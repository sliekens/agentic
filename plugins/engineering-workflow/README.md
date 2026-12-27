# Engineering Workflow Plugin

This plugin provides engineering skills for backlog triage, bug reports, workspace setup, repository documentation (architecture, plain-language writing, and product mapping), flaky-build diagnosis, operator setup, session compounding, consistency auditing, conformance checking, test design, scenario analysis, complexity analysis, technical debt reviews, parallel change, yak-shave planning, and capturing an unowned practice as a skill built from a catalog of primitives.

## Skills

- **Analyze Complexity**: Separate inherent complexity (requirements and external constraints) from accidental complexity in a code path, system, workflow, or architecture, and define the invariants a simplification must preserve. Use when asked what complexity is necessary or unavoidable, for inherent vs. accidental complexity, why a subsystem cannot be simpler, or for a complexity map before refactoring. Also use before a technical-debt audit when constraints and removable complexity are mixed, and before structural changes so changes remove accidental complexity instead of stacking it (`yak-shave`, `expand-and-contract`, and other structure-changing skills read **Stacking complexity**). Do not use for competing greenfield designs (`design-space-exploration`), a pure structural-debt inventory (`technical-debt-audit`), or a whole-codebase refactor done now (`untangle-codebase`).
- **Backlog**: Front door to the workspace backlog: walk blocked issues with the user one at a time, or route a new item to the owning skill. A walk re-investigates each fork first, decides and unblocks single-option or two-way-door forks without asking, and asks the user with recommended options only for real forks or one-way doors. Each decision is recorded and `blocked` comes off; decisions leaving no work close the issue, and the rest return to normal pick order (issues that need `yak-shave` or multi-slice `expand-and-contract` are flagged for the user to run directly). Use when the user runs /backlog, asks to walk, review, or triage the backlog or blocked issues, asks what is waiting on them, or asks to add to the backlog. Route defects to `bug-report`, structural debt with no failing behavior to `technical-debt-audit`, and a missing tracker record to `workspace-setup`. Do not use to implement or fix an issue: this skill walks decisions with a person.
- **Blind Spot Coverage**: Decides whether a behavior deserves a test, and covers blind spots in one method. A qualifying behavior gets one integration test for its longest happy path and smaller unit tests for durable edge cases. A behavior stays untested when it is temporary, has no invariant or contract, or the code is due for rearchitecture. Activates on `/blind-spot-coverage` and on "what should I test here?".
- **Bug Report**: File one reported defect as an issue in the workspace issue tracker, with expected behavior, actual behavior, a repro or an explicit `none`, and evidence as identifiers rather than log or trace payloads. Use when the user reports a bug, says something is broken, or asks to file or write a bug report, and that defect is not already an issue, including a defect `backlog` routes here. Search open issues first and stop when one states the same actual behavior. Stop when the new issue exists. Do not fix the defect. When the issue-tracker record is missing, stop and use `workspace-setup`. Do not use for a structural-debt inventory with no failing behavior (`technical-debt-audit`), or to diagnose an intermittent build (`flaky-build-investigation`).
- **Capture Skill**: Capture a practice the user is introducing as one new skill built from the primitive catalog, after testing that none of the skills they name already own it. Use when the user says they have skills for some jobs but something is missing, says a practice is not captured or is not covered, says nothing captures this, or introduces a workflow that should become a skill — including "we have skills for X, Y, and Z, but I'm missing something." Read the named skills first. If one owns the practice, name it and stop. If the gap is only a missing handoff sentence, patch that boundary and stop. Otherwise select the smallest set of primitives that can do the practice, confirm that recipe, and write one skill whose steps are those primitives and whose description sends each neighboring job to its own skill. Add the return pointer on each neighbor. If the catalog has no primitive for a part of the practice, stop and name the gap. Do not use to record session friction into whatever instruction home fits (`compound`), to revise a skill the user already named, to add a primitive to the catalog, or to carry out the practice after the skill exists.
- **Compound**: End-of-session hill climb on the instruction surface. Encodes this session's friction into AGENTS.md, skills, or project docs so the next session does not pay the same tax. Do not use when the user is introducing a practice the current skills do not own (`capture-skill`).
- **Cross-Check**: Compare two representations of one subject — design and implementation, specification and analysis, reference architecture and code, API documentation and handlers, threat model and deployed controls — on a grid of subject units against comparison facets, classify every cell as agreement, refinement, divergence, or a one-sided gap, and propose a remediation for each discrepancy. Use when the user asks whether the code matches the design, whether a document still describes reality, where two artifacts have drifted apart, or wants a conformance or traceability matrix between a reference and its realization. Do not use for inconsistency among several implementations of one pattern inside a single codebase (`realign`), for single-sided current-state documentation with no reference artifact (`docs`), or for a structural-problem inventory that needs no second side (`technical-debt-audit`).
- **Design Space Exploration**: Map the dimensions along which an architectural or design decision can vary, place known options in that space, and surface the unexplored regions and implicit assumptions before a decision gets locked in. Use eagerly when the user is deciding *how* to build something and multiple valid approaches exist — sync vs. async, monolith vs. services, REST vs. GraphQL, storage tier choices, algorithm/data-structure selection — or asks "what are all the ways we could solve this", "what are we not considering", "help me think through this design tradeoff", or wants a systematic pass before committing to an architecture. This skill reasons about the space of possible systems before one is built. If the goal is instead to enumerate behavior or test scenarios for something already built or specified, use `scenario-design`.
- **Docs**: Serve as the entry point for repository documentation questions, writing, plain-language style review, product capability mapping, and layout audits. Load references/ playbooks to place docs under .agents/ and docs/, enforce lower_snake_case.md naming and 2-hop AGENTS.md reachability, apply ASD-STE100 prose rules, update docs/product_map.md and docs/features/, and run repo-native doc-graph tests. Use when answering documentation questions, writing or editing docs, reviewing doc prose, creating a product map, graduating analysis notes, or reorganizing repo docs. Hand off workflow seed installation to workspace-setup, post-session compounding to compound, doc-versus-code checks to cross-check, session-only complexity analysis to analyze-complexity, and structural debt filing to technical-debt-audit. Root README.md stays a project overview; edit it only after explicit confirmation of the exact plan.
- **Duh**: Before a choice-like turn, drop every option a recorded lock, the code, or a wait already decides. Continue when one option remains. Use on every choice-like turn where the answer might be obvious. That includes a turn that offers a choice, ranks options, or is about to end on a question. Also use when `grill-me` is about to ask, or when an issue workflow is about to treat a choice as the user's. Do not use to interview the user (`grill-me`). Do not use to implement a fix. Do not use to write a `Decision fork:` line. That line is the parent's job after this skill returns `ask`.
- **Expand and Contract**: Replace a system with Parallel Change, also called Expand and Contract. Build the new structure beside the old one, migrate existing usages, then delete the old structure. A later slice waits until production has reached its checkpoint. An additive migration must be in production before code that uses the new schema deploys. A version that has stopped using the old schema must be the running version before a destructive migration removes it. Use when `yak-shave` has confirmed the capability set and the interface, or when the user asks for parallel change or expand-and-contract and that set is already decided. Do not use to choose which capabilities to retain, retire, or introduce (`yak-shave`), to make a local fix on a sound architecture, to choose among greenfield designs (`design-space-exploration`), or to release or deploy.
- **Flaky Build Investigation**: Diagnose intermittent build, test, packaging, or CI pipeline outcomes by comparing equivalent runs and correlating logs, configuration, code, environment, ordering, and timing. Use when a build or test sometimes fails, a rerun passes, behavior depends on runner or execution order, or the user asks why the build is flaky. Default to a bounded read-only investigation. Do not use for consistently failing builds, unrelated runtime defects, or release and deployment execution. When the user wants the failure filed as an issue, stop and use `bug-report`.
- **Operator Setup**: Creates or updates a personal operator profile under `~/.agents/projects/` (index + `OPERATOR.md`) — who you are, skill calibration, and collaboration preferences for this project. Worktree-safe via main worktree path; wires only the current harness. Only invoked when the user explicitly runs `/operator-setup`.
- **Realign**: Audit a codebase for divergent solutions to one recurring problem — several error-handling styles, competing HTTP clients, three ways to assemble the same query — by searching out every instance, clustering them by approach, electing a canonical form from what already exists, and proposing a migration for the outliers. Use when the user says the code is inconsistent, notices the same job done differently in two places, asks which approach is the real one, wants a pattern settled before building on it, or invokes `/realign`. Do not use for comparing an implementation against an external reference such as a design, specification, or architecture document (`cross-check`), for cataloguing current capabilities (`docs`), for structural problems that are not about inconsistency (`technical-debt-audit`), or for untangling and refactoring the whole codebase in one pass (`untangle-codebase`).
- **Reframe**: Challenge the unstated premises of an existing or in-progress mechanism by generating the reframing questions the user did not think to ask, evaluating grounded structural alternatives, and recommending the highest-leverage simplification or confirming the current design survives. Use for `/reframe` or when asked "is there a much simpler way?", "what question am I not asking?", "are we polishing a local optimum?", or "what if we didn't need this layer?". Do not use for complexity mapping without replacements (`analyze-complexity`), greenfield design before code exists (`design-space-exploration`), capability/interface planning on an unsound boundary (`yak-shave`), converging divergent repo patterns (`realign`), filing debt issues (`technical-debt-audit`), or whole-codebase refactoring (`untangle-codebase`).
- **Scenario Design**: Diagnoses the shape of a behavior or scenario-enumeration problem and routes to the right systematic technique below — used when the shape isn't obvious yet or when a problem spans multiple dimensions (e.g. a stateful entity with range-constrained fields) that need more than one technique. Confirms the plan with the user, then hands off to the matching technique skill(s) and ties multi-technique outputs together. Jump straight to a technique skill instead when it's already clear which one fits. Design-option questions belong to `design-space-exploration`. When a scenario cannot be realized on the current architecture, stop and continue under `yak-shave`.
  - **Decision Tables**: Maps every combination of independent yes/no conditions to an outcome, flagging combinations nobody has specified — authorization rules, validation logic, discount/pricing stacking. Tangled nested logic or a stakeholder diagram can start with a cause-effect graph, then derive the same table.
  - **Equivalence Partitioning + BVA**: Partitions an input's valid/invalid ranges into classes and probes the boundaries between them, where bugs disproportionately cluster — numeric ranges, string lengths, date windows, enums.
  - **Combinatorial Testing**: Shrinks an exponential combination space (feature flags, config options) down to a minimal pairwise/orthogonal-array test matrix that still guarantees every pair of values is covered.
  - **State Transition Testing**: Models a stateful entity as states and event-triggered transitions, finding missing transitions, unreachable states, trap states, and undefined invalid-transition handling.
  - **FMEA**: Enumerates failure modes for a system or process and scores each by severity, likelihood, and detectability into a prioritized risk register (RPN = S × O × D). Use this for a scored register. Use Scenario Analysis for named stakeholder situations.
  - **Scenario Analysis**: Builds named, narrative scenarios — who does what under what conditions — to find requirements gaps and give stakeholders a shared vocabulary to validate against. Use FMEA when the output needs severity, occurrence, and detectability scores.
- **Technical Debt Audit**: Identify structural problems in a codebase and file each as a technical debt issue in the project's issue tracker, grouped under one project, milestone, or label (or, when the workspace tracks issues as committed files, as one file per issue plus an index). Use this skill when the user asks about structural problems, code smells, maintainability issues, architectural concerns, god classes, tight coupling, or "what's wrong with this code at a high level." Also use it when the user says things like "what should we clean up", "where is this hard to change", "what are the pain points", or "document our tech debt." The skill produces actionable write-ups, not vague observations. Do not use when the user wants the whole codebase untangled and refactored now rather than recorded as debt (`untangle-codebase`). A failing behavior with an expected and an actual outcome is `bug-report`.
- **Untangle Codebase**: Untangle a whole codebase in one pass, so agents working in it read less per change, break less without noticing, and debug faster. Lists every place the code gets "should these pieces change together?" wrong, redesigns from first principles, and carries the refactor through until subagents find nothing left worth fixing. Use when the user runs /untangle-codebase or asks to untangle, restructure, or thoroughly refactor the whole codebase now. Do not use to file structural problems as issues without fixing them (`technical-debt-audit`), to map inherent versus accidental complexity without changing code (`analyze-complexity`), to settle one recurring problem solved several ways (`realign`), to make a small local fix on a sound architecture, or to replace one system behind a new interface (`yak-shave`). Vendored from [caldoai/skills](https://github.com/caldoai/skills/tree/main/skills/untangle-codebase) under the MIT license; see `skills/untangle-codebase/UPSTREAM.md`.
- **Workspace Setup**: Install and fit the workspace files that engineering-workflow skills depend on — the validation runbook (`validation.md`, including PR vs. direct-push integration) and the issue-tracker record (`issue_tracker.md`) — from bundled seeds, workspace exploration, and a few easy-to-answer questions. Recommends an issue tracker from evidence (such as the git remote), records the choice, and migrates open work from committed markdown into that tracker (deleting migrated files unless repository files were chosen). Use when the user runs /workspace-setup, asks to set up or bootstrap the workflow, asks to move TODO, plan, or debt docs into the issue tracker, or when `expand-and-contract`, `bug-report`, or `backlog` finds its workspace file missing. Re-running updates an existing install instead of overwriting it. Do not use for personal collaboration preferences (`operator-setup`), or for broader repository documentation layout, naming, and graph audits (`docs`).
- **Yak Shave**: Plan a replacement before Parallel Change. Sniff out a bad system or a feature the current architecture cannot hold, inventory what that system does, decide which capabilities to retain, retire, or introduce, and design the interface for that set. Then enter `expand-and-contract`. Use when the user says yak shave or yak shaving, when a new feature does not fit the architecture, or when `scenario-design` finds a scenario the architecture cannot hold. Do not use for a local fix on a sound architecture that already fits the goal, to build, migrate, and delete once the interface is confirmed (`expand-and-contract`), or to untangle the whole codebase in one pass rather than replace one system (`untangle-codebase`).

## Change Log

### v3.0.0

- Added `docs` as the single entry point for repository documentation questions, writing, style review, product capability mapping, and layout audits, backed by modular playbooks under `references/`
- Added `docs/references/architecture.md` defining the `.agents/` versus `docs/` boundary, common `docs/` buckets (`docs/domain.md` at 1 hop, `features/`, `reference/`, `observability/`, `adr/`, lazy `runbooks/`, and other domain-appropriate buckets), `lower_snake_case.md` naming, 2-hop `AGENTS.md` reachability, graduation rules, and repo-native graph tests
- Moved `ste-writing` into `docs/references/ste_writing.md` (with `ste_recurring_errors.md`, attribution, and license), rescoped strictly to repository documentation by removing chat replies, commits, PRs, and Layer 2 reply-shape rules, and removed the standalone `ste-writing` skill and its reference in `compound`
- Moved `product-map` and its supporting view guides into `docs/references/product_map.md` and `docs/references/product_map/`, aligned paths to `lower_snake_case.md`, removed the standalone `product-map` skill, and updated existing `product-map` callers (`cross-check`, `realign`, `expand-and-contract`, `yak-shave`) and `workspace-setup` to point to `docs`
- Analysis skills name register rows, rules, scenarios, test cases, failure modes, and design points with short semantic phrases, and later prose refers to those names
- Scenario Design routes only behavior-enumeration techniques, and design-option questions go to Design Space Exploration
- Cause-effect graphing is an optional first step in Decision Tables; the standalone `cause-effect-graphing` skill is removed
- FMEA stays the scored failure-mode register, and Scenario Analysis stays the named stakeholder-situation skill
- The plugin validator rejects opaque numbered or lettered identifiers and `| ID |` or `| # |` table headers in authored skill templates
- Removed the unused `hole` skill
- Analysis skills keep their output in the conversation, graduate durable invariants or decisions into long-lived docs, and hand accidental complexity and tracked debt to Technical Debt Audit
- Product Map records current-state product capabilities and does not store working-tree verification snapshots
- Workspace setup, yak-shave, cross-check, and technical-debt-audit use `lower_snake_case.md` paths, and yak-shave and cross-check no longer write ephemeral files under `docs/`

### v2.19.0

- Removed the `fix-loop` skill
- Removed `fix-loop` handoffs and references from `analyze-complexity`, `backlog`, `blind-spot-coverage`, `bug-report`, `duh`, `expand-and-contract`, `scenario-design`, `untangle-codebase`, `workspace-setup`, and `yak-shave`

### v2.18.1

- Yak Shave and planning skills cite descriptive feature reference paths, such as `features/create-note.md`

### v2.18.0

- Added Reframe: challenge the unstated premises of an existing or in-progress mechanism, generate the reframing questions the user did not ask, evaluate grounded structural alternatives against `keep-current`, and deliver a source-bound Reframing Brief

### v2.17.0

- Removed the `work-once` skill, the `work-result.md` return protocol, and the `ISSUE_TRACKER.md` `Cursor` (`next_skill`) mechanism
- `fix-loop` now handles single-issue and scheduled runs directly using normal tracker state (open, blocked, open pull request, awaiting release), and marks issues blocked with a comment when they need `yak-shave` or `expand-and-contract` instead of chaining them from the loop
- Removed tick-mode and cursor rules from `yak-shave`, `expand-and-contract`, `bug-report`, `backlog`, `capture-skill`, `duh`, and `workspace-setup`

### v2.16.2

- Shortened the `analyze-complexity`, `backlog`, `capture-skill`, `fix-loop`, `scenario-design`, and `workspace-setup` skill descriptions to stay within the 1024-character limit

### v2.16.1

- Backlog's skill description is a folded YAML scalar, so the colon after `work-once` is text and the skill file parses

### v2.16.0

- Added Duh. On a choice-like turn where the answer might be obvious, it drops every option a recorded lock, the code, or a wait already decides, and continues when one option remains
- Fix Loop loads Duh before a choice in Decide, and takes the survivor when Duh returns proceed

### v2.15.2

- Product Map defaults to a short overview and feature sections grouped by area, with behavior before limits and links to detailed product descriptions. Compact tables and supporting views remain available when they help readers.
- Product Map keeps the scope note short and includes configuration assumptions only when they affect the mapped capabilities.
- Product Map uses progressive disclosure: high-level feature summaries link to detailed references in separate files, independently of neighboring features.
- Product Map uses stable descriptive reference paths instead of numbered feature IDs, preserving existing references during updates.
- Detailed feature references describe product behavior, usage, and limitations. Code and tests support research, while generated product documentation omits supporting-evidence links to them.
- Product Map resolves research gaps through targeted follow-up. A concrete blocker leaves the affected scope incomplete rather than treating unknown labels as completed documentation.
- Product Map sets presentation defaults for product, area, and feature levels. Optional visuals explain behavior or answer reader questions rather than repeat the document hierarchy.

### v2.15.1

- Backlog closes an issue during the walk when its decision leaves no work, and returns every other unblocked issue to the tracker's pick order instead of writing a `fix-loop` cursor that jumps it ahead of unfixed issues

### v2.15.0

- Added Backlog: one front door that walks blocked issues with the user, deciding each fork that has one good option or is a two-way door without asking, and asking only about real forks, one-way doors, and approval rules, several questions per turn. A tooling problem becomes open work instead of a block. It also adds new backlog items through Bug Report, Technical Debt Audit, or one new issue
- Fix Loop investigates a fork before it blocks. It takes the one good option or a two-way door itself, and for a one-way door it ships the expand part of Expand and Contract and blocks only on the contract step

### v2.14.0

- Capture Skill builds a new skill as a recipe of primitives from a catalog in the skill. It confirms the primitives, the stop evidence, and the primitives it left out, then writes one step per primitive
- A practice the catalog cannot express stops the capture. The catalog is not extended in that same run
- Added Bug Report: file one defect as an issue with expected behavior, actual behavior, a repro or `none`, and evidence as identifiers. The skill stops when the issue exists. Fix Loop does the fix
- Fix Loop, Workspace Setup, Technical Debt Audit, and Flaky Build Investigation send an unfiled defect to Bug Report
- Added Work Once. One wake runs one skill for one issue, writes the returned next skill on that issue, and exits. The next wake reads the issue
- Fix Loop in a wake does one issue and returns. A direct Fix Loop still continues through the backlog
- Yak Shave and Expand and Contract return the next skill when Work Once is the caller, and do not enter it in that run
- The issue-tracker record stores that cursor as a label or a body line, plus a comment

### v2.13.0

- Added Untangle Codebase, vendored with attribution from caldoai/skills (MIT): refactor a whole codebase in one pass so pieces that change together sit together, until nothing worth fixing is left
- Technical Debt Audit, Analyze Complexity, Realign, Fix Loop, and Yak Shave hand a whole-codebase refactor done now to Untangle Codebase

### v2.12.0

- Added Hole: teach one step at a time down a rabbit hole. The person steers with `clear`, `unclear`, `down`, `up`, `skip`, `lost`, `fork`, `back`, `map`, and `go`. A side path leaves the next step on the main path waiting, and `back` returns to it
- `map` lists every step on its own line, open or cleared, and the deeper lines still open, then stops. `go N` teaches that one step
- A lesson starts from a teaching request, `/hole`, or `hole`. Bare signal words apply only while that lesson is active, so an ordinary `go` does not start one. A teaching reply offers at most two signals; one level down with a waiting step, those two are `up` and `clear`

### v2.11.0

- Added Capture Skill: when the user introduces a practice and names the skills around it, test whether one of them already owns it, and either name that owner or write one skill with a boundary against each neighbor
- Compound keeps end-of-session friction, and hands a practice the user is introducing to Capture Skill

### v2.10.0

- Added Yak Shave: inventory the current system, confirm which capabilities to retain, retire, or introduce, design the interface, then enter Expand and Contract. Scenario design starts that path when a scenario cannot be realized on the current architecture
- Added Expand and Contract: build the new structure beside the old one, migrate usages, then delete the old structure. A later slice waits for a production checkpoint. An additive schema migration must be in production before code uses the new schema, and a destructive migration waits until production runs a version that no longer uses the old schema
- Fix Loop hardens a sound architecture. A simple bug gets the smallest change, and a larger change is in scope when it removes local accidental complexity. An unsound architecture, or a goal the structure cannot hold, goes to Yak Shave
- Analyze Complexity defines stacking complexity, and skills that change structure read that section before they edit
- Blind Spot Coverage tests a durable invariant only: one integration test for the longest happy path, and smaller unit tests for edges and blind spots

### v2.9.0

- Skills that produced a committed markdown file by default now publish to the project's issue tracker: the eight scenario-design techniques (decision tables, equivalence partitioning, combinatorial testing, state transitions, FMEA, design space, scenario analysis, cause-effect graphing) file one issue per analysis, and Cross-Check files its report as one issue plus one issue per approved remediation
- Technical Debt Audit files one issue per finding under a single project, milestone, or label instead of writing a per-item file and an index, so the group is the index and shows open and closed counts
- A workspace that tracks issues as committed files keeps the file-based output for all of these skills
- Workspace Setup now installs an issue-tracker record (ISSUE_TRACKER.md), asking where to track issues and recommending a tracker from the evidence, such as the host of the `origin` remote and an installed, logged-in forge CLI, and records the choice with the operations and grouping skills need
- Workspace Setup migrates open work from committed markdown (backlogs, plans, debt indexes, open questions, unchecked task lists) into the tracker after the user approves a plan, deletes the migrated files and sections, and repairs links; it skips migration when the user chose repository files
- Fix Loop reads the issue-tracker record, runs Workspace Setup when it is missing, and files structural debt into the debt group

### v2.8.0

- Added Fix Loop for working an issue backlog one issue at a time: confirm, decide, fix, validate, integrate, and file every out-of-scope problem as a new issue, repeating until only blocked issues remain or a release is needed
- Fix Loop derives validation from a repository runbook keyed by kind of change, reviews each validation for missed defects, false results, and cheaper checks, and records what it learns as reusable runbook entries rather than a per-change diary
- Fix Loop lands each fix by direct push or pull request as the runbook's Integration section records, and tracks fixes whose pull requests wait on a merge separately from fixes that wait on a release
- Added Workspace Setup, which installs the workspace files the plugin's skills depend on from bundled seeds (starting with the validation runbook Fix Loop reads, including the integration mode it detects from instructions, branch protection, and history) and fits each copy to the workspace from existing context, exploration, and questions held to a standing rule: only questions that are easy to answer, preferring questions that are hard to ask

### v2.7.1

- Compound now carries its agent-writing guidance inline instead of deferring to skills that live outside this repository, so the procedure works wherever the plugin is installed
- Compound follows junctions to the source of truth and skips plugin cache and marketplace copies, so a delta lands on the real file rather than a copy that is regenerated later
- Compound treats `/compound` as authorizing the whole climb, and naming a skill as authorizing edits to that skill, resolving a body that claimed narrower authority than the command granted

### v2.7.0

- Added STE Writing, moved here from the now-deprecated technical-writing plugin along with its upstream MIT license and pinned source attribution, so the skills that reference it no longer depend on a separately installed package
- STE Writing now tracks upstream 2.0.3, which rewrites the skill as a standing style rule and adds a second layer governing the shape of a reply, and bundles the recurring-errors reference it cites
- STE Writing vendors the instructions only — the upstream Python linter, Node wrapper, and Claude Code hooks stay out, so the manual checklist is now the verification step and the skill needs no runtime beyond the agent

### v2.6.0

- Added Cross-Check for comparing two representations of one subject — design against implementation, specification against analysis, reference architecture against code — on a units-by-facets grid, with a correspondence step that matches elements by behavior before comparing, a refinement-versus-divergence distinction that keeps normal abstraction gaps out of the findings, a per-discrepancy direction-of-truth judgment, and a remediation for every discrepancy
- Realign now searches on behavior rather than names, separates deliberate variation from drift and records accepted exceptions so later passes stop re-reporting them, weighs an elected canonical on failure behavior and call-site clarity ahead of prevalence, reports migration risk and search coverage, and takes an optional rather than mandatory hint
- Realign's discovery metadata now states what it produces and routes explicitly to Cross-Check when an external reference exists, resolving a description that could not compete for invocation and a body that contradicted it by claiming slash-command-only activation

### v2.5.0

- Added Product Map to document implemented capabilities and maintain product maps, with five formats and explicitly connected visual charts.
- Planning and scenario skills now consult existing product maps, reference feature IDs, and keep proposed changes separate from current capabilities.

### v2.4.0

- Added Flaky Build Investigation for bounded, evidence-led diagnosis of intermittent local and CI build failures

### v2.3.0

- Added Compound for end-of-session hill climbing on the instruction surface (AGENTS.md, skills, project docs)

### v2.2.0

- Operator Setup now stores profiles under `~/.agents/projects/` with a path index (main worktree as canonical root), skill calibration menus instead of proficiency scores, minimal mid-session patches, and harness-only self-wiring — no workspace `OPERATOR.md` or repo `AGENTS.md` injection
- Operator Setup migrates and removes legacy workspace `.agents/OPERATOR.md` and the old repo `AGENTS.md`/`CLAUDE.md` operator-load blurb after a successful home-profile write

### v2.1.0

- Added Analyze Complexity for separating required invariants from removable implementation complexity before refactoring or technical-debt analysis

### v2.0.0

- Removed the Distiller, Technical Analyst, Implementer, and Technical Writer agents, making the plugin skills-only
- Removed the Orient skill and updated plugin discovery metadata to reflect the remaining engineering skills

### v1.9.0

- Split Scenario Design's eight specification-based techniques into standalone skills (Decision Tables, Equivalence Partitioning + BVA, Combinatorial Testing, State Transition Testing, FMEA, Design Space Exploration, Scenario Analysis, Cause-Effect Graphing) so a technique can be jumped to directly instead of always routing through Scenario Design
- Scenario Design is now a lean pivot: it diagnoses problem shape and hands off to the matching technique skill(s), rather than embedding every technique's procedure itself
- Decision Tables now gives each rule column a short descriptive name and a one-line plain-English summary, not just a numbered Y/N grid
- Scenario Analysis now explicitly considers adversarial/misuse actors, not just legitimate ones

### v1.8.0

- Technical Debt Audit now links the index from the repo's `AGENTS.md` (or `CLAUDE.md`) after writing it, so any agent working in the repo later — not just this skill — knows to check it before changing code in a covered area

### v1.7.3

- Extended the Technical Debt Audit issue catalog with a new archetype: non-local coupling (code whose correctness cannot be assessed locally because effects, preconditions, or decisions are scattered across files or layers)

### v1.7.2

- Extended the Technical Debt Audit issue catalog with a new archetype: silent error suppression (an error is caught and discarded, causing a misleading loud failure downstream that points away from the real source)

### v1.7.1

- Expanded the Technical Debt Audit issue catalog with two archetypes: misplaced responsibility / leaky layer (a generic component bakes in narrower domain policy) and contract divergence / hidden behaviour (an implementation does more or less than its signature and docs promise)
- Added a short remediation hint to each archetype in the catalog ("usually points to ...") as a starting direction to confirm during solution design

### v1.7.0

- Added the Operator Setup skill for creating or updating `.agents/OPERATOR.md` to capture operator profile, skill levels, and collaboration preferences

### v1.6.0

- Added the Technical Debt Audit skill for identifying structural problems in a codebase and documenting them as actionable technical debt write-ups

### v1.5.0

- Added the Blind Spot Coverage skill for identifying uncovered edge cases, error paths, and unusual inputs in a specific method
- Added the Scenario Design skill for systematic scenario enumeration and gap detection using specification-based techniques

### v1.4.0

- Refactored workflow to use linear flow with bounded subagent delegation instead of circular handoffs
- Removed circular handoffs between Implementer ↔ Technical Analyst and Technical Writer ↔ Implementer/Technical Analyst
- Technical Analyst and Implementer now delegate documentation tasks to Technical Writer as subagents
- Technical Writer no longer has handoffs back to other agents
- Added the Blind Spot Coverage skill for identifying pragmatic test coverage gaps in specific methods

### v1.3.0

- Added the Orient skill for targeted mental-model gap-filling

### v1.2.0

- Added the Technical Writer agent and documentation-aware workflow loops
- Documented contributor-facing documentation responsibilities and handoff boundaries

### v1.1.1

- (Hopefully) fix agent handoffs, tighten responsibilities and boundaries

### v1.1.0

- Added the Realign skill

### v1.0.1

- Renamed agents

### v1.0.0

- Initial version with Distiller, Technical Analyst, and Implementer agents
