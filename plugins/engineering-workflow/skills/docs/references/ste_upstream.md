# Upstream source for STE writing reference

- Repository: https://github.com/woosal1337/blog
- Source: https://github.com/woosal1337/blog/tree/13c4143f778f7a7dc14299b7ddaec148e3a7f82e/videos/ep01-the-cure-for-ai-slop/asd-ste100
- Revision: `13c4143f778f7a7dc14299b7ddaec148e3a7f82e`
- Upstream skill version: 2.0.3 (ASD-STE100 Issue 9, January 2025)
- License: [MIT](ste_license), copied from the upstream repository

ASD-STE100 is a registered EU trademark (No. 017966390) of ASD. This reference is unofficial and not affiliated with ASD. The MIT license covers the upstream project's own text, not the ASD-STE100 specification, which is available from https://asd-ste100.org under ASD's own terms.

## Vendored files

| Local file | Upstream path | Source blob |
| --- | --- | --- |
| `ste_writing.md` | `asd-ste100/SKILL.md` | `6b5bb66be1f3864fe065b0dc0084bcc2d4d32ab7` |
| `ste_license` | `asd-ste100/LICENSE` | `60d713bb54d4aa23c92d86825cb60c321910e552` |
| `ste_recurring_errors.md` | `asd-ste100/references/ste-recurring-errors.md` | `9c4c9a7dbcd4477210a6698e82cd527beeddd9d0` |

## Local modifications

This reference vendors the instructions only. Upstream tools (Python linter, Node wrapper, hooks, installer, and output style) are omitted so the skill needs no external runtime.

Applied to `ste_writing.md` and `ste_recurring_errors.md`:

- Moved from standalone `ste-writing` into `docs/references/` as a documentation playbook.
- Rescoped to repository documentation only (READMEs, reference docs, feature docs, domain docs, ADRs, runbooks, release notes, error and safety text, and tool descriptions).
- Removed Layer 2 (ADHD chat reply shape) and removed chat replies, PR descriptions, commit messages, and task trackers from scope.
- Removed upstream linter instructions (`ste-lint.py`) and kept the 2-pass manual Layer 1 checklist.
- Dropped the numeric `#` index column from `ste_recurring_errors.md` so tables use only semantic headers.

## Refreshing

Compare the blob hashes above against the upstream paths. When they differ, copy the updated files and re-apply the local modifications listed above.
