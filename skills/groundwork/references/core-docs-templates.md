# Core Living Docs & CHANGELOG Templates

Create optional docs (`icp.md`, `userflow.md`, `design.md`) only when earned in the grill. Fill every created doc with real decisions from the interview and recon. Cut any subsection that has nothing concrete to say, or mark explicitly deferred decisions as `TBD: <decision needed>`.

---

## `CHANGELOG.md` (repo root)

```markdown
# Changelog

All notable changes to this project are documented here. Entries under
`## Development` track unreleased work on the integration branch. Entries under
dated headings reflect shipped releases.

## Development

- Initialized project documentation structure (`AGENTS.md`, `CLAUDE.md`, `docs/`).
```

---

## `docs/README.md`

Include rows ONLY for files and folders that actually exist in this repo.

```markdown
# <Project Name> Documentation

Start with [product.md](product.md) for product scope and [trd.md](trd.md) for technical architecture. Living docs state current truth; plans and trackers record execution and verification state.

## Documentation Map

| Location | Contents |
| --- | --- |
| [product.md](product.md) | Product scope, problem, goals, non-goals, key terms, features and metrics |
| [icp.md](icp.md) | Ideal customer profile, personas, pains, positioning and anti-personas |
| [trd.md](trd.md) | Technical architecture, stack, data model, invariants and security boundaries |
| [userflow.md](userflow.md) | Roles, entry points, end-to-end journeys and recovery paths |
| [design.md](design.md) | Visual direction, tokens, components and voice/tone |
| [specs/](specs/) | Durable per-feature specifications (`<feature>.md`) |
| [adr/](adr/README.md) | Numbered architecture decision records (`NNNN-<slug>.md`) |
| [plans/](plans/) | Implementation plans for active and recent work |
| [tracker/](tracker/progress.json) | Thin project index (`progress.json`) and per-feature state (`features/*.json`) |
| [reviews/](reviews/) | Reusable review prompts (`prompts/`) and dated audit/QA reports (`reports/`) |
| [sources/](sources/) | Raw non-authoritative inputs (briefs, PDFs, exports, mockups) |

## Placement Rules

- **No loose files at the top of `docs/`.** Only the core living docs listed above live at `docs/` root.
- **Specs vs. Plans:** Put durable "what it does" contracts in `specs/<feature>.md`. Put step-by-step "how to build or migrate it" guides in `plans/<feature>.md`.
- **ADRs:** One file per decision under `adr/NNNN-<slug>.md`, indexed in `adr/README.md`. Never create a single monolithic `ADR.md`.
- **Tracker:** Keep `tracker/progress.json` as a thin index plus active blockers. Keep one file per durable feature or domain under `tracker/features/<feature>.json`, never one per PR or bugfix.
- **Truth vs. Plans:** Never treat an old plan or checklist as proof a feature shipped. Verify against `tracker/` and current code.
```

---

## `docs/product.md`

```markdown
# <Project Name> Product

> **Status:** <draft / in development / live> · **Last reconciled:** <YYYY-MM-DD>

## One-liner

<One plain sentence a stranger would understand.>

## Problem

<What concrete pain exists today and why current options fall short.>

## Solution

<How this product solves it. Focus on the core bet, not a feature dump.>

## Goals

- <Concrete v1 goal>

## Non-goals (for now)

- <Explicitly out-of-scope item so nobody accidentally builds it>

## Key Terms

<!-- Include when the project has domain concepts that could be confused or overloaded. Omit if none. -->

| Term | Canonical meaning | Do not confuse with |
| --- | --- | --- |
| `<Term>` | <Exact meaning in this product> | <Overloaded word to avoid> |

## Core Features

| Feature | Status | Spec | Audience / Access |
| --- | --- | --- | --- |
| <Feature> | planned / local / live | [spec](specs/<feature>.md) | <Who gets it> |

## Success Metrics

- <Concrete metric or signal that proves this is working>

## Open Product Decisions

- <Only genuine unresolved questions. Remove once settled.>
```

---

## `docs/icp.md` *(optional: create when product has external users or GTM)*

```markdown
# <Project Name> ICP & Positioning

> Feeds product decisions, copywriting, landing pages, and UI design. Use real customer language, never generic buzzwords.

## Ideal Customer Profile

- **Who:** <Role, stage, company or context, environment>
- **Trigger event:** <What happens right before they look for this>
- **Buyer / decision maker:** <Who pays or approves>

## Personas

### <Persona Name / Role>
- **Context and state:** <Where they are and how they feel when using this>
- **Core pain:** <Specific frustration in plain prose; do not wrap paraphrases in invented quotation marks>
- **Current workaround:** <What they hack together today>
- **Why they switch:** <The 1 to 2 concrete wins that beat their workaround>

## Positioning and Messaging Angles

- **Category / frame:** <What they immediately compare this to>
- **Core differentiator:** <What we do that the obvious alternative cannot or will not>
- **Proof points:** <Real, verifiable facts only. Mark unverified proof as TBD.>

## Who It Is NOT For

- **<Anti-persona>:** <Why we intentionally do not optimize for them>
```

---

## `docs/trd.md`

```markdown
# <Project Name> Technical Requirements Document

> **Last reconciled:** <YYYY-MM-DD> · Architectural tradeoffs ("why") live in [docs/adr/](adr/README.md).

## System Overview

<Short architecture summary: components, clients, services, and external providers. Include a small Mermaid diagram when there are 3 or more moving parts.>

## Tech Stack and Runtime Constraints

| Layer | Choice | Version / Constraint | Notes |
| --- | --- | --- | --- |
| Language | | | |
| Framework | | | |
| Storage | | | |
| Auth | | | |
| Infra / Deploy | | | |

## Design Invariants

1. **<Invariant>:** <Rule and how it is enforced (test, lint, schema constraint).>

## Data Model Overview

<Key entities, ownership boundaries, and critical uniqueness or consistency invariants.>

## API and Integration Boundaries

- **Interface conventions:** <Versioning, auth mechanism, error shape, or CLI/library contract.>
- **External integrations:** <Third-party APIs or providers, failure modes, fallback and retry rules.>

## Security and Trust Boundaries

<!-- Omit if the project has no network, auth, untrusted input, or sensitive data. -->

- **Threat model:** <Actors, sensitive assets, trust boundaries.>
- **Auth and authorization:** <Session or token strategy, server-side ownership checks.>
- **Secrets and config:** <Where secrets live vs non-secret config.>

## Non-Functional Requirements and Deployment

- **Performance / scale targets:** <Concrete numbers or `TBD: single-tenant MVP`.>
- **Environments:** <Local, staging/QA, production topology.>
- **Observability:** <Logging, error tracking, health checks.>
```

---

## `docs/userflow.md` *(optional: create when product has distinct journeys or roles)*

```markdown
# <Project Name> User Flows

> **Last reconciled:** <YYYY-MM-DD> · Describes <planned / locally implemented / live> journeys. See [product.md](product.md) and [specs/](specs/).

## Roles and Entry Points

| Role | Entry point | First screen / gate | Destination |
| --- | --- | --- | --- |
| <Visitor / User / Admin> | `/` | <Auth or onboarding gate> | <Main workspace> |

## Primary Journey: <Core Flow Name>

```mermaid
flowchart TD
    A[Entry] --> B[Key step]
    B --> C{Decision / Gate}
    C -- Yes --> D[Outcome]
    C -- No --> E[Recovery / Alternate path]
```

1. <Step 1>
2. <Step 2>
3. <Step 3>

## Gates, Permissions and Edge Recovery

- **Auth and onboarding gates:** <What stays locked until what is completed.>
- **Interruption and error recovery:** <What happens on refresh, disconnect, expired session, or failed external call.>
```

---

## `docs/design.md` *(optional: create when product has bespoke UI or brand)*

```markdown
# <Project Name> Design Direction

> Guides UI screens, components, and marketing surfaces so the product has one coherent personality.

## Visual Personality

- **Feels like:** <3 concrete adjectives plus 1 sentence on why that fits the user's state>
- **Does NOT feel like:** <Explicit anti-patterns to avoid>

## Core Tokens

- **Palette:** <Background, surface, foreground, muted, primary accent, semantic status colors, or `TBD: define in first UI pass`>
- **Typography:** <Display, UI, and mono fonts plus scale rules>
- **Spacing and radii:** <Density, container width, border-radius style>

## Layout and Component Conventions

- <Navigation structure, responsive breakpoints, empty/loading/error state rules>

## Voice and Microcopy

- <Tone rules: e.g. direct, second-person, concrete verbs instead of generic "Submit" or "Success">
```
