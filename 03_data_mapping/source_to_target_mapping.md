# Source-to-target mapping

Every field on the final report, traced back to the system and field it
actually comes from, plus the transformation applied. This is the artifact
that answers "where did this number come from" on the spot, in a board
meeting, instead of after the fact.

| Target field (report) | Source system | Source field(s) | Transformation | Requirement |
|---|---|---|---|---|
| Students Served | Program database | `students_served` | `SUM()` over the reporting period | FR1 |
| Students Served (YoY %) | Program database | `students_served`, `month` | Current-period `SUM()` vs. same period prior year, `% change` | FR1 |
| Completion Rate (per program) | Program database | `completion_rate`, `students_served` | Weighted by `students_served` per program: `SUM(completion_rate * students_served) / SUM(students_served)`, grouped by `program` | FR2 |
| Funding Raised | Donor CRM | `amount` (transaction-level) | `SUM()` over the reporting period, reconciled against CRM export - see [reconciliation check](../04_solution/reconciliation_check.py) | FR3, NFR1 |
| Top Funding Source % | Donor CRM | `amount`, `source` | `SUM(amount)` grouped by `source`, take max, divide by total | FR4 |

## Why the completion rate transformation matters here specifically

This is the same weighting logic used in
[bi-dashboard-project](https://github.com/eliselbarton1/bi-dashboard-project)'s
KPI definitions, but it's not just a technical detail carried over by habit -
it's a direct requirement (FR2). The Program Director explicitly did not want
programs blended into one number, because a smaller or harder cohort could
drag down an otherwise-strong average and look like underperformance. Grouping
by `program` in the transformation isn't optional here; it's the thing that
was actually asked for.

## Grain and period

- **Grain:** the source data is at (month, program, site, donor_source) grain
  in the program database, and at individual-transaction grain in the CRM.
  All report metrics are aggregations up from that grain - nothing in the
  source data is pre-aggregated, which is what makes the reconciliation check
  possible in the first place.
- **Period:** "this year" in the original ask was ambiguous (calendar year?
  fiscal year? trailing twelve months?). Resolved with the ED: **trailing
  twelve months as of the pull date**, since the org's fiscal year doesn't
  align with the board's meeting calendar and a trailing window avoids a
  January board meeting showing only a few weeks of data.

## Known data quality dependency

This mapping assumes the program database and CRM are both already clean and
current - it does not re-derive freshness or ownership checks. Those are
handled upstream by
[data-integration-pipeline-monitoring](https://github.com/eliselbarton1/data-integration-pipeline-monitoring).
This repo starts from "assume the pipeline monitoring caught anything
structurally wrong" and focuses on the requirements-to-report translation
layer on top of that.
