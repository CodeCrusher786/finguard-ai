# Security and privacy review
This is a synthetic-data lab; no real employee, customer, payment, or client records are allowed.

## Threat review
| Threat | Mitigation / evidence |
|---|---|
| Malicious uploaded input | File type/size/schema validation, safe parsing, no executable uploads |
| Prompt injection in policy or source data | Separate trusted instructions from retrieved text; deny unrestricted tools; adversarial tests |
| Hallucinated amounts or citations | Calculation outside LLM, typed output and citation allowlist, abstention |
| Unauthorized analyst write | Role checks; authentication; audit record on authorized operation only |
| Secret leakage | Environment vars/secrets stores, gitignore, sanitized logs and review |
| Data overexposure | Synthetic data, least privilege, access-scope filtering and no raw PII in prompts |
| Availability and runaway model usage | Timeouts, bounded steps/retries and usage budget |
| Dependency vulnerabilities | Version pinning, review and scan before release |

## Out-of-scope caveat
The lab is not an independently audited or regulatory-certified banking solution. Its controls and testing prove only the exercised cases.

## Review workflow
Create a security issue when a finding is observed; reproduce safely in synthetic data, severity, impact, evidence, proposed remediation and regression case. No harmful third-party testing.
