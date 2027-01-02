# AGENTS.md & CLAUDE.md Templates

Use these as the canonical root governance files. Keep `AGENTS.md` crisp (~80 to 150 lines at setup): invariants, operating rules, bookkeeping, real commands, load-bearing paths, and concrete recipes live here. Deep schemas, exception logs, and contracts live in `docs/`.

**Strict omission rule:** Drop any optional section (`Development Environment`, `Project Structure & Architecture`, `Adding Things`, `Project Skills`, `Security Defaults`) that is not true for this repo *today*. Never leave `<placeholder>` shells or generic web-app boilerplate in a repo where it does not apply.

---

## `CLAUDE.md` (exact 7-line bridge)

```markdown
# CLAUDE.md

The full development guide for this repo lives in **AGENTS.md** (the single
source of truth, shared with Codex and other agents). It is imported below, so
**edit `AGENTS.md`, not this file.**

@AGENTS.md
```

---

## `AGENTS.md`

```markdown
# <Project Name> Development Guide

Instructions for AI coding assistants (Claude Code, Codex, and others) and
developers working on `<repo-name>`.

> This file is the **single source of truth**, read by Codex and other agents.
> Claude Code reads `CLAUDE.md`, which imports this file (`@AGENTS.md`), so
> **edit `AGENTS.md`** and both stay in sync.

**Ask before you do anything destructive** (see [Operating Rules](#operating-rules-read-first)).

## What <Project Name> Is

<1 to 2 plain paragraphs: what the system does, who uses it, and its runtime/product shape.>

<N> properties shape every design decision and are the lens for reviewing any
change:

- **<Invariant 1>.** <Concrete rule and why it matters.>
- **<Invariant 2>.** <Concrete rule and why it matters.>

> Keep deep specs, schemas, and exception histories in `docs/` (`trd.md`,
> `specs/`, `adr/`), not appended inline here.

## Operating Rules (read first)

### Ask before destructive or irreversible actions

Stop and get explicit confirmation in the current conversation before running
anything that merges, deletes, overwrites, force-moves, or is hard to undo.
Approval for one action does not carry to the next:

- **History and branch destruction:** `git push --force`, `git reset --hard`, `git rebase`, `git branch -D`, deleting tags.
- **Filesystem and state deletion:** `rm -rf`, wiping local databases, `.env` or secret files, or runtime state directories.
- **Outward-facing actions:** pushing to a remote, opening or closing issues or PRs, deploying, or sending external messages unless explicitly authorized by the current request or workflow.

Prefer non-destructive forms first (`--dry-run`, staging explicit files instead of `git add -A`).

### Never stage secrets or generated state

Stage files explicitly. Never commit `.env*`, credentials, keys, `node_modules/`, `.venv/`, build caches, or local data directories. Secrets live only in environment variables or untracked `.env` files, never in code, config, logs, or tests.

### Branching and Change Workflow

- <Real branch rule from the grill or repo, e.g. `development` is the integration branch and PR base. Promoting `development` into `main` is a human-only action.>
- <Issue/PR conventions if used; omit if none.>

## Documentation and Required Bookkeeping

Start with [`docs/README.md`](docs/README.md) for the documentation map and
placement rules. Do not add loose `.md` files to the top of `docs/` or invent
new top-level doc folders without updating `docs/README.md`.

Before the final response of every run that changes repository files (including
partial work, docs, and local-only changes):

- **`CHANGELOG.md`:** Update under `## Development` with the actual change. Amend an existing entry for the same work instead of duplicating it. Use real issue and PR links only; never invent them or imply a merge.
- **`docs/adr/`:** Add a numbered ADR (`NNNN-slug.md`) and update `docs/adr/README.md` only when a change is hard to reverse, surprising without context, and the result of a real tradeoff. Preserve existing IDs and explicitly supersede old ADRs instead of rewriting history. Skip filler ADRs.
- **`docs/tracker/`:** Maintain **one JSON file per durable feature or domain** under `docs/tracker/features/<feature>.json`, never one per PR or one-off bugfix. Small fixes attach to their parent feature's JSON or log only in `CHANGELOG.md`. Record actual status, files touched, decisions, blockers, and observed verification evidence (including failures, skips, and limits). Keep `docs/tracker/progress.json` thin (feature index, phase, environment, and active blockers only).
- **`docs/specs/` and living docs:** Update affected feature specs or core docs (`product.md`, `trd.md`, etc.) when behavior or contracts change.
- **Honesty rule:** Record incomplete work as incomplete and local-only work as local-only. Never claim a plan or unverified run is delivered or deployed.

Read-only questions, planning-only runs, and trivial typo or formatting-only edits skip tracker and ADR updates. User instructions to stop or leave files untouched take precedence.

## Development Environment

<!-- Include ONLY once real setup, run, or test commands exist. Omit on empty greenfield repos. -->

```bash
# Setup
<real setup command>

# Run locally
<real run command>

# Lint, typecheck and test
<real validation commands>
```

<!-- Include real platform gotchas or runtime env requirements here if any. -->

## Project Structure and Architecture

<!-- Include ONLY once real code directories exist. Omit on empty greenfield repos. -->

File counts shift constantly; the filesystem is canonical. Load-bearing entry
points:

```text
<repo-name>/
├── <real source dir>/            # <1-line description of main layers/modules>
├── docs/                         # Living truth, specs/, adr/, plans/, tracker/
└── <real test dir>/              # <Test layout>
```

- **Architecture and invariants:** [`docs/trd.md`](docs/trd.md).
- **Feature contracts:** [`docs/specs/`](docs/specs/).

## Adding Things

<!-- Include ONLY concrete recipes grounded in real modules and patterns. Omit on empty greenfield repos. -->

### <Concrete recipe, e.g. A new API route / CLI command / module>
1. <Real step naming actual directories or base classes.>
2. <Real step.>
3. <Real test step.>

### Configuration vs. secrets
- **Behavioral config:** `<real config file or settings module>`.
- **Secrets:** environment variables or untracked `.env` only, documented in `.env.example`.

## Project Skills

<!-- Omit this section entirely if the repo does not ship local skills. -->

| Skill | Use it when |
| --- | --- |
| `<skill-name>` | <When to load it> |

## Security Defaults

<!-- Include ONLY when the project has auth, network exposure, untrusted inputs, or sensitive data. Tailor every bullet to this project's actual threat model. -->

**Threat model:** <One concrete sentence naming actors, assets, and trust boundaries, or pointer to `docs/trd.md`.>

- <Concrete project-specific security rule.>
- <Concrete project-specific security rule.>
```
