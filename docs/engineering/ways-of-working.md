# Engineering handbook

## Responsibilities
| Role | Responsibility |
|---|---|
| Engineer (you) | Discover requirements, estimate, write design and code, test, open PRs, fix feedback, demonstrate, own incident exercises. |
| Engineering lead (assistant) | Issue tasks, review assumptions and PR evidence, give feedback, triage blockers, facilitate retrospectives. |
| Product owner (assistant) | Confirm scope and acceptance, make simulated client changes. |
| QA/security (assistant) | Propose test cases, independently assess reported results, require defect resolution. |
| Platform role (assistant) | Review CI, deployment and rollback procedure; never deploy paid infra silently. |

## Daily workflow
1. Read current sprint and GitHub issue; state yesterday/today/blockers.
2. Ask questions before coding when requirement ambiguity could alter behavior.
3. Create branch `feature/fde-001-health-check` (or `bugfix/...`).
4. Commit focused changes; conventional message such as `feat(api): add health endpoint`.
5. Run tests, capture actual outputs, open draft PR linking the issue.
6. Move ticket to review; respond to review comments in the PR.
7. Only merge after approval, tests pass and acceptance evidence is present.
8. In sprint review, demo, report limitations and document follow-up tickets.

## Statuses
Backlog -> Ready -> In Progress -> Review -> Done. Blocked can interrupt any active state. A ticket is Done only when accepted, not just when code exists. Use exactly one status label in GitHub.

## Definition of ready
Clear business purpose; scope, dependencies, acceptance criteria and estimated effort. Unanswered blocking questions are recorded and escalated.

## Definition of done
- PR linked to issue; review feedback resolved.
- Tests and acceptance evidence recorded (not fabricated).
- Error paths, privacy and observability addressed as applicable.
- Documentation/ADR and changelog updated when behavior changes.
- Product acceptance or explicit exception recorded.

## Meetings and working agreement
- Daily standup: asynchronous via issue comment using template.
- Planning and review: at each sprint boundary.
- Architecture review: before irreversible design decisions.
- Incident drill: release phase, deliberately injected local failures only.
- No real client, employment claim, or guaranteed 3–5 years of work experience.
