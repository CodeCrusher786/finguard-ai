# Synthetic inputs
The checked-in CSVs use fictional invoice IDs and integer GBP minor units; no real customer information. They are small deterministic QA fixtures, not a dataset for model training.

- fixture input: fixtures/orders.csv and fixtures/settlements.csv
- expected classification: fixtures/expected.json
- fictional policy snippets: policies/approved-policies.md

For a later public dataset exercise, consult the original training playbook and record source/license, sample size, data transformations and limitations. Do not copy raw restricted data or unidentified PII into the repository.
