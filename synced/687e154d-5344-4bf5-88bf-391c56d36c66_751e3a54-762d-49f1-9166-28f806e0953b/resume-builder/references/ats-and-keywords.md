# ATS and Keywords

Sources: The Tech Resume Inside Out (Gergely Orosz), Amy Miller (former Amazon and Google recruiter), r/EngineeringResumes wiki, MIT CAPD, Harvard Career Services.

This file is the single authority on what ATS does, keyword strategy, and the tailoring procedure. Section names and file construction live in `format-and-structure.md`.

---

## What an ATS actually is

An applicant tracking system is a database and workflow tool for recruiters, not an AI gatekeeper.

It does:
- Store applications and parse resumes into fields (name, contact, roles, dates, skills)
- Track each candidate through stages (new, reviewed, interview, offer, rejected)
- Let recruiters search and filter by keywords
- In some products, rank candidates by relevance to the job description

In most deployments it does not:
- Auto-reject on a score
- Reject PDFs or particular standard fonts
- Count keyword density against a threshold

Exceptions exist: knockout questions on the application form (work authorization, required certifications, years of experience) can auto-reject, but those are answers on the form, not features of the resume file.

## Myths

**"75% of resumes are rejected by ATS before a human sees them."** Widely repeated, with no verifiable underlying study; it traces to vendors selling ATS-beating services. The steep drop-off is real, but it happens at the human screen of 5 to 20 seconds per resume.

**"You need to hit an ATS score."** Mostly false. Where scoring exists it ranks; it rarely hides candidates.

**"PDFs break ATS."** False for modern systems (Greenhouse, Lever, Workday, iCIMS) as long as the PDF has real text rather than a scanned image.

**"You need exact keyword matches."** Mostly false; modern search handles synonyms and variants. Mirroring the job description's wording is still wise, because the recruiter scanning the page looks for familiar terms.

**"Hide keywords in white text."** Never. It rarely works, recruiters recognize it, and it reads as dishonest.

**"ATS can't read tables or columns."** Partly true. Layout tables and multiple columns can scramble reading order in older parsers. Single column is the safe default, and plain comma-separated lines are safer than a table even for skills.

## What actually gets a resume past screening

1. **The 5-second scan.** In one glance a recruiter should find the current or most recent title, the most relevant technologies, the experience level, and a plausible fit. That is why skills sit near the top for engineers and why domain context appears in the first bullet of each role.
2. **Matching language, not stuffing.** Use the job description's own terms for things the candidate genuinely has. For acronyms, give both forms once: "CI/CD (continuous integration and delivery)".
3. **Standard headings,** per `format-and-structure.md`.

## Keyword categories to audit

- Languages, with version or standard when it matters (C++20, Python 3.12, ES2022)
- Frameworks and libraries named in the job description
- Databases, named specifically (PostgreSQL, Redis, ClickHouse)
- Cloud with the actual services (AWS: S3, Lambda, ECS), containers and infrastructure as code (Docker, Kubernetes, Terraform), CI/CD
- Architecture and methods, high value for senior roles (microservices, event-driven, DDD, CQRS, TDD, REST, gRPC)
- Messaging and integrations (Kafka, RabbitMQ, SQS, Stripe, SAP)
- Tools (Git, Jira, Postman, Figma), listed only when the role cares

## Tailoring procedure

1. **Extract requirements.** From the job description, list required technologies, preferred technologies, emphasized soft skills, domain terms (fintech, healthcare), and seniority signals (mentoring, architecture ownership, cross-team work).
2. **Map to real experience.** For each requirement, find where the candidate actually used it. If a skill appears in Skills but in no bullet, work it into the bullet where it was genuinely used.
3. **Reorder before rewriting.** Move the most relevant bullets to the top of each role, lead the Skills section with the most relevant category, and make title alignment obvious. Rewrite only bullets that hide relevant work.
4. **Never fabricate.** Tailoring highlights true experience. Anything on the page is fair game in the interview.

Report to the user which required terms are now covered, which are genuine gaps (and so stay off the resume), and which bullets moved.

## The pipeline, for context

```
Applications (hundreds) → Resume screen (5–20 s) → Recruiter call → Technical screen → Onsite → Offer
```

The resume screen is the steepest drop. The resume's job is to survive a fast scan, show relevant skills and domain, demonstrate impact rather than duties, and be effortless to read.
