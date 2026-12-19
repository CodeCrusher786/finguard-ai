# FinGuard AI · Engineering workspace

> Simulated enterprise project for applied AI / forward-deployed engineering practice. Not employment, financial advice, or a production banking system. All client names and data in the lab are fictional or synthetic unless a source is explicitly attributed.

## Start here
| Workspace | Purpose |
|---|---|
| [Project charter and kickoff](docs/product/charter.md) | What the business needs and why |
| [Discovery meeting](docs/meetings/2026-12-18-kickoff.md) | Stakeholder discussion and unanswered questions |
| [Requirements](docs/product/requirements.md) | Scope, user stories, release acceptance |
| [Technical design](docs/engineering/design.md) | Interfaces, system boundaries and architecture |
| [Ways of working](docs/engineering/ways-of-working.md) | Roles, responsibilities, branches, code review |
| [Live engineering tracker](project/LIVE_TRACKER.md) | Direct issue links and live status filters |
| [Enterprise competency standard](docs/training/enterprise-role-coverage.md) | Ten anonymized job descriptions mapped to evidence-based assignments |
| [Advanced extension tracker](project/EXTENSION_TRACKER.md) | Twenty-one live issues covering enterprise AI, Java, data pipelines, multi-cloud, MLOps and leadership |
| [Sprint board](project/BOARD.md) | Original scope and sprint baseline |
| [Machine-readable backlog](project/backlog.json) | Seed for real GitHub Issues |
| [QA and evaluation plan](docs/quality/test-plan.md) | Evidence and release gates |
| [Privacy and security design](docs/quality/security.md) | Trust boundaries, threats and checks |
| [Release and operations runbook](docs/operations/release-runbook.md) | Release, deployment, rollback and simulated incidents |
| [Sample data and policies](data/README.md) | Reproducible reconciliation inputs |
| [Training references](docs/training/original-playbook.md) | Earlier 30-day plan; this repository supersedes its ticket numbering |

## Current sprint: S01 — establish the engineering foundation
Your first assigned ticket is [**FDE-001**](https://github.com/CodeCrusher786/finguard-ai/issues/1). Read the kickoff and requirements, ask clarifying questions, then open a feature branch and implement the health-check endpoint with tests.

No application implementation is supplied yet. Your coding is the work being assessed. The baseline contains starter directories, requirements and controls; it is NOT a released application.

## Tracking
The initial 30 tickets and 21 enterprise extension assignments are now on GitHub. The extension is additional scope, not evidence of implementation. GitHub Issues and PRs are the live operational source of truth: use status labels, link the ticket in every pull request, record decisions and attach test evidence. The JSON is the original scope baseline, not a second editable status board.

GitHub Actions includes repository validation and a read-only issue status report. The initial repository validation workflow passed. Application testing is not yet implemented; passing the baseline alone is not release readiness.

## Quick local check
```sh
python scripts/validate_project.py
```

## Start work
After cloning, create a virtual environment and install dependencies from `requirements.txt`. Start implementation on a branch, not on main. Never commit `.env`, keys, authentication tokens, real customer information or raw proprietary data.
