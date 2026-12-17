# Vocabulary index

Where terms are defined in this repository. This index points to definitions; it does not define terms.

| Path | What is defined there |
| --- | --- |
| `data/opportunities.schema.json` | Contract for the opportunity register: field names, types, required fields and the priority enum. |
| `data/opportunities.json` | Canonical register of program and channel records (current values). |
| `templates/opportunity-record.json` | Fill-in template for a new record. Not publishable as-is. |
| `scripts/validate_repository.py` | Checks the register against the schema and the pipeline projection. |
| `data/funding-pipeline.json` | Derived projection of the register. Not a definition source. |
| `data/README.md` | How to read the register fields. |
| `docs/scoring-and-qualification.md` | Eligibility gate, scoring criteria and priority rules. |
| `docs/workflow-and-authorization.md` | Issue-work status vs opportunity lifecycle, action authorization, applicant routes. |
| `docs/operations-and-reporting.md` | Lifecycle transitions, benefit types, benefit ledger measures, obligations. |
| `docs/project-configuration.md` | GitHub Project fields and their options, labels. |
| `docs/funding/needs-assessment.md` | Evidence classes and accounting boundary, need ledger. |
| `docs/risk-indicators.md` | Draft risk indicators. |
| `data/budget/compute-demand-model.json` | Compute demand meters and units. |
| `data/budget/operating-budget.json` | Operating budget fields (money in cents, basis points). |

There is no database layer or separate typed model. The schema has one enum (priority); the other status fields are plain strings whose values are listed in the docs.
