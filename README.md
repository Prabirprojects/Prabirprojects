[![Prabir Kumar Pattanayak • AI Engineer • Voice AI, retrieval-augmented generation and applied ML](./voice.png)](https://prabirprojects.github.io/)

<p align="center">
  <a href="https://prabirprojects.github.io/"><strong>Portfolio</strong></a> &nbsp; · &nbsp;
  <a href="https://jobpilot-ai-orpin.vercel.app/"><strong>Try JobPilot</strong></a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/prabir-kumar-pattanayak-415909233/">LinkedIn</a> &nbsp; · &nbsp;
  <a href="mailto:prabirkupattanayak@gmail.com">Email</a>
</p>

I build Python applications that turn speech into actions. I’m especially interested in what happens when someone changes their mind, interrupts an assistant or asks a question that needs evidence.

## Voice AI in practice

### [HomeCare](https://github.com/Prabirprojects/voice-ai-repair-agent) · A repair scheduling agent

> “I can’t make tomorrow morning. Can someone come in the afternoon?”

HomeCare routes a simulated call to the rescheduling flow, checks for a free slot and updates the booking. A database constraint prevents two visits from taking the same technician’s slot. The demo also handles Hindi and English questions using retrieval over service FAQs.

**[Demo video · 2m 50s](https://github.com/Prabirprojects/voice-ai-repair-agent/releases/tag/v1.0-demo)** (442 MB) &nbsp; · &nbsp; [LangGraph workflow](https://github.com/Prabirprojects/voice-ai-repair-agent/blob/main/src/graph.py) &nbsp; · &nbsp; [Test cases](https://github.com/Prabirprojects/voice-ai-repair-agent/blob/main/tests/test_cases.py)

### [Jarvis](https://github.com/Prabirprojects/my-assistant) · A Windows desktop assistant

Jarvis streams microphone audio and screen frames to Gemini Live. You can interrupt a spoken reply, switch to typing or ask it to operate a desktop app.

[Audio streaming](https://github.com/Prabirprojects/my-assistant/blob/main/audio.py) &nbsp; · &nbsp; [Screen capture](https://github.com/Prabirprojects/my-assistant/blob/main/screen.py) &nbsp; · &nbsp; [Release](https://github.com/Prabirprojects/my-assistant/releases/tag/v1.0.0) &nbsp; · &nbsp; [Agensi skill](https://www.agensi.io/skills/jarvis-desktop-companion)

### [AI Mock Interview Coach](https://github.com/Prabirprojects/ai-mock-interview-coach) · Feedback on spoken answers

The coach transcribes an answer, measures speaking pace, long pauses and filler words, then reads back a suggested rewrite. A Markdown scorecard keeps the feedback available after the session.

[Speech analysis](https://github.com/Prabirprojects/ai-mock-interview-coach/blob/main/speech_radar.py) &nbsp; · &nbsp; [Evaluator](https://github.com/Prabirprojects/ai-mock-interview-coach/blob/main/evaluator.py) &nbsp; · &nbsp; [Release](https://github.com/Prabirprojects/ai-mock-interview-coach/releases/tag/v1.0.0)

## What I measure

**Can a recommender find similar titles without seeing their genres?** I removed genres from the ranking features and checked how often the top ten recommendations still shared a genre with the query title.

| Netflix catalog · 500 queries | Genre precision@10 |
|:---|---:|
| Random recommendations | 24.1% |
| TF-IDF and cosine similarity, genres withheld | **51.4%** |

This measures catalog similarity. The dataset has no viewer ratings. [Read the evaluation](https://github.com/Prabirprojects/Netflix-Content-Recommendation-System#evaluation) · [Explore the notebook](https://github.com/Prabirprojects/Netflix-Content-Recommendation-System/blob/main/netflix_recommender.ipynb)

## More projects

- **[PDF question answering](https://prabirprojects.github.io/#work)** · Explore how passages are retrieved to support an answer using LangChain and FAISS.
- **[Restaurant idea generator](https://github.com/Prabirprojects/AI-Restaurant-Idea-Generator)** · Turn a brief into a menu and launch plan with structured output validated by Pydantic.
- **[Financial fraud detection](https://github.com/Prabirprojects/Financial-Fraud-Detection)** · Compare logistic regression and random forests on imbalanced transaction data.
- **[JobPilot](https://jobpilot-ai-orpin.vercel.app/)** · Browse employer listings across India as a guest or sign in to match a résumé and save jobs.

<details>
<summary>Data analysis, dashboards and GitHub activity</summary>

[Global malnutrition analysis](https://github.com/Prabirprojects/Data-Analysis) · [Air quality in India](https://github.com/Prabirprojects/Air_quality_report_dashboard) · [Portfolio source](https://github.com/Prabirprojects/prabirprojects.github.io)

![Recent GitHub contributions](https://raw.githubusercontent.com/Prabirprojects/Prabirprojects/output/contribution-activity.svg)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Prabirprojects/Prabirprojects/output/github-contribution-grid-snake-dark.svg">
  <img alt="Contribution snake animation" src="https://raw.githubusercontent.com/Prabirprojects/Prabirprojects/output/github-contribution-grid-snake.svg">
</picture>

</details>

---

**Gurugram, India** · MCA, Sambalpur University · Former AI data annotation intern at RT Network Solutions

I’m open to early-career AI engineering and applied ML roles in Delhi NCR or remote. [Get in touch](mailto:prabirkupattanayak@gmail.com)
