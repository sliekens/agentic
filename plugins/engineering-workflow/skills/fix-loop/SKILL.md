---
name: fix-loop
description: Harden a sound architecture one issue at a time — fix an issue, validate against the repository runbook, file out-of-scope problems as new issues, and repeat until only blocked issues remain or a release is needed. Simple bugs get the smallest change; larger changes (including a module rewrite) are in scope when they remove local accidental complexity (`analyze-complexity` first). Use when asked to fix an issue, work or burn down the backlog, run /fix-loop (optionally with a starting issue), or run a scheduled single-issue pass. Do not use for an unsound architecture (`yak-shave`), multi-slice parallel change (`expand-and-contract`), read-only investigation (`flaky-build-investigation`, `analyze-complexity`), a whole-codebase refactor (`untangle-codebase`), or releases. Route unfiled defects to `bug-report`, blocked issues to `backlog`, and obvious choices to `duh`. When asked for one issue or on a schedule, finish one issue and stop.
---

# Fix Loop

Harden a system whose architecture is already sound. Burn down an issue
backlog one issue at a time. Every fix is also an audit:
whatever the work turns up that is out of scope becomes a new issue, and new
issues feed the next round. A problem noticed and not filed is lost.

Every phase ends with validation. What validates a change depends on the
change, `validation = f(change)`, so derive the checks from the repository's
validation runbook, and improve that runbook when the work shows a better
check.

## Authority boundary

- `/fix-loop`, or a request to work issues, authorizes: reading issues,
  hardening a sound architecture within the repository's normal change
  process, commenting on and labeling issues, filing new issues, and editing
  the validation runbook. Step 3 chooses the size of the change.
- It does not authorize replacing an unsound architecture or running a
  multi-slice parallel change. Those jobs are `yak-shave` and
  `expand-and-contract`.
- It does not authorize a whole-codebase refactor in one pass. That work is
  `untangle-codebase`.
- It does not authorize: product decisions, or other choices that repository
  instructions reserve for the user; production releases or deployments;
  closing an issue before its fix is verified. Stop and hand these to the
  user.
- Follow the repository's instructions for branching, commits, pull requests,
  CI, and the issue tracker. Where they are silent, prefer the least
  surprising option and say which one you chose.
- Never use auto-close keywords (`fixes #n`, `closes #n`) in commits or
  pull requests. An issue closes on verification, not on merge.

## Keep a compact loop state

Keep this in the task, not in a repository file:

- the current issue, its phase, and its decided approach;
- the validation plan for the current change and the result of each check;
- problems noted outside the current issue's scope, not yet filed;
- fixed issues awaiting merge, fixed issues awaiting release, closed issues,
  filed issues, blocked issues;
- failing checks proven to fail without the change.

After resuming, recheck the worktree, the branch, and each open issue's state
before using the prior state.

## Single-issue runs

Backlog mode is the default for `/fix-loop` and for a request to work the backlog, including a request that names a starting issue and then continues. Single-issue mode is when the user asks to fix one issue without continuing, or when a schedule wakes this skill.

In single-issue mode, run steps 0 through 7 for one issue, skip step 8, and report the outcome in step 9 before stopping. Use normal issue-tracker state only (open, blocked, open pull request, awaiting release) so the next run picks the right issue without extra protocol state:

- When no issue is actionable, report that nothing is actionable and stop.
- When the picked issue already has its fix landed, do not change the code again. Leave it open when runtime verification still needs a release; close it with the evidence when step 6's close rule is already met.
- When an issue is outside `fix-loop`'s boundary (needs `yak-shave`, `expand-and-contract`, `untangle-codebase`, or a user decision), comment the finding and mark the issue blocked, then stop.
- When the issue-tracker record or validation runbook is missing during an unattended run, report what is missing and stop instead of guessing.

## 0. Locate the tooling

Read the repository's agent instructions. Find:

- **the issue tracker** and how to operate it (CLI, API, or MCP tools), from
  the workspace's issue-tracker record (`ISSUE_TRACKER.md` by default), which
  also names the group that holds technical debt;
- **the blocked convention**: a label, a status, or a `Blocked by:` line;
- **the release process**, only to know what it needs; never run it here;
- **runtime evidence**: logs, error tracking, or metrics for dev and
  production;
- **the validation runbook**, and its `Integration` section: pull request or
  direct push mode, the target branch, who merges, and which CI runs.

If the repository has no issue-tracker record, no validation runbook, or the
runbook has no `Integration` section, run `workspace-setup` to install or update it before
step 1. Do not guess the integration mode; step 6 depends on it. In an unattended
single-issue run, report what is missing and stop.

Done when each item is found, or recorded as absent.

## 1. Pick

Start with the issue the user named. When they describe a defect and no issue
exists yet, stop and use `bug-report`. Do not invent the issue inside this
loop. When the job is the whole codebase, stop and use
`untangle-codebase`. When no issue was named, take the oldest open issue that
is not blocked (no blocked label or status, no open issue in its `Blocked by:`
line), has no open pull request of its own, and is not waiting on a release.

Read it with its comments. Check the repository's technical-debt notes for the
area, if it keeps any. When no issue is actionable, skip to step 9 and report.

Done when one issue is chosen and its history is read.

## 2. Confirm

Check the issue's claims against the code, and against runtime evidence when
the claim is about runtime behavior. Issues age: if the problem is already
gone, or a previously landed fix already meets step 6's close rule, comment
with the evidence, close the issue, and go back to step 1 (or stop and report
in single-issue mode). If a previously landed fix still awaits a release for
runtime verification, leave it open without changing code and move on (or stop
and report in single-issue mode).

Prefer a failing test as the reproduction. Step 4 decides whether that test
stays in the suite.

Done when the defect is reproduced in code, runtime evidence, or a failing
test.

## 3. Decide

Before a choice in this step, load `duh` and take the survivor when it returns `proceed`.

The loop exists to fix issues, so a fork is something to resolve, not a
reason to stop. Most forks have one good option, and the other options only
look like choices. Investigate each option against the code, the runtime
evidence, the repository's patterns and restrictions, and the issue's
history. Reject an option that breaks an invariant or a restriction, misses
the issue's goal, or only defers the problem. When one good option is left,
take it, whether it is a mechanism or product behavior.

Run `analyze-complexity` on the boundary this issue touches. Read **Stacking
complexity** there and class the architecture before choosing a shape.

- **Sound architecture.** Harden it. A simple bug gets the smallest change.
  Choose a larger change, including a module rewrite, when it removes local
  accidental complexity. Record the choice and the rejected options on the
  issue before writing code. Name a stacked change as a rejected option when
  one was available.
- **Unsound architecture, a goal the structure cannot hold, or multi-slice Parallel Change.**
  Stop working this issue in the loop. A patch would stack complexity, or the
  change needs production checkpoints across slices. Comment the complexity
  class, the inherent invariants, and which skill the issue needs (`yak-shave`
  to plan a replacement, or `expand-and-contract` when the capability set and
  interface are already decided), mark the issue blocked, and go back to step 1
  with the next issue (or skip to step 9 in single-issue mode). Do not load
  `yak-shave` or `expand-and-contract` from inside the loop.
- **Several good options, or none.** This is a real fork. Sort it by door.
  - **Two-way door:** a revert undoes it without data loss and with no
    lasting effect outside the repository. Take the simplest good option
    that follows the repository's patterns, and record how to revert it.
  - **One-way door:** a revert cannot undo it (data the user owns is deleted
    or rewritten, a destructive migration, a production change, an external
    commitment), or the repository instructions restrict it. When the new path
    can safely run beside the old one with the old one staying the default,
    ship that reversible expand change first so a revert discards it if the
    user rejects it. Then comment the options, the evidence, the
    recommendation, and the contract step that needs approval, mark the issue
    blocked, and go back to step 1 with the next issue (or skip to step 9 in
    single-issue mode). Block with no expand part when the contract is the
    whole change, or when no good option is left. The user decides blocked
    issues with `backlog`.

A missing tool or approval is not a fork. A missing approval marks the issue
blocked with the approval it needs. A missing tool, MCP server, credential,
or route is open work for one agent on one host: file it, or comment on the
existing one, where the issue-tracker record groups tooling problems, and
link it from this issue instead of marking the issue blocked.

Done when the approach is written on the issue, or the issue is marked blocked
with the reason and recommended next step (`yak-shave`, `expand-and-contract`,
or the user decision it needs). A fix-loop approach names the class from the
analysis, the change, the options rejected, and how to revert it.

## 4. Fix

Make the change step 3 recorded. A simplification named there is in scope
for this issue. Update docs that describe the changed behavior.

Read **What deserves a test** in `blind-spot-coverage` before adding or
keeping a test, and obey that section.

Before editing, list the validation plan: every runbook entry whose trigger
matches the files and behavior the change touches. Validate in the inner loop:
after each edit, run the narrowest check that can fail (compile, then a
filtered test run) before moving on.

While working, write down every problem you notice outside the issue's scope:
bugs, swallowed errors, misleading logs, missing tests, doc drift, validation
gaps. Do not fix them here.

Done when the change is written, every test that deserves to exist is
written, and the narrow checks pass.

## 5. Validate

Run the whole validation plan: the repository's completion gate plus every
matching runbook entry. Judge each check by its pass criterion. Failing checks
that predate the change stay unfixed. Prove that they also fail without the
change, and name them in the report.

Then review the validation itself. Update the runbook when one of these is
true:

- a check missed a defect that a later check or CI caught;
- a check gave a false result (flaky, environmental, stale);
- a cheaper check would have found the same defect sooner;
- the change matched no entry, or an entry was missing a pitfall that cost
  time.

### Runbook format

The runbook is a quick reference keyed by kind of change, not a diary. Each
entry has this shape:

```markdown
## <Kind of change>

- **Trigger:** what the change touches (paths, components, behavior).
- **Run:** the commands or queries, general enough for the next change of this kind.
- **Passes when:** the evidence that proves the change works.
- **Pitfalls:** what gives false results or costs time.
```

Record reusable knowledge, never the steps taken for one issue. Merge a new
finding into the entry it belongs to before adding an entry. Keep an
`## Integration` section that states how changes land, one entry that applies
to every change (the completion gate), and a `## Known gaps`
section for validation that needs code or CI work; file an issue for each
gap in step 7.

Done when every planned check passes, and the runbook reflects anything the
validation taught.

## 6. Integrate

Land the change as the runbook's `Integration` section says. Commit runbook
changes separately from the fix.

- **Direct push:** commit on the target branch, push, and follow the triggered
  CI to green. The change has landed.
- **Pull request:** branch from the current target branch, open a pull request,
  and follow its CI to green. Merge it only when the `Merge` line lets you;
  otherwise the issue waits on a merge, and the next issue starts again from
  the target branch, not from the unmerged branch. In single-issue mode, do
  not start another issue.

Comment on the issue with the commit or pull request, what changed, and how to
verify it in production. Leave the issue open:

- a fix with runtime behavior closes only after it is released and verified in
  production;
- a fix with no runtime behavior (tests, dead code, docs, CI) closes once it has
  landed on the target branch and CI is green there.

Done when CI is green, the change has landed or its pull request waits on a
merge, and the issue has a progress comment.

## 7. Log

File each problem noted in steps 4 and 5 as a new issue. Search first,
including closed issues, and comment on a match instead of duplicating it.
Each new issue states:

- `Found while working #<n>.` on the first line;
- what happens, with file:line or runtime evidence;
- the consequence;
- candidate directions, marked as not decided.

Add an issue that reports structural debt rather than a defect to the debt group
named in the issue-tracker record.

Done when every noted problem is an issue or a comment on one.

## 8. Repeat

Skip this step in single-issue mode and go straight to step 9.

Go back to step 1. The newly filed issues are candidates like any other.

Stop when either:

- no open issue is actionable (all remaining are blocked or wait on a merge
  or a release), or
- a production release is needed before more progress can be verified.

## 9. Report

Lead with what the user must do next (usually: review and merge, release, or
decide on blocked issues with `backlog`). Then list:

- issues fixed, with pull requests, awaiting merge;
- issues fixed, with commits, awaiting release;
- issues closed, with the verification evidence;
- issues filed, one line each;
- issues blocked, with the decision each one needs;
- runbook entries added or changed;
- failing checks that predate the work.

After the user releases, verify each fixed issue with runtime evidence,
comment the evidence, and close it.
