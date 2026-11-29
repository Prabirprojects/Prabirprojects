"""Generate dark profile cards from GitHub's aggregate contribution data."""
import json
import os
from collections import Counter
from datetime import date, timedelta
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

QUERY = """
query ProfileMetrics($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
      restrictedContributionsCount
    }
    repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 12, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""
BACKGROUND = "#151515"
INK = "#e8e8e8"
MUTED = "#a8a8a8"
ACCENT = "#ffa500"


def profile_metrics(login):
    request = Request("https://api.github.com/graphql", data=json.dumps({
        "query": QUERY, "variables": {"login": login},
    }).encode(), headers={
        "Authorization": "Bearer " + os.environ["GH_TOKEN"],
        "Content-Type": "application/json",
        "User-Agent": "profile-metrics-workflow",
    })
    with urlopen(request, timeout=25) as response:
        result = json.load(response)
    if result.get("errors") or not result.get("data", {}).get("user"):
        raise RuntimeError("GitHub did not return profile metrics.")
    return result["data"]["user"]


def label(x, y, value, size=14, color=INK, weight=500, anchor="start"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(str(value))}</text>')


def card(title, width, height, parts, background=BACKGROUND):
    description = escape(title)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{description}">'
            f'<title>{description}</title><rect width="100%" height="100%" rx="8" fill="{background}"/>'
            '<g font-family="system-ui,Segoe UI,sans-serif">'
            + label(22, 33, title, 18, ACCENT, 700) + "".join(parts) + "</g></svg>\n")


def stats_card(collection, repos):
    calendar = collection["contributionCalendar"]
    cutoff = date.today() - timedelta(days=29)
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
    recent = sum(day["contributionCount"] for day in days if date.fromisoformat(day["date"]) >= cutoff)
    rows = [("Contributions in the past year", calendar["totalContributions"]),
            ("Contributions in the past 30 days", recent),
            ("Public repositories", repos["totalCount"]),
            ("Stars on displayed public repositories", sum(repo["stargazerCount"] for repo in repos["nodes"]))]
    parts = []
    for i, (name, count) in enumerate(rows):
        y = 65 + i * 23
        parts.extend((label(22, y, name, 13), label(385, y, f"{count:,}", 14, INK, 700, "end")))
    return card("GitHub Stats", 410, 160, parts)


def language_card(repos):
    counts = Counter()
    for repo in repos["nodes"]:
        for edge in repo["languages"]["edges"]:
            counts[edge["node"]["name"]] += edge["size"]
    total = sum(counts.values())
    parts = [label(22, 150, "By bytes · public repositories", 11, MUTED)]
    if not total:
        parts.append(label(22, 80, "No public language data", 13, MUTED))
    else:
        for i, (name, size) in enumerate(counts.most_common(6)):
            x, y = 22 + (i % 2) * 186, 65 + (i // 2) * 27
            parts.extend((f'<circle cx="{x + 4}" cy="{y - 4}" r="4" fill="{ACCENT}"/>',
                          label(x + 15, y, name[:21], 13),
                          label(x + 166, y, f"{size / total:.1%}", 12, MUTED, anchor="end")))
    return card("Top Languages", 410, 160, parts)


def streak_card(calendar):
    days = {date.fromisoformat(day["date"]): day["contributionCount"]
            for week in calendar["weeks"] for day in week["contributionDays"]}
    run = longest = 0
    for day in sorted(days):
        run = run + 1 if days[day] else 0
        longest = max(longest, run)
    day = date.today()
    if not days.get(day):
        day -= timedelta(days=1)
    current = 0
    while days.get(day):
        current += 1
        day -= timedelta(days=1)
    columns = [(103, "Total contributions", calendar["totalContributions"]),
               (260, "Current streak", f"{current} days"),
               (415, "Longest streak", f"{longest} days")]
    parts = []
    for x, name, value in columns:
        parts.extend((label(x, 72, value, 19, INK, 750, "middle"),
                      label(x, 100, name, 12, MUTED, anchor="middle")))
    return card("Contribution Streak", 520, 120, parts)


def activity_card(calendar):
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]][-30:]
    counts = [day["contributionCount"] for day in days]
    peak = max([1, *counts])
    parts = []
    for y in (55, 93, 131, 169):
        parts.append(f'<path d="M 32 {y} H 770" stroke="#30354f" stroke-width="1"/>')
    points = [(32 + i * 25, 169 - 110 * count / peak) for i, count in enumerate(counts)]
    if points:
        line = " ".join(f"{x},{y:.1f}" for x, y in points)
        parts.append(f'<polyline points="{line}" fill="none" stroke="#7aa2f7" stroke-width="2.5"/>')
        for (x, y), day in zip(points, days):
            parts.append(f'<circle cx="{x}" cy="{y:.1f}" r="3" fill="#7aa2f7"><title>'
                         f'{day["date"]}: {day["contributionCount"]}</title></circle>')
        parts.extend((label(32, 198, days[0]["date"], 11, "#a9b1d6"),
                      label(770, 198, days[-1]["date"], 11, "#a9b1d6", anchor="end")))
    return card("Contribution Activity · Past 30 Days", 800, 218, parts, "#1a1b27")


def main():
    profile = profile_metrics(os.environ["PROFILE_LOGIN"])
    collection = profile["contributionsCollection"]
    calendar = collection["contributionCalendar"]
    repos = profile["repositories"]
    cards = {
        "github-stats.svg": stats_card(collection, repos),
        "top-languages.svg": language_card(repos),
        "contribution-streak.svg": streak_card(calendar),
        "contribution-activity.svg": activity_card(calendar),
    }
    directory = Path("dist")
    directory.mkdir(exist_ok=True)
    for name, svg in cards.items():
        (directory / name).write_text(svg, encoding="utf-8")
    print(f"Generated {len(cards)} cards. Calendar total: {calendar['totalContributions']}. "
          f"Anonymized private contributions visible to this request: {collection['restrictedContributionsCount']}.")


if __name__ == "__main__":
    main()
