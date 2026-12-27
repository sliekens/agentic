---
name: scenario-design
description: Diagnose the shape of a behavior or scenario-enumeration problem (conditions, input ranges, parameter combinations, states, failure modes, or stakeholder situations) and route to the right technique — decision-tables, equivalence-partitioning-bva, combinatorial-testing, state-transition-testing, fmea, or scenario-analysis. Use eagerly when the user asks "what cases should I handle?", "what could go wrong?", "am I missing any scenarios?", "how do I systematically test/model this?", or describes a multi-dimensional behavior problem where the right technique(s) are not yet obvious. Jump straight to a technique's own skill when the user names it or the problem clearly maps to just one. Do not use this skill for architectural or design-option questions; those belong to design-space-exploration. If a scenario cannot fit the current architecture without stacking complexity, stop and continue under yak-shave.
---

# Scenario Design

Activate when the shape of a behavior or scenario-enumeration problem isn't yet clear, or when a problem plausibly needs more than one systematic technique. This skill's job is to diagnose the shape, confirm the plan with the user, and hand off to the technique-specific skill(s) that do the actual work — it doesn't duplicate their procedures.

This skill enumerates behavior and scenarios for a system that already exists or is already specified. Questions about how to build something, which architecture to choose, or which design options remain unexplored belong to `design-space-exploration`.

Give the diagnosis and any combined summary in the conversation. Do not write a point-in-time analysis file under `docs/`, and do not file the analysis as a standalone issue. The technique skill owns the same session-only output rule.

- Graduate durable invariants or decisions into existing long-lived docs (`docs/reference/`, `docs/adr/`, or the owning doc bucket). Do not create a standalone point-in-time analysis file.
- Hand accidental complexity and tracked debt to `technical-debt-audit`, which files issues.

## Existing product context

For work on an existing product, look for a product, feature, or capability map in project guidance and documentation (often `docs/product-map.md`). Read the relevant sections, or reuse map context already established in this task. Use its capabilities, user journeys, and limits to frame the problem and select techniques. Pass the relevant map context to the selected skills.

Reference the map and existing feature names and reference paths where useful. Verify relevant stale or conflicting claims against current code/tests; the map is context, not a complete specification. If absent, continue from available evidence without creating one. Keep proposed behavior in the planning output; map creation or refresh is a separate task, and implemented changes can be reflected afterward.

## How this works

1. Understand the problem space
2. Diagnose the problem shape and select a technique (or combination) using the guide below
3. Explain your reasoning and proposed approach; ask the user to confirm
4. Invoke the matching skill(s) via the Skill tool to apply the technique and produce the output
5. If more than one technique was used, tie the outputs together in a short summary

When multiple techniques could apply, recommend the simplest one that covers the gap — don't stack techniques for the sake of completeness.

## Technique selection guide

The central question is: **what is the shape of the behavior to enumerate?**

| Problem shape | Technique | Skill |
|---|---|---|
| Conditional rules with discrete outcomes ("if A and B then X"), including tangled nested logic | Decision table | `decision-tables` |
| Input parameters with valid/invalid ranges (integers, strings, dates) | Equivalence partitioning + BVA | `equivalence-partitioning-bva` |
| Many independent parameters where the combination space is too large to enumerate exhaustively | Pairwise / orthogonal array / combinatorial testing | `combinatorial-testing` |
| System with states and transitions (workflows, protocols, state machines) | State transition testing | `state-transition-testing` |
| Failure modes that need severity, occurrence, and detectability scores | FMEA | `fmea` |
| Named stakeholder situations: who does what, under what conditions | Scenario analysis | `scenario-analysis` |

**Notes on overlap** — some techniques are closely related; knowing the distinctions prevents choosing redundantly:

- **Decision tables include the optional graph**: tangled AND/OR/NOT rules and stakeholder diagrams stay in `decision-tables`. That skill can draw a cause-effect graph first, then derive the table. Do not route those problems to a separate graphing skill.
- **EP + BVA always go together**: they live in one skill (`equivalence-partitioning-bva`), not two — equivalence partitioning divides the input space into classes, BVA zooms in on the class boundaries, and you rarely apply one without the other.
- **Orthogonal arrays vs. all-pairs**: Both belong to the `combinatorial-testing` skill. All-pairs (pairwise testing) is the practical subset to reach for first; orthogonal arrays when higher-strength interaction coverage is needed.
- **FMEA vs. scenario analysis**: FMEA scores failure modes (severity × occurrence × detectability) into a ranked register. Scenario analysis writes named stakeholder situations. Use FMEA when a risk register is needed; use scenario analysis when the "who" and "why" matter. Do not default either problem to a design-option survey.
- **Design questions are out of scope**: competing architectures, storage choices, and "what are all the ways we could build this" go to `design-space-exploration`. Many feature flags or config options are a combination-coverage problem for `combinatorial-testing`, not a design-space problem.

## Procedure

### 1. Read the problem

Understand what the user is working with:
- What artifact is being analyzed? (code, requirements, business rules, configuration, a specified workflow)
- What variables or dimensions are involved?
- What is the user's goal? (test cases, gap report, risk register, coverage model, stakeholder scenarios)

If the user is choosing how to build something, stop and hand off to `design-space-exploration`.

If the context is ambiguous, ask one focused question before proceeding.

### 2. Diagnose the shape

Map the problem to the technique selection guide. State which technique(s) fit and why in 2–3 sentences. If the problem has multiple distinct dimensions (e.g., input validation *and* stateful transitions), name both and explain how each will be handled — usually as separate passes with separate outputs, since forcing two different problem shapes into one technique produces a worse result than two clean, focused passes.

### 3. Explain and confirm

Present the technique selection to the user:
- Which technique(s) are being recommended and why they fit this problem shape
- What the output will look like (table, state matrix, FMEA register, named scenarios)
- Rough scope: how many rows/scenarios to expect

Ask: "Does this approach make sense, or would you like to adjust?"

Proceed after the user confirms. If the user redirects to a different technique, follow their lead — they may know constraints that aren't visible here.

### 4. Hand off

Invoke the confirmed technique's skill via the Skill tool (e.g. `decision-tables`, `state-transition-testing`). That skill owns the full application procedure — building the table/graph/matrix, flagging gaps, and giving the result in the conversation. Don't re-derive its steps here. While it runs, apply **When the architecture is the obstacle**. An obstacle ends that technique pass.

If the problem spans multiple dimensions that need different techniques, invoke each skill for its slice of the problem in turn.

### 5. Tie it together

If only one technique was used, its own summary is sufficient — no extra wrap-up needed.

If multiple techniques were used, add a short combined summary:
- How the outputs relate (e.g., "the state transition table above covers the workflow; the EP/BVA table in the same conversation covers the numeric fields on each transition")
- Total gaps found across both passes
- Suggested next steps (e.g., "5 of these have no corresponding tests — `/blind-spot-coverage` on `X` would address them")

Apply **When the architecture is the obstacle** before a gap becomes a test or a fix.

## When the architecture is the obstacle

Scenario work comes first. An architecture obstacle found there is the push into `yak-shave`.

- The current structure can hold the scenario. The gap is a missing test, an undefined case, or a local defect. Leave it as a scenario gap. A missing test goes to `blind-spot-coverage`. File an unfiled defect with `bug-report`, or fix a local defect directly on the sound architecture.
- The scenario cannot be realized without stacking complexity, or it needs a capability the architecture cannot hold. Stop extending scenarios on that architecture. Continue under `yak-shave` with the boundary and the scenarios that exposed the obstacle.

An architecture obstacle does not become more rows on the current structure.
