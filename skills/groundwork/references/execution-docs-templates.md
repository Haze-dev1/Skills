# Execution, Contract & Memory Templates

Templates for `docs/specs/`, `docs/adr/`, `docs/plans/`, and `docs/tracker/`.

---

## `docs/specs/_template.md`

One durable file per feature (`docs/specs/<feature-slug>.md`). Describes **what** the feature does and its contracts, never step-by-step migration tasks.

```markdown
# Spec: <Feature Name>

> **Status:** draft / implemented_locally / live · **Last reconciled:** <YYYY-MM-DD>
> **Related:** [product.md](../product.md) · [trd.md](../trd.md) · [ADRs](../adr/README.md)

## Goal

<What user or system outcome this feature delivers in 2 to 3 plain sentences.>

## Requirements

- **Must:**
  - <Non-negotiable behavior>
- **Should:**
  - <Important but secondary behavior>
- **Won't (for now):**
  - <Explicit scope boundary>

## Contracts and Behavior

### API / Interface
| Method / Entry | Path / Signature | Auth / Permission | Notes |
| --- | --- | --- | --- |
| | | | |

### Data and Invariants
- <Entities touched, constraints, idempotency, state transitions>

## Edge Cases and Failure Modes

- **<Case>:** <Expected system behavior (fail closed, retry, user-visible message)>

## Acceptance Criteria

- [ ] <Observable, testable outcome>

## Implementation References

<!-- Add links once code exists and keep them accurate. -->
- `<path/to/module>`
```

---

## `docs/adr/README.md`

```markdown
# Architecture Decision Records

Numbered, durable records of significant technical tradeoffs. Only create an ADR
when a decision is **(1) hard to reverse**, **(2) surprising without context**,
and **(3) the result of a real tradeoff**.

Never rewrite or renumber old decisions. Add a new ADR that supersedes the old
one and update its status below.

| ID | Title | Status | Date | Superseded by |
| --- | --- | --- | --- | --- |
| [0000](0000-template.md) | Template | Template | — | — |
```

---

## `docs/adr/0000-template.md`

```markdown
# ADR-NNNN: <Short Imperative Decision Title>

- **Date:** <YYYY-MM-DD>
- **Status:** Proposed | Accepted | Superseded by [ADR-XXXX](XXXX-slug.md)
- **Related:** <Links to specs, plans, PRs, or code>

## Context

<What problem, constraint, or force required a choice right now?>

## Decision

<The exact choice made, stated plainly.>

## Alternatives Considered

- **<Alternative A>:** <Why rejected>
- **<Alternative B>:** <Why rejected>

## Consequences

- **Good:** <What this unlocks or simplifies>
- **Tradeoffs / Costs:** <What becomes harder, slower, or constrained>
```

---

## `docs/plans/_template.md`

Flat folder (`docs/plans/<feature-slug>.md`). Plans are point-in-time build strategies, **never** proof that code shipped.

```markdown
# Plan: <Feature or Change Name>

- **Status:** active | completed | superseded
- **Date:** <YYYY-MM-DD>
- **Spec:** [specs/<feature>.md](../specs/<feature>.md)
- **Tracker:** [tracker/features/<feature>.json](../tracker/features/<feature>.json)

## Scope

<What this plan delivers and what it explicitly leaves out.>

## Steps

1. <Concrete step with target layer or files>
2. <Concrete step>

## Data / Migration / Rollout

- <Schema changes, feature flags, env vars, or "None">

## Verification Plan

- <Exact unit, integration, API, or browser checks required before marking done>
```

---

## `docs/tracker/progress.json`

**Stay thin.** Hold only project-level phase, supported runtime environment, the feature index, and active blockers. Never paste test transcripts here.

```json
{
  "schema_version": 1,
  "project": "<project-slug>",
  "current_phase": "<e.g. initial setup / v1 build / beta>",
  "updated": "<YYYY-MM-DD>",
  "environment": {
    "runtime": "<e.g. Python 3.12 / Node 22>",
    "package_manager": "<e.g. uv / npm / pnpm>",
    "notes": ""
  },
  "features": [
    {
      "work_item": "<feature-slug>",
      "status": "planned",
      "file": "docs/tracker/features/<feature-slug>.json",
      "updated": "<YYYY-MM-DD>"
    }
  ],
  "blockers": []
}
```

Valid `status` values (use consistently across `progress.json` and feature files):
`planned` | `in_progress` | `implemented_locally` | `in_review` | `verified` | `deployed` | `blocked` | `retired`

---

## `docs/tracker/features/<feature-slug>.json`

**One sharded JSON file per durable feature or domain** (never one per PR or small bugfix). Small fixes attach to their parent feature's JSON or log only in `CHANGELOG.md`.

If no feature JSONs are seeded yet at setup, create `docs/tracker/features/.gitkeep` so Git tracks the directory.

```json
{
  "work_item": "<feature-slug>",
  "status": "planned",
  "intended_outcome": "<1 to 2 sentence concrete outcome>",
  "spec": "docs/specs/<feature-slug>.md",
  "plan": "docs/plans/<feature-slug>.md",
  "files": [],
  "decisions": [
    "<YYYY-MM-DD>: <Concrete local decision or ADR outcome>"
  ],
  "verification": [
    {
      "date": "<YYYY-MM-DD>",
      "command": "<Exact command run>",
      "result": "<Observed pass/fail counts, skips, and limits>"
    }
  ],
  "remaining_work": []
}
```
