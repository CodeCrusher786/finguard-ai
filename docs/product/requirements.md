# Product requirements | FG-PRD-001
Status: baseline for discussion; change through an issue and recorded decision.

| ID | Requirement | Acceptance evidence |
|---|---|---|
| BR-01 | Import synthetic or approved public invoice and settlement records. | Correct records imported; malformed values rejected with reason; duplicate ingestion controlled. |
| BR-02 | Reconcile with integer minor units or exact decimal arithmetic. | Fixture results match data/fixtures/expected.json exactly; no floating-point currency operations. |
| BR-03 | Analysts can filter and inspect exceptions. | Run ID, source references, signed delta and exception category visible; pagination. |
| BR-04 | AI drafts evidence-backed explanations using approved policies. | Structured output with valid citation IDs; missing evidence returns abstain; no generated financial amounts used as truth. |
| BR-05 | Human analyst records a review decision. | Authenticated user action is audit logged; AI cannot submit review or payments. |
| BR-06 | Team can test, deploy and diagnose the pilot. | Fresh clone works; CI and smoke checks; runbook; release notes and rollback drill. |
| BR-07 | Protect sensitive information and isolate access. | Mock PII redaction, role restrictions and prompt-injection regression tests; no secret or real customer data committed. |

## Users
- **Operations analyst:** wants a queue of exceptions, source evidence and cited policy guidance.
- **Operations lead:** wants review state and quality signals.
- **Platform operator:** wants deployment, health, logs and rollback.
- **Security reviewer:** wants access boundaries, redaction and audit evidence.

## MVP rules
Currency GBP only. One expected settlement per invoice. Exact match on integer minor units. Multiple settlement rows for one invoice are quarantined as DUPLICATE_SETTLEMENT; no sum-based guess. Missing and unexpected records are explicit. Negative amounts, fees, partial payments, foreign exchange and refunds require separate decisions and are excluded from initial release.

Priority order: data correctness and security > workflow safety > quality > UI polish > performance optimization.

## Proposed success targets (not achieved)
- 100% exact classification on the checked-in deterministic fixture.
- Zero invalid citation IDs in release holdout answers; all refusal fixtures pass.
- No unauthorized review write or real-data exposure in the tested cases.
- Measure retrieval hit@k, task correctness, p50/p95 latency and cost where applicable; publish sample size and limitations.
- Local reproducibility documented. No claim of customer ROI until actually measured.

See discussion in docs/meetings and the QA plan.
