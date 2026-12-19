# Fictional pilot policy library
All entries are fabricated for this simulation and must not be treated as real banking guidance. Each has stable ID, version 1.0 and scope = analyst.

## POL-001 — Missing settlement (v1.0)
Flag an invoice with no matching settlement. Verify source completeness and settlement window before asking a human operations analyst to investigate. Do not create or initiate a payment.

## POL-002 — Amount discrepancy (v1.0)
Compare posted and expected amounts in integer minor units. Retain the signed discrepancy and source evidence. The analyst must verify fee/refund explanations; draft AI text may not alter the underlying amount.

## POL-003 — Duplicate settlement (v1.0)
Quarantine multiple settlement records for one invoice. Retain all source IDs. No model or automated process may select one record and hide the others. Escalate to analyst review.

## POL-004 — Unexpected settlement (v1.0)
If a settlement references an invoice absent from the approved order dataset, classify it as unexpected and verify source scope. Never fabricate an invoice.

## POL-005 — AI assistance (v1.0)
AI may summarize approved evidence, retrieve and quote policy references, and suggest a human next step. It may not adjust amounts, initiate transactions, self-approve exceptions or answer unsupported questions as facts.

## POL-006 — Privacy (v1.0)
Only approved, minimal data enters the model. Remove mock personal identifiers when not needed. An analyst sees data only within their permitted scope.

## POL-007 — Review and audit (v1.0)
A human analyst records a decision through an authenticated workflow. Review evidence and actor are retained. The AI answer remains a draft until human action.

## POL-008 — Failure handling (v1.0)
For provider timeouts, invalid output or missing evidence, return an explicit unavailable/abstain result and a trace ID. Preserve structured deterministic evidence and allow later retry.
