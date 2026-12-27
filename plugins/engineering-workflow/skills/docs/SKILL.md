---
name: docs
description: >-
  Serve as the entry point for repository documentation questions, writing, plain-language style review, product capability mapping, and layout audits. Load references/ playbooks to place docs under .agents/ and docs/, enforce lower_snake_case.md naming and 2-hop AGENTS.md reachability, apply ASD-STE100 prose rules, update docs/product_map.md and docs/features/, and run repo-native doc-graph tests. Use when answering documentation questions, writing or editing docs, reviewing doc prose, creating a product map, graduating analysis notes, or reorganizing repo docs. Hand off workflow seed installation to workspace-setup, post-session compounding to compound, doc-versus-code checks to cross-check, session-only complexity analysis to analyze-complexity, and structural debt filing to technical-debt-audit. Root README.md stays a project overview; edit it only after explicit confirmation of the exact plan.
---

# Docs

Entry point for all repository documentation questions, writing, style review, product mapping, and layout audits. Route specialized non-doc jobs to owning skills, and apply modular playbooks under `references/` for everything inside documentation scope.

## Authority boundary

- Invoking `docs`, or asking any documentation question, edit, style review, product map update, or layout audit, authorizes reading workspace files and `references/*.md`, answering doc questions, reviewing doc prose, writing or updating docs and indexes under `.agents/` and `docs/`, keeping `AGENTS.md` as a lean navigation map, and running a repo-native graph test.
- Moving, renaming, or deleting existing files, graduating and deleting analysis files, installing a new test file, editing a migration source such as a package or source `README.md`, or repairing a broken link in a file outside the default write set (such as root `README.md`, `CONTRIBUTING.md`, or a source file) requires explicit user confirmation after showing the exact plan.
- It does not authorize committing, pushing, modifying product code, weakening existing tests, adding new runtimes (Python, Node, or Bash) solely to check docs, or performing a neighbor skill's job.

## Standing rules

- **Allowed write set:** `.agents/` (outside `skills/`), `docs/`, `AGENTS.md`, and the repo-native graph test file (when installing or fixing it). After explicit user confirmation of the exact plan, the write set also includes migration sources such as package or source `README.md` files, and broken-link repairs in files outside those roots such as root `README.md`, `CONTRIBUTING.md`, or source files.
- **References index:** load only the reference file(s) the task needs:
  - [Architecture](references/architecture.md) — `.agents/` versus `docs/` boundary, common `docs/` buckets, `lower_snake_case.md` naming, 2-hop `AGENTS.md` reachability, graduation rules, subdirectory `README.md` policy, and repo-native graph test specification.
  - [STE Writing](references/ste_writing.md) — ASD-STE100 plain-language rules for docs (`strict` and `STE-flavored` modes, `write`/`rewrite`/`review`, and the 2-pass checklist), with [recurring errors](references/ste_recurring_errors.md).
  - [Product Map](references/product_map.md) — discovering and substantiating current product capabilities into `docs/product_map.md` and `docs/features/*.md`, plus optional supporting views under `references/product_map/`.
- **Core invariants:**
  - `.agents/` owns agent-facing guidelines and `skills/`. `docs/` owns current-state human and agent product documentation.
  - Use `lower_snake_case.md` everywhere in `.agents/` (outside `skills/`) and `docs/`. Keep only tool-locked uppercase names: `AGENTS.md`, `README.md`, and `SKILL.md`.
  - Keep every doc under `.agents/` and `docs/` reachable within 2 hops from `AGENTS.md` with zero orphans and zero executable scripts under `docs/`.
  - Keep `AGENTS.md` as a lean navigation map. Do not copy doc-writing rules into `AGENTS.md`.
  - Keep pre-implementation analysis, FMEAs, scenarios, and complexity maps out of committed `docs/`. Graduate durable invariants into long-lived docs and locked choices into `docs/adr/`.
  - Apply STE plain-language rules to new or edited documentation prose.
- **Definition of done:**
  - For a handoff: name the owning neighbor skill and stop.
  - For an answer or review: deliver the answer or `Rule | Original | Simplified` table citing read paths and loaded references, with zero file edits.
  - For a write, product map update, or reorganization: deliverables exist in the allowed write set, the 5 graph invariants pass (`oracle_result: pass`), and modified prose passes the STE checklist.

## Guardrails

Check every proposed write, move, rename, or delete before it runs:

- **Block scripts in `docs/`:** block adding or keeping executable scripts (`.sh`, `.ps1`, `.js`, `.mjs`, `.py`, etc.) under `docs/`.
- **Block loose root prose:** block writing prose files directly at `docs/` root outside `domain.md`, `product_map.md`, `architecture.md`, and `observability.md`.
- **Block non-snake-case names:** block creating or renaming files in `.agents/` (outside `skills/`) or `docs/` that fail `^[a-z0-9_]+\.md$`, except tool-locked `AGENTS.md`, `README.md`, and `SKILL.md`.
- **Block committed ephemeral analysis:** block creating point-in-time analysis, FMEA, scenario, slice-spec, or complexity-map files under `docs/`.
- **Block out-of-scope edits:** block edits outside the allowed write set, including product code and unrelated test files, unless the user has confirmed the exact plan for a migration-source edit or a broken-link repair.
- **Block unconfirmed structural mutations:** block moving, renaming, or deleting existing files, graduating and deleting analysis files, installing a new test file, editing a migration source, or repairing a broken link outside the default write set without explicit confirmation of the exact proposal.

When a guardrail rewrites a proposed path (for example normalizing a new filename to `lower_snake_case.md`), replace the proposal before confirmation or execution. When a guardrail blocks an action, stop as `refused` and cite the exact guardrail rule. Do not retry a blocked class with varied arguments.

## State

Keep this scratchpad in the task, not in a repository file. Steps read only these declared fields.

| Field | Initial | Writes it | Reads it |
| --- | --- | --- | --- |
| `repo_root` | empty | step 1 | steps 2, 3, 4, 5 |
| `request_kind` | empty | step 2 | steps 3, 4, 5 |
| `references_loaded` | empty list | step 1, step 2 | steps 3, 4, 5 |
| `test_runner` | empty | step 1 | steps 3, 4, 5 |
| `inventory` | empty list | step 1 | steps 2, 3 |
| `classification` | empty list | step 2 | step 3 |
| `plan` | empty | step 3 | steps 3, 5 |
| `approval` | empty | step 3 | step 3 |
| `changed_paths` | empty list | step 3, step 4 | steps 4, 5 |
| `oracle_result` | empty | step 4 | steps 4, 5 |
| `stop_reason` | empty | ending step | step 5 |

`repo_root`, `test_runner`, and `changed_paths` are fresh-lookup identifiers. Re-read any target file from disk after a confirmation wait or user turn before writing bytes.

## 1. Inspect workspace and references

Input: user request and current workspace path.

Read the current workspace authorities fresh:

1. Record `repo_root` and list `AGENTS.md`, `.agents/`, `docs/`, and subdirectory `README.md` files into `inventory` (paths and file types, including any scripts under `docs/`).
2. Inspect existing test-runner markers (`.csproj` / xUnit, `package.json` / `node:test`, `go.mod`, `pytest`, etc.) and any existing doc-graph test. Record the runner and command in `test_runner`, or `none` if the repository has no test suite.
3. Read `AGENTS.md` and the existing doc indexes (`docs/product_map.md`, `docs/architecture.md`, `docs/observability.md`, `docs/adr/index.md`, `docs/runbooks/index.md`, or legacy equivalents) from disk.

Failure edge: if no readable repository exists at the target path, stop as `blocked` and report the missing workspace.

Done when `repo_root`, `inventory`, and `test_runner` are populated from current reads.

## 2. Select mode, references, and buckets

Input: user request, `inventory`, and the references index.

Classify `request_kind` from this closed set, applying the criteria in order:

1. `handoff` — the core job belongs to a specialized neighbor skill:
   - `workspace-setup`: installing or fitting `.agents/validation.md` and `.agents/issue_tracker.md`, or migrating open backlog markdown into the issue tracker.
   - `cross-check`: comparing a document against code or another artifact for drift or conformance.
   - `analyze-complexity`: running a session-only inherent-versus-accidental complexity analysis.
   - `technical-debt-audit`: identifying and filing structural code debt in the issue tracker.
   - `compound`: post-session instruction or skill compounding.
2. `answer` — the user asks a read-only documentation question (where a doc belongs, how layout or naming works, what docs cover a topic) or asks for a prose style review table without editing files.
3. `place` — the user asks to write, add, update, or rewrite one document, graduate durable invariants from a session analysis, or create or update the product map (`docs/product_map.md` and `docs/features/`).
4. `reorganize` — the user asks to audit or reorganize `.agents/` and `docs/`, migrate filenames to `lower_snake_case.md`, graduate and delete `docs/analysis/`, or install a repo-native graph test.

Tie-break: choose `handoff` when a neighbor owns the core job; choose `answer` when the user asks a question without requesting edits; choose `place` over `reorganize` for single-doc work. Record the exact chosen identifier in `request_kind`.

Select and read the matching reference file(s) fresh from disk into `references_loaded`:

- Read [references/architecture.md](references/architecture.md) for any layout, placement, naming, link, graduation, reorganization, or graph-test task.
- Read [references/ste_writing.md](references/ste_writing.md) for any doc writing, rewriting, or prose review task (and [references/ste_recurring_errors.md](references/ste_recurring_errors.md) in `strict` mode).
- Read [references/product_map.md](references/product_map.md) for creating, updating, or reconciling a product, feature, or capability map.

When `request_kind` is `place` or `reorganize`, classify each in-scope document into one bucket from `references/architecture.md` and record `{path, bucket, target_path}` in `classification`:

`agent_guideline`, `domain`, `feature`, `reference`, `observability`, `adr`, `runbook`, `other_bucket`, `ephemeral_work`, `subdir_readme`.

Quote the exact bucket identifier for every item.

Done when `request_kind`, `references_loaded`, and (for `place` or `reorganize`) `classification` are set.

## 3. Execute selected arm

Input: `request_kind`, `references_loaded`, `inventory`, `classification`, and `test_runner`.

Branch on `request_kind` (default `answer` for questions, `place` for single edits). Run only the matching arm. Arms `place` and `reorganize` set `changed_paths` before rejoining at step 4.

### 3A. `handoff`

Stop immediately without editing files. Set `stop_reason` to `handoff` and report the owning neighbor skill and boundary reason in step 5.

### 3B. `answer`

Read any specific repo files needed to answer the question fresh from disk.

- For a documentation question: answer directly, citing exact file paths and the matching rules from `references_loaded`.
- For a prose style review: output the `Rule | Original | Simplified` table from [references/ste_writing.md](references/ste_writing.md) without editing files.

Leave `changed_paths` empty, set `stop_reason` to `done`, and go to step 5.

### 3C. `place`

1. Read current bytes of the target doc (if updating), its parent index, and `AGENTS.md` fresh from disk.
2. Apply [references/architecture.md](references/architecture.md) to confirm the exact destination path, index entry, and 2-hop reachability. When mapping product capabilities, follow [references/product_map.md](references/product_map.md) and ground every capability in current code or tests.
3. Run the Guardrails on every proposed write. If the operation moves, renames, or deletes an existing file, pause and obtain explicit Confirmation with exact source paths, target paths, deletions, and link rewrites before writing; any edit to the proposal invalidates approval, and silence or decline stops as `blocked`.
4. Write or update the doc using [references/ste_writing.md](references/ste_writing.md), update the parent index, and add one navigation link in `AGENTS.md` only when creating a new top-level bucket index or `docs/domain.md`. Record every modified path in `changed_paths`.

### 3D. `reorganize`

1. **Plan:** build an inspectable migration table in `plan` covering every file in `classification`: source path, action (`keep`, `move`, `rename`, `graduate_and_delete`, `update_index`, `install_test`), target path, affected relative links, dependencies, and done test. Include the repo-native graph test file matching `test_runner` (or record `no_test_suite` when `test_runner` is `none`).
2. **Guardrail check:** verify every row in `plan` against the Guardrails. Replace any rewritten target path in `plan` before showing it; stop as `refused` on any blocked action.
3. **Confirmation gate:** show the complete `plan` table with exact source paths, target paths, deletions, graduations, link rewrites, and new test file path. Wait for explicit user approval and record it in `approval`. Any edit to `plan` invalidates prior approval. Silence or decline stops as `blocked` without mutating files.
4. **Re-read and re-plan check:** after approval, re-read affected files fresh from disk. If external edits conflict with `plan`, return to substep 1 and re-confirm the updated plan.
5. **Apply:** execute only approved rows in dependency order:
   - Graduate durable facts from `ephemeral_work` into target long-lived docs and locked choices into `docs/adr/` before deleting the ephemeral file.
   - Move and rename files to `lower_snake_case.md` in their canonical buckets.
   - Update bucket indexes and keep `AGENTS.md` as a lean hop-0 navigation map.
   - Repair all relative links across `.agents/`, `docs/`, and `AGENTS.md`, and repair confirmed broken links in files outside those roots.
   - Install the repo-native graph test specified in [references/architecture.md](references/architecture.md) using the repository's existing test runner (skip and record `no_test_suite` when `test_runner` is `none`).
   - Remove any temporary scaffolding; leave zero temp scripts or draft files behind.
   - Record all modified, created, and deleted paths in `changed_paths`.

Done when the selected arm finishes and `changed_paths` is set (or the run stops as `handoff`, `blocked`, or `refused`).

## 4. Verify invariants and prose

Input: `repo_root`, `test_runner`, `changed_paths`, and `references_loaded`.

Run verification after `place` or `reorganize`:

1. **Graph oracle:**
   - When `test_runner` is not `none` and a repo-native graph test exists, execute that test in the repository's own runtime with no network access and writes restricted to ordinary build/test output.
   - When `test_runner` is `none` (or no graph test is installed yet during a single-doc `place`), run the 5 mechanical checks from [references/architecture.md](references/architecture.md) directly against the filesystem:
     1. Every relative markdown link resolves to an existing file.
     2. Every markdown file in `.agents/` (outside `skills/`) and `docs/` matches `^[a-z0-9_]+\.md$` (excluding `AGENTS.md`, `README.md`, `SKILL.md`).
     3. `docs/` root holds only `domain.md` and hop-1 indexes, common buckets and any additional domain-appropriate bucket directories are allowed, and no loose prose files sit at `docs/` root.
     4. Breadth-first traversal from `AGENTS.md` reaches every `.agents/` (outside `skills/`) and `docs/` markdown file in at most 2 hops with zero orphans.
     5. Zero executable scripts exist under `docs/`.
   - Record the exact command or check summary, failing output lines (if any), and `oracle_result` in `{pass, fail, flake_or_infra}`.
   - Never weaken any of the 5 invariants or existing test assertions to make the oracle pass.
2. **Prose check:** when documentation prose changed, run the 2-pass manual STE checklist from [references/ste_writing.md](references/ste_writing.md) over the changed prose and fix any violations.
3. **Bounded repair loop:** when `oracle_result` is `fail`, revise only the failing links, filenames, index entries, or graph-test bugs named by the oracle output, append modified paths to `changed_paths`, and re-run step 1.
   - Progress signal: count of failing invariant violations decreases.
   - Budget: at most 2 repair passes.
   - Safe to repeat inside the allowed write set.
   - Exit on `pass`, or stop as `blocked` on no progress, budget exhaustion, or `flake_or_infra`.

Done when `oracle_result` is `pass` (set `stop_reason` to `done`) or the run stops as `blocked`.

## 5. Stop

End the run in one of four recorded endings:

| Ending | Required evidence | Next owner |
| --- | --- | --- |
| `done` | For `answer`: read paths and `references_loaded`. For `place` or `reorganize`: `changed_paths`, `oracle_result: pass` with command and 5-invariant summary, STE checklist result, and `test_runner` status (`installed`, `existing`, or `no_test_suite`). | user |
| `blocked` | Blocker (failing oracle output, unapproved plan, conflicting edits, or `flake_or_infra` error), attempts taken, and smallest decision needed. | user |
| `refused` | Exact guardrail rule that blocked the action. | user |
| `handoff` | Named neighbor skill and boundary reason. | named neighbor |

Leave changes uncommitted unless the user explicitly requested a commit.
