# Common Mistakes (Audit Catalogue)

Sources: Harvard Career Services, r/EngineeringResumes wiki, The Tech Resume Inside Out.

Use this file as a scanning checklist when auditing. Each entry names the fix and, where a rule lives elsewhere, points to its owning file rather than restating it. Items marked (lint) are caught by `scripts/lint_resume.py`.

---

## Harvard's top 5
1. Spelling and grammar errors
2. Missing email or phone
3. Passive language instead of action verbs (lint, partially)
4. Poor organization; hard to skim
5. No demonstrated results

## Content (most damaging first)

| Mistake | Fix |
|---|---|
| Responsibility resume: duties instead of accomplishments | Rewrite with the XYZ formula (`bullet-writing-guide.md`) |
| No domain context: generic "developed web applications" | Add industry, system type, and data handled to each role |
| No results anywhere | Add metrics or honest scale indicators; ask the user targeted questions |
| Invented or indefensible metrics | Remove or replace with what the user can explain |
| "Responsible for", "helped", "worked on" openers (lint) | Specific action verb |
| Inflated verbs: spearheaded, leveraged, orchestrated (lint) | Plain verb (`bullet-writing-guide.md`) |
| Same opening verb repeated within a role (lint) | Vary |
| Personal pronouns (lint) | Delete them |
| Self-assessment ("passionate", "fast learner") (lint) | Show it through a bullet or cut it |
| Technology lists without context | "Built X using Y for Z" |
| Listing every technology ever touched | Only what the candidate can discuss in depth |
| Internal codenames or jargon | Describe what the thing does |
| Irrelevant early experience at full length | Condense to 1 or 2 bullets or cut |
| "Various", "multiple", "etc." (lint) | Name them or give a number |
| Mixed tenses within a role | One tense per role (`bullet-writing-guide.md`) |

## Formatting (rules in `format-and-structure.md`)

| Mistake | Fix |
|---|---|
| Multi-column layout, sidebars, text boxes | Single column |
| Icons, photos, skill bars, star ratings | Remove |
| Key information in header or footer | Move into the body |
| Decorative font, body under 10 pt, name over 16 pt | Calibri or Arial, 10.5 pt body, 16 pt name |
| Margins under 0.6 in or over 1 in | 0.75 in |
| Wrong page size for the region | Letter for US and Canada, A4 elsewhere |
| Wall of text or inconsistent spacing | Apply the spacing table |
| Bullet line wrapping with a 1 to 4 word orphan | Tighten wording (check the rendered page) |
| Bullets ending in periods (lint) | Remove |
| Rules drawn between roles | Spacing only |

## Structure (rules in `format-and-structure.md`)

| Mistake | Fix |
|---|---|
| Creative section headings | Skills, Experience, Projects, Education |
| Wrong section order for the candidate type | Use the order table |
| Oldest role first | Reverse chronological |
| Summary or objective on a non-senior, non-changer resume | Remove |
| Page 2 less than half full | Condense to 1 page |
| New graduate on 2 pages | 1 page |

## Dates (rules in `format-and-structure.md`)

| Mistake | Fix |
|---|---|
| Hyphen in a date range (lint) | En dash with spaces |
| En dash without spaces (lint) | `Mar 2022 – Present` |
| "Current", "Now", "Ongoing" (lint) | "Present" |
| Seasons or semesters (lint) | Months |
| '23 or 9/2023 (lint) | Full month and year |
| Education start dates | Graduation date only |
| Mixed "Jan" and "January" | One format |

## Contact and personal data (rules in `format-and-structure.md`)

| Mistake | Fix |
|---|---|
| Street address or postal code | City at most, only when useful |
| Photo, age, date of birth, marital status, religion, parents' names | Remove |
| India-style "Declaration" block with signature | Remove |
| "Email:" and "Phone:" labels, `https://www.`, blue underlined links | Plain black clickable text |
| Unprofessional email handle | Name-based address |
| Empty or irrelevant GitHub | Remove the link |
| "References available upon request" (lint) | Remove |

## Tech-specific

| Mistake | Fix |
|---|---|
| "Proficient in Microsoft Office" (lint) | Remove |
| HTML and CSS headlining a senior backend resume | Move into a frontend line or drop |
| Cloud named without services ("AWS") | "AWS (S3, Lambda, ECS)" |
| Projects without stack or link | Add both |
| Very old projects that predate relevant skills | Cut unless still impressive |

## The "too much information" test

A resume is a marketing document, not an autobiography. For any line, ask whether it makes a recruiter more likely to call. If not, cut it. Usual cuts: high school once a degree exists, generic hobbies (keep them only if relevant, such as open source), a separate soft-skills section, expired or irrelevant certifications.
