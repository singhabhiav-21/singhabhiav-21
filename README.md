<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:1a1b27,50:3b82f6,100:8b5cf6&height=200&section=header&text=Abhinav%20Singh&fontSize=50&fontColor=ffffff&animation=fadeIn&fontAlignY=35" alt="Abhinav Singh" />

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=22&pause=1000&color=3B82F6&center=true&vCenter=true&width=600&lines=Backend+%26+Applied+AI;AI+Engineering+Intern+%40+Solutra+AI;Software+Engineering+Intern+%40+SpaceCorps;Open+to+graduate+software+roles" alt="Backend and applied AI. Intern at Solutra AI and SpaceCorps. Open to graduate software roles." />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/abhinav-singh-0b66a1320/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:abhinav.singh9421@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://fintracker-kw1h.onrender.com"><img src="https://img.shields.io/badge/Live_Demo-8B5CF6?style=for-the-badge&logo=render&logoColor=white" alt="FinTracker live demo" /></a>
</p>

<p align="center">Final-year Computer Science student at Linnaeus University, Sweden</p>

---

## 💼 Experience

### 🤖 Solutra AI
**AI Engineering Intern (part-time)** · Stockholm · Oct 2026 – present

Solutra builds an operating system for small companies, starting with real-estate agencies. I've worked on two of its AI systems, making each one measurable first, then improving what the numbers showed.

- **Buyer–property matching:** hand-labelled 100+ buyer–property pairs (81% blind agreement with my supervisor, Cohen's κ ≈ 0.60), built an evaluation rig with bootstrap confidence intervals, and a ranker that matches buyers' own words across languages using pgvector embeddings
- **AI assistant:** a **50-task evaluation suite** from real requests, including prompt-injection traps, with every answer checked in code for language, facts, invented numbers or times, and unrequested actions
- **Fixes from the results:** one personal letter per buyer in a single step (the clearest gain on re-measuring), chat history stored per user with row-level security and erased on GDPR requests, and a ranked morning list computed in code
- **13+ pull requests**, one change each with its own tests, reviewed by my supervisor

`Node.js` `React` `PostgreSQL / Supabase` `pgvector` `Claude API (tool use)` `OpenAI embeddings`

<br>

### 🧾 SpaceCorps
**Software Engineering Intern (part-time)** · Nov 2026 – present

I proposed and lead the **e-invoicing module** (EN 16931, Germany and Sweden) for [obop](https://github.com/SpaceCorps/obop), an open-source business platform (ERP) in Rust. It's delivered in three stages: reading and validating invoices, receiving and building XRechnung and Peppol files, and CI oracles with ZUGFeRD PDFs.

- Built `obop-edi`, a Rust crate that reads German XRechnung invoices into one typed EN 16931 record (parties, lines, VAT and totals), with exact decimals for money
- Hardened the XML input (no DTDs, limits on document size, safe failure on broken files) and verified it against the official KoSIT XRechnung test suite
- Pinned the official CEN validation artefacts and Peppol BIS Billing versions the project builds against
- Accounting and invoicing: reversing a journal entry books the opposite entry as a draft for review; optional issue and due dates, refusing a due date before the issue date; documented which actions trigger side effects

`Rust` `XML` `EN 16931` `XRechnung` `Peppol` `GitHub Actions`

## 🚀 Featured Projects

### 📄 [Resume Grader](https://github.com/singhabhiav-21/resume_grader)
CV analysis tool that extracts structured data from resumes and compares them to job descriptions using semantic search.

- Semantic matching between resumes and job descriptions using ChromaDB and sentence-transformers
- Improved PDF text extraction for multi-column resumes using custom preprocessing with PyMuPDF
- PDF validation and preprocessing pipeline
- FastAPI backend with JWT authentication, PostgreSQL with SQLAlchemy and Alembic migrations

`Python` `FastAPI` `PostgreSQL` `ChromaDB` `sentence-transformers`

<br>

### 💰 [FinTracker](https://github.com/singhabhiav-21/financial_Tracker)
Personal finance app focused on backend design and deployment. [Live demo ↗](https://fintracker-kw1h.onrender.com)

- REST API built with FastAPI and a custom DAO layer over MySQL (raw parameterized queries, no ORM)
- CSV bank statement import with flexible column mapping and duplicate detection via transaction hashing
- Session-based authentication with salted SHA-256 password hashing and login rate limiting
- GitHub Actions CI pipeline with automated testing; deployed on Render with a managed MySQL instance

`Python` `FastAPI` `MySQL` `GitHub Actions`

## ⚙️ Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,rust,java,js,fastapi,spring,nodejs,react,postgres,mysql,supabase,docker,git,githubactions&perline=7" alt="Python, Rust, Java, JavaScript, FastAPI, Spring, Node.js, React, PostgreSQL, MySQL, Supabase, Docker, Git, GitHub Actions" />
</p>

<p align="center">Also: Claude API (tool use) · pgvector · ChromaDB · sentence-transformers</p>

## 💬 Ask Me About

Backend and API design · LLM evaluation · RAG · E-invoicing (EN 16931, XRechnung, Peppol)

Reach me on [LinkedIn](https://www.linkedin.com/in/abhinav-singh-0b66a1320/) or at [abhinav.singh9421@gmail.com](mailto:abhinav.singh9421@gmail.com).

## 📊 GitHub Activity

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

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:8b5cf6,50:3b82f6,100:1a1b27&height=100&section=footer" alt="" />
