## Solutra AI — making an AI assistant measurable, then better

**AI Engineering Intern · Stockholm · Nov 2026 – present**

Solutra builds a CRM for real-estate agencies, and at its centre is an AI assistant that agents talk to all day: *who should I call back, write to everyone who viewed this house, what do I do first today?* It drafts emails, looks things up and proposes actions, and the agent confirms each one.

When I joined, the assistant felt good in demos, but nobody could say how good it was, or whether a change made it better or worse. So that's where I started.

### First: a way to know

I built an evaluation suite from real agent requests: drafting, answering questions about the agency's own data, multi-step jobs, and traps such as instructions hidden inside an email. Every answer is checked in code, not by eye. Is it in the right language? Are the facts actually in the data? Did it invent a number or a time? Did it take an action nobody asked for? It runs against a realistic demo agency, and it refuses to run on real data or on stale data.

That turned "it seems better" into a number we could argue about, and it showed where the assistant actually fails.

### Then: fixing what the numbers showed

Most of what I've built since came from those results:

- **Writing to groups.** Asked to email ten buyers, the assistant used to loop through them one by one. Now it writes one personal letter per buyer in a single step. It's faster, cheaper, and drafting for groups was the clearest gain in the next measurement.
- **Remembering what it's told.** When an agent corrects the assistant, the correction is saved as a lasting fact about that person, so it doesn't make the same mistake twice.
- **Getting time right.** Small changes, like showing the weekday next to every date and accepting "Monday" without a time, removed a whole class of wrong-day mistakes.
- **"What do I do first today?"** A ranked morning list for each agent, computed in code rather than guessed by the model, with a ready action for each point: an email draft in the client's language, or a link straight to the work.

### What I took from it

- **Measure before you change.** Several "obvious" improvements did nothing, and one fix turned out to break a test case for reasons that had nothing to do with the code.
- **Put rules in code, let the model do the language.** The assistant got more reliable whenever a decision moved out of the prompt and into code.
- **Small, reviewable changes.** Every change went in as its own pull request with its own tests, reviewed by the CTO.

*Node.js · React · PostgreSQL / Supabase · Claude API (tool use) · automated evaluation*
