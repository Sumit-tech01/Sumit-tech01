<p align="center">
  <img src="./assets/orbit.svg" width="100%" alt="Sumit Jagtap · Applied AI and full-stack development · Pune, India" />
</p>

<p align="center">
  <a href="https://sumitjagtap.vercel.app/"><strong>Portfolio ↗</strong></a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/sumitjagtappatil/">LinkedIn</a> &nbsp; · &nbsp;
  <a href="https://sumitjagtap.vercel.app/assets/Sumit_Jagtap_AI_Companies_Resume.pdf">Résumé</a> &nbsp; · &nbsp;
  <a href="mailto:sumitpatil.tech@gmail.com">Email</a>
</p>

I'm **Sumit Jagtap**, a computer science student at Ajeenkya D Y Patil University in Pune and the founder of [**Clariyo**](https://clariyo.vercel.app/). I build search tools, voice assistants and software that works in Marathi and English.

My favorite bugs hide between two steps that work on their own. I've been looking at what happens [after a save](#when-a-save-succeeds-but-the-screen-says-it-failed), [when a workflow ends](https://github.com/microsoft/durabletask-go/pull/226) and [when a model goes offline](https://github.com/Sumit-tech01/AI-Rewrite-Workspace-).

**Open to AI engineering and full-stack internships** · Remote or Pune · B.Tech class of 2029

[Open source](#open-source) &nbsp; / &nbsp; [Projects](#projects) &nbsp; / &nbsp; [Tools I use](#tools-i-use)

## Open source

<img src="./assets/dashboard.svg" width="100%" alt="Year-to-date public activity. Monthly bars show commits in my own public non-fork repositories and pull requests opened in other people's public repositories." />

<sub>Public repos include forks. Lime counts my commits on default branches of public non-forks. Cyan counts PRs I opened in external repos. Dates use IST. <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3ASumit-tech01+-user%3ASumit-tech01&amp;type=pullrequests">Current PR status ↗</a></sub>

### When a save succeeds but the screen says it failed

In **TravelPlanner**, the server could save an activity successfully, then fail to reload the itinerary. The form stayed open and invited the user to save the same activity again. In [#116](https://github.com/NxtLabTech/TravelPlanner/pull/116) I separated those outcomes. A successful save now closes the form and explains what happened if the refresh failed. The patch passed 50 backend tests and 15 frontend tests locally.

What if two identical requests arrive together? [#119](https://github.com/NxtLabTech/TravelPlanner/pull/119) puts the duplicate check and the write in one SQLite transaction. The second request gets an HTTP `409 Conflict`.

### Pull requests by project

Between 5 and 11 December 2026, I opened **13 pull requests across 8 external repositories**. All 13 were open as of 12 December.

| Project | What I proposed |
| :--- | :--- |
| **Microsoft** · Durable Task Go [#226](https://github.com/microsoft/durabletask-go/pull/226) | Drop queued work when a workflow ends, while letting activities already in progress finish. |
| **Google** · ADK Go [#2800](https://github.com/google/adk-go/pull/2800) | Avoid copying locks during JSON conversion and stop a fallback from repeating a panic. |
| **AWS** · CDK CLI [#2223](https://github.com/aws/aws-cdk-cli/pull/2223) | Report failed deletions individually so the cleanup log counts only assets actually removed. |
| **AWS** · Durable Execution SDK for Rust [#261](https://github.com/aws/aws-durable-execution-sdk-rust/pull/261) | Reject durable operations inside `on_pause` before they consume an operation ID. |
| **Supabase** · JavaScript [#3006](https://github.com/supabase/supabase-js/pull/3006) | Let browser-only TypeScript projects use Storage uploads without installing Node.js type declarations. |
| **Hyperium** · Headers [#241](https://github.com/hyperium/headers/pull/241) | Reject paths, query strings and fragments where an HTTP origin is expected. |
| **RTK** · Rust CLI [#5427](https://github.com/rtk-ai/rtk/pull/5427) | Mark a daily telemetry ping as sent only after the request succeeds, so a network failure allows a retry. |
| **NxtLabTech** · TravelPlanner | Handle [large budgets](https://github.com/NxtLabTech/TravelPlanner/pull/114), [long IDs](https://github.com/NxtLabTech/TravelPlanner/pull/115), [refresh failures](https://github.com/NxtLabTech/TravelPlanner/pull/116), [years below 100](https://github.com/NxtLabTech/TravelPlanner/pull/117), [date conflicts](https://github.com/NxtLabTech/TravelPlanner/pull/118) and [simultaneous saves](https://github.com/NxtLabTech/TravelPlanner/pull/119). |

## Projects

### FlipSearch · Search across 205,000+ product reviews

A shopper might search for *“quiet fan for a small room.”* A useful review might say *“I can sleep with it running.”* I built FlipSearch to find those connections across Flipkart reviews while keeping exact product terms in the ranking.

<img src="./assets/retrieval.svg" width="100%" alt="An example query splits into semantic search with SBERT and keyword search with BM25. The two rankings combine to find relevant reviews." />

**SBERT** matches meaning and **BM25** matches keywords. I combine the rankings, then use the retrieved reviews to ground the answers served through **FastAPI**.

[Project notes](https://sumitjagtap.vercel.app/projects) · [Search app](https://sumittech-flipsearch.hf.space/) · [API docs](https://sumittech-flipsearch.hf.space/docs)

### What else I've built

| Project | How it works |
| :--- | :--- |
| **[Clariyo](https://clariyo.vercel.app/)**<br>Founder · Pre-launch | I'm building a place for students to find mentors, hackathons and career opportunities. The waitlist is open while I build the platform. |
| **[Email Triage OpenEnv](https://github.com/Sumit-tech01/Email_Triage_OpenEnv_final)**<br>Python · Docker | A simulated inbox tests an agent at three difficulty levels. [Graders](https://github.com/Sumit-tech01/Email_Triage_OpenEnv_final/blob/main/env/graders.py) score urgency, routing, detection of personal information and the quality of draft replies. |
| **[AI Rewrite](https://github.com/Sumit-tech01/AI-Rewrite-Workspace-)**<br>Python · Flask | When the external model fails, the [rewrite endpoint](https://github.com/Sumit-tech01/AI-Rewrite-Workspace-/blob/main/server.py) can fall back to a local rewriter and tell the user which path produced the result. |
| **[Personal Bank](https://github.com/Sumit-tech01/personal-bank)**<br>Next.js · IndexedDB | A Marathi and English ledger for farm families. It records crop sales, loans and expenses locally, then sends changes to the server for [sync](https://github.com/Sumit-tech01/personal-bank/blob/main/src/lib/sync.ts). |
| **[ARIA](https://github.com/Sumit-tech01/ARIA-v2.5-Online)**<br>React · TypeScript | A voice assistant that detects pauses, displays the microphone waveform and turns Gemini responses into speech with Murf. |
| **[TagIT](https://github.com/Sumit-tech01/esp32-rfid-attendance)**<br>ESP32 · C++ | An RFID tap clocks a person in or out. The device shows the result on an OLED screen and sends the event to Google Sheets through Make. |
| **[DevSphere](https://github.com/Sumit-tech01/DevSphere-Community)**<br>GitHub Discussions · Python | A developer community with coding challenges, project reviews and a [validation script](https://github.com/Sumit-tech01/DevSphere-Community/blob/main/scripts/validate_repository.py) that checks links, templates and discussion posts. |

<details>
<summary><strong>Explore the rest of my public work</strong> · Projects, earlier versions and forks</summary>

### AI, voice and developer tools

- **Recommendation systems** · [MovieRec](https://github.com/Sumit-tech01/MovieRec) recommends films from ratings using item-based collaborative filtering. Related versions include [the original](https://github.com/Sumit-tech01/movie_recommender_system), [an update](https://github.com/Sumit-tech01/Updated-Movie-Recommender) and [the Render build](https://github.com/Sumit-tech01/MovieRec-render).
- **Voice and text** · [Voice Sentiment](https://github.com/Sumit-tech01/Voice-Sentiment-Analysis) records and transcribes speech. The [conversational version](https://github.com/Sumit-tech01/normal-con.-Voice-Sentiment-Analysis) adds audio preprocessing. My text classifiers use [TF-IDF and logistic regression](https://github.com/Sumit-tech01/Our-Own-Sentiment-Server) and [DistilBERT](https://github.com/Sumit-tech01/professional_flask_sentiment-).
- **Assistants** · [ARIA hackathon build](https://github.com/Sumit-tech01/-ARIA-ai-assistant) and [VOS](https://github.com/Sumit-tech01/VOS-Voice-OS) explore voice interaction, command routing and memory. The email agent started with [v1](https://github.com/Sumit-tech01/email-triage-openenv-v1) and an [earlier OpenEnv package](https://github.com/Sumit-tech01/Email_Triage_OpenEnv).
- **Study tools** · [Patil Skill](https://github.com/Sumit-tech01/patil-skill) and my [FastAPI study backend](https://github.com/Sumit-tech01/Chat-gpt-Patil-skill) explore explanations, quizzes and study plans. [Exam Dashboard](https://github.com/Sumit-tech01/semester-exam-dashboard) organizes revision.

### Apps, interfaces and prototypes

- **Business tools** · [Statement analysis](https://github.com/Sumit-tech01/Bank-Statement-Analysis-Platform) extracts transactions from documents. The [ERP dashboard](https://github.com/Sumit-tech01/business-metrics-and-real-time-activity.) tracks finance and inventory. [Task management](https://github.com/Sumit-tech01/THis-TO-DO-APP-) includes Kanban and calendar views.
- **Product interfaces** · [Miraesta](https://github.com/Sumit-tech01/Miraesta) covers shopping and checkout. [Building Management](https://github.com/Sumit-tech01/Building-management-app) is a mobile prototype for residents, complaints and maintenance.
- **Early work** · [Guardian Bridge](https://github.com/Sumit-tech01/guardian-bridge-ai) explores family care dashboards. [SignSync](https://github.com/Sumit-tech01/sign-language) is a sign-language video interface. [Bharat Sahayak](https://github.com/Sumit-tech01/Bharat-Sahayak) is a design and requirements document for explaining government schemes.
- **Personal sites** · [SumitVerse](https://github.com/Sumit-tech01/SumitVerse_Tech), [an early portfolio](https://github.com/Sumit-tech01/sumit-Portfolio), [a later version](https://github.com/Sumit-tech01/normal-portfolio) and [this profile](https://github.com/Sumit-tech01/Sumit-tech01).

### Public forks

I keep these separate from my own projects. My pull requests are listed above.

[ADK Go](https://github.com/Sumit-tech01/adk-go) · [AWS CDK](https://github.com/Sumit-tech01/aws-cdk-cli) · [AWS Durable Execution](https://github.com/Sumit-tech01/aws-durable-execution-sdk-rust) · [AWS Network Policy Agent](https://github.com/Sumit-tech01/aws-network-policy-agent) · [Durable Task Go](https://github.com/Sumit-tech01/durabletask-go) · [Durable Task Python](https://github.com/Sumit-tech01/durabletask-python) · [Headers](https://github.com/Sumit-tech01/headers) · [RTK](https://github.com/Sumit-tech01/rtk) · [Supabase JS](https://github.com/Sumit-tech01/supabase-js) · [TravelPlanner](https://github.com/Sumit-tech01/TravelPlanner)

</details>

## Tools I use

- **AI and search** · Python, SBERT, BM25, Whisper, Transformers and retrieval-augmented generation
- **Web and APIs** · TypeScript, JavaScript, React, Next.js, FastAPI, Flask and Node.js
- **Data and infrastructure** · SQLite, PostgreSQL, MongoDB, Cloudflare Workers, Docker and GitHub Actions
- **Learning through contributions** · Concurrency in Go and error handling in Rust

<a href="mailto:sumitpatil.tech@gmail.com"><img src="./assets/connect.svg" width="100%" alt="Let's build together. Email Sumit Jagtap." /></a>

I'm especially interested in **search, AI agents and reliable backend systems**. If your team is working on one of those, I'd love to hear which problem you're trying to solve.

**[sumitpatil.tech@gmail.com](mailto:sumitpatil.tech@gmail.com)** · [LinkedIn](https://www.linkedin.com/in/sumitjagtappatil/) · [Portfolio](https://sumitjagtap.vercel.app/) · [X](https://x.com/jagtapsumiit)
