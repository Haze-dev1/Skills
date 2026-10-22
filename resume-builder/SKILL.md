---
name: "resume-builder"
description: "Create, rewrite, tailor, and ATS-check resumes and CVs to Harvard Career Services, r/EngineeringResumes, and recruiter-sourced standards, delivered as an editable .docx plus a verified text-based PDF. Use this skill whenever the user mentions a resume, CV, curriculum vitae, hoja de vida, job application, ATS, tailoring to a job description, or wants experience bullets, projects, or a skills section reworded or quantified, even if they only say 'help me get hired', 'fix my resume', 'make this sound stronger for recruiters', or paste a job posting next to their work history. For reviewing, critiquing, scoring, or roasting an existing resume, prefer the resume-reviewer skill when it is available. Also use for cover letters built from resume material and for producing multiple resume variants (1-page vs 2-page, role-specific, English and Spanish). Do not use for LinkedIn profile optimization or portfolio websites."
---

# Resume Builder

A resume is read by a human for 5 to 20 seconds before a yes or no, and it is parsed by an applicant tracking system (ATS) that mostly stores and searches it rather than rejecting it. Every rule in this skill serves one of those two readers: make the right facts findable in a 5-second scan, and keep the file cleanly parseable. When a rule seems arbitrary, reason from those two readers.

## Reference files

Read the files relevant to the task before writing anything. Each rule lives in exactly one file, so if two passages ever seem to disagree, the owning file wins.

| File | Owns | Read when |
|---|---|---|
| `references/format-and-structure.md` | Page size, margins, fonts, spacing, section names and order, contact line, dates, locations, page count, regional conventions, .docx implementation values | Building or reformatting any resume file |
| `references/bullet-writing-guide.md` | XYZ/STAR formula, verb lists, quantification, domain context, bullet mechanics, tense, Spanish verbs | Writing or rewriting any bullet |
| `references/ats-and-keywords.md` | What ATS does and does not do, keyword strategy, tailoring procedure | Tailoring to a job description or answering ATS questions |
| `references/common-mistakes.md` | Anti-pattern catalogue used for audits | Reviewing an existing resume |

## Decide the mode

| Request | Mode | Output |
|---|---|---|
| "Create my resume" / raw work history | Build | .docx + .pdf |
| "Improve / rewrite my resume" (file attached) | Rewrite | .docx + .pdf, plus a short change summary |
| "Review my resume" / "what's wrong with this" | Audit | Written audit in chat (template below); no file unless asked |
| Job description + resume | Tailor | Tailored .docx + .pdf, plus keyword coverage notes |
| "Just fix these bullets" | Bullets | Rewritten bullets inline in chat; no file |
| "Make a 1-page and 2-page" / "English and Spanish" | Variants | One .docx + .pdf pair per variant |
| "Is my resume ATS-friendly?" | ATS check | Run the linter, then a short verdict in chat |
| Cover letter | Cover letter | See the section below |

## Workflow for Build, Rewrite, Tailor, and Variants

### 1. Gather information without interrogating

Extract everything you can from what the user already provided (pasted text, uploaded resume, job posting, earlier conversation) before asking anything. Then ask only for the gaps, batched into one message. The facts you need:

- Work history: title, company, location, dates, and what the company does
- Technical skills, education (graduation date, grade if strong), projects with links
- Target roles, target region (drives page size and conventions), page preference

Domain context is the highest-leverage question, because it is what turns "developed web applications" into a specialist's bullet. For each role, find out the industry, what kind of system was built, what data it handled (financial, PII, medical, legal), who used it, and what changed because of it.

### 2. Pick the structure

Classify the candidate (student or new graduate, early career, experienced, career changer) and the target region, then take section order, page size, and page count from `references/format-and-structure.md`.

### 3. Write the content

Follow `references/bullet-writing-guide.md`. The core shape is action verb + what was done + domain and technical context + measurable result.

Never invent metrics, scale, or technologies. A fabricated "reduced latency by 40%" will be probed in an interview and costs the candidate more than a vague bullet would. When a bullet needs a number the user has not given, either ask, or write a bracketed placeholder such as `[X%]` and list every placeholder when delivering so the user can fill or remove it.

### 4. Build the .docx

Read the `docx` skill (`/mnt/skills/public/docx/SKILL.md`) and build with it, using the exact values in the "Implementing in .docx" section of `references/format-and-structure.md`. Single column, no layout tables, no text boxes, no headers or footers, no graphics.

### 5. Convert and verify

```bash
# Convert (the docx skill ships a sandbox-safe LibreOffice wrapper)
python /mnt/skills/public/docx/scripts/office/soffice.py --headless --convert-to pdf --outdir <dir> resume.docx
# Fallback if that wrapper is unavailable:
soffice --headless --convert-to pdf --outdir <dir> resume.docx

# Lint: extractable text, page count, dates, pronouns, periods, banned wording
python <skill-dir>/scripts/lint_resume.py resume.pdf --pages 1
python <skill-dir>/scripts/lint_resume.py resume.docx
```

Fix every ERROR the linter reports and judge each WARN (some are legitimate, such as "I" inside a product name). Then render page 1 to an image (`pdftoppm -png -r 80 -f 1 -l 1 resume.pdf page`) and look at it: the linter cannot see a bullet that wraps with a one-word orphan line, uneven spacing, or a date that failed to right-align.

### 6. Deliver

Present both files (PDF first). In chat, give a short summary of what changed and why, list any `[placeholders]` the user must fill, and note any judgment calls (for example, a role cut to save space).

## Audit mode output

If the `resume-reviewer` skill is available, use it for reviews and roasts; it simulates the recruiter's scan and scores against a rubric. Otherwise use this structure so the most valuable fixes come first:

```
**Verdict:** one sentence on whether it passes a 5-second scan for the target role, and why.

**Top 3 fixes** (ranked by impact on getting a callback)
1. ...

**Bullet rewrites**
- Before: ...
  After: ...
  (Why: one clause)

**Format and ATS issues:** short list, each with its fix.

**Keep:** what is already working, so it survives the next edit.
```

Rewrite at least the weakest 3 to 5 bullets rather than only describing problems. If the resume was uploaded as a file, run the linter on it and fold its findings into the audit.

## Tailoring mode

Follow the four-step procedure in `references/ats-and-keywords.md`. In the delivery message include a compact coverage note: which required job-description terms now appear, which the user genuinely lacks (never add these), and which bullets moved. Tailoring reorders and re-emphasizes true experience; it does not add experience.

## Cover letters

Build from the same verified facts as the resume. Keep it under one page in 3 to 4 short paragraphs: why this company and role specifically, the 2 or 3 accomplishments most relevant to the job description (reusing resume metrics), and a plain closing. Avoid restating the whole resume and avoid generic praise of the company. Deliver as .docx + .pdf with the same font and margins as the resume so the pair looks like a set.

## Languages

English: active voice, no personal pronouns, spelling matched to the target market (US or UK).

Spanish: the same structure and principles, professional register, industry terms kept in English (backend, frontend, DevOps, SOLID, CQRS), bullets starting with first-person preterite verbs listed in `references/bullet-writing-guide.md`.

For bilingual sets, write each version natively rather than translating line by line; each should read as if written in that language first.

## Pre-delivery checklist

Run `scripts/lint_resume.py` first; it enforces the mechanical items automatically. Then confirm by eye:

- [ ] Section names, order, and page count match `references/format-and-structure.md` for this candidate and region
- [ ] Page size matches the region (Letter for US and Canada, A4 elsewhere)
- [ ] Dates right-aligned, en dashes with spaces, "Present" for current role
- [ ] Contact line is one line, plain-text clickable links, no "Email:" style labels
- [ ] Every role states its domain (industry, system type, data handled)
- [ ] Every bullet starts with a varied action verb and carries a result or scale where one exists
- [ ] No invented numbers; every placeholder is listed for the user
- [ ] Technologies appear both in the Skills section and in the roles where they were used
- [ ] No internal jargon or project codenames an outside recruiter would not recognize
- [ ] No orphan words on wrapped bullet lines (checked on the rendered page)
- [ ] PDF text is extractable and page count is as intended (linter confirms)
- [ ] Both .docx and .pdf delivered
