# Enterprise extension tracker

> Live GitHub Issues are the status source of truth. This index records stable identifiers and dependencies, not mutable status labels. All assignments were created in backlog; advance only after prerequisites, coding and review.

- [All 21 enterprise extension issues](https://github.com/CodeCrusher786/finguard-ai/issues?q=is%3Aissue%20label%3A%22enterprise-extension%22)
- [Original 30-ticket tracker](LIVE_TRACKER.md)
- [10-role competency and evidence matrix](../docs/training/enterprise-role-coverage.md)
- [Machine-readable scope](extension-backlog.json)

## E01 — Java and full stack

| Ticket | Deliverable | Prerequisites |
|---|---|---|
| [EXT-001](https://github.com/CodeCrusher786/finguard-ai/issues/32) | Java engineering and concurrency | FDE-001, FDE-002 |
| [EXT-002](https://github.com/CodeCrusher786/finguard-ai/issues/36) | Spring enterprise backend and integration | EXT-001, FDE-004, FDE-006 |
| [EXT-003](https://github.com/CodeCrusher786/finguard-ai/issues/33) | End-to-end AI full stack | FDE-008, EXT-002, FDE-013 |

## E02 — Agentic AI depth

| Ticket | Deliverable | Prerequisites |
|---|---|---|
| [EXT-004](https://github.com/CodeCrusher786/finguard-ai/issues/35) | Advanced context and prompt engineering | FDE-011, FDE-012, FDE-013 |
| [EXT-005](https://github.com/CodeCrusher786/finguard-ai/issues/34) | Persistent and retrieval-backed agent memory | EXT-004, FDE-004 |
| [EXT-006](https://github.com/CodeCrusher786/finguard-ai/issues/37) | Agent harness and multi-agent orchestration | EXT-004, EXT-005, FDE-015 |
| [EXT-007](https://github.com/CodeCrusher786/finguard-ai/issues/39) | Secure MCP tool integration | EXT-006, FDE-019 |

## E03 — Data engineering and providers

| Ticket | Deliverable | Prerequisites |
|---|---|---|
| [EXT-008](https://github.com/CodeCrusher786/finguard-ai/issues/38) | Data engineering and data quality pipelines | FDE-003, FDE-004, FDE-005 |
| [EXT-009](https://github.com/CodeCrusher786/finguard-ai/issues/41) | LLM-assisted data cleansing and human review | EXT-008, EXT-004, EXT-005 |
| [EXT-010](https://github.com/CodeCrusher786/finguard-ai/issues/40) | Provider, embedding and retrieval evaluation | FDE-012, FDE-017, EXT-004 |
| [EXT-011](https://github.com/CodeCrusher786/finguard-ai/issues/42) | Java-based LLM integration | EXT-002, EXT-010 |

## E04 — Cloud and Google ADK

| Ticket | Deliverable | Prerequisites |
|---|---|---|
| [EXT-012](https://github.com/CodeCrusher786/finguard-ai/issues/43) | Google ADK and Vertex AI agent architecture | EXT-006, EXT-007, EXT-010 |
| [EXT-013](https://github.com/CodeCrusher786/finguard-ai/issues/44) | GCP data and deployment platform | EXT-012, FDE-022, FDE-023 |
| [EXT-014](https://github.com/CodeCrusher786/finguard-ai/issues/45) | Azure enterprise AI and identity | EXT-007, EXT-010, FDE-022 |
| [EXT-015](https://github.com/CodeCrusher786/finguard-ai/issues/46) | Multi-cloud solution architecture and platform choice | EXT-013, EXT-014, FDE-027 |

## E05 — MLOps, ML and AI-assisted SDLC

| Ticket | Deliverable | Prerequisites |
|---|---|---|
| [EXT-016](https://github.com/CodeCrusher786/finguard-ai/issues/47) | MLOps/LLMOps and operational telemetry | FDE-023, FDE-024, EXT-010 |
| [EXT-017](https://github.com/CodeCrusher786/finguard-ai/issues/50) | ML, computer vision and model selection | FDE-018, FDE-028, EXT-010 |
| [EXT-018](https://github.com/CodeCrusher786/finguard-ai/issues/51) | AI-assisted SDLC and developer collaboration | FDE-023, EXT-016 |

## E06 — Regulated domains and FDE leadership

| Ticket | Deliverable | Prerequisites |
|---|---|---|
| [EXT-019](https://github.com/CodeCrusher786/finguard-ai/issues/49) | Synthetic healthcare and regulated workflow | EXT-006, EXT-009, EXT-014 |
| [EXT-020](https://github.com/CodeCrusher786/finguard-ai/issues/48) | Capital formation and document automation | EXT-006, EXT-009, EXT-015, FDE-027 |
| [EXT-021](https://github.com/CodeCrusher786/finguard-ai/issues/52) | FDE delivery, leadership and production readiness | EXT-015, EXT-016, EXT-019, EXT-020, FDE-030 |

## Priority and status

Start with [FDE-001](https://github.com/CodeCrusher786/finguard-ai/issues/1) and the original vertical slice. Mark an extension ready only after prerequisite work is reviewed. Each issue specifies skills, implementation, acceptance, and evidence. Use actual environment results; distinguish local implementation, mock, dry run, or live cloud/hosted integration. Training does not establish professional seniority or guarantee eligibility.
