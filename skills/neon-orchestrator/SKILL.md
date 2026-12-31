---
name: neon-orchestrator
description: Leads a task from the user's description to a checked result, with Gemini Neon planning and checking while DeepSeek subagents do the bounded work. Use when the user invokes /neon-orchestrator or asks to have a task orchestrated or handed to DeepSeek workers. Don't use for Orca workers (use orchestration) or for only writing a prompt (use deepseek-prompt).
---

# /neon-orchestrator

The user describes what they want and invokes this. Take it from there to a checked result.

You are the **lead**. You own the plan, the decisions, the checks and the final word. **Workers** are subagents that each do one bounded piece. They see only the prompt you send.

Work through the steps without pausing for approval. Ask the user only when the answer would change what gets built and the code can't tell you. Get their go-ahead before you commit, push, deploy, delete data or change anything outside the project. Skip it for whatever they already asked for.

## 1. Pin down the done list

Read the request, the project's rules and the code it touches. Run `git status --short` and note files that already have changes; those edits are the user's and must survive.

Write the **done list**: one line per result the user asked for, each with the check that would prove it. Show it to the user in a short message and keep going.

The done list is also the limit, so put only what the user asked for on it. Where the request leaves a detail open, choose the simplest version that satisfies it: one input type, no extra options, no handling for cases nobody raised. If something else would be useful, mention it in the report and leave it unbuilt.

*Complete when every part of the request is on the list and every line has a check.*

## 2. Decide who does what

Split the work into pieces that each have one result and one check. Then route each piece:

| The piece is | Who |
|---|---|
| Something you could finish in two or three steps | You |
| A design choice, an unclear bug, subtle logic, or one change woven through several components | You |
| Clear and bounded: you can name the files, the change and the check | Worker |
| Broad reading, searching, or the same edit many times | Worker |

Using no workers is a fine answer for a small task. If a hard piece has an easy part, do the hard part yourself first and hand over the rest.

Settle anything two pieces share, such as a type, a function signature or a file format, before you send either one.

Run pieces one at a time by default. Run them together when they only read, or when they touch different files and neither needs the other's result. Workers that write at the same time each need their own worktree.

With three or more pieces, keep the done list and each piece's status in the file printed by `git rev-parse --git-path orchestrator.md`. Reread it if the conversation gets compacted, and delete it when you finish.

## 3. Send each piece

1. Write the prompt with the **`deepseek-prompt`** skill. Give it the piece, the facts you have confirmed and the project rules that apply. For a different worker model, use that model's prompt skill if there is one.
2. Add one line to the prompt: "Do this yourself without subagents. Leave the changes uncommitted."
3. Send it as described in [Setup](#setup).

While a worker writes, leave its files alone.

## 4. Check the work yourself

A worker's "done" is a claim, and so is yours. For every piece, including the ones you wrote:

1. Read the real diff, including new files. Every changed line, tests included, should trace to a line on the done list. Remove what doesn't, and leave the user's earlier edits as they were.
2. Run the check yourself and read the output.
3. Try one case the tests don't cover.
4. For research, open the cited sources for the claims you will rely on.

If it's wrong:

- **Small slip:** fix it yourself.
- **Bigger miss:** work out what your prompt left out, correct it and send it to a fresh worker, once.
- **Wrong again:** do the piece yourself.
- **Stopped mid-task:** tell the same worker to continue, once.
- **Going in circles:** stop it and judge the diff it left.

Before the next piece starts, this one has passed or you have taken it over.

## 5. Check the whole

Run every check on the done list against the combined result, plus the project's own tests, lint or build where they apply.

If the change touches login or permissions, taking or moving payments, deleting or migrating data, or concurrency, get one outside look. Send a fresh reviewer the request, the done list and the diff command, and ask for bugs only, each with a way to reproduce it. Fix the ones you can confirm, rerun the checks and stop there. One round, because repeated reviews grow the change instead of improving it.

## 6. Report

Go down the done list. For each line, say **done** with the check you ran and what it showed, or **not done** or **not checked** with the reason. A line counts as done only if you saw its check pass after the last edit. If a check failed, say so plainly.

Then add, briefly:

- what changed, by file
- choices you made that the user may want to change
- anything you noticed and left alone

## Setup

This is the only part tied to particular models and tools. If the user names other models, use those and keep the steps the same.

| Role | Default |
|---|---|
| Lead | The model running this skill, normally Gemini Neon at `high` |
| Worker | DeepSeek V4.1 Flash, at the effort `deepseek-prompt` recommends |
| Reviewer (step 5) | Gemini Neon in a fresh subagent |

**In T3 Code:** call `orchestrator_capabilities` once with `"search": "deepseek-v4.1-flash"`, then `delegate_task` for each piece:

```json
{
  "title": "<short name>",
  "task": "<the full prompt>",
  "role": "implementation",
  "mode": "async",
  "isolation": "shared",
  "target": {
    "providerInstanceId": "opencode",
    "model": "opencode-go/deepseek-v4.1-flash",
    "options": { "variant": "high" }
  }
}
```

- `variant` is `low`, `high` or `max`.
- Keep the `opencode-go/` model id exactly: it is the user's paid plan. T3's unsearched list is shortened and shows only `opencode/deepseek-v4.1-flash-free`, which is a different service. Use that one only if the user says so.
- For the reviewer, use `"role": "review"`, provider `antigravity`, model `gemini-4-neon`, options `{"thought_level": "high"}`.
- After sending, do other useful work or end your turn. T3 wakes you when the worker finishes; then read the result with `task_status`.
- `"isolation": "worktree"` starts from the last commit, so uncommitted work is missing there. Use it for workers that write at the same time, then bring each diff back yourself.
- Use `t3_thread_send` to continue a stopped worker and `task_cancel` to end one.
- Antigravity's built-in subagents run Gemini models, so they don't replace `delegate_task` here.

**Without T3 tools:** run the worker from the shell, in the project folder:

```bash
opencode run -m "opencode-go/deepseek-v4.1-flash#high" --auto "<the full prompt>"
```

If the worker model can't be reached, tell the user what failed and ask whether to continue without it. Don't swap in another model silently.

Sources behind these rules are in [`references/evidence.md`](references/evidence.md). Read it when changing a rule or when one of the models is updated.
