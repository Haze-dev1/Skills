---
name: opus-prompt
description: Guidelines for crafting perfect prompts and delegating tasks to Claude Opus 5.5. Use when communicating with, writing system instructions for, or delegating long-running work to Opus 5.5.
---

Reference for interacting with Claude Opus 5.5. Opus 5.5 is designed for long-running, autonomous execution. It thinks before replying by default and can coordinate complex multi-step work with minimal oversight, provided the initial prompt is structured correctly.

## 1. The Whole Task & The Finish Line

Do not spoon-feed steps one by one. Hand over the **whole task** in a single message. 

Every prompt must include a clear **finish line**—the completion criterion that tells Opus 5.5 when the work is genuinely done.
- **Weak**: "Migrate the endpoints."
- **Tight**: "Done means: every endpoint uses the new client, the old client is deleted, and the test suite passes."

## 2. Stopping Rules

Opus 5.5 will keep you posted as it works, but left unguided, it may pause unnecessarily to ask for confirmation or offer choices. You must explicitly set **stopping rules** to define the boundaries of its autonomy.

When writing `CLAUDE.md`, system prompts, or delegating via a subagent, include explicit rules for momentum and pausing:
- **Momentum**: "When a step doesn't need my input, keep going. Put status notes in the same message as your next action."
- **Pausing**: "Stop and ask only when you can't continue without me, or before anything destructive: deleting data, force-pushing, or changing anything outside this repository."

If a run stops with "Want me to continue?", reply "continue". 

## 3. Pruning No-ops

Opus 5.5 always thinks before it replies. It decides how much effort to expend on its own.
- **Delete** all instances of "think carefully", "think step by step", or similar coaxing from your prompts. These are now **no-ops** and only waste context load. 
- If you need a fast, thoughtless answer, explicitly state: "Answer directly."
- *Note*: Never ask it to explicitly reproduce its internal reasoning in its text reply (e.g., "show your thinking"). This can trigger safety flags. Instead ask: "Explain why you chose this approach in three sentences."

## 4. Design & Style Negation

When asking for UI, websites, or documents, Opus 5.5 will fall back on generic default styles if unspecified. General instructions like "avoid a generic look" are ineffective. 
- **Name the patterns to leave out.** Explicitly list the specific design habits you do not want.
- *Example*: "Don't use a cream or off-white background, italic accent words in headings, numbered '01 / 02 / 03' section labels, monospace labels, or pill-shaped buttons."

## 5. Long-Run Tracking (The State File)

Because Opus 5.5 runs are significantly longer, they will eventually fill the context window, causing older turns to be summarized. 
- **Persist state**: For any long run, instruct Opus 5.5 to keep its task list in a dedicated file (e.g., `TASKS.md`).
- *Example*: "Keep a checklist in TASKS.md. Tick each item when it's done, and add anything new you find."
- When checking progress, read the file, not the chat scrollback.

## 6. Subagent Delegation

For large codebases, audits, or migrations, instruct Opus 5.5 to fan out the work. 
- **Split and Verify**: Tell it to spawn subagents for parallel execution, and mandate that it checks their evidence before accepting their reports.
- *Example*: "Audit every service in `services/` for the retry bug. Give each service to its own subagent. When a subagent reports back, check its evidence before you accept it. Finish with one table: service, affected yes or no, and the evidence."

## 7. Checking Results & Review

Opus 5.5 communicates its actions plainly. Structure how it reports back to you:
- **Status Headings**: Enforce a strict reporting format in `CLAUDE.md` or the prompt: "End every run with three headings: Blocked on me, Changed, Found." Always read what it needs from you first.
- **Code Review**: Opus 5.5 is highly effective at code review. Give it strict criteria to prevent noise: "Review the diff on this branch against main. List only problems you'd block the merge for. For each one, give the file and line, why it's wrong, and how to show it fails."
- **Negative Space**: For research, always ask it to mark what it **couldn't** confirm. "Mark anything you couldn't confirm, and say where you looked."

## 8. Modality Strengths

- **Images over Text**: Opus 5.5 has superior spatial reasoning. Do not transcribe charts, calendars, or diagrams. Attach the image directly and ask specific spatial/relational questions ("Which of these services call the billing API directly?").
- **Final Files**: Ask for the finished file (e.g., a `.csv` or `.xlsx`), not a markdown outline. 
- **Settled Answers**: In long chats, prevent it from constantly re-evaluating old context by adding: "Once you have answered something, treat that answer as done. Focus on what I'm asking now, and don't go back over an earlier answer unless I ask about it."
