<h1 align="center">Hi, I'm Abhinav </h1>

<p align="center">
  Final-year Computer Science student at Linnaeus University, Sweden.<br>
  Software Engineering Intern at <a href="https://github.com/SpaceCorps">SpaceCorps</a> and AI Engineering Intern at Solutra AI.
</p>

<p align="center">
  Open to graduate software engineering roles.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/abhinav-singh-0b66a1320/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="mailto:abhinav.singh9421L@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" /></a>
</p>

---

### About Me

- Backend systems in Rust, Python and Node.js: typed data models, safe input handling, tested changes
- Applied AI: LLM evaluation and retrieval-augmented generation (RAG); Resume Grader uses semantic search to match CVs to job descriptions
- Now: building e-invoicing in an open-source Rust ERP at SpaceCorps, and measuring and improving an AI assistant at Solutra AI

---

### Experience

#### Software Engineering Intern · [SpaceCorps](https://github.com/SpaceCorps) (part-time)
*Nov 2026 – present* · Project: [obop](https://github.com/SpaceCorps/obop), an open-source business platform (ERP) written in Rust

- Proposed the e-invoicing module (EN 16931, Germany and Sweden) and own its delivery plan: 3 stages, 12 issues
- Built `obop-edi`, a new crate that reads XRechnung (CII) invoices into one typed EN 16931 record, with safe XML input (no DTDs, node limits) and exact decimals for money ([#201](https://github.com/SpaceCorps/obop/pull/201))
- Verified against the official KoSIT XRechnung test suite: all 48 cases read
- Accounting and invoicing changes: reversing a journal entry books the opposite entry as a draft; a due date before the issue date is refused
- Next: Swedish Peppol BIS 3.0 samples and validating the EN 16931 business rules

`Rust` `XML (CII / UBL)` `EN 16931` `XRechnung` `Peppol` `GitHub Actions`

<details>
<summary>Example pull requests and delivery plan</summary>

Several pull requests across the e-invoicing module and the core, for example:

- [#201](https://github.com/SpaceCorps/obop/pull/201): New crate `obop-edi` that reads XRechnung (CII) invoices into one typed EN 16931 record
- [#202](https://github.com/SpaceCorps/obop/pull/202): German test invoices with expected results, provenance and SHA-256 hashes
- [#203](https://github.com/SpaceCorps/obop/pull/203): UBL reader for invoices and credit notes, filling the same record
- [#166](https://github.com/SpaceCorps/obop/pull/166): Pinned the CEN validation artefacts and Peppol BIS Billing versions in the docs
- [#126](https://github.com/SpaceCorps/obop/pull/126): Reversing a journal entry books the opposite entry as a draft
- [#127](https://github.com/SpaceCorps/obop/pull/127): Optional issue and due dates on invoices; a due date before the issue date is refused
- [#139](https://github.com/SpaceCorps/obop/pull/139): Documented which actions use effects

**Delivery plan (3 stages, 12 issues)**
1. Reading and validation
2. Receiving and building XRechnung and Peppol files
3. CI oracles and ZUGFeRD PDFs

</details>

#### AI Engineering Intern · Solutra AI
*Nov 2026 – present* · A CRM for real-estate agencies with a built-in AI assistant. I measure the assistant, then improve what the measurements show.

- Built an evaluation bank of 50 real assistant tasks (drafts, knowledge questions, multi-step flows, prompt-injection traps) with automatic code checks, and the rig that runs it against a seeded demo database
- Wrote the baseline and follow-up measurements and the analysis of what changed and why
- Morning list: one ranked "what do I do first today?" list per agent, computed in code, with a ready action card for each point
- One email card with a personal letter per buyer for group writing, which cut tool calls for that task roughly in half
- 10 pull requests, each one change with its own tests, tested offline and against the demo database before review

`JavaScript` `Node.js` `React` `PostgreSQL` `Supabase` `Claude API (tool use)` `node:test`

<details>
<summary>More detail</summary>

- Evaluation checks: language, required facts, grounding of numbers and times, cards, time limit
- Rig guards against running on real data or a stale seed
- Morning-list action cards include email drafts in five languages, following house style rules
- Server-side conversation storage per turn, with per-turn usage measurement
- Agent corrections saved as lasting facts about a contact
- Tasks show their owner, accept a date without a time, and follow the "mine vs. whole agency" rule
- Fixed answer assembly and how dates are shown to the model (weekday next to every date)

</details>

---

### Featured Projects

<table>
<tr>
<td width="50%" valign="top">

**[Resume Grader](https://github.com/singhabhiav-21/resume_grader)**

CV analysis tool that extracts structured data from resumes and compares them to job descriptions using semantic search.

- Semantic matching between resumes and job descriptions using ChromaDB and sentence-transformers
- Improved PDF text extraction for multi-column resumes using custom preprocessing with PyMuPDF after standard extraction produced unstructured output
- OCR fallback for scanned/image-based PDFs (pytesseract)
- FastAPI backend with JWT authentication, PostgreSQL with SQLAlchemy and Alembic migrations

`Python` `FastAPI` `PostgreSQL` `ChromaDB` `sentence-transformers`

</td>
<td width="50%" valign="top">

**[FinTracker](https://github.com/singhabhiav-21/financial_Tracker)**

Personal finance management app focused on backend design and deployment workflows.  
Live demo: https://fintracker-kw1h.onrender.com

- REST API built with FastAPI and a custom DAO layer over MySQL (raw parameterized queries, no ORM)
- CSV bank statement import with flexible column mapping and duplicate detection via transaction hashing
- Session-based authentication with salted SHA-256 password hashing and login rate limiting
- GitHub Actions CI pipeline with automated testing; deployed on Render with a managed MySQL instance

`Python` `FastAPI` `MySQL` `GitHub Actions`

</td>
</tr>
</table>

---

### Tech Stack

<p><b>Languages</b><br>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white" />
  <img src="https://img.shields.io/badge/Rust-CE422B?style=flat-square&logo=rust&logoColor=white" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" />
</p>

<p><b>Backend &amp; Data</b><br>
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Spring%20Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white" />
  <img src="https://img.shields.io/badge/Node.js-5FA04E?style=flat-square&logo=nodedotjs&logoColor=white" />
  <img src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB" />
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" />
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white" />
  <img src="https://img.shields.io/badge/Supabase-3FCF8E?style=flat-square&logo=supabase&logoColor=white" />
</p>

<p><b>Tools &amp; AI</b><br>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" />
  <img src="https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" />
  <img src="https://img.shields.io/badge/Claude%20API-D97757?style=flat-square&logo=claude&logoColor=white" />
</p>

---

### Interests

Backend engineering · API design · RAG applications · LLM evaluation · Distributed systems · Software architecture
