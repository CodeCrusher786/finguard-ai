# Release, deployment and incident runbook
## Environments
DEV is local, STAGING is a local Docker/Compose reproduction or approved cloud sandbox, PROD-SIM is a tagged demonstration release, not a real production banking system. No paid cloud deployment without explicit budget.

## Release gates
1. Milestone scope accepted and reviewed PRs merged.
2. GitHub Actions required validation and application test runs pass.
3. QA/security evidence and known limitations recorded.
4. Release candidate tagged only when tests exist and gates pass.
5. Build versioned artifact; deploy to staging; smoke test; run approved synthetic fixtures.
6. Simulated Product Owner approves UAT; record release notes and rollback plan.
7. Promote demonstration tag (e.g., v0.1.0); no real production traffic.
8. Monitor logs, error rate, latency, retrieval/quality failures.

## Rollback
Stop promotion. Revert to prior verified commit/image tag; do not discard data blindly. Check migrations for forward/backward compatibility. Execute smoke test and record issue and customer-style communication. If no prior release, stop services and record the limitation.

## Incident exercise
Scenario: settlement feed contains duplicates, or model adapter times out. Open incident issue, note time, severity, scope, observed symptoms, hypothesis, mitigation, recovery and follow-up regression test. Use synthetic fixtures only. No claim of real pager incident.

## Release record template
- Version / commit / image digest:
- Environment:
- Issues included:
- Test and eval evidence:
- Migration and rollback:
- Security review:
- Known limitations:
- UAT decision:
- Deployment time and operator:
- Result (not started / failed / verified):
