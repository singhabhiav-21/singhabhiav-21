<h1 align="center">Hi, I'm Abhinav </h1>

<p align="center">
  Final-year CS student at Linnaeus University building backend systems and applied AI.
</p>

<p align="center">
  Open to graduate software engineering roles.
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/abhinav-singh-0b66a1320/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="mailto:abhinav.singh9421L@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" /></a>
</p>

---

### Currently Working On

<table>
<tr>
<td width="50%" valign="top">

**[SpaceCorps](https://github.com/SpaceCorps)** · Software Engineering Intern (part-time)  
*Nov 2026 – present*

I proposed and lead the e-invoicing module (EN 16931, Germany and Sweden) for [obop](https://github.com/SpaceCorps/obop), an open-source business platform (ERP) in Rust. It's delivered in three stages: reading and validating invoices, receiving and building XRechnung and Peppol files, and CI oracles with ZUGFeRD PDFs.

- Built `obop-edi`, a Rust crate that reads German XRechnung invoices into one typed EN 16931 record (parties, lines, VAT and totals), with exact decimals for money
- Hardened the XML input (no DTDs, limits on document size, safe failure on broken files) and verified it against the official KoSIT XRechnung test suite
- Pinned the official CEN validation artefacts and Peppol BIS Billing versions the project builds against
- Accounting and invoicing: reversing a journal entry books the opposite entry as a draft for review; optional issue and due dates, refusing a due date before the issue date; documented which actions trigger side effects

`Rust` `XML` `EN 16931` `XRechnung` `Peppol` `GitHub Actions`

</td>
<td width="50%" valign="top">

**Solutra AI** · AI Engineering Intern (part-time)  
*Stockholm · Oct 2026 – present*

Solutra builds an operating system for small companies, starting with real-estate agencies. I've worked on two of its AI systems, making each one measurable first, then improving what the numbers showed.

- **Buyer–property matching:** hand-labelled 100+ buyer–property pairs (81% blind agreement with my supervisor, Cohen's κ ≈ 0.60), built an evaluation rig with bootstrap confidence intervals, and a ranker that matches buyers' own words across languages using pgvector embeddings
- **AI assistant:** a 50-task evaluation suite from real requests, including prompt-injection traps, with every answer checked in code for language, facts, invented numbers or times, and unrequested actions
- **Fixes from the results:** one personal letter per buyer in a single step (the clearest gain on re-measuring), chat history stored per user with row-level security and erased on GDPR requests, and a ranked morning list computed in code
- 13+ pull requests, one change each with its own tests, reviewed by my supervisor

`Node.js` `React` `PostgreSQL / Supabase` `pgvector` `Claude API (tool use)` `OpenAI embeddings`

</td>
</tr>
</table>

---

### Featured Projects

<table>
<tr>
<td width="50%" valign="top">

**[Resume Grader](https://github.com/singhabhiav-21/resume_grader)**

CV analysis tool that extracts structured data from resumes and compares them to job descriptions using semantic search.

- Semantic matching between resumes and job descriptions using ChromaDB and sentence-transformers
- Improved PDF text extraction for multi-column resumes using custom preprocessing with PyMuPDF after standard extraction produced unstructured output
- PDF validation and preprocessing pipeline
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

### Tech I'm Using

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

### Ask Me About

Backend and API design · LLM evaluation · RAG · E-invoicing (EN 16931, XRechnung, Peppol)

---

### How to Reach Me

Message me on [LinkedIn](https://www.linkedin.com/in/abhinav-singh-0b66a1320/) or email [abhinav.singh9421L@gmail.com](mailto:abhinav.singh9421L@gmail.com).
