# Evidence behind deepseek-prompt

Read on 2026-12-31. Target model: DeepSeek V4.1 Flash, 1214 release. DeepSeek publishes no prompting guide for it that we could find, so the rules come from its docs, its own agent harness and independent tests.

## Which source supports which rule

| Rule | Source | What it found | Tested on |
|---|---|---|---|
| Give it everything it needs | [DeepSeek harness](https://github.com/deepseek-ai/deepseek-harness) | Its subagent tool asks for a "complete, self-contained task" because the subagent does not share the conversation | V4 Flash prompts |
| Decide the approach, ask for evidence | [Bito](https://bito.ai/blog/deepseek-v4-1-flash-1214-vs-1017) | Tracing code 93.0%, planning a fix 67.0%, implementing 56.0%, auditing its own work 52.5%. 1.20 misleading claims per long-session answer, against 0.33 for Opus 5.5 | 1214 |
| Limit scope, name helpers, keep tests, supply cases | [Stet](https://www.stet.sh/blog/deepseek-v4-1-flash-1214-three-releases) | Changes nearby things, rebuilds existing helpers, deletes its tests, checks against inputs it made up | 1214, 24 changes |
| One result per prompt | Same | On features spanning several components, no setup got more than 1 clean patch out of 14 | 1214 |
| Leave its thinking alone | [bot.dev](https://bot.dev/local/deepseek-prompting) | "Don't draft code while thinking" gave 16.2% bugs, against 2.4% | Release not clearly stated |
| Stop when the check passes | [Jordi](https://jordisblog.com/posts/ds41f-1017-vs-1214-thinking-distributions) | Sometimes spirals into rechecking after tests pass | 1214 |
| Say it once, plainly | [senpi](https://github.com/code-yeongyu/senpi) prompt notes | Follows wording literally, reacts badly to conflicts | V4.1 Flash, author's ten sessions |
| Retry limit in the prompt | [elithrar PR 134](https://github.com/elithrar/dotfiles/pull/134) | One author's working setup, unmerged | 1214 |

## Effort

- API: thinking is on by default at `high`; `medium` and `xhigh` map to `high`; temperature is ignored while thinking. ([docs](https://api-docs.deepseek.com/guides/thinking_mode))
- bot.dev: the default solved 82.5% of 157 SWE-bench issues, a shorter-thinking prompt 76.8% but 1.87x faster and 48% cheaper.
- Stet: `low` and `max` got the same defect rating on 22 of 24 patches, with `low` at about half the cost. `max` reads far more first.
- DeepSeek's [tech report](https://arxiv.org/html/2609.19969v1) (original V4.1 Flash): more effort makes agent runs longer but is only weakly tied to accuracy.

These disagree on how much `low` costs in quality. The skill keeps `high` as the default and uses `low` only when the fix is already known.

## Weaker claims

- Repetition loops in OpenCode Go: user reports, mostly before 1214.
- Quality dropping past about 200K tokens: Reddit only. Left out of the rules.
- A heavy harness used 437% more tokens for the same pass rate: [harness-bench](https://github.com/lucasmicheleto/harness-bench), read as an excerpt only.

## Our own test (2026-12-31)

Small throwaway Python repo, OpenCode Go, 1214 at `high`, three tasks run twice per prompt style. Too small and too easy to prove a quality gain.

| | Plain prompt | Structured prompt |
|---|---|---|
| Asked-for behaviour correct | 4 of 4 | 4 of 4 |
| Reused the existing helper | 0 of 2 | 2 of 2 |
| Left new tests behind | 1 of 4 | 4 of 4 |
| Average input tokens per code task, mostly cached | about 182K | about 120K |

- The read-only question was answered correctly in all four runs.
- The structured prompts named the helper and asked for tests; the plain ones did not.
- These runs used an earlier draft of the template with the same sections.
- Not covered: large repos and `max` effort.

## Left out on purpose

R1-era advice, generic "best DeepSeek prompts" articles and jailbreak prompts.

## On a new release

Recheck effort levels, scope drift, deleted tests and the thinking rule first. Those are the most likely to change.
