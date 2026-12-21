# FinGuard local pilot · release candidate

## Decision record and kickoff answers

Use the existing GBP-only fixture and assume one expected payment per order. Keep integer pence throughout. A £5 shortfall is −500. Multiple payments take precedence over other categories and preserve every source ID. Only the analyst can mark reviewed or escalate. Neither action moves money. Reject malformed input atomically and test invalid policy selections and timeouts.

GET /health checks the process and public API version. GET /ready opens the database and checks the schema. A storage failure returns 503 on readiness. API documentation is at /docs. Trace IDs and request durations appear in the server output. The local database retains run evidence and per-case investigation and review history. Identical CSV input has the same SHA-256 digest. Review decisions are final for that run.

For reproducible offline use this candidate uses SQLite, a browser-native HTML/JS workbench, and a fixed retrieval and verification workflow. SQLite suits the single analyst demo. The planned PostgreSQL, pgvector, React/TypeScript, Java services, multi-agent orchestration, identity isolation, enterprise cloud deployments, specialized data pipelines, and leadership exercises remain separate backlog work. No production or customer acceptance is claimed.

## Investigation and tools

The offline ranker compares normalized category words with policy headings using sparse cosine similarity. It selects a citation and the verifier checks the retrieved set and permitted policy. Guidance is drawn from fixed actions and the policy text. Model-generated amounts or actions are never executed. For optional local inference set FG_MODEL to an installed Ollama model name and start the native app with the local service listening on port 11434. Only the category and headings go to that endpoint. Malformed output or unavailable inference results in abstention. A timeout gets one retry. The offline score does not evaluate that optional model.

Install the optional MCP package with `python -m pip install "mcp>=1.12,<2"`. Start the stdio server using `python -m app.tools` from the repository root. The two tools read only the bundled evidence and policy library. Verify client discovery and rejection of review calls with `python scripts/check_mcp.py`. This standalone interface does not have access to the live queue.

## Reproduction and results

Local Python 3.12 run, FastAPI 0.141.1, Uvicorn 0.52.1, HTTPX 0.28.1. Dependency ranges allow other compatible versions. Five unittest methods passed, including exact agreement on all five reference classifications, database failure, idempotency, pagination, missing or malformed evidence, invalid inputs, denied review and conflicting review. The live smoke test started Uvicorn twice with the same temporary database and confirmed A4's escalation and both audit entries survived. The MCP client test passed. JavaScript syntax checked with Node.

The evaluator generates 20 development and 40 held-out variants of five templates. The template logic overlaps and labels have not been independently reviewed. The figures measure synthetic regression behavior only. Rerun to obtain raw rows and local timing. No hosted calls were made.

| Holdout method | Exact evidence | Policy hit at 2 | Correct including abstentions | Abstained |
|---|---:|---:|---:|---:|
| No retrieval | 40/40 | 0/32 | 8/40 | 40 |
| Lexical | 40/40 | 32/32 | 40/40 | 8 |
| Sparse cosine | 40/40 | 32/32 | 40/40 | 8 |

All eight matched cases require abstention. Both retrieval methods tied. These inputs cannot establish a semantic search advantage. The model adapter, browser and Docker need separate verification. Install Playwright with pip, run `python -m playwright install chromium`, then `python scripts/browser.py`. For Compose supply a private FG_REVIEW_TOKEN environment variable and run `docker compose up --build`. Bind only to localhost.

## Release and recovery

Use synthetic data only. No tenant isolation, external identity, tamper-proof audit store, automatic retention policy or production rate limiting is included. Do not publish the running service. Keep the DB and token private. Before upgrading, stop the process and copy the SQLite database to a private location. If a deployment fails, stop it, restore the previous code and matching database snapshot, restart, check both probes and verify a known review via the audit endpoint. The restart test is separate from a full version rollback. Complete browser, image, CI, policy review and user acceptance checks before promotion.
