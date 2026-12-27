# Documentation Architecture

Standing layout, naming, reachability, graduation, and mechanical testing rules for repository documentation.

## Home boundary

Keep agent-facing rules and product documentation in two separate roots:

| Root | Owns | Must not contain |
| --- | --- | --- |
| `.agents/` | Agent-facing guidelines (validation, issue tracker, testing, code style, deployment, error investigation) and `skills/` | Product feature docs, ADRs, or end-user reference docs |
| `docs/` | Current-state product and system documentation shared by humans and agents | Agent-only loop contracts, point-in-time analysis files, or executable scripts (`.sh`, `.ps1`, `.js`, `.mjs`, `.py`, etc.) |

## Common `docs/` buckets

These buckets are common conventions, not a closed list. A repository may add a domain-appropriate bucket such as `technical_debt/` or `guides/` when needed. Keep zero loose prose files at `docs/` root. Every bucket still obeys `lower_snake_case.md`, 2-hop reachability, zero orphans, and no scripts under `docs/`.

| Bucket | Root or index (hop 1) | Leaf files (hop 2) | Owns |
| --- | --- | --- | --- |
| `domain` | `docs/domain.md` | none (single top-level doc) | Core domain concepts, entities, ubiquitous language, and bounded context. Elevated to 1 hop because architecture follows the domain. |
| `feature` | `docs/product_map.md` | `docs/features/<name>.md` | Observable user and operator product capabilities. |
| `reference` | `docs/architecture.md` | `docs/reference/<name>.md` | System architecture, subsystem contracts, protocols, and technical reference. |
| `observability` | `docs/observability.md` | `docs/observability/<name>.md` | Metrics, logs, tracing, dashboards, alerts, and telemetry pipelines. |
| `adr` | `docs/adr/index.md` | `docs/adr/<nnnn>_<name>.md` | Immutable locked architectural decisions and their rationale. |
| `runbook` (lazy) | `docs/runbooks/index.md` | `docs/runbooks/<name>.md` | Standalone operational runbooks or host inventories. Create this bucket only when a repository has standalone runbooks. |
| additional bucket | `docs/<bucket>.md` or `docs/<bucket>/index.md` | `docs/<bucket>/<name>.md` | Domain-appropriate documentation that does not fit a common bucket. Keep the hop-1 index reachable from `AGENTS.md`. |

Only top-level entry or index files (`domain.md`, `product_map.md`, `architecture.md`, `observability.md`, and any additional hop-1 index) sit directly at `docs/` root. Omit any bucket that the repository does not need yet.

## Artifact classification

Classify every documentation candidate into one of these identifiers:

- `agent_guideline` — rules or workflows consumed by coding agents -> `.agents/<name>.md`.
- `domain` — core domain model and vocabulary -> `docs/domain.md`.
- `feature` — user or operator product capability -> `docs/features/<name>.md`, linked from `docs/product_map.md`.
- `reference` — subsystem contract or technical specification -> `docs/reference/<name>.md`, linked from `docs/architecture.md`.
- `observability` — telemetry, logging, metrics, or dashboards -> `docs/observability/<name>.md`, linked from `docs/observability.md`.
- `adr` — locked architectural decision -> `docs/adr/<nnnn>_<name>.md`, linked from `docs/adr/index.md`.
- `runbook` — standalone operator procedure -> `docs/runbooks/<name>.md`, linked from `docs/runbooks/index.md`.
- `other_bucket` — domain-appropriate documentation that does not fit a common bucket -> `docs/<bucket>/<name>.md`, linked from that bucket's hop-1 index.
- `ephemeral_work` — pre-implementation analysis, FMEA, scenario set, complexity map, slice spec, or open backlog -> do not commit under `docs/`. See **Graduate and delete** below.
- `subdir_readme` — a `README.md` inside a source or package subdirectory -> keep absent, a short pointer to `docs/`, or tool/package metadata only. Move substantive documentation into `docs/` or `.agents/`.

## Graduate and delete

Pre-implementation analyses, FMEAs, design-space notes, scenario sets, implementation slice specs, and complexity maps are session-only. Keep them in the conversation. Do not commit them under `docs/`, and do not file them as standalone analysis issues.

- Graduate durable invariants and subsystem guarantees into `docs/reference/` or the owning bucket.
- Record locked architectural decisions in `docs/adr/`.
- Send accidental complexity and tracked structural debt to `technical-debt-audit`.
- Delete any leftover ephemeral file once its durable facts are graduated and its open work is tracked.

## 2-hop RAG reachability

Every documentation file under `.agents/` (outside `skills/`) and `docs/` must be reachable within 2 link hops from `AGENTS.md`, with zero unlinked orphans:

- **Hop 0:** `AGENTS.md` — lean read-only navigation map pointing to `.agents/*.md` guidelines, `docs/domain.md`, and the `docs/` bucket indexes. Do not inline doc-writing rules into `AGENTS.md`.
- **Hop 1:** `.agents/*.md` guidelines, `docs/domain.md`, and bucket indexes (`docs/product_map.md`, `docs/architecture.md`, `docs/observability.md`, `docs/adr/index.md`, `docs/runbooks/index.md`, and the hop-1 index of any additional bucket).
- **Hop 2:** Leaf docs inside each bucket (`docs/features/*.md`, `docs/reference/*.md`, `docs/observability/*.md`, `docs/adr/*.md`, `docs/runbooks/*.md`, and leaves of any additional bucket).

When a bucket grows large, group entries under headings inside its hop-1 index instead of introducing a third hop.

## Filename casing

Standardize on `lower_snake_case.md` (`^[a-z0-9_]+\.md$`) for all indexes and leaf files under `.agents/` (outside `skills/`) and `docs/`:

- Examples: `.agents/validation.md`, `.agents/issue_tracker.md`, `docs/domain.md`, `docs/product_map.md`, `docs/features/live_preview.md`, `docs/adr/0001_working_color_space.md`.
- Keep uppercase only for genuinely tool-locked filenames: `AGENTS.md`, `README.md`, and `SKILL.md`.
- Do not preserve legacy uppercase filenames such as `CONTEXT.md`, `ARCHITECTURE.md`, or `VALIDATION.md` when reorganizing, unless a concrete tool in the workspace strictly requires that exact path.

## Repo-native graph test

Enforce the structural invariants mechanically inside the repository's existing test runner with zero new toolchain dependencies (no extra Python, Node, or Bash requirement):

- **.NET (xUnit / MSTest / NUnit):** one architecture test class using `System.IO`, `System.Text.RegularExpressions` (`[GeneratedRegex]`), and relative link resolution.
- **JavaScript / TypeScript (`node:test` / Vitest / Jest):** one test file using `node:fs` and `node:path`.
- **Go (`go test`):** one `*_test.go` using `os`, `path/filepath`, and `regexp`.
- **Python (`pytest` / `unittest`):** one `test_docs_architecture.py` using `pathlib` and `re`.
- **No test suite:** record `no_test_suite` and run the five checks on demand during `docs` audits.

Every repo-native graph test must assert all five invariants and print exact failing paths on failure:

1. **Relative links resolve:** parse every local Markdown link `[label](target)` (excluding external URLs, `mailto:`, and pure `#fragment` anchors; stripping `#fragment` and query strings) in `AGENTS.md`, `.agents/*.md` (outside `skills/`), and `docs/**/*.md`, and assert the target path exists on disk.
2. **Snake-case naming:** assert every `.md` filename under `.agents/` (outside `skills/`) and `docs/` matches `^[a-z0-9_]+\.md$`, excluding `AGENTS.md`, `README.md`, and `SKILL.md`.
3. **Index-only root and bucket directories:** assert direct children of `docs/` are either allowed top-level docs (`domain.md` and hop-1 indexes such as `product_map.md`, `architecture.md`, `observability.md`, or an additional bucket index) or bucket directories. Common buckets are `features`, `reference`, `observability`, `adr`, and `runbooks`; additional domain-appropriate bucket directories such as `technical_debt` or `guides` are allowed. Assert every bucket directory contains only `.md` files (plus image assets if used) with no nested prose subtrees that create a third hop. Assert `docs/` root holds no loose prose files.
4. **2-hop BFS and zero orphans:** run breadth-first search starting at `AGENTS.md` (depth 0) following relative `.md` links across `.agents/` (outside `skills/`) and `docs/`. Assert every `.md` file in `.agents/` (outside `skills/`) and `docs/` is visited at depth `<= 2`, and assert the unvisited orphan set is empty.
5. **No scripts in `docs/`:** assert zero files under `docs/` carry executable script extensions (`.sh`, `.bash`, `.ps1`, `.psm1`, `.bat`, `.cmd`, `.js`, `.mjs`, `.cjs`, `.ts`, `.py`, `.rb`, `.pl`).
