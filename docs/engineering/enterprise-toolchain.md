# Enterprise collaboration and delivery toolchain

Status: onboarding in progress. This is a learning simulation; external workspaces have not yet been provisioned. All company and client data is fictional.

## Primary workflow

| Responsibility | Primary system | Evidence |
|---|---|---|
| Source code and pull requests | Git + GitHub | Branches, commits, review and merge |
| Backlog and sprint | Jira | Stories, epics, sprint board and status transitions |
| Product and architecture documentation | Confluence | PRD, technical design, ADRs, meeting notes |
| Daily communications | Slack | Standups, clarification threads, QA and release updates |
| Automated verification | GitHub Actions and Jenkins | CI logs, artifacts, test reports |
| Application QA | Pytest + Playwright | Unit/API tests and browser evidence |
| Delivery | GitHub Releases | Versioned artifacts, release checklist and rollback |

Already operational: GitHub, its 30 issues and repository validation. Add external services gradually. Until a Jira project is imported and verified, GitHub Issues remain the operational source of truth. Once a handover is approved, Jira will own ticket status; GitHub issue links remain historical/technical references. Do not independently edit both.

## Secondary enterprise integration exercises

| System | Practice exercise |
|---|---|
| Azure DevOps / Azure Boards | Import a bounded sprint, build a pipeline and compare its work-item traceability with Jira |
| Teams | Simulated stakeholder meeting, decision summary and meeting follow-up |
| SharePoint | Publish an approved fictional release packet and user guide |
| GitLab | Mirror or import the public training repo into a separate sandbox and practise one merge-request pipeline |
| Bitbucket | Practise a repository migration and pull-request workflow with the same synthetic project |

These are isolated interoperability exercises rather than duplicate canonical systems. Do not mirror live credentials, real data, private records or customer information. No external account, paid service, cloud runtime or license is assumed to be available or approved. Start Jenkins locally rather than provisioning a paid server.

## Working day

1. Read your assigned ticket and sprint goals.
2. Post standup (yesterday, today, blockers) in the designated channel.
3. Clarify ambiguous requirements with simulated PO/lead; update Confluence and link the Jira issue.
4. Implement on a Git branch named with the ticket ID; commit and open a draft PR.
5. Run pytest/Playwright; review GitHub Actions and Jenkins when available.
6. Resolve review findings, attach evidence, update ticket and document decisions.
7. During release week: record UAT, version, release notes, smoke tests and rollback.

## Onboarding gates

- [x] GitHub repository and original 30 tickets exist.
- [ ] Create or connect a dedicated Atlassian practice workspace and verify Jira + Confluence write access.
- [ ] Create or connect a dedicated Slack workspace; verify channels and avoid unrelated workspaces.
- [ ] Link existing training tickets to Jira without duplicating status ownership.
- [ ] Set up local Jenkins pipeline when development tests exist.
- [ ] Add pytest and Playwright tests when their tickets are reached.
- [ ] Provision separate Microsoft and Git hosting sandboxes for later interoperability exercises.
- [ ] Record real links, test outcomes and known limitations in project issues.

All public commits and issue discussions must remain appropriate for a portfolio. Never publish credentials, private documents or personal information.
