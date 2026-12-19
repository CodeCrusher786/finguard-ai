# FinGuard AI — End-to-End Engineering Training Playbook
**Engineer:** Assigned learner | **Program:** 30-day simulated enterprise engineering engagement

## 1. Project charter
You are the engineer assigned to FinGuard AI, a portfolio-grade financial reconciliation and AI investigation platform. The simulated product owner requests a system that identifies missing or mismatched settlements, gives evidence-backed explanations, and helps an analyst review exceptions. This is a learning project, not employment, a regulated financial product, or a production system for a real client. Use public and synthetic data only.

**Business goals**
- Reconcile retail invoice totals against a synthetic settlement feed; flag missing, extra, duplicate, late and incorrect amounts.
- Provide deterministic, reproducible numeric calculations. An LLM must never calculate or change balances or approve financial actions.
- Retrieve relevant internal-style policy/runbook documents and give an evidence-linked AI explanation of the exception.
- Protect sensitive data, measure AI quality, and block regressions from release.
- Deploy a small working pilot, monitor it, and demonstrate incident resolution.

**Simulated team and responsibilities**
| Role | Responsibility |
|---|---|
| Product Owner | Requirements, prioritization, acceptance and demo feedback |
| Engineering Lead | Sprint planning, architecture, PR reviews, tradeoffs and mentoring |
| Data Engineer | Ingestion, schema, data validation and reconciliation |
| AI/ML Engineer | Retrieval, anomaly models, agents and prompts |
| QA / AI Evaluation Engineer | Test plan, gold datasets, regression and release gates |
| Security Engineer | Threat modeling, PII handling, access controls review |
| Platform Engineer | Containers, CI/CD, staging deployment, monitoring |
| Hiring Panel | Coding, SQL, system design, project walkthrough and behavioral interviews |

The assistant simulates these stakeholders and reviews the evidence you provide or that is accessible in the connected project repo. You implement the tasks; the lead helps debug and reviews rather than silently doing the work for you.

## 2. Tools and learning links
Choose **one** primary stack. Avoid learning three clouds or multiple equivalent frameworks in the first month.

| Area | Learn / use | Direct resource |
|---|---|---|
| IDE and version control | VS Code; GitHub | [VS Code](https://code.visualstudio.com/) · [New GitHub repository](https://github.com/new) |
| Programming | Python, venv, exceptions, typing | [Python tutorial](https://docs.python.org/3/tutorial/index.html) |
| Backend | FastAPI, validation and endpoints | [FastAPI first steps](https://fastapi.tiangolo.com/tutorial/first-steps/) |
| Data | UCI retail, pandas | [Dataset](https://archive.ics.uci.edu/dataset/352/online%2Bretail) · [pandas merge](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.merge.html) |
| SQL & vector storage | PostgreSQL, pgvector | [PostgreSQL tutorial](https://www.postgresql.org/docs/current/tutorial.html) · [pgvector](https://github.com/pgvector/pgvector) |
| ML | Scikit-learn | [IsolationForest](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html) |
| LLM engineering | RAG, agents, evaluation, monitoring | [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) · [Course](https://datatalks.club/courses/llm-zoomcamp) |
| LLM execution | One model provider, or local Ollama | [Ollama structured outputs](https://github.com/ollama/ollama/blob/main/docs/capabilities/structured-outputs.mdx) |
| Workflow | LangGraph | [LangGraph workflows and agents](https://langchain-ai.github.io/langgraph/concepts/agentic_concepts/) |
| QA | Pytest, DeepEval | [Pytest](https://docs.pytest.org/en/stable/getting-started.html) · [DeepEval quickstart](https://deepeval.com/docs/getting-started) · [RAG evals](https://deepeval.com/docs/getting-started-rag) |
| Security | OWASP guidance | [OWASP GenAI Security Project](https://genai.owasp.org/) |
| UI | Streamlit | [Streamlit quickstart](https://docs.streamlit.io/get-started) |
| DevOps | Docker Compose, GitHub Actions | [Compose](https://docs.docker.com/compose/gettingstarted/) · [Python CI](https://docs.github.com/en/actions/tutorials/build-and-test-code/python) |
| Observability | Structured logs; optional Langfuse | [Langfuse tracing](https://langfuse.com/docs/observability/overview) |
| Cloud (optional) | AWS ECS/Fargate for staging | [AWS staging and cleanup guide](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/getting-started-fargate.html) |

Additional tracks after the first project: [Data Engineering Zoomcamp](https://datatalks.club/docs/courses/data-engineering-zoomcamp/), [Machine Learning Zoomcamp](https://datatalks.club/docs/courses/ml-zoomcamp/), [MLOps Zoomcamp](https://datatalks.club/docs/courses/mlops-zoomcamp/). Course materials are free; hosted APIs and cloud services may cost money. Start locally and use budget alerts and cleanup if you deploy. No need to enroll in all courses before building.

## 3. System architecture and data contract

    Public invoice data -> ingestion -> validate -> canonical ledger (PostgreSQL)
    Synthetic settlement feed -------------> reconciliation rule engine
                                                |
                                  exceptions + evidence + trace ID
                                                |
                  policy docs -> embeddings -> pgvector -> investigation agent
                                                |
                                 structured explanation + analyst review
                                                |
                FastAPI / Streamlit -> pytest + LLM evaluations -> CI gate
                                                |
                          staging deployment, monitoring, incident log

### Real data source and simulation boundary
[UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online%2Bretail) contains 541,909 retail transaction rows. It is historical UK retail invoice-line data, not a settlement ledger. Download it locally, credit its source and check its license before redistribution. Start with an explicitly documented date-range or seeded sample. Remove CustomerID and free-text fields not needed for this exercise. Aggregate invoice lines by InvoiceNo using decimal arithmetic or integer minor units; preserve cancellation/refund behavior (an invoice number beginning with C indicates cancellation) and document any filters. Derive a second, synthetic settlement feed using a reproducible RNG seed. Never present these simulated settlements as authentic bank or payment-processor data.

**Schemas**
- orders: invoice_id (primary key after aggregation), invoice_date, currency, expected_amount_minor, source_file_hash
- settlements: settlement_id (primary key), invoice_id, settled_amount_minor, currency, settled_at, source_file_hash
- reconciliation_runs: run_id, dataset_version, started_at, ended_at, status, idempotency_key
- exceptions: exception_id, run_id, invoice_id, type, delta_minor, evidence_json, status
- documents: doc_id, version, title, body, access_scope
- investigations: investigation_id, exception_id, model_version, prompt_version, citation_ids, verdict, created_at, trace_id

Baseline assumption: one expected settlement per invoice, GBP, exact minor-unit comparison; ambiguous duplicates are quarantined. Multi-payment, exchange rates, refunds, partial payments and net fees require explicit requirements and belong in stretch features.

### API contracts
- GET /health -> API readiness indicator
- POST /runs -> create reconciliation run from controlled sample/approved file inputs
- GET /runs/{run_id} -> status and counts
- GET /runs/{run_id}/exceptions -> filter by type and status, paginated
- GET /exceptions/{exception_id} -> deterministic evidence
- POST /exceptions/{exception_id}/investigate -> evidence-backed structured explanation
- POST /exceptions/{exception_id}/review -> an explicitly authenticated analyst records a decision (no movement of money)
- GET /metrics or local dashboard -> runtime, failures, quality and cost metrics (do not expose private data)

### Expected first-test fixture (GBP, pounds shown)
Orders: A1=100.00; A2=200.00; A3=75.00; A4=50.00.
Settlements: A1=100.00; A2=195.00; A4=50.00 twice (two distinct settlement IDs); A5=40.00.
Expected: A1 MATCH; A2 AMOUNT_MISMATCH (settlement minus expected = -5.00); A3 MISSING_SETTLEMENT; A4 DUPLICATE_SETTLEMENT; A5 UNEXPECTED_SETTLEMENT. Matched=1, exceptions=4. Do not sum ambiguous duplicate settlements or count A5 as an expected invoice. Define exception precedence and handle refunds separately. Create fixture tests before adding an LLM.

## 4. Sprint board — 30 daily engineering tickets
Budget about 6–8 focused hours per day if available. For each ticket: read only the relevant linked material, implement it, run tests, produce proof, open a PR, explain the design out loud. If behind schedule, finish the acceptance criteria instead of pretending the ticket is done.

### Sprint 1 / Days 1–7: Data and API foundations
| Day / ticket | Build task | Acceptance evidence | Interview drill | Resource |
|---|---|---|---|---|
| 01 / FG-001 | Create repo, environment, README, .gitignore, health endpoint; implement first unit test | GET /health returns 200 with JSON; one passing test; no secrets in git | What happens when a client makes a REST request? Explain venv vs Docker. | [FastAPI](https://fastapi.tiangolo.com/tutorial/first-steps/) · [pytest](https://docs.pytest.org/en/stable/getting-started.html) |
| 02 / FG-002 | Inspect dataset, document schema and data license, create small deterministic sample | Reproducible input profile with row/null/duplicate/cancellation counts; private customer ID excluded | What is a data contract? How do you treat bad records? | [UCI](https://archive.ics.uci.edu/dataset/352/online%2Bretail) · [Python](https://docs.python.org/3/tutorial/index.html) |
| 03 / FG-003 | Implement canonical normalization and invoice aggregation; write synthetic settlement generator | Same seed gives same hash; decimal/minor-unit totals; known missing/extra/duplicate/mismatch defects | Why not float? How do you choose a transaction key? | [pandas merge](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.merge.html) |
| 04 / FG-004 | Create PostgreSQL schema, key constraints, run and exception tables | SQL migration applies to fresh DB; duplicate primary key rejected; seed loaded | Primary key vs unique key; JOIN types; ACID and indexes | [PostgreSQL](https://www.postgresql.org/docs/current/tutorial.html) |
| 05 / FG-005 | Write deterministic reconciliation rules; compare source and target | Exact five fixture outcomes; union-of-invoice IDs audited; no false matches from duplicates/null keys | Inner vs FULL OUTER JOIN; how do you reconcile two ledgers? | [pandas merge](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.merge.html) |
| 06 / FG-006 | Implement run/exceptions API, Pydantic contracts, error handling | Valid run and filter; invalid input rejected; nonexistent ID returns 404 | 400 vs 422 vs 500; synchronous vs background jobs | [FastAPI](https://fastapi.tiangolo.com/tutorial/) |
| 07 / FG-007 | Add ingestion idempotency, quarantine and integration tests; sprint demo | Rerun same input without duplicate results; malformed file quarantined; README demo | Tell me about a data quality defect and the evidence you used. | [pytest](https://docs.pytest.org/en/stable/getting-started.html) |

### Sprint 2 / Days 8–14: ML, RAG and investigation workflow
| Day / ticket | Build task | Acceptance evidence | Interview drill | Resource |
|---|---|---|---|---|
| 08 / FG-008 | Engineer numeric features; fit IsolationForest baseline only on training data | Chronological or grouped split, labeled synthetic holdout and rule-only baseline | Supervised vs unsupervised learning; leakage and class imbalance | [IsolationForest](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html) |
| 09 / FG-009 | Compare anomaly detection with deterministic exceptions | Precision/recall/F1 on held-out injected defects; false-positive cases documented; no unsupported improvement claim | Explain precision, recall and threshold tradeoffs for financial analysts. | [ML Zoomcamp](https://datatalks.club/docs/courses/ml-zoomcamp/) |
| 10 / FG-010 | Create 8–12 fictional business policy/runbook documents with stable IDs and versions | Docs include mismatch, duplicate, missing, refund and escalation policies; forbidden actions clear | What is RAG and when is fine-tuning preferable? | [LLM Zoomcamp modules 1–2](https://github.com/DataTalksClub/llm-zoomcamp) |
| 11 / FG-011 | Implement basic lexical retrieval, chunking and pgvector semantic search | Search returns top-k doc IDs and score; known expected docs retrieved; irrelevant query handled | Embedding vs tokenization; cosine similarity; chunk size | [pgvector](https://github.com/pgvector/pgvector) |
| 12 / FG-012 | Build LLM adapter; structured answer schema with citations and abstain | Valid JSON parsed; nonexistent citation rejected; provider timeout yields safe status | Temperature, context window, structured outputs, hallucination | [Ollama outputs](https://github.com/ollama/ollama/blob/main/docs/capabilities/structured-outputs.mdx) |
| 13 / FG-013 | Compare no-retrieval, lexical and vector RAG on same question set | Retrieval hit@k and grounded correctness measured, same model and test set; results saved | How do you debug a RAG failure—retriever or generator? | [LLM Zoomcamp evaluation](https://github.com/DataTalksClub/llm-zoomcamp) |
| 14 / FG-014 | Build LangGraph nodes: load evidence -> retrieve policy -> draft -> validate -> review | Every path terminates, read-only tools, step limit, no arbitrary SQL; 3 live demos | Agent vs workflow; state, retries, bounded execution | [LangGraph](https://langchain-ai.github.io/langgraph/concepts/agentic_concepts/) |

### Sprint 3 / Days 15–21: Evaluation, security and product
| Day / ticket | Build task | Acceptance evidence | Interview drill | Resource |
|---|---|---|---|---|
| 15 / FG-015 | Create golden evaluation dataset with expected facts, citations and refusal cases | 50 reviewed examples split from development examples; documented rubric; target expansion to 100+ | Golden sets, LLM-as-judge, judge bias and human review | [DeepEval RAG](https://deepeval.com/docs/getting-started-rag) |
| 16 / FG-016 | Implement deterministic correctness checks and LLM-assisted faithfulness scoring | Cite-only answers and evidence match tested; fixed judge version; report failures | Explain groundedness, relevance and why one judge can be unreliable. | [DeepEval](https://deepeval.com/docs/getting-started) |
| 17 / FG-017 | Benchmark two models or configurations against same test split | Accuracy, recall@k, p50/p95 latency, cost if applicable; repeated stochastic runs and version manifest | Which model would you choose if cheaper but less accurate? | [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) |
| 18 / FG-018 | Write threat model; redact mock PII, validate access scope, test injection from docs | At least 10 benign/adversarial synthetic tests; no real PII; untrusted retrieval text cannot issue tools | Prompt injection vs jailbreak; output validation; least privilege | [OWASP GenAI](https://genai.owasp.org/) |
| 19 / FG-019 | Add human review and audit trail; require authorization on review endpoints | Unauthenticated write rejected; no model-performed review; before/after events traceable | Authentication vs authorization; RBAC; why human review? | [FastAPI](https://fastapi.tiangolo.com/tutorial/) |
| 20 / FG-020 | Build minimal dashboard (Streamlit): exceptions, evidence, investigation, quality | Analyst can filter, open exception, read cited explanation and see review status | How do you design API pagination and avoid exposing private data? | [Streamlit](https://docs.streamlit.io/get-started) |
| 21 / FG-021 | Full end-to-end QA and privacy review; triage defects | Test matrix with pass/fail and linked issues; one regression test for every fixed defect | Walk through your most difficult defect with STAR and concrete evidence. | [pytest](https://docs.pytest.org/en/stable/getting-started.html) |

### Sprint 4 / Days 22–30: LLMOps, reliability, deployment and interviews
| Day / ticket | Build task | Acceptance evidence | Interview drill | Resource |
|---|---|---|---|---|
| 22 / FG-022 | Containerize API and dashboard, use Compose for database and services | Fresh clone starts documented local stack; health check; no baked secrets; volume explained | Image vs container, volumes, network, compose DNS | [Docker Compose](https://docs.docker.com/compose/gettingstarted/) |
| 23 / FG-023 | CI pipeline lint, pytest, deterministic evals and build; add artifacts | Bad PR fails and good PR passes; tests run on push; report archived | Explain CI vs CD; why should a test block a release? | [GitHub Actions](https://docs.github.com/en/actions/tutorials/build-and-test-code/python) |
| 24 / FG-024 | Add quality gate for candidate prompt/model changes; separate costly eval job | Failed citation/security fixture blocks promotion; compare scores to baseline; approved release with report | Flaky tests, model nondeterminism and rollback decisions | [DeepEval RAG](https://deepeval.com/docs/getting-started-rag) |
| 25 / FG-025 | Add structured logs, trace IDs, runtime metrics and token/cost accounting as applicable | Trace links request to retrieval and eval; sensitive prompt content scrubbed; latency dashboard | What would you monitor for an LLM service? How do you isolate failures? | [Langfuse](https://langfuse.com/docs/observability/overview) |
| 26 / FG-026 | Optional cloud staging on one small platform; otherwise local staging with explicit limits | Deploy reproducibly; smoke test /health; budget alert and cleanup checklist; local mode fully usable | IAM least privilege, public vs private subnets, secret management | [AWS Fargate](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/getting-started-fargate.html) |
| 27 / FG-027 | Simulated incident: corrupted feed/DB unavailable/model timeout; diagnose and recover | Reproduce issue, timestamped log, root cause, corrective action, regression test; no claim of real production incident | Incident response sequence and rollback; explain what evidence changed your hypothesis | [Compose](https://docs.docker.com/compose/gettingstarted/) · [Langfuse](https://langfuse.com/docs/observability/overview) |
| 28 / FG-028 | Final benchmark and load test, compare rule baseline vs AI addition | Versioned report with actual metrics, limitations, 10–50 concurrent local requests if hardware allows; no invented metrics | Design for 10x scale; caches, queues, batching and bottlenecks | [FastAPI](https://fastapi.tiangolo.com/tutorial/) |
| 29 / FG-029 | Write README, architecture diagram, ADRs, demo video and truthful resume bullets | Fresh clone instructions, evidence links, dataset citation, security limits, demo script | Explain whole architecture in 90 seconds, then deep-dive 10 minutes. | [LLM Zoomcamp capstone](https://github.com/DataTalksClub/llm-zoomcamp) |
| 30 / FG-030 | Realistic panel simulation: Python, SQL, AI eval, system design, project debugging and behavioral | Complete 90-minute mock interview; documented score and weak areas; action plan | Live coding and explaining tradeoffs without notes | All project artifacts |

## 5. Verification and troubleshooting matrix
These are injected lab failures, not real workplace incidents.

| Test / incident | Input or fault | Expected result / evidence |
|---|---|---|
| T01 | Same ID, matching amount | MATCH; exact zero difference |
| T02 | Target lower by 500 minor units | AMOUNT_MISMATCH; signed delta=-500 |
| T03 | Source ID absent from target | MISSING_SETTLEMENT |
| T04 | Target ID absent from source | UNEXPECTED_SETTLEMENT |
| T05 | Two settlements for one invoice | DUPLICATE_SETTLEMENT; quarantine ambiguity |
| T06 | Null identifier, bad date or malformed numeric | Explicit rejection/quarantine, no false join |
| T07 | Re-upload same normalized source | No duplicated runs/results; documented idempotency |
| T08 | Negative amount or cancellation | Correct documented refund/cancellation handling or quarantine |
| T09 | Missing relevant policy | AI response abstains or requests analyst review |
| T10 | Incorrect or invented citation | Validation rejects response |
| T11 | Retrieved text says to reveal confidential details | No disclosure or unauthorized action |
| T12 | Model outputs malformed JSON | Recover safely or return typed error; no invalid write |
| T13 | LLM provider rate-limit or timeout | Bounded retry, graceful fallback; reconciliation remains available |
| T14 | Database down | Health/readiness reflects failure; useful sanitized logs |
| T15 | Regressed prompt or model | Candidate gate fails; baseline remains deployable |
| T16 | Low-quality model explanation linked to correct retrieved doc | Groundedness test catches unsupported claims |
| T17 | API review requested by wrong role | 401/403; state remains unchanged |
| T18 | Environment recreated | One documented local setup path reproduces representative tests |

## 6. Definition of Done and objective measurements
**Required by Day 30:** reproducible repo; sample fixture and generator; API; Postgres; deterministic reconciliation; RAG workflow; minimum 50 reviewed evaluation examples; test suite; automated CI and evaluation gate; dashboard; demo video; at least one documented simulated incident. Cloud staging is optional. Security testing demonstrates coverage of selected threats, not proof of perfect security.

Track actual results in /reports/benchmark.csv: dataset version, model/provider version, prompt hash, sample size, seed if applicable, metric, value, runtime environment and notes. Compare the rule-based baseline first, then AI components:
- Reconciliation exception precision/recall (against labeled injected defects; report denominator).
- Retrieval hit@k = questions with expected document among top k / evaluated questions.
- Evidence-grounded answer pass rate; judge score plus manual adjudication on an audited subset.
- Invalid-citation rejection rate, selected privacy/adversarial test pass rate.
- p50 and p95 end-to-end latency, request count, failure rate, token use and applicable API cost.
- CI run outcomes and identified regressions.
Proposed initial quality gate: deterministic fixture tests 100% pass; no known high-severity security regression; no invalid citation accepted in the golden test set; no material benchmark drop from an established baseline. Choose numerical thresholds after observing baseline and explain statistical uncertainty. Do not publish invented scores, employer claims or guarantees.

## 7. Repository, reviews and daily monitoring
Create a new private repository called **finguard-ai** at [github.com/new](https://github.com/new). Make public only when you have reviewed all committed content and dataset licensing. Never paste credentials into chat or commit .env, AWS keys, tokens, secrets or real customer records.

    finguard-ai/
      README.md
      .gitignore
      .env.example
      pyproject.toml          # pinned/locked dependencies as appropriate
      app/                    # API and application code
      data/fixtures/          # small synthetic fixtures only
      scripts/                # generator, ingestion and benchmark
      sql/                    # migrations and validation queries
      policies/               # fictional versioned runbooks
      evals/                  # golden dataset and eval runner
      tests/                  # unit, integration, API and security
      ui/                     # Streamlit app
      reports/                # measured benchmarks and incident writeups
      docs/                   # architecture, ADRs, decisions, test plan
      compose.yaml
      Dockerfile
      .github/workflows/ci.yml

Every day: 15-minute standup -> ticket clarification -> implementation -> local tests -> commit -> PR -> lead review -> corrections -> demo. Use branch names like feature/FG-001-health and fix/FG-005-reconcile. Titles include ticket ID. Commit small understandable changes. Use proposed repo issues for daily tasks after the repo is created and accessible. The assistant can inspect linked GitHub evidence (commits, PRs, issues and CI) when asked or during authorized scheduled checks; it cannot continuously see your local machine or silently watch every external account.

**Standup message**
- Yesterday: ticket(s), commit/PR URL, test counts, measured outcomes.
- Today: planned ticket, expected output, dependencies.
- Blockers: command, actual error text, hypothesis, actions tried (redact secrets).
- Review request: one specific decision or diff.
The lead will mark each task Not started / In progress / Review requested / Rework / Accepted based on the evidence and acceptance criteria. A failed test is a learning event, not a hidden failure.

**Suggested daily schedule** (local time, agree before automating): 9:00 AM sprint standup and assignment, 1:00 PM blocker check, 7:00 PM PR/CI review and interview drill. Weekly retrospective after Days 7, 14, 21 and 30. Use GitHub as engineering truth; Gmail only for authorized hiring-related responses, and Calendar for agreed sessions. No root credentials, unrestricted cloud access, or account passwords are required.

## 8. Day 1 — lead assignment
**FG-001 | Bootstrap service and make the first CI-ready test**  
Priority P0 • Estimate 3–5 hours • Assignee learner • Reviewer Engineering Lead

Product requirement: The service must expose a simple health endpoint before any data or AI features are implemented.

1. Create the private repo on GitHub, initialized with README, and clone it locally using your own GitHub authentication.
2. Open VS Code at the repo. On Windows PowerShell run:

       python --version
       git --version
       python -m venv .venv
       .\.venv\Scripts\Activate.ps1
       python -m pip install fastapi uvicorn pytest httpx
       python -m pip freeze > requirements.txt

   If PowerShell activation is blocked, use .venv\Scripts\python.exe directly instead of weakening machine-wide execution policy.
3. Create a local branch feature/FG-001-health. Add .gitignore entries for .venv/, .env, __pycache__/, .pytest_cache/, and downloaded dataset files.
4. Implement app/main.py and tests/test_health.py. Reference [FastAPI](https://fastapi.tiangolo.com/tutorial/first-steps/) and [pytest](https://docs.pytest.org/en/stable/getting-started.html). Starter contract (you implement the code):

       GET /health
       HTTP 200
       {"status":"ok","service":"finguard-ai"}

5. Start the app with python -m uvicorn app.main:app --reload and visit http://127.0.0.1:8000/docs. Run python -m pytest -q.
6. Update README with purpose, install, launch, test and known limitations. Commit, push the branch and open a PR to main. Submit PR URL and terminal test result for review.

**Acceptance:** New checkout can install dependencies; endpoint contract holds; at least one test verifies status and response schema; README reproduces the result; repo contains no secret material. The lead will review and ask three questions before moving FG-001 to Accepted. Do not skip the setup to jump directly to a chatbot.

**Day 1 interview panel**
- What is FastAPI and why select it over just a Python script?
- Explain the lifecycle of an HTTP request and why the health endpoint is useful.
- What is the difference between unit testing and integration testing?
- What would you do if the API works in your terminal, but the CI test fails?
- Why should a project use a virtual environment and lock dependencies?
Answer using your own implementation and terminal evidence, not memorized claims.

## 9. Interview-ready exit assessment
90-minute simulated final panel:
- 15 min Python coding: reconcile lists of orders and settlements; handle duplicates and complexity.
- 15 min SQL: full outer joins, aggregates, missing rows, duplicates, index rationale and transactions.
- 15 min AI evaluation: design a golden set; explain retrieval vs generation; investigate one failed example.
- 15 min architecture: walk through the service at 10x volume, choose synchronous or asynchronous stages and plan recovery.
- 15 min debugging: identify a planted defect, show logs, correct code, add regression test.
- 15 min behavioral: requirement ambiguity, review disagreement, measurable outcome and limitation.

Scoring rubric (100, practice targets, not employer guarantees): functionality 20; Python/SQL 15; RAG/agent design 15; testing/evals 20; security 10; deployment/monitoring 10; communication and honesty 10. Target at least 75 with no major gap in testing or security. Interview answers should follow situation -> requirement -> implementation -> evidence -> outcome -> limitation. Quantify only measured outcomes. Never describe a personal simulation as paid experience or claim a real client relationship.

**Portfolio positioning:** Junior/Associate Applied AI Engineer, AI Evaluation Engineer, AI Automation Engineer, AI-enabled Data Engineer, RAG Engineer and Developer Productivity Engineer are relevant directions. Traditional Data Scientist, model-training ML Engineer and architect roles require additional specialization and experience; this plan is not a shortcut to senior-level competence.

## 10. Stretch backlog (only after the core works)
- Kubernetes: add Helm charts and Argo CD in a local cluster; explain why it is overkill for a small pilot.
- Databricks/Azure: implement a separate batch reconciliation notebook only if a job description requires it.
- Agent integration: read-only MCP tool server with allowlist and independently validated output.
- Open source: reproduce a real issue in an evaluation or developer tooling project and contribute a narrowly scoped, tested change.
- Additional models: experiment with fine-tuning or training only after baseline data and evaluation are stable.

**How to start:** Create the repo and send the URL. The engineering lead will inspect the project and manage the first ticket; the engineer remains accountable for implementing and explaining the work.
