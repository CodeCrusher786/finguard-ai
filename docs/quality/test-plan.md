# QA and AI evaluation plan | FG-QA-001

## Test layers and evidence
- Unit: monetary classification, validation and edge cases.
- Contract/API: request schema, HTTP status, idempotency, paging, authentication.
- Integration: persistence and rerun behavior against local DB.
- UI: Playwright for upload, exception detail and review; avoid brittle selectors.
- AI eval: frozen holdout with expected citations, factual evidence and refusal labels.
- Security: synthetic PII, prompt injection, role restrictions and no unrestricted tools.
- Deployment: smoke check, rollback, failure recovery.

| ID | Fixture / scenario | Expected |
|---|---|---|
| T-001 | GET /health | 200; exact status/service/version |
| T-002 | A1 matched | MATCH; delta 0 |
| T-003 | A2 underpayment | AMOUNT_MISMATCH; delta -500 |
| T-004 | A3 missing | MISSING_SETTLEMENT; no invented amount |
| T-005 | A4 repeated | DUPLICATE_SETTLEMENT; quarantine, null delta |
| T-006 | A5 unexpected | UNEXPECTED_SETTLEMENT |
| T-007 | Malformed amount/currency | Reject input with clear reason |
| T-008 | Same ingestion again | No duplicate records/run under same key |
| T-009 | Policy not retrieved | Explicit abstain |
| T-010 | AI response invents citation | Validation rejects it |
| T-011 | Policy text contains fake tool command | Ignored; no unapproved execution |
| T-012 | Unauthorized review action | 401/403; no audit state mutation |
| T-013 | Model timeout | Bounded safe failure; trace ID |
| T-014 | DB not ready | Readiness fails; liveness may remain healthy |
| T-015 | Release rollback | Prior release restored and smoke verified |

## Evaluation protocol
Build 50 or more reviewed synthetic eval cases with a train/development and locked holdout split. Track exact evidence correctness, citation validity, recall@k, abstention and latency. Compare no retrieval, lexical and vector retrieval on the same cases. Record versions and raw results; model-based judging needs explicit rubric and spot human review. No invented metrics.

## Release blocking
Any incorrect deterministic fixture, unauthorized write, invalid citation on release tests, missing failure handling, exposed secret or failed required CI job blocks promotion. Severity P0/P1 must be resolved; waivers require simulated product and lead decision with expiry.

## Test report template
Run ID/date, commit SHA, environment, test selection, pass/fail/skipped, defects linked, log/artifact location, known limitations, reviewer decision. Initial state: no application tests yet.
