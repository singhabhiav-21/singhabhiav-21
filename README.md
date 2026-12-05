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

#### Software Engineering Intern (part-time) · [SpaceCorps](https://github.com/SpaceCorps)
*Nov 2026 – present* · [obop](https://github.com/SpaceCorps/obop), an open-source business platform (ERP) in Rust

- Proposed the e-invoicing module (EN 16931, Germany and Sweden) and own its delivery plan: 3 stages, 12 issues. Next: Swedish Peppol BIS 3.0 samples and EN 16931 business rule validation
- Built `obop-edi`, a new crate that reads XRechnung (CII) invoices into one typed EN 16931 record, with safe XML input and exact decimals for money ([#201](https://github.com/SpaceCorps/obop/pull/201), merged); UBL reader for invoices and credit notes ([#203](https://github.com/SpaceCorps/obop/pull/203), in review)
- All 48 cases in the official KoSIT XRechnung test suite are read; German test invoices with expected results, provenance and SHA-256 hashes ([#202](https://github.com/SpaceCorps/obop/pull/202), in review)
- Also merged: pinned CEN validation artefacts and Peppol BIS Billing versions ([#166](https://github.com/SpaceCorps/obop/pull/166)), journal entry reversal ([#126](https://github.com/SpaceCorps/obop/pull/126)), invoice issue and due dates ([#127](https://github.com/SpaceCorps/obop/pull/127)), documentation on effects ([#139](https://github.com/SpaceCorps/obop/pull/139))

`Rust` `XML (CII / UBL)` `EN 16931` `XRechnung` `Peppol` `GitHub Actions`

#### AI Engineering Intern · [Solutra AI](experience/solutra.md)
*Nov 2026 – present* · A CRM for real-estate agencies with an AI assistant at its centre

- Built an evaluation suite from real agent requests, with every answer checked in code: right language, facts in the data, no invented numbers or times, no actions nobody asked for
- Writing to groups: one personal letter per buyer in a single step instead of a loop, the clearest gain in the next measurement
- Corrections saved as lasting facts about a person; weekday shown next to every date, removing a whole class of wrong-day mistakes
- A ranked "what do I do first today?" list per agent, computed in code, with a ready action for each point

`Node.js` `React` `PostgreSQL / Supabase` `Claude API (tool use)` `automated evaluation` · [Read more →](experience/solutra.md)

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
