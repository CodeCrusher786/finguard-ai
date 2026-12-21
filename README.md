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

## Run the local pilot

Use Python 3.12 from the repository root. In a virtual environment run the following.

```sh
python -m pip install -r requirements.txt
python -m app.main
```

Open http://127.0.0.1:8000 and keep the terminal private. The sample loads on first visit. For local interactive use the server prints a randomly generated session token unless you set FG_REVIEW_TOKEN. Keep that value out of logs shared with others. Do not expose this synthetic lab to a network. Anyone with access can read all records and import synthetic files. Only decisions require a token.

Select invoice A4, check S3 and S4, click Investigate, verify POL-003, then paste the token and select Escalate. Reload to check the audit history. Re-importing identical inputs reopens the same run. Use the two exact CSV headers in data/fixtures. A new FG_DB path starts a separate lab.

[Implementation, verification and remaining work](docs/pilot.md) · [Original tickets](project/LIVE_TRACKER.md) · [Advanced scope](project/EXTENSION_TRACKER.md)

## Checks

```sh
python -m unittest discover -s tests
python scripts/smoke.py
python -m app.evaluate > results.json
```

The original engineering and extension trackers describe intended work. This candidate implements the local pilot. Human acceptance and production sign-off remain outstanding.
