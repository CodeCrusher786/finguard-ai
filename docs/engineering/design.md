# System design | FG-TDD-001
Status: proposal • Review required before changes

```mermaid
flowchart LR
  I[Invoice and settlement inputs] --> V[Validate / normalize]
  V --> DB[(PostgreSQL)]
  DB --> R[Deterministic reconciliation]
  R --> Q[Exceptions and evidence]
  D[Approved policy documents] --> X[Versioned retrieval index]
  Q --> A[Investigation workflow]
  X --> A
  A --> L[LLM adapter]
  L --> E[Schema, citations and policy validation]
  E --> H[Human analyst review]
  Q --> API[FastAPI]
  H --> API
  API --> UI[React and TypeScript]
  API --> LOG[Structured logs and trace IDs]
```

## Contracts
- GET /health: liveness response with service and version; HTTP 200 when reachable. Separate readiness endpoint planned for dependencies.
- POST /runs: create idempotent reconciliation run from authorized inputs; return run ID.
- GET /runs/{run_id}: state, counts and dataset version.
- GET /runs/{run_id}/exceptions: paginated, filterable records.
- GET /exceptions/{exception_id}: deterministic evidence.
- POST /exceptions/{exception_id}/investigate: cited, structured draft or abstain.
- POST /exceptions/{exception_id}/review: authenticated human action; no money movement.

## Data model
orders(invoice_id, invoice_date, currency, expected_amount_minor, file_digest)
settlements(settlement_id, invoice_id, settled_at, currency, settled_amount_minor, file_digest)
runs(run_id, dataset_version, status, idempotency_key, started_at, ended_at)
exceptions(exception_id, run_id, invoice_id, category, delta_minor, evidence, status)
policy_docs(doc_id, version, title, text, access_scope)
investigations(investigation_id, exception_id, model_version, prompt_version, citation_ids, verdict, trace_id)
audit_events(event_id, actor, action, target_id, timestamp, outcome)

## Critical boundaries
- Reconciliation logic is ordinary deterministic code (AI is downstream).
- Document text is untrusted; no arbitrary SQL, shell execution, model-controlled network or write tools.
- Begin with a deterministic mock provider. Real LLM integration is optional until keys and budget are approved.
- Never commit secrets; run and deployment details belong in the runbook.
- Every nontrivial design change gets an ADR (architecture decision record).
