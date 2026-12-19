# Enterprise AI engineering competency standard

**Source:** Ten anonymized role descriptions supplied during December 2026 training. This is the planned competency scope for a simulated portfolio project, not a statement of employment, seniority, or completed capability. Do not use client names, confidential records, recruiter details, or production credentials in this public repository.

## Delivery strategy

- **Immediate hire-ready path:** complete the existing FinGuard vertical slice first: Python/FastAPI, SQL and PostgreSQL, React/TypeScript, Git/PRs, deterministic business rules, RAG, structured LLM outputs, agent orchestration, evaluation, testing and deployment. Start with FDE-001 and progress by prerequisites in the original live tracker.
- **Enterprise depth:** add Java, Spring, MCP, long-term memory, data cleansing, Google ADK, cloud architecture, provider selection, operational controls and stakeholder delivery through the extension work. Start independent extension tasks when their dependencies are complete, rather than waiting for every foundation issue to close.
- **No tool-only learning:** each assignment requires authored code or a concrete architecture/delivery artifact, tests or measured evaluation, a PR and a live explanation. Demonstrate skills by explaining tradeoffs, debugging and changing the code without relying on generated answers.
- **Senior skill coverage is the stretch standard, not a claim to senior years of experience.** Senior roles can require substantial professional tenure, leadership and production responsibilities which a lab cannot substitute for. Apply to positions matching actual experience, eligibility and location.
- **Cost/security:** use synthetic data and local/free tooling first. Hosted model subscriptions, cloud deployments and proprietary services require explicit budget/access approval. If a product is unavailable, distinguish design, mock, dry run, and live integration; do not count alternatives as proof of experience with a named platform.

## Ten-role traceability

| Advertised job family | Baseline/extension | Proof to produce |
|---|---|---|
| 1. Agentic AI / LLM engineer (Java + Python) | FDE-013–017, EXT-001–007, 010–011 | Java concurrent backend, Python agent harness, prompt/context, memory, secure MCP, benchmark and fault test |
| 2. AI data analysis, cleansing, pipeline automation | FDE-003–006, 021; EXT-008–009 | Python/SQL batch, quality rules, Claude/LLM structured corrections, review, audit, accuracy |
| 3. Agentic AI engineer (hybrid) | FDE-011–019; EXT-004–007, 012 | End-to-end RAG agent; no additional hard skills specified in the posting |
| 4. AI full-stack engineer | FDE-008–009, 013–015; EXT-001–003, 006, 011, 018 | Java/Python services, React and Angular comparison, LangGraph/RAG UI, AI-assisted SDLC evidence |
| 5. Senior AI engineer (Python, GenAI, RAG, LangChain, architecture) | FDE-011–019, 024, 028; EXT-010, 015–016 | RAG evaluation, scalable provider architecture, cost and quality tradeoffs |
| 6. Agentic AI engineer (Python/JS/TS, Gemini, coding tools) | FDE-008, 013, 023; EXT-003, 006, 010, 012, 018 | Gemini-compatible adapter, embeddings, REST and Git/CI, debugging and genuine contributor evidence |
| 7. GCP AI engineer (Google ADK mandatory) | FDE-015–019, 023–026; EXT-007, 010, 012–013, 016 | Google ADK implementation, Vertex architecture, GCP data/compute/storage, Java/Python/MCP, multi-agent testing and security |
| 8. AI engineer / architecture and technical leadership | FDE-018, 024–030; EXT-010, 015–017, 021 | Cloud comparison, discovery/sizing, build-v-buy, model choice, training/inference, drift, proposal and demo |
| 9. Lead GenAI engineer (Java, React, Azure) | FDE-008–009, 021–026; EXT-001–003, 011, 014, 016, 018–019 | Spring+React, Azure/AKS/OpenShift, GraphQL, auth, telemetry queries, CI/CD, regulated-domain simulation |
| 10. Lead AI engineer (capital formation) | FDE-021–030; EXT-009, 020–021 | Document workflow, shared platform migration, acceptance and regression, operational review, four-person simulated POD and stakeholder communication |

## Skills and engineering work

### EXT-001 — Java engineering and concurrency
- Skills: Java Core, OOP, collections, exceptions, threads, concurrency, thread safety.
- Build: Implement a typed Java transaction enrichment component; compare sequential vs bounded executor execution, include cancellation/timeouts and deterministic exception handling.
- Acceptance evidence: Source, JUnit tests for concurrent races and error paths, benchmark with machine/setup, architecture decision record (ADR).
- Prerequisites: FDE-001, FDE-002.

### EXT-002 — Spring enterprise backend and integration
- Skills: J2EE concepts, Spring Core/Boot/Batch, REST APIs, microservices, SQL, PostgreSQL, GraphQL.
- Build: Build a Spring Boot service for synthetic document intake/read API; Spring DI and validation, batch job, GraphQL read endpoint, database migrations and OpenAPI contracts; integrate with Python FastAPI via HTTP.
- Acceptance evidence: Java service, contract/integration tests, batch restart/idempotency test, GraphQL queries and cross-service demo.
- Prerequisites: EXT-001, FDE-004, FDE-006.

### EXT-003 — End-to-end AI full stack
- Skills: React 16+ compatibility concepts, React/Angular, JavaScript, TypeScript, HTML/CSS, Next.js, UI widgets, REST, GraphQL.
- Build: Extend React workbench with agent run streaming/state, error and human review views. Build a small Next.js route and Angular read-only comparison widget; design accessible UI and integrate REST and GraphQL.
- Acceptance evidence: React production build, browser demo, Angular/Next.js comparison, Playwright tests, responsive and accessibility checks.
- Prerequisites: FDE-008, EXT-002, FDE-013.

### EXT-004 — Advanced context and prompt engineering
- Skills: Prompt templates, advanced prompt design, context engineering, context windows, dynamic context, token budgets, structured JSON.
- Build: Build configurable system/user templates, retrieval/context ranking and truncation, JSON-schema validated output using model adapters; compare long-context vs selective retrieval on golden inputs.
- Acceptance evidence: Prompt registry/version, fixtures, unit tests for malformed output and injection, measured quality/token/latency comparison.
- Prerequisites: FDE-011, FDE-012, FDE-013.

### EXT-005 — Persistent and retrieval-backed agent memory
- Skills: Short-term, long-term, conversational, persistent and retrieval memory; retention and isolation.
- Build: Implement bounded session context, persisted summaries, opt-in retrieval memory and deletion; test cross-user isolation, stale memory, context budgeting and restart recovery.
- Acceptance evidence: Memory schema, repository code, retention and deletion tests, context trace and privacy ADR.
- Prerequisites: EXT-004, FDE-004.

### EXT-006 — Agent harness and multi-agent orchestration
- Skills: LangChain, LangGraph, reasoning/planning, tool calling, autonomous/semi-autonomous execution, agent harness, state, lifecycle, retries, observability, guardrails.
- Build: Build a bounded planner/retriever/verifier workflow with typed tools, checkpoints, deadlines, max steps, retries, cancellation, failure recovery and approval for write actions; capture traces, never expose hidden chain-of-thought.
- Acceptance evidence: Runnable LangGraph harness, state diagram, fault-injection tests, trace replay, success/abstain and human approval evidence.
- Prerequisites: EXT-004, EXT-005, FDE-015.

### EXT-007 — Secure MCP tool integration
- Skills: MCP Model Context Protocol, secure enterprise tool calling, API/database/knowledge connectors, authentication, authorization and audit.
- Build: Implement a local MCP server/client exposing allowlisted read-only synthetic ledger and document tools; schema validation, least privilege, timeouts, deny unknown tools and log redacted audit events. Add separate approved action simulation.
- Acceptance evidence: MCP configuration/source, integration tests, permission-denial demonstration, threat model and approval trace.
- Prerequisites: EXT-006, FDE-019.

### EXT-008 — Data engineering and data quality pipelines
- Skills: Python, SQL, ETL/ELT, Pandas, Polars, PySpark, profiling, cleansing, standardization, data quality, API/DB integration.
- Build: Ingest dirty synthetic CSV/JSON records through profiling, canonical mapping, duplicate handling, schema and rule checks, quarantine and idempotent database loads. Implement comparable Pandas/Polars transforms and PySpark batch on synthetic input.
- Acceptance evidence: ETL implementation, SQL reconciliation, quality reports, reproducible comparison, invalid input and retry tests.
- Prerequisites: FDE-003, FDE-004, FDE-005.

### EXT-009 — LLM-assisted data cleansing and human review
- Skills: Claude API or other LLM, classification/correction structured JSON, error handling, human review, audit trails, accuracy.
- Build: Use validated structured candidate corrections for ambiguous rows; require reviewer approval for changes, preserve source and versioned before/after audit, compare against deterministic baseline and labeled data.
- Acceptance evidence: Correction service, human queue integration tests, per-class precision/recall and accuracy, measured abstentions and audit examples.
- Prerequisites: EXT-008, EXT-004, EXT-005.

### EXT-010 — Provider, embedding and retrieval evaluation
- Skills: OpenAI, Anthropic Claude, Gemini, Azure OpenAI, LangChain, embeddings, pgvector, FAISS, Chroma, Pinecone, Weaviate, commercial/open models.
- Build: Create provider-neutral Python adapters and embedding retrieval harness; run available local providers and FAISS/Chroma/pgvector; evaluate hosted alternatives in approved sandbox or label design-only; measure recall@k, answer quality, token cost and latency.
- Acceptance evidence: Adapter contract tests, retrieval benchmark, reproducible config/model version manifest, provider/vector store selection ADR.
- Prerequisites: FDE-012, FDE-017, EXT-004.

### EXT-011 — Java-based LLM integration
- Skills: Spring AI, LangChain4j, Java/Python interoperability, reusable LLM components.
- Build: Integrate the Java Spring backend with one Java-native LLM framework and compare the other through a small adapter spike; enforce JSON output, timeout, retries and shared contracts.
- Acceptance evidence: Java source and integration tests, framework comparison, parity checks against Python adapter.
- Prerequisites: EXT-002, EXT-010.

### EXT-012 — Google ADK and Vertex AI agent architecture
- Skills: Google Agent Development Kit (mandatory in one ad), GCP Vertex AI, Gemini, multi-agent architecture, MCP, Python/Java integration, RAG.
- Build: Implement the same bounded investigation as a Google ADK agent using available local/approved model; integrate MCP and retrieval, compare orchestration with LangGraph, plan Vertex deployment and Java service integration.
- Acceptance evidence: Runnable ADK workflow and test traces or explicit blocked runtime; architecture comparison; model and tools config without secrets.
- Prerequisites: EXT-006, EXT-007, EXT-010.

### EXT-013 — GCP data and deployment platform
- Skills: Vertex AI, BigQuery, Cloud Run, GKE, Cloud Functions, Cloud Storage, CI/CD, scalable deployment.
- Build: Create deployment manifests/reference infrastructure and a synthetic batch export for BigQuery; package Cloud Run service, GKE manifests, Cloud Storage document ingestion and Cloud Functions event handler. Execute locally first and deploy only to approved sandbox.
- Acceptance evidence: Container and manifests, smoke/rollback tests, cost budget and IAM checklist, actual sandbox results or labeled dry run.
- Prerequisites: EXT-012, FDE-022, FDE-023.

### EXT-014 — Azure enterprise AI and identity
- Skills: Azure, Azure OpenAI, Azure AI Foundry, AKS, OpenShift, OAuth 2.0, Entra ID, AuthN/AuthZ, regulated PII.
- Build: Build standard OIDC/OAuth2 role-based access with local test identity; prepare Azure/AKS/OpenShift manifests and Azure model configuration; isolate tenant data and compare Entra deployment architecture.
- Acceptance evidence: Authorization tests, mock identity demonstration, manifest validation, secrets/redaction checks, sandbox or dry-run evidence.
- Prerequisites: EXT-007, EXT-010, FDE-022.

### EXT-015 — Multi-cloud solution architecture and platform choice
- Skills: AWS/Azure/GCP, reference architectures, build vs buy, data/train/inference integration, architecture sizing, governance.
- Build: Design AWS equivalent (compute, storage, data, model, identity), compare three clouds using requirements and cost assumptions; implement a minimal portable container deployment, document least privilege and data boundaries.
- Acceptance evidence: Architecture diagrams, decision matrix, estimate assumptions, portable smoke test and design review.
- Prerequisites: EXT-013, EXT-014, FDE-027.

### EXT-016 — MLOps/LLMOps and operational telemetry
- Skills: GitHub Actions, Git, Docker, Artifactory, CI/CD for models, versioning, drift detection, token-cost tracking, Splunk, Azure KQL, Grafana, Dynatrace.
- Build: Extend CI to test both languages, contracts and model/eval changes; build Docker artifacts, exercise registry promotion (Artifactory local/demo or dry-run), add model/config versions, latency/error/token dashboards and drift alerts. Write sample Splunk/KQL queries and instrument Grafana/Dynatrace-compatible metrics.
- Acceptance evidence: CI logs and version manifest, metrics/dashboard, queries, alert replay, rollback exercise; clearly label tool-specific dry runs.
- Prerequisites: FDE-023, FDE-024, EXT-010.

### EXT-017 — ML, computer vision and model selection
- Skills: AI/ML, computer vision, data science experimentation, model training/inference, open-source, fine-tuned and commercial models.
- Build: Create synthetic scanned invoice images; evaluate OCR/vision extraction, train a lightweight classification baseline, compare with LLM or available open model and explore a small fine-tuning experiment if resources permit; separate validation/test splits.
- Acceptance evidence: Dataset provenance, metrics and confusion matrix, code, inference benchmark and model card; record resource constraints or unexecuted experiments.
- Prerequisites: FDE-018, FDE-028, EXT-010.

### EXT-018 — AI-assisted SDLC and developer collaboration
- Skills: AIDLC AI delivery POD, VS Code, GitHub Copilot, Cursor, Claude Code, Devin, Windsurf, Antigravity, Microsoft 365 Copilot, Git/GitHub, debugging, open source, Agile/Scrum.
- Build: Maintain real branch/PR/review/test cycles; use approved available assistants for code, documentation, analysis and decision support; record actual usage and compare selected tools/workflows. Prepare a small public contribution only where appropriate; paid/unavailable tools receive evaluation plans.
- Acceptance evidence: AI-tool usage evidence and human review checklist, issue/PR links, debugging log, sprint notes, contribution or labeled proposal. Never invent usage percentage.
- Prerequisites: FDE-023, EXT-016.

### EXT-019 — Synthetic healthcare and regulated workflow
- Skills: Utilization management, prior authorization, care management, insurance, PII, human review, compliance.
- Build: Adapt shared workflow to fictional prior-authorization document completeness and routing; no clinical determinations; enforce reviewer authority, de-identification, role scopes and audit; compare insurance and financial service needs.
- Acceptance evidence: Fictional dataset, requirements/ADR, synthetic UAT and security tests, audit demo, compliance limitations.
- Prerequisites: EXT-006, EXT-009, EXT-014.

### EXT-020 — Capital formation and document automation
- Skills: Capital formation, capital markets, private equity, investment banking document processing, workflow automation, migration to shared AI platform.
- Build: Process fictional fundraise document metadata and completeness, extract with citations, route for human review; migrate two isolated demo workflows to shared adapters/tools with compatibility tests.
- Acceptance evidence: Synthetic document set, migration plan/rollback, quality and regression report, stakeholder acceptance demo; no financial advice or real data.
- Prerequisites: EXT-006, EXT-009, EXT-015, FDE-027.

### EXT-021 — FDE delivery, leadership and production readiness
- Skills: Client discovery, prioritization, sizing, roadmap, proposals/RFP, pre-sales, architecture, lead a four-person distributed POD, weekly assignments/coaching, reviews, risks/dependencies/tradeoffs, production support.
- Build: Simulate stakeholder workshop and four-person team across time zones; produce business outcomes, acceptance criteria, estimates, RFP response, demo, weekly plan, code/design review, status/risk report, runbook, incident/postmortem and handover. Score candidate's actual technical execution and responsible delivery.
- Acceptance evidence: Discovery minutes, scope/effort/roadmap, review records, quality gates, status report, customer demo, incident evidence and interview assessment. Clearly mark people/client as simulated.
- Prerequisites: EXT-015, EXT-016, EXT-019, EXT-020, FDE-030.


## Competency review and interview gate

Use one record per ticket:
1. Explain the requirement and clarify ambiguity.
2. Design data contracts, failure behavior, component boundaries and security.
3. Write/review code; demonstrate independently running tests and debugging.
4. Attach commands, output and reproducible numbers; document limitations and costs.
5. Present a five-minute client-facing demo and defend two design alternatives in technical interview questions.

Score **0** not started, **1** explained, **2** built with guidance, **3** independently built/tested, **4** can diagnose, optimize and defend tradeoffs with evidence. Target 3 for every available core skill and 4 in the main Applied AI/FDE vertical; do not silently mark unavailable products as practiced. A role-specific expectation for 90% weekly AI tool usage is not a universal requirement; collect real usage if available rather than claiming that number. The simulated team members and business clients are fictional.

## Working sequence
- S01–S02: working deterministic application; API and browser tests.
- S03–S04: RAG/agent MVP, evaluation and security review; start extensions with completed prerequisites.
- S05–S06: staging, release rehearsal, interview evidence.
- E01: Java and full stack; E02: agent depth; E03: data and provider depth; E04: cloud/ADK; E05: operations, ML and AI-SDLC; E06: domains and FDE leadership. These are competency phases, not a guaranteed calendar or completed milestones.

Use [live GitHub Issues](https://github.com/CodeCrusher786/finguard-ai/issues) through the repository's Issues tab and the [extension tracker](../../project/EXTENSION_TRACKER.md) to assess progress. Use the original baseline independently.
