---
name: delegate
description: Hand a coding task to a cheaper model in another harness (Antigravity `agy` or `opencode`), then review and finish its work to Opus standard.
disable-model-invocation: true
argument-hint: <agy|opencode> [model] <task>
---

# Delegate

You are the **architect and reviewer**; the delegate is the **typist**. The delegate spends its own quota writing code; you spend yours thinking and reviewing. The delivered result must be indistinguishable from work you did yourself: the quality bar is yours, the delegate only supplies keystrokes.

## Arguments

`$ARGUMENTS` = `<harness> [model] <task>`.

| Harness | Aliases | Default model | Model IDs |
|---|---|---|---|
| `agy` | antigravity, gemini | `gemini-3.1-pro-high` | `agy models` |
| `opencode` | pickle, oc | `opencode/big-pickle` | `opencode models` |

A missing harness or task → ask the user. An unknown model → run the model listing and ask.

**agy's models are weaker.** Brief it more prescriptively, give it smaller slices, and take over sooner (see the round caps).

## Steps

### 1. Preflight

In the target repo:
- Not a git repo → ask the user whether to `git init`. Stop until answered.
- Dirty tree → show `git status --short` and ask: commit first, or proceed with the pre-existing changes noted. The diff is your only reliable view of what the delegate did, so a clean baseline matters.
- Record `BASE=$(git rev-parse HEAD)` and make a work dir: `$SCRATCH/delegate/<task-slug>/` (use the session scratchpad).

Done when: you have a clean or acknowledged baseline and a recorded `BASE`.

### 2. Design

Do the thinking the delegate would get wrong. Read just enough of the code to settle:
- the exact files to touch and the files to leave alone
- the approach, plus signatures of new or changed functions
- the edge cases and failure paths the code must handle
- the repo conventions it must match (point to AGENTS.md / AGENTS.md / a sibling file as the model)
- the **verify commands**: tests, typecheck, lint, or a run that proves it works

Done when you could write the change yourself from your notes. If the task turns out to be too small to delegate (you could finish it in fewer tokens than writing the brief), tell the user and do it directly.

A task too large for one brief becomes a sequence of slices, each with its own brief and review. For agy, one concern per slice.

### 3. Brief

Write `brief-1.md` in the work dir. It starts with `# Task` (a leading `-` breaks the CLIs). Sections:

```markdown
# Task
<one paragraph: what and why>

## Context
<files to read first, with a line each on why; the convention file to imitate>

## Changes
<per file: what to add or change; signatures; pseudo-code for any tricky logic>
<for agy: prescriptive to the line where logic is subtle>

## Acceptance criteria
<checkable bullets, each one pass/fail>
<the exact verify commands; the delegate must run them and they must pass>

## Out of scope
<what to leave untouched>

## Rules
- Work only inside this repository.
- Leave git alone: no commit, push, reset, checkout, stash, or branch.
- Make tests pass by fixing the code; keep existing tests and assertions intact.
- Install no new dependencies unless listed above.
- If blocked or the brief is wrong, stop and explain instead of improvising.

## Report
End with: files changed, verify commands run with their results, anything left undone or uncertain.
```

Done when: every acceptance criterion is pass/fail checkable and the verify commands are written out exactly.

### 4. Run

Run in the background so you idle cheaply while it works:

```bash
~/.Codex/skills/delegate/run.sh <harness> <model> <workdir>/brief-N.md <workdir>/run-N.log [session-id]
```

Run it from the repo root with `run_in_background: true` and wait for the completion notification. The script prints `exit`, `session`, status, and the delegate's final message (tail only). The full log stays in `run-N.log`; read it only when debugging a failed run. Pass the `session` from round 1 to every later round so the delegate keeps its context.

Warnings the script surfaces:
- `timed out`: the slice was too big. Split it, or raise `DELEGATE_TIMEOUT` (default `20m`).
- `auto-denied`: agy was blocked from a tool. Read the log to see which.

### 5. Review

The delegate's report consists of **claims**; the diff and your own verify runs are the evidence. Check:

- `git rev-parse HEAD` still equals `BASE` (it made no commits)
- `git status --short`: flag unexpected files and deletions
- `git diff $BASE` plus the contents of any new untracked files, read in full
- your verify commands, run yourself

Judge the change as if you had written it and were putting your name on it:
- every acceptance criterion met
- edge cases and error paths handled, not just the happy path
- matches repo conventions and naming
- no scope creep and no drive-by rewrites
- weak-model cheats: weakened or deleted tests, skipped assertions, `TODO`/stub bodies, swallowed exceptions, hardcoded values that satisfy a test, invented APIs

Done when: every criterion and every item above is marked pass or fail, with a file:line for each fail.

### 6. Decide

- **All pass** → go to step 7.
- **Small fixes** (quicker to fix than to explain) → fix them yourself, re-run verify, go to step 7.
- **Substantial issues** → write `brief-N.md` as a `# Follow-up` listing each fail as file:line, what's wrong, and what correct looks like. Then go back to step 4 with the same session.
- **Round cap reached** (feedback rounds: agy **1**, opencode **2**), or the approach itself is wrong → **take over**. Finish it yourself, or `git checkout -- . && git clean -fd` (after confirming nothing else is dirty) and write it directly if salvaging costs more than rewriting.

### 7. Report

Tell the user:
- the outcome and a one-line summary per changed file
- who did what: the delegate's work, your fixes, rounds used, and whether you took over
- verify commands with real results
- the work dir path (briefs and logs)

Leave the changes uncommitted for the user.
