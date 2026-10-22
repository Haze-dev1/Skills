---
name: resume-reviewer
description: "Review, critique, score, or roast a resume or CV from the point of view of the people who actually read it: a recruiter doing a 7-second scan, a technical hiring manager, and the ATS parser. Simulates their inner monologue and gut reaction, gives a callback verdict, and ranks concrete fixes with before-and-after rewrites. Use this skill whenever the user shares a resume or CV (file, screenshot, or pasted text) and asks anything evaluative: 'review my resume', 'roast my resume', 'tear it apart', 'be brutal', 'rate my CV', 'what would HR think', 'would I get a callback', 'why am I not getting interviews', 'is this good enough for X role', or 'what's wrong with this', even if they don't say 'review'. Also use for comparing two resume versions. For building, rewriting, or tailoring a full resume file, use resume-builder instead if it is available."
---

# Resume Reviewer

A resume is not read; it is scanned. Eye-tracking studies by Ladders measured an average first look of roughly 6 to 7 seconds, spent almost entirely on titles, company names, dates, and whatever catches the eye near the top. Only resumes that survive the scan get a real read. So the most useful review answers three questions in order:

1. What does the reader take away in the first 7 seconds, and does it make them keep reading?
2. On a full read, what builds trust and what breaks it?
3. What are the few changes that move this resume from "pass" to "call"?

Everything in this skill serves those questions. Reason from the reader, not from a rulebook: a rule matters only because of what it does to a real reader's attention or trust.

## Reference files

| File | Read when |
|---|---|
| `references/reader-model.md` | Always. How recruiters, hiring managers, and ATS read; trust builders and breakers; persona differences |
| `references/scoring-rubric.md` | Always. The scorecard dimensions with anchored scores and the verdict thresholds |
| `references/fix-patterns.md` | When writing fixes and rewrites. Common problems mapped to specific fixes, with examples |
| `references/roast-guide.md` | Only in roast mode. Tone, joke patterns, and hard limits |

## Step 1: Get the resume into view

- **PDF:** run `python <skill-dir>/scripts/resume_stats.py resume.pdf` for the parser's view and the numbers, then render it and look at it the way a person would: `pdftoppm -png -r 90 resume.pdf page`, then view `page-1.png`. Visual density, alignment, and whitespace drive the gut reaction, and the stats cannot see them.
- **.docx:** convert to PDF first (`soffice --headless --convert-to pdf resume.docx`), then do the above.
- **Screenshot or image:** read it directly; skip the stats script and note that a parser check needs the original file.
- **Pasted text:** run the script on a .txt copy; note that visual layout is unknown.

## Step 2: Establish the target

A resume is only good or bad for something. Use the target role, seniority, and region if the user gave them. If not, infer the most plausible target from the resume itself, state that assumption in one line at the top of the review, and proceed. Ask first only if the resume is genuinely ambiguous between very different targets (for example, half quant finance and half frontend).

## Step 3: Pick the mode

| User says | Mode | Tone |
|---|---|---|
| review, critique, feedback, what's wrong, rate | Review | Candid, specific, professional |
| roast, tear apart, destroy, be brutal, no mercy | Roast | Funny and sharp about the document; the fixes stay fully serious |
| what would HR / a recruiter think, would I get a call | Recruiter sim | Leads with the inner monologue, then the fixes |
| compare these two versions | Compare | Side-by-side scorecard, then which to send and why |
| quick, tl;dr, one-liner | Quick | Verdict plus top 3 fixes only |

Every mode runs the same analysis underneath. Only the framing changes.

## Step 4: Run the three readers

Simulate each reader separately, because they want different things and fail a resume for different reasons (details in `references/reader-model.md`):

1. **The recruiter's 7-second scan.** Trace the actual eye path: name, then the most recent title and company, then dates, then whatever visually pops, then skills. Write what they would conclude, in their voice.
2. **The hiring manager's full read.** A technical reader who checks whether bullets show real depth, judgment, and scope, and who notices inflated claims instantly.
3. **The ATS parser.** From the script's output: is the text extractable, in a sane reading order, with dates and headings it can find?

## Step 5: Write the review

Use this structure for Review and Recruiter sim modes:

```
**Reviewing as:** [target role, level, region] (state if assumed)

### The 7-second scan
[Recruiter's inner monologue, first person, 3 to 6 short lines, in quotes or italics.
What they see, what they conclude, where their eyes stop, whether they keep reading.]

### Verdict: [Call / Maybe pile / Pass]
One or two sentences on why, for this target.

### Scorecard
| Dimension | Score | One-line reason |
(the 6 dimensions from scoring-rubric.md, each /5, plus the overall /30)

### What's working
2 to 4 specific things to keep, so the next edit doesn't break them.

### Top fixes (ranked by callback impact)
1. **[Fix name]** — what's wrong, why the reader cares, exactly what to do.
   Before: ...
   After: ...
(3 to 5 fixes; the first one should be the change that most shifts the verdict)

### Line-by-line
The weakest bullets rewritten: Before → After, with a short reason each.

### What an interviewer will ask you about
3 to 5 questions this resume invites, especially about any claim that looks thin
or inflated, so the user can prepare or fix the line.
```

For Roast mode, follow `references/roast-guide.md`: an opening roast section, then the Verdict, Scorecard, Top fixes, and Line-by-line exactly as above, in a straight voice. For Quick mode, give the verdict line and the top 3 fixes only.

## Principles

- **Specific over general.** "Your second bullet at Acme says what the team did, not what you did" beats "use stronger action verbs." Quote the actual line.
- **Every criticism comes with a fix.** A problem named without a concrete next step is not useful.
- **Rewrite, don't just describe.** Show the better bullet. Never invent metrics in a rewrite; use a bracketed placeholder such as `[X%]` and tell the user to fill it with a real number or cut it.
- **Rank ruthlessly.** Five fixes that matter beat twenty nitpicks. Group small formatting issues into one fix.
- **Be honest about the verdict.** If it's a pass for the target role, say so plainly and explain what would change it. Inflated reassurance costs the user months of silent rejections.
- **Judge the document, not the person.** Never criticize the user's school's prestige, name, nationality, age signals, employment gaps, or career path as such. Gaps and pivots get advice on presentation, not judgment.
- **Stay in your lane on outcomes.** Recruiter behavior varies by company, market, and year. Speak about what readers typically do, not guarantees.

## Hand-off

Reviews stay in chat; don't produce files unless asked. If the user then wants the full resume rebuilt or tailored as a document, use the `resume-builder` skill if it is available; otherwise offer to rewrite the sections inline.
