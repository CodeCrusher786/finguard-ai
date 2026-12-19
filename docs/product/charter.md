# Project charter | FG-CHARTER-001
Status: proposed baseline • Date: 2026-12-18 • Sponsor: simulated client Operations Director

## Engagement
Fictional client **Northstar Retail Operations** reconciles its order ledger with settlements and investigates exceptions. Analysts currently jump between CSV files, SQL queries and policy PDFs. Their goal is a controlled reconciliation and investigation workbench, not an autonomous financial decision-maker.

## Expected business value
- Detect missing, unexpected, duplicate and amount-mismatch settlements reproducibly.
- Give analysts evidence-linked explanations, citations and explicit uncertainty.
- Reduce manual lookup effort; measure against a baseline rather than claiming a saving.
- Provide a secured, auditable, tested pilot that a client can inspect.

## Scope and release milestones
- R0 — Engineering foundation: API structure, local environment, schema, fixture and test harness.
- R1 — Deterministic pilot: upload, reconcile and review exceptions via API and UI.
- R2 — AI pilot: retrieval, structured explanation, evaluation, abstention and human approval.
- R3 — Demonstration release: security testing, CI, monitoring, incident exercise and handover.

Out of scope: moving money, processing live card/customer data, connecting to a real client, training a foundation model, certifying regulatory compliance. Optional paid cloud/model services require separate approval and a budget. Local/mocked mode is the default.

## Team simulation
The learner is responsible for discovery, design proposals, implementation, test evidence, deployment preparation and handoff. The assistant simulates Product Owner, Engineering Lead, Data Engineer, AI Architect, QA, Security, Platform, Client and Hiring Panel. These are educational roles, not real staff or employer relationships.
