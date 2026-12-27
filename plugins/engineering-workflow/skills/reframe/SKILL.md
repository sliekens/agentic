---
name: reframe
description: >
  Challenge the unstated premises of an existing or in-progress mechanism by
  generating the reframing questions the user did not think to ask, evaluating
  grounded structural alternatives, and recommending the highest-leverage
  simplification or confirming the current design survives. Use for `/reframe`
  or when asked "is there a much simpler way?", "what question am I not
  asking?", "are we polishing a local optimum?", or "what if we didn't need
  this layer?". Do not use for complexity mapping without replacements
  (`analyze-complexity`), greenfield design before code exists
  (`design-space-exploration`), capability/interface planning on an unsound
  boundary (`yak-shave`), converging divergent repo patterns (`realign`),
  filing debt issues (`technical-debt-audit`), or whole-codebase refactoring
  (`untangle-codebase`).
---

# Reframe

Challenge the unstated premises of a working or in-progress mechanism so you
can jump straight to a major structural simplification instead of polishing
inside a local optimum.

The agent reads the code, its callers, and sibling paths in the codebase, asks
the reframing questions itself, compares concrete alternatives against the
current design, and stops with a source-bound recommendation.

## Authority boundary

- `/reframe`, or a request to step back and challenge a current mechanism's
  framing, authorizes read-only inspection of the target code, its call sites,
  and sibling mechanisms in the repository, plus delivering the Reframing Brief.
- It authorizes no file writes, no code edits, no issue creation, and no
  commits. The scratchpad stays in the task.
- It does not implement the winning simplification. The user decides whether to
  adopt it.
- When the user chooses an alternative that replaces an unsound boundary and
  needs capability dispositions and an interface contract, hand off to
  `yak-shave` and stop.
- When the user wants only an inherent-vs-accidental complexity map with no
  replacement proposals, hand off to `analyze-complexity` and stop.
- When no implementation exists yet and the user is exploring upfront parameter
  tradeoffs, hand off to `design-space-exploration` and stop.
- When the task is electing one canonical form among several existing
  implementations of one recurring pattern across the repo, hand off to
  `realign` and stop.
- When the task is filing structural smells as backlog debt issues, hand off to
  `technical-debt-audit` and stop.
- When the task is refactoring the whole codebase in one pass, hand off to
  `untangle-codebase` and stop.

## Instruction

These rules hold on every turn of this skill.

- The write set is empty. Do not edit files, create tickets, or leave
  scaffolding behind. Give the Reframing Brief in the conversation.
- Graduate a durable decision into existing long-lived docs
  (`docs/reference/`, `docs/adr/`, or the owning doc bucket) only when the
  user asks to record it. Do not write a standalone point-in-time analysis
  file.
- Hand accidental complexity and tracked debt to `technical-debt-audit`,
  which files issues.
- Do not ask the user what question to investigate. Generate the reframing
  questions from the inspected code and answer them yourself.
- Do not propose local polish inside the current mechanism (renaming,
  reordering conditionals, shrinking a filter). Only structural alternatives
  that dissolve a layer, state machine, special case, or duplicate path qualify.
- Always include `keep-current` as a candidate so the skill can honestly decide
  that no reframing beats the current design.
- Every premise, caller constraint, sibling mechanism, and claimed deletion
  must come from inspected code, not from memory or speculation.
- Apply these reframing lenses when interrogating the target:
  1. **Inherited pattern:** Was this mechanism copied from a library sample or
     framework default whose assumptions do not hold here?
  2. **Implicit vs. explicit:** Does an implicit hook (filter, middleware,
     attribute, ambient state, convention) hide a boundary that an explicit
     call would make clearer and safer?
  3. **Duplicate path:** Does another entry point in the same codebase (e.g.,
     background job, worker, CLI, message handler) already solve this concern
     with a simpler mechanism both could share?
  4. **Layer deletion:** What happens if this wrapper, abstraction, or stage
     did not exist at all? Which invariant would actually break?
  5. **Lifecycle mismatch:** Is a mechanism guessing outcomes after the fact
     (e.g., inspecting HTTP status codes or mutable flags) instead of owning
     the call that succeeds or throws?
- Done evidence is the Reframing Brief paired with one explicit stop ending
  (`simplification-found`, `current-survives`, or `blocked`).

## Worked examples

Each example shows one property. Do not copy its names, paths, or counts into
the task.

### Layer-dissolving simplification

Property: challenging an inherited implicit hook against a sibling mechanism in
the same codebase dissolves an entire layer.

Input: An API PR adds an MVC `IAsyncActionFilter` and a marker attribute on 7
controller actions to open and commit a transactional session, inspecting
`ActionResult` status codes to decide whether to commit. Background jobs in the
same repo already use a `TransactionalSessionScopeFactory`. All 7 controller
actions already pass `User` explicitly on their commands and throw on failure.

Output (`simplification-found`):
- **Premise challenged:** HTTP endpoints need an MVC filter + attribute +
  result-status inspection separate from background jobs.
- **Reframing question:** What if the 7 actions called `Send` on the existing
  `TransactionalSessionScopeFactory` explicitly instead of opting into an MVC
  filter?
- **Selected candidate:** `shared-scope-factory-send` — deletes the filter, the
  attribute, and all `IsSuccessful()` status guessing; unifies HTTP and
  background jobs on one tested path.
- **Verify before implementing:** Confirm `IHttpContextAccessor` (`AsyncLocal`)
  flows claims headers across `CreateAsyncScope()` in an integration test.

### Current design survives

Property: when every extracted premise is load-bearing, `keep-current` wins
instead of inventing churn.

Input: A custom pipeline behavior injects an empty header on internal framework
control messages because an upstream shared package throws `KeyNotFoundException`
when that header is absent, and the upstream package cannot be modified in this
repository.

Output (`current-survives`):
- **Premise challenged:** The application must keep the upstream framework
  package and compensate locally.
- **Reframing question:** What if we dropped the upstream framework wrapper and
  configured the underlying transport directly?
- **Selected candidate:** `keep-current` — dropping the framework duplicates
  endpoint policy across three hosts and loses shared telemetry/installers to
  avoid a 20-line isolated workaround; keep the shim guarded by an integration
  test until the upstream defect is fixed.

## Scratchpad

Keep this in the task, not in a file. Start every field empty. Later steps read
their inputs from here instead of reconstructing them from prose.

| Field | Initial | Writer | Reader |
| --- | --- | --- | --- |
| `target` | empty | Step 1 (Fresh lookup) | Steps 3, 4, 5, 7 |
| `caller_facts` | empty | Step 1 (Fresh lookup) | Steps 2, 3, 4, 5, 6 |
| `premises` | empty | Step 3 (Deliberation) | Steps 4, 7 |
| `reframing_questions` | empty | Step 3 (Deliberation) | Steps 4, 7 |
| `candidates` | empty | Step 4 (Deliberation) | Steps 5, 6, 7 |
| `rubric_verdict` | empty | Step 5 (Judgment) | Steps 6, 7 |
| `recommendation` | empty | Step 6 (Selection) | Step 7 |

`target` and `caller_facts` store file paths and `file:line` identifiers for
fresh lookup on resume. On resume after a user turn, edit, or compaction,
re-read those files before relying on their conclusions. The remaining fields
are procedure facts.

## 1. Fresh lookup

**Input:** The target mechanism, diff, PR, or files named by the user (or
inferred from the active conversation).
**Output:** `target` and `caller_facts` in the scratchpad.

Read the current bytes from the repository — never rely on earlier chat
summaries:

1. The target files (or active branch diff) implementing the mechanism.
2. Every call site that invokes, configures, or opts into the target mechanism.
3. Sibling entry points or modules in the same repository that solve the same
   or adjacent concern (for example, background jobs, workers, message
   handlers, CLI commands, or another controller).

A new user turn, a file edit, or a compaction invalidates a previous read;
re-read before deciding.

Write `target` (exact paths and current revision/HEAD) and `caller_facts`
(each caller's real dependencies, error/cancellation behavior, and each sibling
mechanism found, with `file:line` identifiers).

**Failure edge:** If the target scope is ambiguous or the files cannot be read,
leave `target` empty and jump directly to Step 7 with stop ending `blocked`.

Done when `target` and `caller_facts` hold fresh, identified observations.

## 2. Source binding

**Input:** `caller_facts`.
**Output:** Verified `file:line` bindings on every material claim used in
Steps 3 through 7.

Material claims for this skill are:

- every extracted premise ("this design assumes X");
- every caller constraint ("all callers pass `User` explicitly", "no caller
  injects `DbContext` in its constructor");
- every sibling mechanism ("background jobs already call `ScopeFactory.Open`");
- every claimed deletion ("deletes files A and B and removes status-code
  branching");
- every risk or unverified runtime behavior.

Identifier format: `path/to/File.ext:line` (or `path/to/File.ext:start-end`).

Rule for unsourced claims: drop any claim about current code that has no
`file:line` citation. If a candidate depends on a runtime property that static
reading cannot prove (such as `AsyncLocal` propagation or DI scope behavior),
label it explicitly as an **unverified check** required before implementing
rather than stating it as fact. Do not run a second entailment pass.

Done when every entry in `caller_facts` carries a `file:line` identifier or is
marked as an unverified check.

## 3. Extract premises and ask reframing questions

**Input:** `target` and `caller_facts`.
**Output:** `premises` and `reframing_questions`.

Deliberate strictly from `target` and `caller_facts`. Do not introduce facts
that are not in those observations.

1. List the unstated premises the current mechanism committed to (what it
   assumed had to be true about callers, framework hooks, lifecycles,
   boundaries, or external samples), each citing `file:line`. Write them to
   `premises`.
2. Apply the five reframing lenses from **Instruction** to invert or drop each
   premise and generate 3 to 5 concrete reframing questions the user did not
   ask. Each question must point at a specific premise and, where one exists, a
   real sibling mechanism or caller fact from `caller_facts`. Write them to
   `reframing_questions`.

**Failure edge:** If fewer than 2 concrete premises can be grounded in the
inspected files, record that explicitly in `premises` and proceed — `keep-current`
will likely survive in Step 6.

Done when `premises` and `reframing_questions` are written and grounded in
`target` and `caller_facts`.

## 4. Propose structural alternatives

**Input:** `target`, `caller_facts`, `premises`, and `reframing_questions`.
**Output:** `candidates` (closed set).

Deliberate strictly from the observations in `target` and `caller_facts`.

Produce 2 to 4 concrete, structurally distinct candidate designs answering the
reframing questions, **plus** `keep-current` as the mandatory baseline. Give
each candidate a short kebab-case identifier.

For every candidate (other than `keep-current`), specify:

- **Mechanism:** the concrete shape using real types/services in the codebase.
- **Deletes:** exact classes, attributes, filters, flags, or duplicate paths
  removed.
- **Changes:** call sites and wiring that must move.
- **Preserves / Verify:** which cited invariants it preserves directly and
  which unverified runtime checks must be proven with a test before shipping.

Reject any candidate that merely polishes inside the existing mechanism without
changing its framing.

Write the closed set to `candidates`.

Done when `candidates` holds `keep-current` plus 2 to 4 structurally distinct,
source-bound alternatives.

## 5. Judge candidates

**Input:** `target`, `caller_facts`, and `candidates`.
**Output:** `rubric_verdict`.

Judge every candidate in `candidates` (including `keep-current`) without
modifying any files. Record explicitly that this is same-pass self-judgment
with no executed code oracle.

Score each candidate against this anchored rubric, citing a criterion and
`file:line` observation for every point:

| Criterion | Weak (1) | Adequate (2) | Strong (3) |
| --- | --- | --- | --- |
| **Mechanism deleted** | Only renames or reshuffles lines | Simplifies one component locally | Dissolves an entire layer, state machine, or duplicate code path |
| **Invariant & failure safety** | Introduces silent failure or weakens an invariant | Preserves current invariants | Preserves invariants and removes a class of bugs or blind spots |
| **Call-site clarity & unification** | Splits callers further or hides control flow | Clear at call site, separate paths remain | Explicit at call site and unifies callers on one tested path |
| **Migration & verification risk** | Broad churn or uncheckable runtime risk | Moderate refactor with clear test plan | Small, contained change with a single concrete check to verify |

Write the per-candidate verdicts to `rubric_verdict`.

Done when every candidate in `candidates` has a cited verdict on all four
criteria.

## 6. Select winner

**Input:** `caller_facts`, `candidates`, and `rubric_verdict`.
**Output:** `recommendation`.

Select from the closed set `candidates`. Do not invent a new option here.

Apply these criteria in order:

1. **Invariant gate:** Drop any candidate that violates a cited caller
   constraint or inherent invariant in `caller_facts`.
2. **Simplification gate:** Drop any non-baseline candidate that scores Weak (1)
   on **Mechanism deleted** (local polish or reshuffling does not qualify).
3. **Leverage:** Among remaining candidates, pick the one with the strongest
   simplification leverage — the most accidental machinery and failure surface
   dissolved relative to migration and verification risk.

**Tie-break:**

- If no alternative clearly beats `keep-current`, select `keep-current` (do not
  recommend structural churn for a marginal gain).
- If two structurally distinct alternatives both clearly beat `keep-current`
  and tie on leverage, keep both as co-winners and state the one tradeoff that
  separates them so the user can choose.

Quote the winning identifier(s) verbatim from `candidates` into
`recommendation`, along with the decisive criterion and every unverified check
required before implementing.

Done when `recommendation` quotes a valid identifier from `candidates`.

## 7. Deliver and stop

**Input:** `target`, `premises`, `reframing_questions`, `candidates`,
`rubric_verdict`, and `recommendation`.
**Output:** The Reframing Brief in the conversation and a named stop ending.

Deliver one concise **Reframing Brief** in chat with these sections (keep it
tight; omit boilerplate):

1. **Stop ending:** `simplification-found`, `current-survives`, or `blocked`.
2. **Hidden premises found:** the load-bearing or accidental assumptions baked
   into the current mechanism (`file:line`).
3. **Questions worth asking:** the 3 to 5 reframing questions generated from
   those premises.
4. **Alternatives evaluated:** each candidate ID, what it deletes, rubric
   verdict (noting self-judgment), and any unverified checks.
5. **Recommendation:** the quoted winner from `recommendation`, why it wins
   (or why `keep-current` survives), what must be verified first, and the next
   step if the user wants to act (implement directly, or hand off to
   `yak-shave` if replacing an unsound boundary requires capability
   dispositions and a formal interface).

### Stop endings

| Ending | Required evidence | Next owner |
| --- | --- | --- |
| `simplification-found` | Winner != `keep-current`, `file:line` citations for callers/siblings/deletions, rubric verdict, and explicit unverified checks | User (decides whether to implement or hand off to `yak-shave`) |
| `current-survives` | `keep-current` wins Selection, with a cited load-bearing reason for every rejected alternative | User |
| `blocked` | Exact missing target path, diff, or unreadable authority | User (supplies target scope) |

Done when the Reframing Brief is delivered with its stop ending and required
evidence, and no files were modified.
