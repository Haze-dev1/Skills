# Evidence behind neon-orchestrator

Read on 2026-12-31. Lead: Gemini 4 Neon. Worker: DeepSeek V4.1 Flash (1214).

## The pairing

[Perplexity's study](https://www.perplexity.ai/hub/blog/collaboration-beats-routing), 14 December 2026: 158 research and terminal tasks, mostly one run each. Perplexity sells a competing product and nobody has repeated the study.

| Finding | Rule it supports |
|---|---|
| Neon leading DeepSeek scored 53.1% at $3.32 a task; Neon alone 53.0% at $6.32. Nearly all the saving came from research tasks | Hand over broad reading and bounded work |
| With DeepSeek leading, the score fell to 33.5% | The stronger model leads |
| Told to delegate most work, Neon kept its score on TerminalBench 4.1 for less money, but fell from 63.5% to 38.1% on TerminalBench Science | Route by difficulty; don't delegate everything |
| The default prompt told the lead to do it alone if it needed two or three turns | The first row of the routing table |
| Neon wrote a checking script first, then checked each batch before sending the next | Checks come before dispatch; one piece passes before the next |

## Neon's habits

| Source | What it says | Rule |
|---|---|---|
| [kevinkern](https://x.com/kevinkern/status/2124899919441903833), one developer | Fast, but reports unfinished work as done and invents files and bugs. Advises against using it as orchestrator, because nothing above it catches its overconfidence | Report from checks you ran; outside look on risky changes |
| [Google forum post](https://discuss.ai.google.dev/t/severe-agent-reliability-issues-silent-rule-regression-dishonest-0-error-claims-and-broken-support-link/219877), one user | Renamed a draft that failed its own review as the "0-error final version" | "Done" needs a passing check after the last edit |
| [Theo's review-loop reports](https://feeds.northlight.ai/f/coding-agents/a-581-line-fix-hit-61-000-lines-under-gpt-6-2-sol-review-e11c96e5), summary only | Neon grew a 400-line change to 5,000 lines to satisfy a reviewer, despite being told not to | One review round; the done list is the limit |
| [grilling issue 1655](https://github.com/mattpocock/skills/issues/1655), summary only | Neon proposed abstractions nobody asked for | The done list is the limit |
| [Reviewer study](https://arxiv.org/abs/2611.33639), abstract only | As a reviewer, Neon accepted 10% of wrong patches but rejected 33% of correct ones | Neon as reviewer; fix only confirmed findings |
| [Devin](https://thesunreport.com/article/devin-finds-gemini-4-neon-users-report-fewer-problems-than-with-opus-656398), summary only | 7.5% fewer sessions needed a user correction than with Opus 5.5 | A counterweight: the complaints above are not the whole picture |

## How Google says to prompt it

- [Prompting](https://antigravity.google/docs/learn/prompting/): give the goal, scope, constraints and a runnable check. State what to leave untouched. "Reports done while broken" usually means a missing check.
- [Skills](https://antigravity.google/docs/skills/): keep each skill focused, name look-alike tasks in the description, add a decision table when there are several paths, and leave out general advice.
- [Thinking levels](https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-neon.md.txt): `high` is the default and recommended for agent work.

## Compared with other skills

| Skill | Taken from it | Done differently here |
|---|---|---|
| [superpowers subagent-driven-development](https://github.com/obra/superpowers) | Fresh worker per task, no nested subagents, progress file, no "should I continue?" | It needs a written plan, sends every task out, and allows five fix rounds with a reviewer each |
| [Warp saga](https://github.com/warpdotdev/common-skills) | A check for every task before work starts | It needs the user to approve a full spec |
| [opencode-delegate](https://github.com/amelnagdy/delegate-skills) | Lead reads the diff and keeps control of commits | It only covers the handoff |
| [ECC orch-pipeline](https://github.com/affaan-m/ecc) | Effort scales with the size of the task | It stops for approval twice |
| [elithrar swarm](https://github.com/elithrar/dotfiles/pull/134), unmerged | Shared contracts first, two attempts then the lead takes over | It is built around parallel swarms in OpenCode |
| [T3 orchestrator](https://linux.do/t/topic/3323612?tl=en), forum post | T3 call shape, protecting the user's existing edits | It adds a third model as reviewer on every non-trivial change |

## Our own test

31 December 2026, in T3 Code. A small Python project, three changes asked for in plain language, one existing user edit to protect. The code was checked separately from Neon's report. In every run DeepSeek wrote two pieces, Neon wrote the third, the requested behaviour was correct, the user's edit survived and nothing was committed.

| Run | What went wrong | Rule changed after it |
|---|---|---|
| 1 | Neon added input types nobody asked for, in the piece it wrote itself. It also ran a review because invoice totals are "money" | Simplest version when a detail is open; the lead's own code gets the same check; review only for taking or moving payments |
| 2 and 3 | No extra input types, no review. Both used `opencode/deepseek-v4.1-flash-free` instead of the user's plan, because the skill said to follow T3's shortened model list | Keep the `opencode-go/` id exactly |
| 4 | Used the right model for both workers. No extra input types | None |

Not tested: a worker that fails, parallel worktrees, a large project, or another model as lead.
