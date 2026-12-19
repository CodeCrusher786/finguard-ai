# Engineering backlog baseline

> Current status in this file is the initial state only. After issue import, use GitHub Issues and PRs, not this file, for live status.

## Current assignment: FDE-001 (READY)
Review the [kickoff](../docs/meetings/2026-12-18-kickoff.md), answer discovery questions and implement the first ticket. No development tickets are done.

| ID | Sprint | Title | Priority | Initial status | Hours | Dependencies |
|---|---|---|---|---|---:|---|
| FDE-001 | S01 | Backend liveness endpoint | P0 | ready | 3 | — |
| FDE-002 | S01 | Development dependency and API conventions | P1 | backlog | 3 | FDE-001 |
| FDE-003 | S01 | Synthetic ledger ingestion and schema validation | P0 | backlog | 5 | FDE-002 |
| FDE-004 | S01 | PostgreSQL data model and migrations | P0 | backlog | 5 | FDE-003 |
| FDE-005 | S01 | Reconciliation engine and deterministic tests | P0 | backlog | 6 | FDE-003, FDE-004 |
| FDE-006 | S02 | Runs API and idempotency | P0 | backlog | 5 | FDE-005 |
| FDE-007 | S02 | Exception listing and detail contracts | P0 | backlog | 4 | FDE-006 |
| FDE-008 | S02 | React/TypeScript analyst workbench | P1 | backlog | 6 | FDE-007 |
| FDE-009 | S02 | API and Playwright regression harness | P1 | backlog | 5 | FDE-008 |
| FDE-010 | S02 | R1 deterministic pilot UAT and demo | P0 | backlog | 4 | FDE-009 |
| FDE-011 | S03 | Policy ingestion and chunking | P0 | backlog | 4 | FDE-010 |
| FDE-012 | S03 | Lexical and pgvector retrieval baseline | P0 | backlog | 6 | FDE-011 |
| FDE-013 | S03 | LLM adapter and structured output contract | P0 | backlog | 5 | FDE-012 |
| FDE-014 | S03 | Investigation endpoint with abstention | P0 | backlog | 6 | FDE-013 |
| FDE-015 | S03 | Controlled agent workflow and review gate | P0 | backlog | 6 | FDE-014 |
| FDE-016 | S04 | Golden evaluation dataset | P0 | backlog | 5 | FDE-015 |
| FDE-017 | S04 | AI regression evaluator and quality report | P0 | backlog | 6 | FDE-016 |
| FDE-018 | S04 | Model/configuration experiment | P1 | backlog | 5 | FDE-017 |
| FDE-019 | S04 | Security review and adversarial test cases | P0 | backlog | 5 | FDE-015, FDE-017 |
| FDE-020 | S04 | R2 AI pilot review and client UAT | P0 | backlog | 4 | FDE-018, FDE-019 |
| FDE-021 | S05 | Human review and audit integration | P0 | backlog | 6 | FDE-020 |
| FDE-022 | S05 | Container and local staging | P1 | backlog | 6 | FDE-021 |
| FDE-023 | S05 | CI application tests and AI evaluation gate | P0 | backlog | 5 | FDE-022 |
| FDE-024 | S05 | Observability and cost/latency measurement | P1 | backlog | 5 | FDE-023 |
| FDE-025 | S05 | R3 staging approval and release rehearsal | P0 | backlog | 4 | FDE-024 |
| FDE-026 | S06 | Incident drill and postmortem | P1 | backlog | 5 | FDE-025 |
| FDE-027 | S06 | Forward deployment client change request | P1 | backlog | 5 | FDE-025 |
| FDE-028 | S06 | Final benchmark and limitations report | P1 | backlog | 5 | FDE-026, FDE-027 |
| FDE-029 | S06 | Handover documentation and release v0.1.0 | P0 | backlog | 5 | FDE-028 |
| FDE-030 | S06 | Mid-level FDE interview assessment | P1 | backlog | 4 | FDE-029 |

## Milestones
- S01: local engineering foundation.
- S02: rules-only R1 pilot.
- S03: RAG and agent workflow.
- S04: evaluated R2 AI pilot.
- S05: deployable R3 rehearsal.
- S06: simulated release, client change and interviews.

Estimates are planning estimates, not actual hours. Work in dependency order; only mark a ticket Done after acceptance.
