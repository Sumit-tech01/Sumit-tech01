<p align="center">
  <img src="./assets/orbit.svg" width="100%" alt="Sumit Jagtap · Applied AI and full-stack development · Pune, India" />
</p>

<h1 align="center">Sumit Jagtap</h1>
<p align="center"><strong>AI Product Engineering · Full-Stack Development · Open-Source Contributions</strong></p>
<p align="center">Computer Science student in Pune, India · Founder of Clariyo · Building practical AI products and reliable software</p>

<p align="center">
  <a href="https://sumitjagtap.dev/"><strong>Portfolio ↗</strong></a> &nbsp;·&nbsp;
  <a href="https://sumitjagtap.dev/resume">Résumé</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/sumitjagtappatil/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="https://sumitjagtap.dev/social-media">Social profiles</a> &nbsp;·&nbsp;
  <a href="mailto:jagtapsumitt@gmail.com">Email</a>
</p>

## About me

I'm Sumit Jagtap, a B.Tech Computer Science student at Ajeenkya D Y Patil University, Pune, focused on AI, machine learning and data science. I build AI-powered products, full-stack applications, developer tooling and automation systems. My independent project experience includes designing interfaces, building APIs, working with databases, integrating models and testing the edge cases that affect real users.

I enjoy investigating what happens when a system fails between two apparently successful steps: a save that succeeds but a refresh that fails, a workflow that ends with work still queued, or a model that goes offline mid-request. I care about reproducible fixes and clear engineering decisions, not just working demos.

**Open to AI engineering, software engineering and full-stack internships (remote or Pune).**

[Open source](#open-source) · [Selected projects](#selected-projects) · [Technical toolkit](#technical-toolkit) · [More work](#more-public-work) · [Connect](#connect)

## Open source

| 38 | 14 | 21 | 25 |
| :---: | :---: | :---: | :---: |
| Upstream PRs opened | **Merged upstream (including maintainer landing)** | Open upstream PRs | External repositories |

| 100 repositories (73 public) | 53 total PRs (22 merged) | 2 public upstream bug reports | 3 upstream PRs closed without merge |
| :---: | :---: | :---: | :---: |

<sub>Verified GitHub snapshot: 31 December 2026. Public repositories include forks; upstream PRs exclude my own repositories. GitHub marked 22 PRs merged overall: 14 upstream and 8 in my own repositories. Of the 14 upstream merges, 13 merged directly and slop-check #1047 landed through maintainer PR #1049. Open PRs are proposals, not accepted fixes. <a href="https://github.com/search?q=is%3Apr+is%3Apublic+author%3ASumit-tech01+-user%3ASumit-tech01&amp;type=pullrequests">Check current PR status ↗</a></sub>

### Merged contributions

| Project | Contribution | Result |
| :--- | :--- | :---: |
| [AWS CDK CLI #2245](https://github.com/aws/aws-cdk-cli/pull/2245) | Prevent concurrent Docker asset pushes from racing and failing. | Merged |
| [Microsoft Durable Task Python #384](https://github.com/microsoft/durabletask-python/pull/384) | Isolate sync client failure tracking by channel and start recovery cooldown at the first replacement. | Merged |
| [SeniorDS #11](https://github.com/turki013/seniords/pull/11) | Handle undefined WAPE and infinite bootstrap inputs. | Merged |
| [SeniorDS #13](https://github.com/turki013/seniords/pull/13) | Compare split leakage using matched test observations. | Merged |
| [MemoBox #6](https://github.com/study8677/memobox/pull/6) | Fix duplicate detection when project names contain colons. | Merged |
| [LogosNote #5](https://github.com/study8677/LogosNote/pull/5) | Prevent stale asynchronous title generation from reviving deleted notes or losing edits. | Merged |
| [Browser Sense #45](https://github.com/Veer376/browser-sense/pull/45) | Correct global regular-expression filters in browser event listeners. | Merged |
| [JevAlt #80](https://github.com/mertkayacs/jevalt/pull/80) | Preserve “unknown” as a normal choice when abstention is disabled. | Merged |
| [AWS Labs VAMS #3231](https://github.com/awslabs/visual-asset-management-system/pull/3231) | Isolate CLI tests from a developer’s real profile configuration. | Merged |
| [Poly Hammer Character DNA #398](https://github.com/poly-hammer/character-dna-addon/pull/398) | Preserve case when mirroring word-side tokens. | Merged |
| [TesterKit #384](https://github.com/pragmatest-dev/testerkit/pull/384) | Clarify safe wiring readings and run-history guidance in documentation. | Merged |
| [Microsoft FreeHand #1149](https://github.com/microsoft/FreeHand/pull/1149) | Preserve literal image labels in terminal history. | Merged |
| [slop-check #1047](https://github.com/tisankanj/slop-check/pull/1047) | Explain configured custom rules; maintainer retained my commits in the landing PR. | [Landed via #1049](https://github.com/tisankanj/slop-check/pull/1049) |
| [OpenModelRouter #12](https://github.com/Zacaria/openmodelrouter/pull/12) | Return HTTP 502 for failed command route decisions instead of incorrectly rejecting valid proxy requests with 400; 19 focused local tests passed. | Merged |

### Engineering highlights in review

- **[AWS Durable Execution SDK Python #1041](https://github.com/aws/aws-durable-execution-sdk-python/pull/1041):** avoid repeatedly tokenizing the same state in an inline decider. 34 focused fixture tests passed; type checking was re-run after review feedback.
- **[AWS Durable Execution SDK Python #1019](https://github.com/aws/aws-durable-execution-sdk-python/pull/1019):** suppress redundant terminal-step replay spans. Addressed maintainer feedback; 701 targeted telemetry and replay tests passed.
- **[Microsoft Durable Task Python #393](https://github.com/microsoft/durabletask-python/pull/393):** preserve client recovery failure streaks through expected long-poll deadlines. Added regression tests and updated three package changelogs.
- **[Cloudflare AI Gateway #709](https://github.com/cloudflare/ai/pull/709):** send the correct token-limit parameter for reasoning models without changing unrelated providers or explicit overrides. 57 provider tests passed locally.
- **[TravelPlanner #116](https://github.com/NxtLabTech/TravelPlanner/pull/116):** separate a successful activity save from itinerary refresh failure; 50 backend and 15 frontend tests passed locally. [#119](https://github.com/NxtLabTech/TravelPlanner/pull/119) places duplicate detection and insertion in one transaction.

### Complete upstream PR index

<details>
<summary><strong>Explore all 38 PRs across 25 upstream repositories</strong></summary>

| Repository | Pull requests and status |
| :--- | :--- |
| **[aws/aws-advanced-python-wrapper](https://github.com/aws/aws-advanced-python-wrapper)** | [#1469](https://github.com/aws/aws-advanced-python-wrapper/pull/1469) Open |
| **[aws/aws-cdk-cli](https://github.com/aws/aws-cdk-cli)** | [#2245](https://github.com/aws/aws-cdk-cli/pull/2245) Merged · [#2223](https://github.com/aws/aws-cdk-cli/pull/2223) Open |
| **[aws/aws-durable-execution-sdk-python](https://github.com/aws/aws-durable-execution-sdk-python)** | [#1041](https://github.com/aws/aws-durable-execution-sdk-python/pull/1041) Open · [#1026](https://github.com/aws/aws-durable-execution-sdk-python/pull/1026) Closed (not merged) · [#1019](https://github.com/aws/aws-durable-execution-sdk-python/pull/1019) Open |
| **[aws/aws-durable-execution-sdk-rust](https://github.com/aws/aws-durable-execution-sdk-rust)** | [#261](https://github.com/aws/aws-durable-execution-sdk-rust/pull/261) Open |
| **[awslabs/visual-asset-management-system](https://github.com/awslabs/visual-asset-management-system)** | [#3231](https://github.com/awslabs/visual-asset-management-system/pull/3231) Merged |
| **[Azure/fiberd](https://github.com/Azure/fiberd)** | [#137](https://github.com/Azure/fiberd/pull/137) Open |
| **[cloudflare/ai](https://github.com/cloudflare/ai)** | [#709](https://github.com/cloudflare/ai/pull/709) Open |
| **[google/adk-go](https://github.com/google/adk-go)** | [#2800](https://github.com/google/adk-go/pull/2800) Open |
| **[hyperium/headers](https://github.com/hyperium/headers)** | [#241](https://github.com/hyperium/headers/pull/241) Open |
| **[mertkayacs/jevalt](https://github.com/mertkayacs/jevalt)** | [#80](https://github.com/mertkayacs/jevalt/pull/80) Merged |
| **[microsoft/durabletask-go](https://github.com/microsoft/durabletask-go)** | [#226](https://github.com/microsoft/durabletask-go/pull/226) Open |
| **[microsoft/durabletask-python](https://github.com/microsoft/durabletask-python)** | [#393](https://github.com/microsoft/durabletask-python/pull/393) Open · [#384](https://github.com/microsoft/durabletask-python/pull/384) Merged |
| **[microsoft/FreeHand](https://github.com/microsoft/FreeHand)** | [#1149](https://github.com/microsoft/FreeHand/pull/1149) Merged · [#1146](https://github.com/microsoft/FreeHand/pull/1146) Closed (not merged) |
| **[microsoft/powerquery-language-services](https://github.com/microsoft/powerquery-language-services)** | [#439](https://github.com/microsoft/powerquery-language-services/pull/439) Open |
| **[NxtLabTech/TravelPlanner](https://github.com/NxtLabTech/TravelPlanner)** | [#119](https://github.com/NxtLabTech/TravelPlanner/pull/119) Open · [#118](https://github.com/NxtLabTech/TravelPlanner/pull/118) Open · [#116](https://github.com/NxtLabTech/TravelPlanner/pull/116) Open · [#117](https://github.com/NxtLabTech/TravelPlanner/pull/117) Open · [#115](https://github.com/NxtLabTech/TravelPlanner/pull/115) Open · [#114](https://github.com/NxtLabTech/TravelPlanner/pull/114) Open |
| **[poly-hammer/character-dna-addon](https://github.com/poly-hammer/character-dna-addon)** | [#398](https://github.com/poly-hammer/character-dna-addon/pull/398) Merged |
| **[pragmatest-dev/testerkit](https://github.com/pragmatest-dev/testerkit)** | [#384](https://github.com/pragmatest-dev/testerkit/pull/384) Merged · [#203](https://github.com/pragmatest-dev/testerkit/pull/203) Closed (not merged) |
| **[rtk-ai/rtk](https://github.com/rtk-ai/rtk)** | [#5427](https://github.com/rtk-ai/rtk/pull/5427) Open |
| **[study8677/LogosNote](https://github.com/study8677/LogosNote)** | [#33](https://github.com/study8677/LogosNote/pull/33) Open · [#5](https://github.com/study8677/LogosNote/pull/5) Merged |
| **[study8677/memobox](https://github.com/study8677/memobox)** | [#6](https://github.com/study8677/memobox/pull/6) Merged |
| **[supabase/supabase-js](https://github.com/supabase/supabase-js)** | [#3006](https://github.com/supabase/supabase-js/pull/3006) Open |
| **[tisankanj/slop-check](https://github.com/tisankanj/slop-check)** | [#1047](https://github.com/tisankanj/slop-check/pull/1047) Landed via [#1049](https://github.com/tisankanj/slop-check/pull/1049) |
| **[turki013/seniords](https://github.com/turki013/seniords)** | [#13](https://github.com/turki013/seniords/pull/13) Merged · [#11](https://github.com/turki013/seniords/pull/11) Merged |
| **[Veer376/browser-sense](https://github.com/Veer376/browser-sense)** | [#45](https://github.com/Veer376/browser-sense/pull/45) Merged |
| **[Zacaria/openmodelrouter](https://github.com/Zacaria/openmodelrouter)** | [#12](https://github.com/Zacaria/openmodelrouter/pull/12) Merged |

</details>

### Bug reports

| Project | Investigation |
| :--- | :--- |
| [Cloudflare Workers SDK #17868](https://github.com/cloudflare/workers-sdk/issues/17868) | Wrangler reports an expected R2-disabled account state as an unexpected API failure, rather than guiding the user to activation. |
| [Epic Games OpenRigLogic #7](https://github.com/EpicGames/OpenRigLogic/issues/7) | Reproducible singular-matrix inversion discrepancy; reported with a minimal C++ reproducer and requested clarification of the intended API behavior. |

My contribution workflow: reproduce the issue, understand the repository's conventions, use a focused regression test, run relevant checks, and follow up on review feedback. I keep local test results distinct from upstream CI and maintainer acceptance.

## Selected projects

### AI, agents and developer tools

| Project | What I'm building / exploring |
| :--- | :--- |
| **[Clariyo](https://sumitjagtap.dev/projects/clariyo)** · Founder | A student opportunity platform bringing mentoring, hackathons, career opportunities and founder communities together. Pre-launch development. |
| **[Buddy Skill](https://github.com/Sumit-tech01/buddy-skill)** | A cross-agent skill catalog with a small project-local router and on-demand retrieval of original upstream skills. The V0.3 release provides 12 verified original skills and 834 reference-only catalog paths. |
| **[VERB Browser](https://github.com/Sumit-tech01/verb-browser)** | An Electron-based voice and agentic browser prototype exploring voice commands, supervised browser automation and approval flows. Work in progress; voice latency and interruption handling still require refinement. |
| **DevOS / Godfather** | An experimental development environment for turning project briefs into structured application-building workflows, with controlled tools and human review. |
| **InternHunter AI** | A prototype workflow for discovering internship opportunities, scoring fit and preparing human-reviewed applications. |
| **OSS Hunter AI** | A prototype for finding relevant open-source issues and tracking contribution workflows, with review and verification safeguards. |
| **PharmaGuru AI** | A bilingual English/Marathi educational assistant for pharmacy study, exploring document extraction, retrieval and AI-assisted explanations. Educational, not clinical advice. |
| **[TAKE ONE Studio](https://github.com/Sumit-tech01/takeone-studio)** | AI-assisted creative workflow with structured content drafts, a React/TypeScript interface, API output validation and quota/error handling. |
| **[Email Triage OpenEnv](https://github.com/Sumit-tech01/Email_Triage_OpenEnv_final)** | A simulated inbox environment for agent evaluation, including urgency, routing, personal-information detection and reply grading. Python and Docker. |
| **[AI Rewrite](https://github.com/Sumit-tech01/AI-Rewrite-Workspace-)** | Text rewriting API with model failure handling and a clearly identified local fallback. Python and Flask. |
| **FlipSearch** | Product-review search experiment combining semantic SBERT retrieval with keyword BM25 ranking, served through FastAPI. [Search app](https://sumittech-flipsearch.hf.space/) · [API docs](https://sumittech-flipsearch.hf.space/docs). |
| **[ARIA](https://github.com/Sumit-tech01/ARIA-v2.5-Online)** and **[VOS](https://github.com/Sumit-tech01/VOS-Voice-OS)** | Voice-assistant and command-routing experiments across speech recognition, model integration and interactive interfaces. |

### Full-stack, web and product engineering

| Project | What it does |
| :--- | :--- |
| **[Professional Knowledge Hub](https://sumitjagtap.dev/)** | My engineering portfolio, including project case studies, open-source activity, technical experience and résumé. Built with Next.js and TypeScript. |
| **Vibloo** | A random video and text conversation product under development, exploring real-time communication and moderation. |
| **[Anatomia](https://github.com/Sumit-tech01/3d-biology)** | An interactive 3D biology and anatomy learning prototype. [Live preview](https://3d-biology.vercel.app/). |
| **[3D Architecture](https://github.com/Sumit-tech01/3d-building)** | A web-based architectural visualization prototype exploring interactive property interiors and lighting. [Live preview](https://3d-building-sable.vercel.app/). |
| **[Personal Bank](https://github.com/Sumit-tech01/personal-bank)** | Marathi/English ledger for farm families, tracking crop sales, loans and expenses with local storage and synchronization. |
| **[Miraesta](https://github.com/Sumit-tech01/Miraesta)** | E-commerce product interface and shopping/checkout exploration. |
| **[DevSphere Community](https://github.com/Sumit-tech01/DevSphere-Community)** | An open developer community for coding challenges, project reviews and collaboration, with repository validation tools. |
| **[TagIT](https://github.com/Sumit-tech01/esp32-rfid-attendance)** | ESP32 RFID attendance prototype with an OLED interface and event logging to Google Sheets. |

Some products are prototypes or pre-launch and their source repositories are private. Public code and current project status are linked where available.

## Technical toolkit

| Area | Tools, concepts and interests |
| :--- | :--- |
| **Languages** | Python, TypeScript, JavaScript, HTML, CSS, foundational C/C++ |
| **AI engineering** | LLM integrations, agent workflows, retrieval-augmented generation, SBERT, BM25, Transformers, speech recognition, evaluation |
| **Frontend** | React, Next.js, accessible UI, responsive layouts, client state, Electron |
| **Backend** | FastAPI, Flask, Node.js, REST APIs, validation, asynchronous workflows |
| **Databases** | PostgreSQL, SQLite, MongoDB, IndexedDB, Cloudflare D1 |
| **Cloud and delivery** | Cloudflare Workers, R2, Vercel, Docker, GitHub Actions |
| **Engineering quality** | Git/GitHub, unit and regression tests, debugging, type checking, review, defensive error handling |
| **Learning through open source** | Go concurrency, Rust error handling, Python SDK reliability and distributed workflows |

## More public work

<details>
<summary><strong>Earlier experiments, applications and community projects</strong></summary>

### AI, data and study

- [MovieRec](https://github.com/Sumit-tech01/MovieRec) · rating-based recommendations, with [original](https://github.com/Sumit-tech01/movie_recommender_system), [updated](https://github.com/Sumit-tech01/Updated-Movie-Recommender) and [Render](https://github.com/Sumit-tech01/MovieRec-render) versions.
- [Voice Sentiment](https://github.com/Sumit-tech01/Voice-Sentiment-Analysis) and [conversational variant](https://github.com/Sumit-tech01/normal-con.-Voice-Sentiment-Analysis) · speech transcription and preprocessing.
- [Sentiment Server](https://github.com/Sumit-tech01/Our-Own-Sentiment-Server) and [Flask Sentiment](https://github.com/Sumit-tech01/professional_flask_sentiment-) · text classification experiments.
- [Patil Skill](https://github.com/Sumit-tech01/patil-skill), [study backend](https://github.com/Sumit-tech01/Chat-gpt-Patil-skill) and [Exam Dashboard](https://github.com/Sumit-tech01/semester-exam-dashboard) · study plans, quizzes and revision.
- [Molecules Studio](https://github.com/Sumit-tech01/Molecules-Studio) · molecular visualization project.
- [ARIA hackathon](https://github.com/Sumit-tech01/-ARIA-ai-assistant), [Email Triage v1](https://github.com/Sumit-tech01/email-triage-openenv-v1) and [earlier OpenEnv](https://github.com/Sumit-tech01/Email_Triage_OpenEnv) · previous agent experiments.

### Business and product interfaces

- [Bank Statement Analysis](https://github.com/Sumit-tech01/Bank-Statement-Analysis-Platform), [Business Metrics](https://github.com/Sumit-tech01/business-metrics-and-real-time-activity.) and [Task Manager](https://github.com/Sumit-tech01/THis-TO-DO-APP-) · finance, analytics and workflow dashboards.
- [Building Management](https://github.com/Sumit-tech01/Building-management-app), [Guardian Bridge](https://github.com/Sumit-tech01/guardian-bridge-ai), [SignSync](https://github.com/Sumit-tech01/sign-language) and [Bharat Sahayak](https://github.com/Sumit-tech01/Bharat-Sahayak) · community, accessibility and public-service prototypes.
- [SumitVerse](https://github.com/Sumit-tech01/SumitVerse_Tech), [early portfolio](https://github.com/Sumit-tech01/sumit-Portfolio) and [normal portfolio](https://github.com/Sumit-tech01/normal-portfolio) · earlier personal sites.

[Browse public repositories ↗](https://github.com/Sumit-tech01?tab=repositories)

</details>

## Education and current direction

**B.Tech Computer Science and Engineering · Ajeenkya D Y Patil University, Pune**

I'm growing toward AI product engineering, with an emphasis on dependable agent workflows, strong full-stack fundamentals, system design and meaningful open-source work. I work in English, Hindi and Marathi.

## Connect

If you're building AI agents, developer tools, a full-stack product, or reliable backend systems, I'd love to hear about the problem you're solving.

- **Portfolio:** [sumitjagtap.dev](https://sumitjagtap.dev/)
- **Résumé:** [Professional profile](https://sumitjagtap.dev/resume)
- **LinkedIn:** [Sumit Jagtap](https://www.linkedin.com/in/sumitjagtappatil/)
- **Email:** [jagtapsumitt@gmail.com](mailto:jagtapsumitt@gmail.com)

<a href="mailto:jagtapsumitt@gmail.com"><img src="./assets/connect.svg" width="100%" alt="Let's build together. Email Sumit Jagtap." /></a>
