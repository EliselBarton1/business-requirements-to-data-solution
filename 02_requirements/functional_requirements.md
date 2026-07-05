# Functional requirements

Derived directly from [`stakeholder_notes.md`](stakeholder_notes.md). Each
requirement traces back to a specific conflict or ask surfaced there - nothing
here is a guess.

## Functional requirements

| ID | Requirement | Source |
|---|---|---|
| FR1 | Report must show total students served, with a year-over-year comparison | Program Director |
| FR2 | Program completion rate must be shown per-program, never blended into a single org-wide number | Program Director (explicit ask) |
| FR3 | Report must show total funding raised for the period | Development Director |
| FR4 | Report must show funding concentration (at minimum, the top donor source as % of total) rather than a full source-by-source table | Development Director + ED (slide space) |
| FR5 | The entire report must fit on one board slide, capped at 5 headline numbers | ED |
| FR6 | Every number on the slide must be reproducible from source systems - no manually-adjusted figures | ED (defensibility) + Development (past incident) |

## Non-functional requirements

| ID | Requirement | Why |
|---|---|---|
| NFR1 | Funding total must reconcile to the CRM export to the cent before the slide is finalized | Direct response to the prior mismatch incident - see [`04_solution/reconciliation_check.py`](../04_solution/reconciliation_check.py) |
| NFR2 | Data must be pulled no earlier than 1 business day before the board meeting | The prior incident happened because a report was pulled early and missed late-arriving transactions |
| NFR3 | The underlying data model must be reusable for the newsletter, not single-purpose for the board slide | ED asked for reuse explicitly |

## Explicitly out of scope

Documenting what got cut is as important as what got included - this is what
keeps the deliverable from quietly growing back into "every metric everyone
wants":

- **Program-level funding breakdown** (which program received which donor's
  money) - not asked for, and mixing it in would blow past the 5-number cap.
- **Volunteer-level detail** (which specific volunteers logged the most
  hours) - a real report exists for this already (internal program review);
  duplicating it here creates two sources of truth for the same thing.
- **Real-time refresh** - a board slide prepared once per meeting doesn't
  need live data; NFR2's "one business day before" cutoff is deliberately a
  static pull, not a live dashboard connection.

## Traceability back to the actual solution

FR1-FR4 map directly onto the KPIs actually shipped in
[bi-dashboard-project](https://github.com/eliselbarton1/bi-dashboard-project):
Volunteer Hours, Students Served, Funding Raised, Weighted Completion Rate,
and Funding per Volunteer Hour. See
[`03_data_mapping/source_to_target_mapping.md`](../03_data_mapping/source_to_target_mapping.md)
for exactly which source field became which report field.
