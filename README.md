# haze-stack

The agent skills I use every day. One folder per skill.

## Skills

| Skill | Say | What it does |
|---|---|---|
| [`neon-orchestrator`](skills/neon-orchestrator/SKILL.md) | `/neon-orchestrator` | Takes a described task to a checked result: Gemini Neon plans and checks, DeepSeek subagents do the bounded work. |
| [`deepseek-prompt`](skills/deepseek-prompt/SKILL.md) | `/deepseek-prompt` | Writes a good prompt for DeepSeek V4.1 Flash. |
| [`opus-prompt`](skills/opus-prompt/SKILL.md) | `/opus-prompt` | Writes a good prompt for Claude Opus 5.5. |
| [`dris`](skills/dris/SKILL.md) | `/dris` | Writes or edits content so it's clear, simple and direct. |
| [`incident-report`](skills/incident-report/SKILL.md) | `/incident-report` | Turns a plain account of a bug or outage into a report a developer can act on. |
| [`groundwork`](skills/groundwork/SKILL.md) | `/groundwork` | Grills you through a decision tree to set up, retrofit, or refresh a lean repo documentation system (`AGENTS.md`, `CLAUDE.md`, `CHANGELOG.md`, `docs/`). |

`neon-orchestrator` uses `deepseek-prompt`, so install both.

## Install

```bash
git clone git@github.com:Haze-dev1/Skills.git haze-stack
mkdir -p ~/.claude/skills ~/.gemini/config/skills
cp -R haze-stack/skills/* ~/.claude/skills/          # Claude Code
cp -R haze-stack/skills/* ~/.gemini/config/skills/   # Antigravity
```

## Requirements

`neon-orchestrator` works best in [T3 Code](https://github.com/pingdotgg/t3code), with Antigravity and OpenCode connected and an OpenCode Go plan. Without T3 Code it runs its workers through the `opencode` CLI.

