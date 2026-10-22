# Fix Patterns

Common problems, why the reader cares, and the fix, with before-and-after examples. Use these to write the Top fixes and Line-by-line sections. Always adapt the fix to the user's actual lines; never paste an example verbatim.

Never invent numbers in a rewrite. When a bullet needs a metric the user hasn't given, use a bracketed placeholder (`[X%]`, `[N users]`) and tell them to fill it with something they can defend in an interview, or cut the clause.

---

## Scan-level fixes (highest impact)

**Invisible fit.** The recruiter can't see the target in the top third.
Fix: put the most relevant skills line near the top, lead each role with its most relevant bullet, and make sure titles read in standard terms ("Software Engineer Intern", not "Tech Ninja").

**Unknown company, no context.** "Acme Labs" means nothing to the reader.
Fix: add a few words of context in the first bullet or after the company name: "Acme Labs (proprietary trading firm)".

**Generic summary eating prime space.** "Passionate, results-driven engineer seeking challenging opportunities."
Fix: delete it. Keep a summary only for career changers or senior roles, and then make it 2 lines of specifics.

**Wrong order for the candidate.** A student with Education buried at the bottom, or an experienced engineer leading with coursework.
Fix: students lead with Education; everyone else leads with Skills and Experience.

**Two pages for a student or new graduate.**
Fix: one page. Cut the weakest projects, coursework lists, and bullets that repeat a skill already shown.

## Bullet-level fixes

**Duty instead of result.**
Before: Responsible for maintaining the data ingestion pipeline
After: Rebuilt the market-data ingestion pipeline in Python, cutting daily load failures from [N] to 0 and freeing [X] hours a week of manual reruns

**Tool list pretending to be a bullet.**
Before: Worked with Python, Pandas, Kafka, Docker, and PostgreSQL
After: Built a Kafka-to-PostgreSQL pipeline in Python that ingests [N] news articles a day for sentiment scoring, containerized with Docker

**Team did it, not you.**
Before: Our team migrated the monolith to microservices
After: Migrated the billing module out of the monolith into its own service, owning the API design and the zero-downtime cutover

**Number without a mechanism.**
Before: Improved performance by 60%
After: Cut backtest runtime 60% (25 min to 10 min) by vectorizing the signal loop with NumPy

**Inflated verb on modest work.**
Before: Spearheaded the revolutionary redesign of the internal dashboard
After: Redesigned the internal trading dashboard, reducing page load from 4 s to 1 s

**Buzzword chain.**
Before: Leveraged cutting-edge AI to drive scalable, impactful solutions
After: Fine-tuned a FinBERT model to classify [N] headlines a day by sentiment, feeding the signal into the firm's swing-trading strategy

**Too long.** Three or more lines.
Fix: split into two bullets, or cut the least important clause. Each bullet makes one point.

**Orphan word.** The last line holds one or two words.
Fix: trim 3 to 5 words so it fits on one line.

## Credibility fixes

**Title inflation.** "Lead" or "Head" as an intern or solo founder with no team.
Fix: keep the real title if it is official, but make the first bullet show what was actually led (people, scope). If it is not official, use the standard title.

**Skills list wider than the experience.**
Fix: cut anything the user couldn't discuss for 10 minutes in an interview. Group the rest by category. No ratings or bars.

**AI-sounding text.** Uniform rhythm, abstract nouns, no concrete nouns.
Fix: every bullet needs at least one concrete noun (a system, a dataset, a number, a named technology in context). Vary sentence shape.

**Unverifiable project.**
Fix: add a link (GitHub, demo, write-up) and one line of what makes it non-trivial (a benchmark, a design choice, a scale).

## Formatting fixes (group these into one fix unless severe)

- Multi-column or sidebar layout → single column
- Skill bars, icons, photo, date of birth, marital status, "Declaration" → remove
- Hyphenated or mixed-format dates → "Mar 2024 – Present", one format throughout
- Periods at the end of some bullets but not others → no periods
- Links shown as "https://www.github.com/..." or labeled "GitHub:" → plain "github.com/user"
- Body text under 10 pt or cramped margins → 10.5 pt, 0.75 in margins
- Creative headings ("My Journey") → Experience, Projects, Education, Skills

## Special situations

**Employment gap.** Don't judge it. If the gap is long and recent, suggest filling it truthfully with what happened (a project, study, caregiving, freelance) or simply leaving dates accurate; a gap explained in one line reads better than one hidden with year-only dates.

**Career pivot.** Lead with the skills and projects that prove the new direction; compress the old career to its transferable wins; a 2-line summary is justified here.

**Too little experience.** Projects become the experience section; give them the same structure as jobs (what, how, result, link). Competitions, open source, and teaching count.

**Non-native English.** Focus on clarity and conventional phrasing; fix grammar silently in the rewrites rather than listing every error.
