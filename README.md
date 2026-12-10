<img width="100%" src="assets/pixel/header.svg" alt="Abhinav Singh" />

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=VT323&size=30&pause=1000&color=FFEC27&center=true&vCenter=true&width=720&lines=Backend+%26+Applied+AI;Backend+Engineering+Intern+%40+Solutra+AI;Software+Engineer+%40+SpaceCorps+Technology;Open+to+graduate+software+roles" />
    <img src="https://readme-typing-svg.demolab.com?font=VT323&size=30&pause=1000&color=1D2B53&center=true&vCenter=true&width=720&lines=Backend+%26+Applied+AI;Backend+Engineering+Intern+%40+Solutra+AI;Software+Engineer+%40+SpaceCorps+Technology;Open+to+graduate+software+roles" alt="Backend and applied AI. Backend Engineering Intern at Solutra AI, Software Engineer at SpaceCorps Technology. Open to graduate software roles." />
  </picture>
</p>

<p align="center">
  <a href="https://singhabhiav-21.github.io/singhabhiav-21/"><img src="https://img.shields.io/badge/Website-FFEC27?style=for-the-badge&logo=githubpages&logoColor=black" alt="Personal website" /></a>
  <a href="https://www.linkedin.com/in/abhinav-singh-0b66a1320/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:abhinav.singh9421@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://fintracker-kw1h.onrender.com"><img src="https://img.shields.io/badge/FinTracker_Demo-8B5CF6?style=for-the-badge&logo=render&logoColor=white" alt="FinTracker demo" /></a>
</p>

<p align="center">Final-year Computer Science student at Linnaeus University, Sweden</p>

---

## <img src="assets/pixel/icon-case.svg" width="28" alt="" /> Experience

### Solutra AI
**Backend Engineering Intern**

Solutra builds an operating system for small companies, starting with real-estate agencies. I've worked on two of its AI systems, making each one measurable first, then improving what the numbers showed.

- **Buyer–property matching:** hand-labelled 100+ buyer–property pairs (81% blind agreement with my supervisor, Cohen's κ ≈ 0.60), built an evaluation rig with bootstrap confidence intervals, and a ranker that matches buyers' own words across languages using pgvector embeddings
- **AI assistant:** a **50-task evaluation suite** from real requests, including prompt-injection traps, with every answer checked in code for language, facts, invented numbers or times, and unrequested actions
- **Fixes from the results:** one personal letter per buyer in a single step (the clearest gain on re-measuring), chat history stored per user with row-level security and erased on GDPR requests, and a ranked morning list computed in code
- **13+ pull requests**, one change each with its own tests, reviewed by my supervisor

`Node.js` `React` `PostgreSQL / Supabase` `pgvector` `Claude API (tool use)` `OpenAI embeddings`

<br>

### SpaceCorps Technology

**Software Engineer**

I proposed and lead the e-invoicing module (EN 16931, Germany and Sweden) for [obop](https://github.com/SpaceCorps/obop), an open-source business platform (ERP) in Rust. It's planned in three stages: reading and validating invoices, receiving and building XRechnung and Peppol files, then CI oracles and ZUGFeRD PDFs.

- Built **obop-edi**, a Rust crate that reads e-invoices in both XML syntaxes (CII and UBL), covering XRechnung, Peppol BIS 3.0 and plain EN 16931, into one typed record, with exact decimals for money
- Hardened XML input against malicious files: DTDs refused, and node, attribute and nesting limits are checked before parsing. An attribute flood that took ~34 s now fails in under a millisecond
- Wrote German and Swedish test invoices (XRechnung, Peppol BIS with Swedish VAT rules, credit notes, reverse charge), checked against the official Peppol and EN 16931 rule files
- Pinned the CEN validation artefacts and Peppol BIS Billing versions the project builds against
- Accounting and invoicing: reversing a journal entry books the opposite entry as a draft; optional issue and due dates, refusing a due date before the issue date
- Website: a blog with a first post on e-invoicing in seven languages, the OpenAPI document and structured data for search engines and AI agents

`Rust` `XML` `EN 16931` `XRechnung` `Peppol` `GitHub Actions`

## <img src="assets/pixel/icon-chest.svg" width="28" alt="" /> Featured Projects

### [Resume Grader](https://github.com/singhabhiav-21/resume_grader)
CV analysis tool that extracts structured data from resumes and compares them to job descriptions using semantic search.

- Semantic matching between resumes and job descriptions using ChromaDB and sentence-transformers
- Improved PDF text extraction for multi-column resumes using custom preprocessing with PyMuPDF
- PDF validation and preprocessing pipeline
- FastAPI backend with JWT authentication, PostgreSQL with SQLAlchemy and Alembic migrations

`Python` `FastAPI` `PostgreSQL` `ChromaDB` `sentence-transformers`

<br>

### [FinTracker](https://github.com/singhabhiav-21/financial_Tracker)
Personal finance app focused on backend design and deployment. [Live demo ↗](https://fintracker-kw1h.onrender.com)

- REST API built with FastAPI and a custom DAO layer over MySQL (raw parameterized queries, no ORM)
- CSV bank statement import with flexible column mapping and duplicate detection via transaction hashing
- Session-based authentication with salted SHA-256 password hashing and login rate limiting
- GitHub Actions CI pipeline with automated testing; deployed on Render with a managed MySQL instance

`Python` `FastAPI` `MySQL` `GitHub Actions`

### Agentic Code Translation Pipeline (Softwerk AI Challenge)

An LLM agent pipeline that translated the Python library sqlparse into Java 21. Private repository (challenge work); happy to walk through it.

- Translated ~4,150 lines of Python (170 functions) into ~9,500 lines of Java 21, passing 465 of 501 ported tests (93%) for under $30 in model cost
- Scripts do the routine work (analysis, scaffolding, data tables); agents only make judgment calls. Each translated function must compile and keep all passing tests green, or it is reverted and retried with feedback
- Raised the pass rate from 22 to 465 tests by fixing 8 root causes in the pipeline, never by hand-editing the generated code

`Python` `Java 21` `Claude (Opus, Sonnet)` `Gradle` `JUnit 5` `GitHub Actions`

          
## <img src="assets/pixel/icon-star.svg" width="28" alt="" /> Tech Stack


<p align="center">
  <img src="https://skillicons.dev/icons?i=py,rust,java,js,fastapi,spring,nodejs,react,postgres,mysql,supabase,docker,git,githubactions&perline=7" alt="Python, Rust, Java, JavaScript, FastAPI, Spring, Node.js, React, PostgreSQL, MySQL, Supabase, Docker, Git, GitHub Actions" />
</p>

<p align="center">Also: Claude API (tool use) · pgvector · ChromaDB · sentence-transformers</p>

## <img src="assets/pixel/icon-mail.svg" width="28" alt="" /> Ask Me About

Backend and API design · LLM evaluation · RAG · E-invoicing (EN 16931, XRechnung, Peppol)

Reach me on [LinkedIn](https://www.linkedin.com/in/abhinav-singh-0b66a1320/) or at [abhinav.singh9421@gmail.com](mailto:abhinav.singh9421@gmail.com).

## <img src="assets/pixel/icon-bolt.svg" width="24" alt="" /> GitHub Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=singhabhiav-21&theme=tokyonight&hide_border=true" />
    <img src="https://streak-stats.demolab.com/?user=singhabhiav-21&hide_border=true" alt="GitHub contribution streak" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/singhabhiav-21/singhabhiav-21/output/snake-dark.svg" />
    <img width="100%" src="https://raw.githubusercontent.com/singhabhiav-21/singhabhiav-21/output/snake.svg" alt="Snake animation over my contribution graph" />
  </picture>
</p>

<img width="100%" src="assets/pixel/footer.svg" alt="" />

<img src="https://singh-abhinav.goatcounter.com/count?p=/github-profile&t=GitHub%20profile" width="1" height="1" alt="" />
