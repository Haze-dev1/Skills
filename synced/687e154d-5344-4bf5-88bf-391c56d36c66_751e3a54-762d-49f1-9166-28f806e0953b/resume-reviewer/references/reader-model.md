# Reader Model

How the three readers of a resume actually process it, and what makes each one keep going or stop. Sources: Ladders eye-tracking studies (2012, 2018), The Tech Resume Inside Out (Gergely Orosz), r/EngineeringResumes wiki, recruiter commentary (Amy Miller and others), Harvard Career Services.

## Contents
1. The recruiter's scan
2. The hiring manager's read
3. The ATS parser
4. Trust builders
5. Trust breakers
6. Persona and market differences
7. Writing the inner monologue

---

## 1. The recruiter's scan

**Who:** an in-house or agency recruiter, often non-technical, screening dozens to hundreds of applications for one role, usually against a short checklist from the hiring manager (must-have skills, level, sometimes location or work authorization).

**How long:** Ladders' eye-tracking work measured roughly 6 seconds per resume in 2012 and about 7.4 seconds in its 2018 follow-up. Treat "under 10 seconds" as the working assumption for the first pass.

**Eye path.** Attention lands in a rough F-shape down the left side and across the top:
1. Name and the top of the page
2. Most recent job title and company
3. Dates of the most recent role, then the previous role
4. The skills block, if it's near the top
5. Anything that visually pops: bold text, a number, a recognizable company or school name
6. The first few words of bullets, rarely whole bullets

**What they're deciding:** "Does this person plausibly match my checklist, at the right level?" Not "is this person talented?" A strong candidate whose fit isn't visible in the scan gets passed over.

**What makes them keep reading:**
- A recognizable, relevant title near the top
- The must-have technologies visible without hunting
- A known company, school, or a striking number
- A clean page where the structure is obvious at a glance

**What makes them stop:**
- Can't tell what the person does or wants within the top third
- Dense wall of text; no visual hierarchy
- Level mismatch visible from titles and dates (too junior or too senior)
- Obvious formatting chaos, typos near the top, an odd file name, or a photo in markets that don't expect one
- Must-have skill not visible anywhere obvious

## 2. The hiring manager's read

**Who:** the engineer, lead, or manager who will work with the hire. Reads only resumes the recruiter passed forward, and reads them properly, often for 1 to 3 minutes.

**What they look for:**
- **Ownership:** what this person did, as opposed to what the team did
- **Depth:** real technical decisions and trade-offs, not a list of tools
- **Scope and impact:** scale, users, latency, money, time saved; why it mattered
- **Trajectory:** growing responsibility over time
- **Signal of taste:** projects that were hard for good reasons, not tutorial clones

**What they distrust:**
- Claims that are too big for the role ("architected the company's infrastructure" as an intern)
- Numbers without a mechanism ("improved performance by 300%")
- Technology lists far wider than the experience could support
- Buzzword chains with no concrete noun ("scalable, robust, AI-driven solutions")
- Bullets that could appear on anyone's resume

A hiring manager forgives a plain resume with real substance far more readily than a polished one that sounds hollow.

## 3. The ATS parser

Most ATS store, parse, and search resumes rather than auto-rejecting them (the "75% rejected by robots" figure has no verifiable source). What does matter:
- **Extractable text:** a scanned or image-based PDF is invisible to search.
- **Reading order:** multi-column layouts and layout tables can scramble text order, merging a job title with the wrong dates.
- **Findable structure:** standard headings (Experience, Education, Skills, Projects) and consistent dates parse cleanly.
- **Searchable terms:** recruiters search the database by keyword, so relevant technologies must appear as plain text, in the job description's own wording where true.

Knockout questions on the application form (work authorization, years of experience) can auto-reject, but those are form answers, not the resume.

## 4. Trust builders

- Specific numbers with a mechanism: "Cut p99 latency from 480 ms to 120 ms by replacing per-request DB lookups with a Redis cache"
- Domain context: the reader immediately knows what kind of system and what kind of business
- Consistency: skills listed at the top actually show up in bullets
- Proportionate claims: scope matches the title and tenure
- Links that pay off: a GitHub or portfolio with real, relevant work
- Clean, conventional formatting: signals care without drawing attention

## 5. Trust breakers

- Inflated verbs (spearheaded, orchestrated, revolutionized) on modest work
- Vague quantities ("various", "multiple", "numerous")
- Suspiciously round or unexplained metrics ("increased efficiency by 50%")
- Skill ratings, progress bars, or "Expert in 14 languages"
- Text that reads as unedited AI output: uniform bullet rhythm, stacked abstract nouns, "leveraging cutting-edge technologies to drive impactful solutions"
- Typos, inconsistent dates, or formatting drift (these read as carelessness)
- Keyword stuffing, especially hidden text
- Personal details that don't belong (photo, date of birth, marital status) in markets where they aren't expected

## 6. Persona and market differences

| Reader | Weights most | Forgives |
|---|---|---|
| Big-tech recruiter | Recognizable signals, clean fit to level, keywords | Plain design |
| Startup founder or small-team lead | Shipped things, ownership, breadth, speed | Unconventional path |
| Quant or trading firm | Math, systems performance, competition results, school and grades | Thin industry experience for students |
| Systems or infrastructure team | Depth in C, C++, Rust, OS, networking, performance numbers | Few projects if they are deep |
| Agency recruiter | Keyword match to the brief, recent titles | Almost nothing; very literal |

Students and new graduates are read differently: education, projects, internships, and competitions carry more weight, and a lack of full-time experience is expected rather than penalized.

Region matters for conventions (page size, photos, personal details, "CV" vs "resume") but less for substance; a clear, specific resume reads well everywhere.

## 7. Writing the inner monologue

The monologue should sound like a busy, fair-minded recruiter thinking, not a narrator describing:

- First person, present tense, short fragments
- Follows the actual eye path in order
- Names concrete things the reader sees ("Win Capital... never heard of it, what do they do?")
- Includes the decision point ("Skills line has Rust. OK, reading the first role.")
- Ends with the action ("Maybe pile." / "Forwarding to the hiring manager." / "Next.")

Example:
> *"Priya Nair. Final-year CS, graduating 2027, fine for the intern pipeline. First role: Backend Lead Intern... 'Lead' as an intern, hm. Company I don't know, and nothing says what it does. Skills: Python, C++, Rust, good. Bullets are dense, but I see 'built' and a number in the first one. Projects section has an async runtime in C++20, that's unusual. Forwarding it."*
