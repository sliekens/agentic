# issue_tracker.md

<purpose: where this workspace tracks issues and the work artifacts that become issues, and how skills reach it. State that skills read this file before they publish anything.>

## Mechanism

- **Tracker:** <forge issues | external tracker | repository files | none>
- **Location:** <host and project, for example `gitea.example.com/owner/repo`; for repository files, the directory that holds them>
- **Tool:** <CLI, API, or MCP tools that operate it, with the login or flag they need>
- **Basis:** <user's choice, or the evidence behind the recommendation, for example the git remote host>

## Operations

- **Create:** <command>
- **Read:** <command, including comments>
- **List and search:** <command; how to include closed issues>
- **Comment:** <command>
- **Label or assign:** <command>
- **Close:** <command; whether it takes a comment>
- **Blocked convention:** <label, status, or `Blocked by:` line>

## Grouping

- **Technical debt:** <the project, milestone, or label that holds debt issues, and how to add an issue to it; `none` when the tracker cannot group>
- **Other groups:** <one line per group skills must use, or `none`>

## Artifacts

| Artifact | Destination |
| --- | --- |
| Analysis results (decision tables, scenarios, FMEA, state models, design spaces) | session conversation; graduate durable decisions to `docs/reference/`, `docs/adr/`, or the owning doc bucket; tracked debt goes to `technical-debt-audit` |
| Technical debt findings | <one issue per finding, added to the debt group> |
| Conformance and consistency findings (`cross-check`, `realign`) | <one issue per report, with one issue per approved remediation> |
| Durable current-state documents (product maps, ADRs, runbooks, reference docs) | <repository docs; the tracker holds work, not reference> |

## Repository files (only when the user chose this mechanism)

- **Directory:** <path>
- **Naming:** <pattern>
- **Status:** <how a file records open or closed, for example front matter>
- **Index:** <path of the index file, if any>
