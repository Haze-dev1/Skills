# Format and Structure

Sources: Harvard Career Services, r/EngineeringResumes wiki, The Tech Resume Inside Out (Gergely Orosz), MIT CAPD.

This file is the single authority for layout, section names, section order, the contact line, dates, and page count. Other reference files point here instead of restating these rules.

## Contents
1. Page setup
2. Typography and spacing
3. Section names
4. Section order by candidate type
5. Contact line
6. Experience block
7. Dates and locations
8. Page count
9. ATS-safe construction
10. Regional conventions
11. Implementing in .docx (exact values)

---

## 1. Page setup

| Setting | Value | Why |
|---|---|---|
| Page size | US Letter for US and Canada; A4 everywhere else (UK, Europe, India, LATAM, most of Asia) | A mismatched size prints with cropped or odd margins |
| Margins | 0.75 in on all sides; never below 0.6 in or above 1.0 in | Below 0.6 in feels cramped; above 1.0 in wastes space |
| Columns | One | Multi-column layouts scramble reading order in some parsers and slow the human scan |
| Headers and footers | None | Some ATS skip them, so anything placed there can vanish |

## 2. Typography and spacing

Fonts: Calibri preferred, Arial as the alternative, Garamond acceptable for a more traditional look. Avoid Times New Roman (parses fine but reads as dated) and anything decorative or not installed by default on Windows and macOS. In the Linux sandbox Calibri may be substituted by Carlito, which is metrically identical, so layout is preserved.

| Element | Size | Style |
|---|---|---|
| Name | 16 pt | Bold, centered |
| Contact line | 10.5 pt | Regular, centered |
| Section headings | 11.5 pt | Bold, with a thin bottom border |
| Body and bullets | 10.5 pt | Regular, black |
| Technologies line | 9.5 pt | Italic, gray #505050, "Technologies:" label in bold italic |

10 pt is the floor for everything except the technologies line, which is deliberately secondary.

| Spacing | Value |
|---|---|
| Line spacing (body) | Exactly 13 pt |
| Before a section heading | 10 pt |
| After a section heading | 4 pt |
| Before each role or project block | 7 pt |
| Bullets | 1 pt before, 2 pt after |
| After the technologies line | 1 pt |

Separate roles with spacing alone; do not draw rules between roles. The only lines on the page are the section-heading borders.

## 3. Section names

Use these canonical headings: **Skills**, **Experience**, **Projects**, **Education**.

Common standard variants ("Technical Skills", "Work Experience") parse fine and are not errors, but the short forms are preferred because they are the clearest and shortest. What to avoid is creative naming ("Toolbox", "Career Journey", "Things I've Built", "Academic Background"), which slows the human scan and can confuse parsers. Do not split projects into "Academic Projects" and "Personal Projects"; one "Projects" section, reverse chronological.

## 4. Section order by candidate type

Order sections by what is most persuasive for that candidate.

| Candidate | Order |
|---|---|
| Student or new graduate (under about 1 year full-time) | Education, Skills, Experience, Projects |
| Student whose projects outclass their internships | Education, Skills, Projects, Experience |
| Early career and experienced (1+ years full-time) | Skills, Experience, Projects, Education |
| Career changer or senior/staff | Optional 2-line summary, then Skills, Experience, Projects, Education |

Omit the summary or objective for everyone else; it spends prime space restating what the bullets prove. Within every section, list entries newest first.

Education detail: degree, institution, graduation month and year only (no start dates). Include the grade when it helps: US GPA at or above 3.5/4.0, Indian CGPA at or above roughly 8.0/10, UK first or 2:1. Report the grade on its native scale; never convert between scales. Relevant coursework is worth a single line for students only.

## 5. Contact line

Name on its own line; everything else on one centered line separated by ` | `.

```
name@gmail.com | +91 98765 43210 | linkedin.com/in/profile | github.com/username
```

- Email: professional, on Gmail or Outlook or a personal domain.
- Phone: include it everywhere except the US, where it is optional (recruiters usually email first).
- LinkedIn: include; it is standard in most markets.
- GitHub or portfolio: include only if it has substantive, relevant content. An empty GitHub hurts.
- City: include only when applying in that city or when location is a genuine signal (for example, already in the target country). Never a street address or postal code.
- Links: plain text, still clickable, black, not underlined, no `https://www.`, no "Email:" or "GitHub:" labels.
- Never: photo, age, date of birth, gender, marital status, religion, parents' names, nationality (unless visa status needs stating; then a short "US Citizen" or "Authorized to work in the UK" near the name).

## 6. Experience block

```
Job Title, Company Name – City, Country (Remote)                     Mar 2024 – Present
• Action verb + what was done + domain and technical context + result
• ...
Technologies: Python, PostgreSQL, AWS (S3, Lambda), Docker
```

- Title bold; company regular; dates right-aligned on the same line with a right tab stop.
- Bullets never extend past the right edge of the dates.
- The technologies line follows the bullets, lists only what was used in that role, and every key item on it also appears in the Skills section.
- Projects follow the same shape, with a link (github.com/user/repo) where one exists.

Skills section shape: 3 to 5 plain lines, each a bold category label followed by a comma-separated list. Plain lines are safer than a table.

```
Languages: C++20, Rust, Python, SQL
Systems: coroutines, lock-free queues, epoll, io_uring
Tools: Git, CMake, Docker, Linux, perf
```

## 7. Dates and locations

- Month abbreviations: Jan, Feb, Mar, Apr, May, June, July, Aug, Sept, Oct, Nov, Dec (no periods).
- Full four-digit years; never '23 or 9/2023; no days; no seasons or semesters.
- Ranges use an en dash with a space on each side: `Mar 2022 – Present`. Never a hyphen, never "to".
- "Present" for current roles, never "Current", "Now", or "Ongoing".
- Education shows only the graduation date (expected graduation: `Expected June 2027` or simply `June 2027`).
- One date format throughout; ATS date parsing breaks on inconsistency.
- Role locations: `City, Country`, `City, ST` in the US, add `(Remote)` when applicable. This role location is separate from the contact-line city rule in section 5.

## 8. Page count

| Full-time experience | Pages |
|---|---|
| Student, new graduate, 0 to 3 years | 1, strictly |
| 3 to 7 years | 1, or 2 if the content earns it |
| 7+ years | 2 |
| 15+ years or executive | 2, never 3 |

On a 2-page resume, page 1 carries the most recent and relevant material, and page 2 must be at least half full; otherwise condense to 1.

Bullets per role, for guidance on a 2-page layout: current role 5 to 7, recent previous role 4 to 6, older roles 3 to 4, roles over 5 years old 2 to 3. On a 1-page resume, scale down: 3 to 5 for the strongest role, 2 to 3 for others.

## 9. ATS-safe construction

1. Single column; no sidebars, text boxes, or layout tables.
2. No images, icons, skill bars, or ratings.
3. Nothing in headers or footers.
4. Canonical section headings (section 3).
5. Consistent dates (section 7).
6. Real text, not text rendered as an image; the linter confirms extractability.
7. Both .docx and text-based .pdf are fine for modern ATS (Greenhouse, Lever, Workday, iCIMS). Deliver both; the PDF is what gets sent.

## 10. Regional conventions

| Region | Page | Notes |
|---|---|---|
| US, Canada | Letter | Called a resume; no photo or personal data; phone optional |
| UK, Ireland | A4 | Called a CV; same exclusions as US; UK spelling |
| Continental Europe | A4 | Photos appear in some local markets but are unnecessary and safest omitted for international and tech roles |
| India | A4 | Phone and LinkedIn standard; omit the traditional photo, date of birth, parents' names, and signed "Declaration" block, which read as dated to tech firms and multinationals; CGPA on its 10-point scale |
| LATAM, Spain | A4 | CV or hoja de vida; same exclusions; technical terms stay in English |

## 11. Implementing in .docx (exact values)

For the `docx` skill (docx-js or raw OOXML). Units: DXA/twips = 1/20 pt, 1440 per inch; font size in half-points; borders in eighths of a point.

| Setting | Value |
|---|---|
| Page, Letter | width 12240, height 15840 |
| Page, A4 | width 11906, height 16838 |
| Margins 0.75 in | 1080 on all sides |
| Text width, Letter | 10080 (right tab stop for dates goes here) |
| Text width, A4 | 9746 |
| Name 16 pt | size 32 |
| Heading 11.5 pt | size 23 |
| Body 10.5 pt | size 21 |
| Technologies 9.5 pt | size 19, color 505050 |
| Line spacing exactly 13 pt | line 260, lineRule exact |
| 10 / 7 / 4 / 2 / 1 pt spacing | 200 / 140 / 80 / 40 / 20 |
| Heading bottom border | single, size 6 to 8 (0.75 to 1 pt), black, space 1 |
| Bullet indent | left 360, hanging 360 |

Use a real bullet list (numbering definition with the • glyph), not typed "•" characters, so Word treats the lines as a list. Hyperlinks: real hyperlink runs styled black with no underline.
