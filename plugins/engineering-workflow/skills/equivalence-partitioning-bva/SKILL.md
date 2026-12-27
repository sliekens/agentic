---
name: equivalence-partitioning-bva
description: Turn a parameter's valid/invalid ranges into a systematic set of test cases by partitioning the input space into equivalence classes and probing the boundaries between them, where bugs disproportionately cluster. Use eagerly whenever the user needs test cases for numeric ranges (age, quantity, price, days), string length constraints, date/time windows, or enumerated sets — especially when they say "what test cases should I write for this", "what are the edge cases", "boundary values", "off-by-one", or describe a method with documented min/max constraints on its parameters. Also trigger when they mention validation logic for a range-constrained input and aren't sure what to check beyond the happy path. If the problem is really about combinations of many independent parameters rather than the boundaries of one, the scenario-design skill can route to combinatorial-testing instead.
---

# Equivalence Partitioning & Boundary Value Analysis

**Equivalence partitioning (EP)** divides the input space into classes where every value in a class is expected to behave the same way. Once you've identified the classes, you need only one representative value per class — the assumption being that if one value in the class passes (or fails), they all will.

**Boundary value analysis (BVA)** zooms in on the edges between equivalence classes, because bugs disproportionately cluster at boundaries. For every boundary between a valid and invalid class, you test: the value just inside, the boundary value itself, and the value just outside.

EP and BVA almost always apply together — EP gives you the structure, BVA tells you which values within that structure are actually worth testing. Don't do one without the other; a class list with no boundary probes misses where the bugs actually live, and boundary values with no class structure miss whole categories of invalid input (nulls, wrong types, empty collections).

## Existing product context

For work on an existing product, look for a product, feature, or capability map in project guidance and documentation (often `docs/product-map.md`). Read the relevant sections, or reuse map context already established in this task. Use its relevant capability limits as context; verify exact ranges and boundary behavior in implementation or requirements before deriving cases.

Reference the map and existing feature names and reference paths where useful. Verify relevant stale or conflicting claims against current code/tests; the map is context, not a complete specification. If absent, continue from available evidence without creating one. Keep proposed behavior in the planning output; map creation or refresh is a separate task, and implemented changes can be reflected afterward.

## When to use

- Any method that accepts numeric ranges (age, quantity, price, score)
- String length constraints (min/max characters)
- Date/time ranges (booking windows, expiry periods)
- Enumerated sets (status codes, role types, currency codes)
- Any parameter with documented valid/invalid ranges

## How to apply

### Step 1 — Identify all input parameters

List every parameter the method or component accepts. For each one, note its type and any documented constraints.

### Step 2 — Define equivalence classes for each parameter

For each parameter, define:
- **Valid classes**: Inputs that the system should accept and process normally
- **Invalid classes**: Inputs that the system should reject (with an appropriate error)

For numeric ranges, the typical partition for a range [min, max] is:
- Invalid low: values below min
- Valid: values between min and max (inclusive)
- Invalid high: values above max

For strings:
- Too short (below minimum length)
- Valid length
- Too long (above maximum length)
- Special cases: empty string, null/undefined, non-ASCII characters

For enumerations:
- Each valid value is its own class (or group related values if behavior is identical)
- Invalid/unrecognized values form one class

### Step 3 — Apply BVA to numeric and length boundaries

For each boundary between a valid and invalid class, identify three test values:
- **Just below the boundary** (e.g., min - 1)
- **At the boundary** (e.g., min)
- **Just above the boundary** (e.g., min + 1)

Do the same for the upper boundary (max - 1, max, max + 1).

For non-numeric boundaries (e.g., string patterns, date formats), identify the analogous "just inside" and "just outside" values.

### Step 4 — Combine across parameters

If the method has multiple parameters, note which combinations are worth testing together. You don't need every combination (that's combinatorial testing — see the `combinatorial-testing` skill if the combination space itself is the concern), but interactions between boundary cases are worth flagging.

## Output format

Produce one table per parameter, followed by a combined test case list. Name each test case with a short semantic phrase for the input it covers, and refer to cases by that name.

```markdown
## Equivalence Partitions: [Method/Component Name]

### Parameter: age (integer, valid range: 0–150)

| Class | Range / Values | Type | Representative value | BVA values |
|---|---|---|---|---|
| Below minimum | < 0 | Invalid | -1 | -1, 0 (boundary) |
| Valid range | 0–150 | Valid | 75 | 0, 1, 149, 150 |
| Above maximum | > 150 | Invalid | 200 | 150 (boundary), 151 |
| Null/missing | null, undefined | Invalid | null | — |

### Parameter: name (string, 1–100 characters)

| Class | Range / Values | Type | Representative value | BVA values |
|---|---|---|---|---|
| Empty | length = 0 | Invalid | "" | — |
| Valid | length 1–100 | Valid | "Alice" | 1-char, 100-char |
| Too long | length > 100 | Invalid | 101-char string | 100-char, 101-char |
| Null/missing | null | Invalid | null | — |

## Test cases derived

| Case | age | name | Expected outcome |
|---|---|---|---|
| Age below minimum | -1 | "Alice" | Reject: age below minimum |
| Age at lower boundary | 0 | "Alice" | Accept (lower boundary) |
| Representative valid age | 75 | "Alice" | Accept (representative valid) |
| Age at upper boundary | 150 | "Alice" | Accept (upper boundary) |
| Age above maximum | 151 | "Alice" | Reject: age above maximum |
| Empty name | 75 | "" | Reject: name empty |
| Name at upper boundary | 75 | [100-char string] | Accept (name upper boundary) |
| Name too long | 75 | [101-char string] | Reject: name too long |
| Age missing | null | "Alice" | Reject: age missing |

**Gaps identified:**
- Behavior for negative zero (-0) not specified
- No documentation on behavior when both age and name are invalid simultaneously
```

## Procedure

While drafting, and again before you publish: when a result cannot be realized on the current architecture, and this pass is not already inside `yak-shave`, stop and apply **When the architecture is the obstacle** in `scenario-design`.

1. Understand the method or component being analyzed and confirm the documented (or inferred) valid ranges for each parameter with the user if unclear.
2. Apply the steps above: partition each parameter, then derive boundary values, then combine into a test case list.
3. Publish the output to the project's issue tracker. Read the workspace's issue-tracker record (`ISSUE_TRACKER.md` by default; the agent instructions link it) for the mechanism, commands, and artifact destination. File one issue titled `Equivalence partitions and boundaries: <artifact name>` whose body is the full output. Search first and extend an existing issue for the same artifact instead of duplicating it. Write a markdown file (suggested default: `docs/analysis/<artifact-name>-ep-bva.md`; confirm the path first) only when the record names repository files as the mechanism. When no record exists and the project has an issue tracker, use that tracker and suggest `/workspace-setup`; when it has none, give the output in the conversation and ask where it should go.
4. Summarize: how many parameters and test cases were covered, and any gaps flagged (e.g. null handling, multi-parameter invalid combos) that need a product or spec decision.
