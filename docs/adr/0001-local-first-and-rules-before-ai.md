# ADR 0001 — Local-first pilot, deterministic reconciliation before AI
Date: 2026-12-18 • Status: proposed baseline, learner review due

Context: incorrect amounts or unauthorized actions are unacceptable; the learner also needs a reproducible setup without mandatory cloud/API cost.

Decision: create a small local API, deterministic ledger rules and fixture before model integration. Use Python/FastAPI and PostgreSQL; React is the target UI. Use a mock LLM adapter until real provider choice is reviewed. Retrieval is limited to approved policy documents.

Alternatives: AI-first chatbot (fast demo, weak evidence); end-to-end cloud-first (more infra complexity and potential cost); training a foundation model (not justified).

Consequences: initial release does not demonstrate deep learning; clear boundaries support eventual production-style evaluation. Revisit when working R1 data and API evidence exists.
