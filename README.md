# Business Requirements to Data Solution

A case study in turning a one-sentence, ambiguous business request into a
reconciled, scoped, board-ready report - for the same fictional STEM
nonprofit used across my other repos
([data-integration-pipeline-monitoring](https://github.com/eliselbarton1/data-integration-pipeline-monitoring),
[bi-dashboard-project](https://github.com/eliselbarton1/bi-dashboard-project)).
This repo is the requirements-and-translation layer; `bi-dashboard-project`
is the resulting dashboard.

## Problem

The Executive Director asked for a board slide showing "impact" - volunteers,
kids helped, money raised, "whatever tells a good story." That single
sentence hides three different, quietly conflicting definitions of "impact"
held by three different stakeholders, plus an unstated requirement (the
funding number has to reconcile exactly, because a past board deck didn't and
it became a credibility problem). None of that is visible in the original
ask. All of it has to surface before a single chart gets built.

## What this project shows

The full path from request to shipped artifact, with every step documented:

1. **The original ask**, verbatim and unedited in spirit ([`01_intake/`](01_intake/))
2. **Stakeholder interviews** that surfaced three conflicting definitions of
   "impact" and the clarifying questions that resolved them ([`02_requirements/`](02_requirements/))
3. **Structured functional/non-functional requirements**, each one traceable
   back to a specific stakeholder ask - including an explicit "what we're
   NOT building" section ([`02_requirements/functional_requirements.md`](02_requirements/functional_requirements.md))
4. **A source-to-target data mapping** connecting every report field to its
   source system, field, and transformation ([`03_data_mapping/`](03_data_mapping/))
5. **A runnable reconciliation check** that catches the exact bug a
   stakeholder flagged from a past incident - a report pulled too early that
   missed late-arriving donations ([`04_solution/reconciliation_check.py`](04_solution/reconciliation_check.py))
6. **The final one-slide spec** and a **retrospective** on what got cut and
   why ([`04_solution/report_spec.md`](04_solution/report_spec.md), [`05_retrospective/`](05_retrospective/))

## Tools used

`Python` (reconciliation check, sample data generation) - requirements
documentation in Markdown - the resulting data model is the one built out in
[bi-dashboard-project](https://github.com/eliselbarton1/bi-dashboard-project)

## Folder structure

```
.
├── 01_intake/
│   └── original_request.md            # the ambiguous ask, as received
├── 02_requirements/
│   ├── stakeholder_notes.md            # 3 conflicting definitions of "impact", resolved
│   └── functional_requirements.md      # structured FRs/NFRs, traced to source, + explicit scope cuts
├── 03_data_mapping/
│   └── source_to_target_mapping.md     # report field -> source system/field -> transformation
├── 04_solution/
│   ├── generate_sample_data.py         # builds the CRM + draft-report sample data
│   ├── reconciliation_check.py         # catches the early-pull cutoff bug
│   ├── report_spec.md                  # final one-slide spec
│   └── sample_data/                    # generated CRM transactions + draft report
└── 05_retrospective/
    └── lessons_learned.md
```

## Running the reconciliation check

```bash
cd 04_solution
python3 generate_sample_data.py   # builds crm_donor_transactions.csv + draft_board_report.csv
python3 reconciliation_check.py   # compares them
```

## Sample output

```
CRM total (source of truth): $400,340.91  (195 transactions)
Draft report total:          $389,298.00  (179 transactions)
Gap:                         $11,042.91

[FAIL] 16 transaction(s) in the CRM are missing from the draft report:
    TXN-00182  2026-06-29  Fundraising Event  $    668.04
    ...
All missing transactions fall on: 2026-06-29, 2026-06-30
This matches a report pulled before those dates were available - i.e., the
early-pull cutoff bug flagged in 02_requirements/stakeholder_notes.md.
Do not finalize the slide until the report is re-pulled after these dates.
```

Full run in [`04_solution/reconciliation_check.py`](04_solution/reconciliation_check.py) -
the discrepancy isn't scripted in after the fact; it falls out naturally from
filtering the same transaction data by pull date, the same way the original
incident happened.

## What I learned

See [`05_retrospective/lessons_learned.md`](05_retrospective/lessons_learned.md)
for the full write-up. Short version: the hardest part of this request was
never the report itself - it was getting three people to admit they meant
three different things by the same word, before any chart got built. Saying
no to unstated "nice to haves" (program-level funding breakdown, live
refresh, rebuilding an existing volunteer report) mattered as much as what
shipped.
