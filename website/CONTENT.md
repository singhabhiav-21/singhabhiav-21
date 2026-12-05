# Website content

Collected on 2026-12-05 from the GitHub profile README, public GitHub data and public repo READMEs. Solutra and SpaceCorps text is from the write-ups Abhinav supplied. Private repos are not included.

---

## Identity

- **Name:** Abhinav Singh
- **GitHub:** https://github.com/singhabhiav-21
- **Avatar:** https://avatars.githubusercontent.com/u/184562090?v=4
- **Location:** Växjö, Sweden
- **Education:** Final-year Computer Science student at Linnaeus University, Sweden
- **Tagline:** Final-year CS student at Linnaeus University building backend systems and applied AI.
- **Status:** Open to graduate software engineering roles
- **Typing-line phrases used on the profile:** Backend & Applied AI · Backend Engineering Intern @ Solutra AI · Software Engineering Intern @ SpaceCorps · Open to graduate software roles

## Contact

- **Email:** abhinav.singh9421@gmail.com
- **LinkedIn:** https://www.linkedin.com/in/abhinav-singh-0b66a1320/
- **GitHub:** https://github.com/singhabhiav-21

## Ask me about

Backend and API design · LLM evaluation · RAG · E-invoicing (EN 16931, XRechnung, Peppol)

---

## Experience

### Solutra AI · Backend Engineering Intern

Solutra builds an operating system for small companies, starting with real-estate agencies: website, CRM, email, documents and AI agents sharing one knowledge layer about every customer. I've worked on two of its AI systems, making each one measurable first, then improving what the numbers showed.

**Short version (profile):**
- **Buyer–property matching:** hand-labelled 100+ buyer–property pairs (81% blind agreement with my supervisor, Cohen's κ ≈ 0.60), built an evaluation rig with bootstrap confidence intervals, and a ranker that matches buyers' own words across languages using pgvector embeddings
- **AI assistant:** a 50-task evaluation suite from real requests, including prompt-injection traps, with every answer checked in code for language, facts, invented numbers or times, and unrequested actions
- **Fixes from the results:** one personal letter per buyer in a single step (the clearest gain on re-measuring), chat history stored per user with row-level security and erased on GDPR requests, and a ranked morning list computed in code
- **13+ pull requests**, one change each with its own tests, reviewed by my supervisor

**Longer detail (for a case-study page, if the template has one):**

*Buyer–property matching*
- Read the matching pipeline (SQL functions, scoring, feedback storage), wrote a map of how it works, and proposed how to measure it: precision@3 ("are the first three people worth calling?") and NDCG@10 for ranking quality, with the ways each metric could mislead
- No labelled data existed, so I wrote labelling rules first, then judged 100+ buyer–property pairs, logging every rule change. Blind agreement with my supervisor's labels: 81% (Cohen's κ ≈ 0.60). Two properties sealed away as a held-out test
- Evaluation rig scores any ranker against those labels with bootstrap confidence intervals; building it found and fixed bugs in agency scoping and held-out data handling
- Learning ranker: reads buyers' own words across languages with embeddings in Postgres (pgvector), so *"ruhig, Meerblick"* can match *"tranquila, vistas al mar"*; learns per agency from viewings and rejections; handles negation ("no pool"); every suggestion has a reason traceable to a real sentence or event; falls back to the old rules with too little history
- Honest result: most of the gain came from ranking more buyers, not from learning, and I reported it that way

*AI assistant*
- 50-task evaluation suite from real requests (drafting, questions about the agency's data, multi-step jobs, prompt-injection traps), every answer checked in code; runs against a seeded demo agency with deliberate contradictions and refuses to run on real or stale data
- Fixed how answers are assembled (a later "correction" could silently replace the whole answer)
- Server-side conversation history per user with row-level security, erased properly on GDPR "forget me" requests
- Agent corrections saved as lasting facts about a person
- Group emails: one personal letter per buyer in a single step instead of a slow loop, the clearest gain in the follow-up measurement
- Time handling: weekdays next to dates, date-only tasks, no invented times
- Task ownership and the "mine vs. whole agency" rule
- Morning list: "What do I do first today?" ranked per agent, computed in code, with a ready action for each point
- Re-ran the full suite and wrote up what improved, what didn't, and what might be noise

*How I work*
- Measure first, then change, then measure again. Report the result even when it's unflattering
- Put rules in code and let the model handle the language
- One change per pull request, each with its own tests

**Tech:** Node.js · React · PostgreSQL / Supabase · pgvector · Claude API (tool use) · OpenAI embeddings · evaluation design

**Rules:** no Solutra repo links, internal code, customer names or screenshots.

### SpaceCorps · Software Engineering Intern

- **Company:** https://github.com/SpaceCorps
- **Project:** [obop](https://github.com/SpaceCorps/obop), an open-source business platform (ERP) in Rust (Apache-2.0)

I proposed and lead the e-invoicing module (EN 16931, Germany and Sweden) for obop. It's delivered in three stages: reading and validating invoices, receiving and building XRechnung and Peppol files, and CI oracles with ZUGFeRD PDFs.

- Built `obop-edi`, a Rust crate that reads German XRechnung invoices into one typed EN 16931 record (parties, lines, VAT and totals), with exact decimals for money
- Hardened the XML input (no DTDs, limits on document size, safe failure on broken files) and verified it against the official KoSIT XRechnung test suite
- Pinned the official CEN validation artefacts and Peppol BIS Billing versions the project builds against
- Accounting and invoicing: reversing a journal entry books the opposite entry as a draft for review; optional issue and due dates, refusing a due date before the issue date; documented which actions trigger side effects

**Pull requests (status checked 2026-12-05):**
| PR | Change | Status |
|----|--------|--------|
| [#201](https://github.com/SpaceCorps/obop/pull/201) | `obop-edi`: read XRechnung CII invoices into one record | Merged |
| [#202](https://github.com/SpaceCorps/obop/pull/202) | German sample invoices checked against expected results | Open |
| [#203](https://github.com/SpaceCorps/obop/pull/203) | UBL invoices and credit notes into the same record | Open |
| [#166](https://github.com/SpaceCorps/obop/pull/166) | Pin CEN validation artefacts 1.3.17 and Peppol BIS Billing 3.0.22 | Merged |
| [#126](https://github.com/SpaceCorps/obop/pull/126) | Reverse books the opposite entry as a draft | Merged |
| [#127](https://github.com/SpaceCorps/obop/pull/127) | Optional issue and due dates; refuse due before issue | Merged |
| [#139](https://github.com/SpaceCorps/obop/pull/139) | Document the actions that use effects | Merged |

**Tech:** Rust · XML (CII / UBL) · EN 16931 · XRechnung · Peppol · GitHub Actions

---

## Projects

### obop (open source, via SpaceCorps)
- **Repo:** https://github.com/SpaceCorps/obop
- **One-liner:** An open-source business platform (ERP) in Rust. I proposed and lead its e-invoicing module (EN 16931, Germany and Sweden).
- Built `obop-edi`, a Rust crate that reads German XRechnung invoices into one typed EN 16931 record (parties, lines, VAT and totals), with exact decimals for money ([#201](https://github.com/SpaceCorps/obop/pull/201))
- Hardened the XML input (no DTDs, limits on document size, safe failure on broken files) and verified it against the official KoSIT XRechnung test suite
- Pinned the official CEN validation artefacts and Peppol BIS Billing versions the project builds against ([#166](https://github.com/SpaceCorps/obop/pull/166))
- Accounting and invoicing changes: journal entry reversal ([#126](https://github.com/SpaceCorps/obop/pull/126)), invoice issue and due dates ([#127](https://github.com/SpaceCorps/obop/pull/127)), documentation of side effects ([#139](https://github.com/SpaceCorps/obop/pull/139))
- In review: German sample invoices ([#202](https://github.com/SpaceCorps/obop/pull/202)) and a UBL reader ([#203](https://github.com/SpaceCorps/obop/pull/203))
- **Tech:** Rust · XML (CII / UBL) · EN 16931 · XRechnung · Peppol · GitHub Actions

### Resume Grader
- **Demo video:** https://www.youtube.com/watch?v=ZfMPQVu_QVk (embed: https://www.youtube-nocookie.com/embed/ZfMPQVu_QVk)
- **Repo:** https://github.com/singhabhiav-21/resume_grader
- **One-liner:** Full-stack RAG app that compares a resume with a job description and returns a requirement-by-requirement gap analysis.
- Semantic matching between resumes and job descriptions using ChromaDB and sentence-transformers (`all-MiniLM-L6-v2`), bucketing each requirement into covered, partial or gap
- Improved PDF text extraction for multi-column resumes using custom preprocessing with PyMuPDF
- Strict PDF validation (magic bytes, size cap, page count, encryption check) and job-description checks against prompt and code injection
- LLM feedback (Gemini) streamed to the client over Server-Sent Events
- FastAPI backend with JWT authentication, PostgreSQL with SQLAlchemy and Alembic migrations; React frontend
- **Tech:** Python · FastAPI · PostgreSQL · ChromaDB · sentence-transformers · Gemini · React · Docker
- Note: OCR is listed in the repo as future work, not a built feature

### FinTracker
- **Repo:** https://github.com/singhabhiav-21/financial_Tracker
- **Live demo:** https://fintracker-kw1h.onrender.com (demo login is in the repo README)
- **Screenshot:** https://github.com/user-attachments/assets/4ff440ac-4b4a-466c-8469-d8c7624cb669
- **One-liner:** Personal finance app focused on backend design, secure data handling and deployment.
- REST API built with FastAPI and a custom DAO layer over MySQL (raw parameterized queries, no ORM)
- CSV bank statement import with flexible column mapping and duplicate detection via transaction hashing
- Monthly PDF reports (ReportLab) and multi-currency accounts with cached exchange rates
- Session-based authentication with salted SHA-256 password hashing and login rate limiting
- GitHub Actions CI pipeline with automated testing; deployed on Render with a managed MySQL instance
- **Tech:** Python · FastAPI · MySQL · Pandas · ReportLab · Chart.js · GitHub Actions · Docker

### OptimizerAi
- **Repo:** https://github.com/singhabhiav-21/OptimizerAi
- **Demo video:** https://www.youtube.com/watch?v=6C9dWa64vZw (embed: https://www.youtube-nocookie.com/embed/6C9dWa64vZw)
- **One-liner:** A routing layer that sends each financial question to one of four local LLMs based on task type, built on top of the FinTracker backend.
- Routes queries across Phi-3, Gemma 3, Qwen 2.5 and LLaMA 3 based on task classification, with a manual model override
- Local-first inference via Ollama, with Groq as a cloud fallback
- Builds structured context from transactions, balances and categories before each call; computes a financial health score
- Streams tokens back over Server-Sent Events
- **Tech:** Python · FastAPI · MySQL · Ollama · Groq API · httpx

---

## Tech stack

- **Languages:** Python, Java, Rust, JavaScript
- **Backend & data:** FastAPI, Spring Boot, Node.js, React, PostgreSQL, MySQL, Supabase, pgvector, ChromaDB
- **Tools & AI:** Docker, Git, GitHub Actions, Claude API (tool use), sentence-transformers, Ollama
