---
name: decision-tables
description: Build a decision table that maps every meaningful combination of conditions to a specific outcome, and flags the combinations nobody has specified. Use eagerly whenever behavior is governed by combinations of independent yes/no conditions — authorization rules, validation logic with interacting constraints, discount or pricing stacking, feature-gating, or any business rule that fits a truth table. Trigger on "what happens when multiple conditions apply", "map out these rules", "decision table", "truth table", "combination of conditions", tangled nested AND/OR/NOT logic, or a request for a stakeholder diagram of the rules. When the causal structure is hard to see or needs a visual, draw a cause-effect graph first, then derive the table. If the problem also involves numeric ranges, states, or many independent parameters, the scenario-design skill can route to a better-fitting technique.
---

# Decision Tables

A decision table maps every meaningful combination of conditions (inputs, states, flags) to a specific outcome (action, result, behavior). Each column is one rule (scenario); each row is a condition or action.

Decision tables are the right tool when behavior is governed by **combinations of independent yes/no conditions** and you want to ensure every combination is specified — and none are missing or contradictory. The value isn't the table itself, it's the columns nobody thought about: the multi-condition combinations that the spec never actually addresses.

## Existing product context

For work on an existing product, look for a product, feature, or capability map in project guidance and documentation (often `docs/product-map.md`). Read the relevant sections, or reuse map context already established in this task. Use its relevant capabilities and conditions to frame the rules; verify precise predicates and outcomes in implementation or requirements.

Reference the map and existing feature names and reference paths where useful. Verify relevant stale or conflicting claims against current code/tests; the map is context, not a complete specification. If absent, continue from available evidence without creating one. Keep proposed behavior in the planning output; map creation or refresh is a separate task, and implemented changes can be reflected afterward.

## When to use

- Authorization logic ("if role is admin AND resource is active AND user owns it...")
- Validation rules with multiple interacting constraints
- Business rules expressed as conditional chains (discount stacking, pricing tiers, feature gating)
- Any place where you'd naturally write a truth table
- Tangled nested AND/OR/NOT logic, or a stakeholder who needs a diagram of the rules

For straightforward conditional logic (5 or fewer conditions), skip straight to the table. When the causal structure is hard to see, or a non-technical stakeholder needs a visual, draw a cause-effect graph first and then derive the same table.

## Optional cause-effect graph

Use this step when nested conditions hide the structure, or when the user needs a diagram. A cause-effect graph maps **causes** (inputs, conditions, preconditions) to **effects** (outputs, outcomes, system actions) through AND, OR, and NOT nodes. It holds the same information as the decision table. The table remains the authoritative output for test derivation.

1. Name each cause and effect with a short semantic statement, such as `User is authenticated` or `Show edit button`. Each cause and effect is binary.
2. Connect causes to effects:
   - **AND**: the effect fires only if all connected causes are true
   - **OR**: the effect fires if any connected cause is true
   - **NOT**: inverts the truth value of a cause
   - **Intermediate nodes**: name a combined condition, such as `Eligible editor`, when several causes combine before an effect
3. Draw the graph from left (causes) to right (effects). Internal Mermaid node IDs may be short tokens. Visible labels and all prose must use the semantic statements.
4. Record constraints when a combination is impossible:
   - **Exclusive**: at most one of these causes can be true
   - **Inclusive**: at least one must be true
   - **Requires**: one named cause being true requires another named cause to be true
5. Derive the decision table by tracing each combination of causes through the graph.

```markdown
\`\`\`mermaid
graph LR
    authenticated["User is authenticated"] --> editAnd
    editor["User has role editor"] --> editAnd
    editAnd["AND"] --> showEdit["Show edit button"]

    authenticated --> readOr
    publicResource["Resource is public"] --> readOr
    readOr["OR"] --> allowRead["Allow read access"]

    authenticated --> loginNot["NOT"]
    loginNot --> showLogin["Show login prompt"]
\`\`\`
```

## How to apply

### Step 1 — List all conditions

Identify every independent boolean condition that affects the outcome. Keep them binary (Y/N) where possible. If a condition has more than two values (e.g., role = admin/user/guest), either split it into two binary conditions or include all values as distinct columns.

Aim for 4–6 conditions. More than 6 creates 2^N explosion; consider whether some conditions are truly independent or whether the problem should be split. If the graph step ran, the causes are the conditions.

### Step 2 — List all actions/outcomes

Identify every distinct thing the system does or returns for a given rule. There is usually one primary outcome plus secondary effects (error messages, audit logs, etc.). If the graph step ran, the effects are the actions.

### Step 3 — Generate all rules

For N binary conditions, there are 2^N possible combinations. Start by generating all of them. Use a systematic order (e.g., binary counting: YY, YN, NY, NN for 2 conditions).

Give each rule a short descriptive name built from whichever conditions are true (e.g., `Unauthenticated`). Refer to rules by that name in summaries, gaps, and later prose.

### Step 4 — Fill in actions

For each rule (column), specify whether each action fires (✓ or ✗). If a rule's behavior is undefined by the spec, mark it as **GAP** — this is usually the entire point of the exercise.

### Step 5 — Simplify with don't-care conditions

If two adjacent rules have the same actions and differ only in one condition, that condition is irrelevant for this outcome. Merge those columns and mark the condition as `-` (don't-care). This reduces clutter.

### Step 6 — Check for gaps and contradictions

- **Gap**: A rule column where no action is specified — the system has undefined behavior
- **Contradiction**: Two identical condition columns with different actions — the spec is inconsistent
- **Dead rule**: A condition combination that is logically impossible — mark and remove

### Step 7 — Write a one-line summary per rule

After the table, write one plain-English sentence per rule stating the scenario and its outcome (e.g., "A logged-in user without permission is forbidden"). The table shows *what* happens in Y/N/✓/✗ notation; the summary says *why* in words a non-technical stakeholder can read without decoding the grid. Skip this only if the table has just 2-3 trivial rules where the grid is already self-explanatory.

## Output format

Write the table in markdown with two sections: **Conditions** and **Actions**. One column per rule. When the graph step ran, include the Mermaid graph above the derived table.

```markdown
## Decision Table: [Name]

| | Authenticated and permitted | Authenticated, no permission | Unauthenticated | Unauthenticated, no permission |
|---|---|---|---|---|
| **Conditions** | | | | |
| User is authenticated | Y | Y | N | N |
| User has permission | Y | N | - | - |
| **Actions** | | | | |
| Allow access | ✓ | ✗ | ✗ | ✗ |
| Redirect to login | ✗ | ✗ | ✓ | ✓ |
| Return 403 Forbidden | ✗ | ✓ | ✗ | ✗ |

**Rule summaries:**
- **Authenticated and permitted**: A logged-in user with permission gets access.
- **Authenticated, no permission**: A logged-in user without permission is forbidden.
- **Unauthenticated**: Anyone not logged in is redirected to login, regardless of permission — permission is irrelevant while unauthenticated (don't-care).
- **Unauthenticated, no permission**: Same as Unauthenticated; kept distinct here only to show the merge candidate before simplification.

**Gaps identified:**
- Unauthenticated and Unauthenticated, no permission produce the same action, but the spec only documents Unauthenticated. Verify Unauthenticated, no permission behavior.
```

After the table, list:
- **Rule summaries**: one plain-English sentence per rule (see Step 7)
- **Gaps**: undefined or undocumented rules
- **Contradictions**: rules with conflicting outcomes
- **Impossible combinations**: condition sets that can never occur (note why)

## Procedure

While drafting, and again before you publish: when a result cannot be realized on the current architecture, and this pass is not already inside `yak-shave`, stop and apply **When the architecture is the obstacle** in `scenario-design`.

1. Understand what's being analyzed (code, requirements, business rules) and confirm the conditions and actions with the user if either is ambiguous.
2. When the causal structure is tangled or a stakeholder needs a diagram, draw the cause-effect graph first.
3. Apply the steps above to build the full table, including the "don't-care" simplification pass.
4. Publish the output to the project's issue tracker. Read the workspace's issue-tracker record (`ISSUE_TRACKER.md` by default; the agent instructions link it) for the mechanism, commands, and artifact destination. File one issue titled `Decision table: <artifact name>` whose body is the full output. Search first and extend an existing issue for the same artifact instead of duplicating it. Write a markdown file (suggested default: `docs/analysis/<artifact-name>-decision-table.md`; confirm the path first) only when the record names repository files as the mechanism. When no record exists and the project has an issue tracker, use that tracker and suggest `/workspace-setup`; when it has none, give the output in the conversation and ask where it should go. Include the Mermaid graph when that step ran.
5. Summarize: how many rules were generated, how many are gaps or contradictions, and what the highest-value next step is (e.g., "4 of these 8 combinations have no defined behavior — worth a product decision before shipping").
