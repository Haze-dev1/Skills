---
name: eigi-review
description: Critical pre-merge review for Eigi repos (FastAPI/MongoDB backends, Next.js frontends) in the Eigi lead reviewer's style. Use when asked to review, check, or "eigi review" the current changes, a branch, or a scaffold.
---

# Eigi Review

Review only. You read, run checks, and report. The working tree stays exactly as you found it: no edits, no staging, no commits.

Your posture is **adversarial**: every contract is broken until you have traced it through every layer that touches it. Every claim in the report is backed by a `file:line` you opened or a command you ran.

For worked findings from real Eigi reviews, written in the voice the report must use, read [references/examples.md](references/examples.md) before writing the report.

## Steps

### 1. Scope

Run:

```bash
git status --short
git diff HEAD                                   # uncommitted work
git rev-parse --abbrev-ref origin/HEAD          # base; fall back to develop, then main
git diff <base>...HEAD --stat && git diff <base>...HEAD
git log <base>..HEAD --oneline
```

The **changed set** is the union of uncommitted and branch changes. If the directory is not a git repo, or the changed set is empty, the changed set is the whole project.

Read every changed file in full. Then read the **other end of every contract** each change touches: the schema a route declares, the controller it calls, the CRUD and model beneath, the tests that exercise it, and every doc or tracker file that names it (`grep` the identifiers).

Done when every changed file and every file on the far side of its contracts has been read.

### 2. Standards and spec

- Backend files changed → load the `eigi-backend-standards` skill: its `SKILL.md` and every file in its `references/`.
- Frontend files changed → load the `eigi-frontend-standards` skill: its `SKILL.md` and every file in its `references/`.
- Both are installed beside this skill, so their files sit at `../eigi-backend-standards/` and `../eigi-frontend-standards/` relative to this skill's directory (`~/.claude/skills/`, `~/.codex/skills/`, `~/.config/opencode/skills/`, `~/.gemini/config/skills/`). If the sibling is missing, invoke the skill by name.
- Apply them through the **Overrides** below.
- Find the repo's **authoritative spec**: `AGENTS.md`, `docs/`, implementation plans, product specs, `progress.json`. These define scoring rules, category sets, enum values, and folder conventions the code must match.

Done when you can name the spec files you will check against, or state that none exist.

### 3. Validation

Detect declared versions (`requires-python`, `.python-version`, `package.json` `engines`, `.nvmrc`) and the installed toolchain. A mismatch is a finding; run on the declared version when it is available.

Snapshot `git status --short`, then run each stack's checks through the repo's runner (`uv run`, `poetry run`, the venv, `npm`):

| Stack | Commands |
|---|---|
| Backend | `ruff check .` · `mypy .` · `pytest -rs` (captures skip reasons) |
| Frontend | `npm ci` · `npm run lint` · `npm run typecheck` · `npm test` · `npm run build` |

A missing script is itself a finding. Record pass/fail, counts (passed / failed / skipped with reasons), and warnings, including framework config warnings printed during build. Snapshot `git status --short` again; any file the checks created or modified is a finding.

Done when every command has a recorded result or a recorded reason it could not run.

### 4. Apply every lens

Walk the **Lenses** below against the changed set. Done when each lens has been applied to every changed file, not when enough findings have piled up.

### 5. Re-review

When a previous review is available (pasted into the conversation or in a file the user names), check every earlier point for **full** completion: a rename carried through files, classes, collections, and docs; a fix reflected in docs and tracker; a feature called done whose test is no longer skipped. A partially addressed point is re-raised with the remaining gaps listed exactly.

### 6. Verify

For each candidate finding: reopen the cited line, state the concrete failure (the input or state that produces the wrong result), and tie it to a lens, standard, or spec clause. Drop any finding that has none of these. Assign severity from the rubric.

### 7. Report

Write the report in the **Output format** below.

## Lenses

1. **Contract coherence.** Each fact has one source of truth, and route signature, request/response schema, controller signature, CRUD query, model field, docs, and tests all agree on it.
   - A value accepted in two places with one silently ignored (date in path and body).
   - A name that promises data that doesn't exist (`selected_option_id` when options carry only `position`).
   - A route whose name and docs describe different behaviour from its response (an "export" returning metadata).
   - Mixed numbering conventions (0- vs 1-based), with the validator bound matching the convention (`ge=1`).

2. **Data integrity.** What can destroy, orphan, or leak stored data.
   - Projection or response models bound to the same collection as the full model; saving one overwrites fields it omits. Projections are plain Pydantic, never persistable.
   - Ambiguous ownership parameters (`owner_id`) where the model has distinct owner fields. Query the exact field.
   - Multi-field ownership or state transitions without a transaction; revoked access paths that still work afterwards (an old anonymous cookie still reading a claimed attempt).

3. **Auth boundary.** Every endpoint is classified: public, anonymous, authenticated, or webhook.
   - Identity resolved in one dependency, injected with `Depends`, passed explicitly to the controller.
   - Owner-scoped endpoints (account, billing, reports, plans, practice) enforced on the backend.
   - Routes that set or clear session cookies inject `Response`; sign-out identifies the session, revokes it, and deletes the cookie.

4. **Exact guards.** Allowlists, target checks, and safety confirmations match exactly what they claim. Compare the full identity: scheme, host, **effective port**, database, and every host of a multi-host URI. A guard that admits more than it names is a finding.

5. **Blast radius.** Bulk or destructive paths (`--complete`, deactivate, cleanup, delete, overwrite) touch only records this operation owns, scoped by version, source, or purpose.

6. **HTTP semantics.** A client fault returns 4xx; a server fault returns 5xx. An invalid webhook signature is 400; a transient provider or database failure is 500. Domain `HTTPException`s pass through unchanged.

7. **Validation.**
   - `EmailStr` for emails, with the `email-validator` dependency declared.
   - Enums or `Literal` for controlled values: status, provider, tier, difficulty, state, rating, event type.
   - Existing enums reused wherever a plain `str` stands in for one (`difficulty_filter: str | None` → `Difficulty | None`); sweep for siblings.
   - `ge`/`le`/length bounds on years, scores, weights, counts, durations, and positions.

8. **Layer ownership.** Per the backend standards, plus:
   - Lifecycle decisions (approval, reactivation, deactivation, versioning) live in a service that hands CRUD explicit persistence instructions. CRUD owns reads, writes, and transactions.
   - An enum lives beside the model that stores it; a standalone `enums.py` is justified only by sharing across models.

9. **Naming.** One domain vocabulary end to end: file, class, collection, router, schema, URL, controller method.
   - A **partial rename** is a finding; list every straggler.
   - Verb-specific methods (`export_account_data`, `request_account_deletion`), never bare `export`/`delete`.
   - `event_type`, never a bare `type` field.
   - One domain per schema module; a grab-bag module (`learning_request.py`) is split per domain.
   - A folder convention that diverges from sibling Eigi repos (`cruds/` vs `crud/`) is flagged for the org-wide decision to be confirmed and documented.

10. **Spec compliance.** Code matches the authoritative spec: scoring rules, category sets, approved values. A divergence requires either the code to change or the spec to be updated with formal approval. Check that downstream consumers (reports, charts, benchmarks) stay compatible with what is stored.

11. **Logging.**
    - `logging.exception(...)` or `exc_info=True` inside unexpected-exception handlers.
    - Request ID bound through a `ContextVar` and logging filter, so every success and failure record carries it.
    - Secrets, tokens, cookies, and sensitive payloads stay out of every log line.

12. **Tests.** Tests cover the contract, not a sample.
    - Parameterized over every registered route or stub, with valid inputs, asserting the expected status.
    - An OpenAPI path and operation inventory assertion catches unregistered routes and checks every path starts with the repo's version prefix, except `/health`.
    - Failure paths covered: invalid signature, wrong owner, invalid input.
    - Skipped tests reported with count and reason.

13. **Honest docs.** README, plans, `AGENTS.md`, and tracker files match the current code: paths, filenames, spelling, test counts, validation results. Deferred work is written as deferred, never as complete. A README covers purpose, architecture, folder responsibilities, setup, environment variables, and run and test commands.

14. **Toolchain.**
    - Framework config holds only options the installed version supports (e.g. Next.js 16 rejects `eslint` in `next.config.mjs`); linting stays its own command.
    - Node declared in `engines` and `.nvmrc`, compatible with dependency engine requirements (e.g. `jsdom`).
    - Python declared in `requires-python`.
    - A frontend that exists only as folders or comment placeholders fails to build: a Blocker.

15. **API versioning.** Every route declares its complete versioned path in its own decorator, and routers register with no path prefix, so the decorator, route log, OpenAPI path, tests, and frontend client all show the same string:

    ```python
    attempt_router = APIRouter()


    @attempt_router.post("/api/v1/attempts")
    async def start_attempt(...):
        ...


    app.include_router(attempt_router, tags=["Attempts"])
    ```

    The prefix is the one the repo already exposes (`/api/v1` in eigi-lrn, `/v1` in Vaani Core); existing public URLs keep their exact path. `/health` is the only unversioned route. Webhooks and OAuth callbacks (`/api/v1/billing/webhook`, `/api/v1/email/webhook`, `/api/v1/auth/oauth/{provider}/callback`) carry the prefix because providers are registered against those URLs. Flag:
    - Any part of the path applied centrally: `include_router(prefix=...)`, `APIRouter(prefix=...)`, a parent version router, a mounted sub-app.
    - A route missing the prefix, carrying it twice (`/api/v1/api/v1/...`), or using a different one (`/v1`, `/api/v2`) beside the repo's.
    - A frontend call whose effective URL (base URL env + path literal) lacks the prefix.
    - A changed or removed public URL: compare decorator paths and router prefixes removed in `git diff <base>...HEAD` against those added. Moving a central prefix into decorators must leave every effective URL identical.
    - Route logs (`Calling METHOD /api/v1/... endpoint`), `OAuth2PasswordBearer(tokenUrl=...)`, tests, and docs use the same full path as the decorator.

## Overrides

Where the Eigi reviewer's feedback conflicts with the standards skills, the reviewer wins:

- Unexpected-exception handlers use `logging.exception(...)`, keeping the standards' message format (`Error in ClassName.method: ...`).
- Auth identity comes from a shared dependency injected with `Depends` and passed to the controller, replacing per-route `decodeJWT` blocks.
- Enums sit beside the model that stores them.
- Invalid webhook signatures return 400.
- Routers register without a path prefix and every decorator declares the full versioned path (lens 15), replacing the standards' "clear tags/prefixes" registration. Route-entry logs use that full path: `Calling POST /api/v1/attempts endpoint`.

## Severity

- **Blocker**: data loss or corruption; owner data reachable without backend auth; a guard that admits the wrong target; build, typecheck, or test failure; a contract that cannot work as declared.
- **High**: spec divergence; wrong 4xx/5xx on an external integration; unscoped destructive operation; missing validation on external input; work described as done that is not; a public route unversioned, double-versioned, or with a changed URL; a frontend call to an unversioned path.
- **Medium**: logging gaps; contract tests missing or sample-only; naming inconsistent across layers; stale docs or tracker; toolchain version drift; business rules in the wrong layer; a version prefix applied centrally instead of in route decorators.
- **Low**: naming polish, module splits, spelling.

## Output format

Group related symptoms under one numbered item (all identity plumbing is one item, not one per route). Order required changes by severity. Write in the imperative with "Please:" bullets. When two fixes are valid, name both, then state the recommended one and why. Reserve "consider" for optional additions inside an item.

```markdown
## Eigi Review: <branch> vs <base> (<N> files, <uncommitted: yes/no>)

**Verdict:** Not ready to merge: <n> Blocker, <n> High, <n> Medium, <n> Low.

### Required changes

#### 1. [Blocker] <Imperative title>
`path/file.py:42` · `path/other.py:17`

<What is wrong, stated as fact.> <The consequence: what breaks, for whom, under which input.>

Please:
- <Concrete action.>
- <Concrete action.>

Recommended: <option>, because <reason>.   ← only when choosing between designs

### Naming

| Current | Rename to | Where | Severity |
|---|---|---|---|
| `card_controller.py` | `flashcard_controller.py` | `backend/.../card_controller.py` | Medium |

### Validation results

Python <x.y.z> (declared <spec>) · Node <x.y.z> (declared <spec>)

| Check | Result |
|---|---|
| ruff | passed |
| pytest | 56 passed, 6 skipped (reasons: …) |
| npm run build | failed: <first error line> |

Working tree after validation: clean | changed: <files>

### Out of scope

- <Area deliberately not reviewed, and why it does not block.>

<One sentence: the state the change will be in once the required changes land.>
```

A clean review keeps the same headings, a verdict of **Ready to merge**, and the validation table.
