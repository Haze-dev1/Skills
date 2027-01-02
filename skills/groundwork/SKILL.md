---
name: groundwork
description: Interviews the user relentlessly using a decision-tree grill to set up, retrofit, or refresh a lean, disciplined repository documentation system (AGENTS.md, CLAUDE.md, CHANGELOG.md, and docs/ covering product, ICP, TRD, userflows, design, specs, per-file ADRs, plans, and sharded feature trackers). Use when running /groundwork, starting a new project's docs, scaffolding or reorganizing a repo's docs/ folder, writing AGENTS.md/CLAUDE.md with bookkeeping rules, or refreshing and auditing existing repo documentation. Do not use for creating Obsidian vault project folders (use new-project).
---

# /groundwork

Set up, retrofit, or refresh a repository's documentation system by **grilling the user first** so every file is lean, accurate, and earned.

Four rules hold on every run:

1. **Interview before writing.** Never dump empty templates full of `TODO`s. The grill decides both what goes inside the docs and which optional docs deserve to exist.
2. **Facts are your job; decisions are the user's.** Inspect the repo silently before asking anything. Never ask for facts already on disk.
3. **Separate living truth from execution.** `product.md`, `icp.md`, `trd.md`, `userflow.md`, `design.md`, and `specs/` state what is true now. `plans/`, `tracker/`, and `reviews/` track active work and verification evidence. Never treat a plan as shipped code.
4. **Enforce anti-sprawl boundaries.** Only core living docs (`README.md`, `product.md`, `trd.md`, plus earned `icp.md`, `userflow.md`, `design.md`) sit at the top of `docs/`. Everything else lives in a typed folder (`specs/`, `adr/`, `plans/`, `tracker/`, plus earned `reviews/`, `sources/`). No `plans/archive/`, no duplicate folders (`tracker/` vs `trackers/`), no single mega-`ADR.md`, and no test-log dumps in `progress.json`.

---

## Step 1: Silent Recon

Before asking a single question, inspect the repository quietly:

- Check root files: `AGENTS.md`, `CLAUDE.md`, `CHANGELOG.md`, `README.md`, `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `Dockerfile`, `.github/`, `.claude/skills/`, `.codex/skills/`.
- Inspect any existing `docs/` tree and note loose files, overlapping folders, giant single files, or stale plans.
- Check if a matching project folder exists in `~/vault/Projects/` for read-only context. Never write to the vault unless the user explicitly asks via `/dump` or `/new-project`.
- Detect the mode automatically:
  - **Greenfield:** new or empty repo, or no `docs/` yet.
  - **Retrofit / Audit:** existing codebase with missing, messy, or sprawling docs.
  - **Refresh / Expand:** repo already uses this layout, and now has new code, drifted docs, or newly earned optional docs (for example, adding `icp.md`, `design.md`, or real `AGENTS.md` commands and recipes after v1 code lands).

In **Retrofit** or **Refresh** mode, also:
- Read the actual code as ground truth, not old plans or stale docs. List any doc-vs-code contradictions you find.
- Grep code, tests, scripts, CI workflows, and local skills for references to existing doc paths (such as `docs/ADR.md` or `docs/tracker/progress.json`) before proposing any rename or move.

---

## Step 2: Decision-Tree Grill

Interview the user until you reach a shared understanding of intent. Map the setup as a **decision tree**: every settled decision pushes the frontier outward to unblock dependent questions and prunes branches (and files) the project does not need.

Work in **rounds**:
- Ask the current **frontier** (questions whose prerequisites are already settled) in one batch, **up to 7 questions per round**.
- Run **as many rounds as it takes** to get the intent right. Do not rush past unresolved branches.
- Number every question and give a concrete recommended answer (`➡️`). Wait for the user's reply before the next round.

Format every round like this:

```markdown
❓ **Q1** - **<short title>**: <concise question body, with concrete options when useful>

➡️ <your recommended answer>

---

❓ **Q2** - **<short title>**: <concise question body>

➡️ <your recommended answer>
```

Grill rules:
- **Never ask downstream questions early.** If Q5 depends on Q2, wait for the next round.
- **Never ask for facts you can look up.** Dispatch a search or read the repo instead.
- **Skip premature Day-0 questions.** On an empty greenfield repo with no code yet, do not grill for "Adding Things" recipes or existing test commands. Leave those out of `AGENTS.md` until code exists, then fill them in a Refresh run.
- **Sharpen overloaded terms.** Before drafting each round, scan the user's previous reply for fuzzy or overlapping synonyms (like "account" vs "user" vs "member", or "note" vs "page" vs "card") and include a question to lock one canonical term. Record settled definitions in the **Key Terms** table inside `docs/product.md`.
- **Respect TBDs and escape hatches.** If the user says "don't know yet", "decide later", or "TBD" on a branch, accept it, note `TBD: <decision needed>`, and move on instead of re-asking. If the user explicitly says "that's enough, generate from what we have", stop grilling and go to Step 3.

### Decision Tree Branches & Pruning Rules

Walk only the branches that apply to the detected mode (skip anything already settled by code or prior answers):

1. **Shape, Audience & Pruning (Round 1)**
   - One-liner: what is this and what concrete problem does it solve?
   - Audience: external customers/end-users, internal team, or developer tool/CLI/library?
   - Core bet, explicit non-goals, and MVP/v1 boundary.
   - **Auto-pruning rules:**
     - External users, marketing, or GTM needs -> earn `docs/icp.md`. Otherwise prune.
     - Distinct user roles, multi-step journeys, or screens -> earn `docs/userflow.md`. Otherwise prune.
     - Bespoke product UI or brand surface -> earn `docs/design.md`. Otherwise prune.
     - Formal QA, security, or browser review passes -> earn `docs/reviews/` (`prompts/`, `reports/`). Otherwise prune (add later when needed).
     - Raw client briefs, PDFs, or external exports -> earn `docs/sources/`. Otherwise prune.

2. **ICP, Journeys & Design *(only branches earned above)***
   - `icp.md`: exact ideal customer, painful current workaround, why they switch, positioning angle, and who it is NOT for.
   - `userflow.md`: roles, entry points, onboarding/auth gates, core flows, and error/exit recovery.
   - `design.md`: visual personality, tokens/type/color constraints, layout patterns, and voice/microcopy tone.

3. **Technical Architecture, Invariants & Operations (feeds `trd.md`, `AGENTS.md`, `adr/`)**
   - Stack, runtime versions, storage/data model, external integrations, deploy target.
   - **2 to 4 Design Invariants:** the non-negotiable properties that shape every change and serve as the review lens in `AGENTS.md`.
   - Security threat model (1 concrete sentence) and real project defaults. Skip security boilerplate if the project has no network, auth, or sensitive data.
   - Branching and release rules (for example, `development` integration branch and human-only `main` merge). Only ask for dev/test commands or "Adding Things" recipes if code or tooling already exists.

4. **Initial v1 Features (feeds `specs/` and `tracker/progress.json`)**
   - The first 2 to 5 concrete v1 features or domains.
   - Which features should get an initial `docs/specs/<feature>.md` now (Must / Should / Won't, contracts, edge cases, acceptance criteria) vs stay queued in `docs/tracker/progress.json`.

5. **Retrofit or Refresh Cleanup *(Retrofit / Refresh modes only)***
   - Present sprawl, doc-vs-code contradictions, and any path references found in code/CI/skills.
   - Confirm what to consolidate, what to keep with pointers so nothing breaks, what to update from real code, and whether any newly earned optional docs should be added now. Never delete or overwrite existing files without explicit confirmation.

---

## Step 3: Shared-Understanding Checkpoint (Manifest Gate)

When the frontier is empty (or the user stops the grill), **do not write files yet**. Present a concise **Doc Manifest**:

1. **Files to create or update:** exact tree, noting which optional docs were pruned and why.
2. **Content summary:** 1 to 2 lines per living doc confirming the real decisions going into it, plus any `TBD` items.
3. **Initial ADRs (if any):** propose an ADR **only** when all three are true:
   - **Hard to reverse:** meaningful cost to change later.
   - **Surprising without context:** a future reader will ask "why did they do it this way?"
   - **Real tradeoff:** genuine alternatives were weighed and rejected for specific reasons.
   - If any of the three is missing, skip the ADR.
4. **Retrofit/Refresh impact *(if applicable)*:** any path moves and confirmation that code/CI/skill references were checked.

Wait for explicit user confirmation before writing anything to disk.

---

## Step 4: Lean Generation

Read the exact templates before writing:
- [references/agents-template.md](references/agents-template.md): `AGENTS.md` (single source of truth + Required Bookkeeping gate) and `CLAUDE.md` (`@AGENTS.md` bridge).
- [references/core-docs-templates.md](references/core-docs-templates.md): `CHANGELOG.md`, `docs/README.md`, `product.md`, `icp.md`, `trd.md`, `userflow.md`, `design.md`.
- [references/execution-docs-templates.md](references/execution-docs-templates.md): `specs/_template.md`, `adr/README.md`, `adr/0000-template.md`, `plans/_template.md`, `tracker/progress.json`, `tracker/features/<feature>.json`.

### Always-created structure

```text
<project-root>/
├── AGENTS.md                       # Single source of truth (invariants, rules, bookkeeping, real repo details)
├── CLAUDE.md                       # 7-line bridge importing @AGENTS.md
├── CHANGELOG.md                    # Keep-a-Changelog (## Development + dated releases)
└── docs/
    ├── README.md                   # Map + strict placement rules
    ├── product.md                  # Scope, goals, non-goals, key terms, features, metrics
    ├── trd.md                      # Living architecture, stack, data model, invariants, security
    ├── specs/
    │   └── _template.md            # + initial <feature>.md files if confirmed
    ├── adr/
    │   ├── README.md               # Index table of numbered ADRs
    │   └── 0000-template.md        # + 0001-<slug>.md only if 3-part ADR bar met
    ├── plans/
    │   └── _template.md            # Flat plans folder (no archive/ subfolder)
    └── tracker/
        ├── progress.json           # Thin index ONLY (phase, env, features[], blockers[])
        └── features/               # Sharded per-feature JSONs (or .gitkeep if empty)
```

### Optional files & folders (create ONLY when earned in Step 2)

- `docs/icp.md`: ICP, personas, workarounds, positioning, anti-personas.
- `docs/userflow.md`: roles, entry points, journeys (with Mermaid), gates, error recovery.
- `docs/design.md`: visual personality, tokens, typography, components, voice/tone.
- `docs/reviews/prompts/` and `docs/reviews/reports/`: reusable review prompts and dated reports (`YYYY-MM-DD-<topic>.md`).
- `docs/sources/`: raw non-authoritative external inputs (PDFs, client briefs, mocks).

### Writing discipline

- **Zero invented content or generic boilerplate.** Write only facts observed in the repo and decisions confirmed in the grill. Never invent persona quotes, customer stats, or copy generic web-app security bullets into a CLI or local tool. If a sentence could appear unchanged in any other project's docs, cut it.
- **Omit sections that are not true yet.** On a greenfield repo with no code, omit empty `Project Structure`, `Adding Things`, `Project Skills`, and placeholder command blocks from `AGENTS.md`. Add them in a later Refresh pass once code exists.
- **Mark deferred items cleanly.** Use `TBD: <what needs deciding>` for unsettled choices rather than vague prose.
- **Track empty directories in Git.** Put a `.gitkeep` file in every created directory that starts with no files (`docs/tracker/features/`, `docs/reviews/prompts/`, `docs/reviews/reports/`, `docs/sources/`).
- **Keep `AGENTS.md` crisp (~80 to 150 lines).** Push deep schemas, exception histories, and feature contracts into `docs/trd.md`, `docs/specs/`, and `docs/adr/`.
- **Keep `docs/tracker/` disciplined.** `progress.json` stays a thin index. Create **one JSON file per durable feature or domain, never per PR or one-off bugfix**. Small fixes log in their parent feature's JSON or only in `CHANGELOG.md`.
- **Retrofit & Refresh safety.** Merge into existing `AGENTS.md`, `CHANGELOG.md`, and docs. Preserve real history and never silently clobber existing project rules.

---

## Step 5: Verification & Handoff

Before finishing:

1. Verify every relative link in `AGENTS.md`, `CLAUDE.md`, `docs/README.md`, and `docs/adr/README.md` points to an existing file or directory.
2. Validate `docs/tracker/progress.json` and every JSON under `docs/tracker/features/` parses cleanly.
3. Confirm `docs/README.md` lists only files and folders that actually exist in this repo.
4. Confirm every empty created directory contains `.gitkeep`, and count created files directly from disk rather than estimating.

End with a concise summary listing:
- Files created or updated.
- Optional docs intentionally pruned (and how to add them later via `/groundwork` Refresh).
- Any `TBD` items left for future decisions.
