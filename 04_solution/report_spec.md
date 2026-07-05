# Final report spec

One slide, 5 numbers, each traceable to
[`03_data_mapping/source_to_target_mapping.md`](../03_data_mapping/source_to_target_mapping.md)
and reconciled per
[`reconciliation_check.py`](reconciliation_check.py) before it ships.

## Layout

```
+--------------------------------------------------------------+
|  [Org name] - Impact, Trailing 12 Months                     |
|                                                                |
|   Students Served        Funding Raised                      |
|   [value]  (+X% YoY)     [value]                              |
|                                                                |
|   Top Funding Source: [source] ([X]% of total)                |
|                                                                |
|   Completion Rate by Program                                  |
|   [bar per program - never blended into one number]            |
+--------------------------------------------------------------+
```

## The 5 numbers (per FR5's cap)

1. Students Served (+ YoY %)
2. Funding Raised
3. Top Funding Source %
4-5. Completion Rate, shown per-program (counts as one visual element, not
   one number - satisfies both FR2's "never blend" requirement and FR5's
   5-number cap, since the ED agreed a small multi-bar chart reads as a
   single slide element)

## Relationship to bi-dashboard-project

This spec is deliberately narrower than the full
[bi-dashboard-project](https://github.com/eliselbarton1/bi-dashboard-project)
dashboard. The dashboard is the operational, always-available view for staff
(5 KPIs, filterable, refreshed regularly). This board slide is a **curated
subset of the same underlying data**, built to a stricter constraint (must
fit one slide, must be reconciled by hand before every use) that a live
dashboard doesn't need to satisfy. Same data model, different delivery
requirement - which is exactly why the data mapping work happened once, here,
rather than being redone per deliverable.

## Sign-off

Before this ships to the board, both the Program Director and Development
Director confirm the numbers match what they'd expect from their own
systems - not just that the report "runs successfully." A report that
executes without error but shows a number a stakeholder wouldn't recognize
has still failed.
