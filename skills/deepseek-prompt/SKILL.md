---
name: deepseek-prompt
description: Guidelines for writing the best possible prompt for DeepSeek V4.1 Flash (1214). Use when writing, rewriting or improving any prompt meant for DeepSeek.
---

# /deepseek-prompt

How to prompt DeepSeek V4.1 Flash. It is fast, follows wording literally, and does well on small, concrete tasks. It does worse when it has to plan, guess what you meant or judge its own work. A good prompt makes those decisions for it.

Given a task or a rough prompt, return the finished DeepSeek prompt in one code block.

## 1. One result, stated as behaviour

Ask for one thing, and describe what is true when it works.

- **Weak**: "Improve the invoice totals."
- **Tight**: "`total()` returns whole cents. Each line is rounded half up before it is added."

## 2. Decide the approach for it

Planning is one of its weaker skills. If you know the cause or the fix, say it. Name the function, the file and how it is called.

- **Weak**: "Figure out why totals are off and fix it."
- **Tight**: "`total()` in `shop/invoice.py` adds lines without rounding them. Round each line there."

State only what you have checked. Mark the rest "unconfirmed", because it will treat your guess as fact.

## 3. Give it everything it needs

It knows only what the prompt says and what it can open. Replace "as discussed" or "the bug above" with the actual content. Give paths for files it can open, and paste only what it can't.

## 4. Draw the edges

It tends to change nearby things and rebuild helpers that already exist. Name what to touch, what to leave and what to reuse.

- *Example*: "Change only `shop/invoice.py` and `tests/test_shop.py`. Keep `legacy_total()` output as it is. Use `to_cents()` from `shop/money.py`."

## 5. Supply the test cases

Left alone, it checks its work against inputs it made up, then often deletes the tests. Give it real inputs with expected outputs, including the awkward ones.

- *Example*: "`"1h30m"` -> 5400. `"30m1h"`, `"90"` and `""` -> ValueError. Add these to `tests/test_shop.py` and keep them there."

## 6. Give it a finish line

It can keep rechecking work that already passes. Name one exact check and say when to stop.

- *Example*: "Run `python3 -m unittest -q`. When it passes, stop. If it fails, fix the cause and rerun, at most twice, then report what is still failing."

## 7. Plain words, said once

- Two instructions that pull apart confuse it more than a missing one. Read the prompt for conflicts before you finish.
- Skip capitals, "critical" and repeated reminders.
- Say what to do rather than what to avoid. Keep "don't" for hard limits.
- Leave out rules that don't affect this task.

## 8. Leave its thinking alone

It thinks by default, so "think step by step" adds nothing. Never tell it to avoid drafting code while it thinks; that raised bug rates in testing. Control depth with the effort setting:

- `high`: the default.
- `low`: the fix is already known, or the task is a search or a mechanical edit.
- `max`: unfamiliar code it must read widely first.

If you add a line to steer its thinking, put it at the end of the prompt.

## 9. Ask for evidence

It can sound sure and be wrong. Ask for something you can check.

- **Code**: "Report the files changed, the check's final output lines, and anything unfinished."
- **Questions**: "Cite path:line for every claim. Say 'not found' when the code doesn't show it."
- **Facts**: give it the source to read instead of relying on its memory.

## Template

Drop any line that has nothing to say.

```text
Goal: <one result, as behaviour>

Context: <where the code is, the cause, how it is called>
Reuse: <existing helper, with its path>
Change only: <files>
Keep unchanged: <nearby behaviour, signatures>

Cases that must hold:
- <input> -> <expected output>
- <edge case> -> <expected output>
Add these to <test file> and keep them there.

Check: <exact command>. When it passes, stop. If it fails, fix the cause and rerun, at most twice, then report what is still failing.

Report: files changed, the check's final output lines, anything unfinished.
```

For a question, use only the goal, where to look, and the evidence line.

Sources and test results are in [`references/evidence.md`](references/evidence.md). Read it when changing a rule here or when DeepSeek ships a new version.
