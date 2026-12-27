---
name: fmea
description: Systematically enumerate failure modes for a system or process, score each by severity, likelihood, and detectability, and produce a prioritized risk register (Risk Priority Number = S × O × D). Use eagerly whenever the user asks "what could go wrong", wants a pre-launch risk review of a critical feature, is turning an incident postmortem into a broader risk analysis, needs a documented risk assessment for compliance, or describes a new system/integration where failure modes haven't been catalogued yet. Trigger on "failure modes", "risk register", "what are the risks here", "RPN", "risk priority", or "what should we worry about before we ship this". Prefer this over scenario-analysis when the output needs to be quantified and prioritized. Do not use for stakeholder stories of who does what under which conditions (`scenario-analysis`).
---

# FMEA — Failure Mode and Effects Analysis

FMEA is a systematic method for identifying how a system can fail, what the consequences of each failure are, and which failures to prioritize based on their risk. The core output is a **risk register**: a table where each row is a failure mode, scored by severity, probability of occurrence, and detectability. The product of these three scores — the **Risk Priority Number (RPN)** — determines what to address first.

FMEA originated in hardware engineering (aerospace, automotive) but applies equally well to software systems, API integrations, data pipelines, and any complex process.

## Existing product context

For work on an existing product, look for a product, feature, or capability map in project guidance and documentation (often `docs/product-map.md`). Read the relevant sections, or reuse map context already established in this task. Use its capabilities, user outcomes, and operational limits to bound the analysis and identify who is affected by each failure.

Reference the map and existing feature names and reference paths where useful. Verify relevant stale or conflicting claims against current code/tests; the map is context, not a complete specification. If absent, continue from available evidence without creating one. Keep proposed behavior in the planning output; map creation or refresh is a separate task, and implemented changes can be reflected afterward.

## When to use

- Designing a new system or integration where failure modes aren't yet documented
- Pre-launch risk review of a critical feature
- Incident post-mortems (to turn "what happened" into "what else could happen")
- Compliance contexts that require documented risk assessment
- Any situation where the user asks "what could go wrong?" and needs a prioritized, structured answer

FMEA produces a ranked failure-mode register. Use `scenario-analysis` when the user needs named stakeholder situations (who does what, under what conditions) rather than scored failures. Do not add RPN scores to narrative scenarios; if the user later wants a scored register, run this skill on the failure modes those scenarios exposed.

## Scoring

Each failure mode is scored on three dimensions (1–10 scale):

**Severity (S)**: How bad is the impact if this failure occurs?
- 1–3: Minor inconvenience, no data loss, easily recoverable
- 4–6: Degraded functionality, recoverable with effort, some data risk
- 7–9: Major functionality loss, potential data loss, user-facing outage
- 10: Catastrophic — data corruption, security breach, irrecoverable loss

**Occurrence (O)**: How likely is this failure to occur?
- 1–2: Remote — unlikely under normal conditions
- 3–4: Low — occasional, known edge case
- 5–6: Moderate — intermittent, known to happen under certain conditions
- 7–8: High — frequent or expected under normal load
- 9–10: Very high — near-certain without mitigation

**Detection (D)**: How easy is it to detect this failure before it impacts users?
- 1–2: Certain detection — monitored, alerted, automatically caught
- 3–4: High — likely caught by existing tests or monitoring
- 5–6: Moderate — may be caught, but not reliably
- 7–8: Low — likely to go undetected until user reports
- 9–10: Undetectable — no current mechanism to detect it

**RPN = S × O × D**. Higher RPN = higher priority. Focus mitigation on items with RPN > 100 (or whatever threshold fits the user's risk appetite).

## How to apply

### Step 1 — Define the scope

Agree on what system, component, or process is being analyzed. FMEA works best on a bounded scope — one service, one data flow, one integration.

### Step 2 — Identify components or process steps

Break the system into logical components or sequential steps. Each component/step is a candidate source of failure modes.

### Step 3 — Enumerate failure modes for each component

For each component, ask: "In what ways could this fail?" Think about:
- Input failures (malformed data, missing fields, unexpected values)
- Dependency failures (downstream service unavailable, database timeout, external API rate limit)
- State failures (concurrent modification, stale cache, race condition)
- Resource failures (memory exhaustion, disk full, network partition)
- Human/operator failures (misconfiguration, deployment error)

### Step 4 — Identify effects

For each failure mode: what is the user-facing or system-level consequence? Think about the immediate effect and any downstream cascading effects.

### Step 5 — Score and calculate RPN

Score each failure mode on S, O, and D. Calculate RPN = S × O × D.

### Step 6 — Identify current controls

Note any existing mitigations: circuit breakers, retries, input validation, monitoring alerts, rate limits. These inform the Detection score and suggest where to invest.

### Step 7 — Recommend actions

For high-RPN items, propose specific mitigations that reduce S, O, or D. Prioritize reducing Detection (add monitoring) and Occurrence (add guards) before Severity (which often can't be changed).

## Output format

Name each register row with a short semantic phrase for the failure mode, and refer to rows by that name in the high-priority list and later prose.

```markdown
## FMEA: [System/Component Name]

| Failure mode | Component | Effect | Severity (S) | Occurrence (O) | Detection (D) | RPN | Current controls | Recommended action |
|---|---|---|---|---|---|---|---|---|
| Payment API timeout | Payment API | Order stuck in pending; user sees no feedback | 7 | 5 | 4 | 140 | None | Add timeout + retry with exponential backoff; add monitoring alert for pending orders > 5 min |
| Inventory last-item race | Inventory check | Oversell; fulfillment failure | 8 | 3 | 7 | 168 | None | Add optimistic locking on inventory decrement |
| Corrupt cart JSON | Cart serialization | Cart lost silently | 6 | 2 | 8 | 96 | None | Add schema validation on cart deserialization; log corruption events |
| SMTP unavailable | Email notification | Order confirmation not sent | 4 | 3 | 3 | 36 | Retry queue | Existing retry queue adequate; consider dead-letter queue for visibility |

**High-priority items (RPN > 100):**
- Inventory last-item race (RPN 168) — recommend immediate action before launch
- Payment API timeout (RPN 140) — implement retry logic and alerting

**Gaps identified:**
- No analysis of authentication failures — should be added as a separate FMEA pass
- Detection scores are estimates; actual monitoring coverage not verified
```

## Procedure

While drafting, and again before you publish: when a result cannot be realized on the current architecture, and this pass is not already inside `yak-shave`, stop and apply **When the architecture is the obstacle** in `scenario-design`.

1. Understand the system/component/process being analyzed and confirm the scope with the user — FMEA sprawls badly on an unbounded scope.
2. Apply the steps above: decompose into components, enumerate failure modes, score, calculate RPN, recommend mitigations.
3. Publish the output to the project's issue tracker. Read the workspace's issue-tracker record (`ISSUE_TRACKER.md` by default; the agent instructions link it) for the mechanism, commands, and artifact destination. File one issue titled `FMEA: <artifact name>` whose body is the full output. Search first and extend an existing issue for the same artifact instead of duplicating it. Write a markdown file (suggested default: `docs/analysis/<artifact-name>-fmea.md`; confirm the path first) only when the record names repository files as the mechanism. When no record exists and the project has an issue tracker, use that tracker and suggest `/workspace-setup`; when it has none, give the output in the conversation and ask where it should go.
4. Summarize: the highest-RPN items and the single most urgent recommended action.
