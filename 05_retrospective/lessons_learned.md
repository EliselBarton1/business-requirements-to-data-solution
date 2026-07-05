# Retrospective

## What changed from the original ask

The original request was one sentence: "something like volunteers, kids we
helped, money raised... whatever tells a good story." What shipped was 5
specific numbers with documented formulas, a reconciliation check, and an
explicit list of what was deliberately left out. Almost none of that
structure was in the original ask - it came entirely from the stakeholder
conversations in
[`02_requirements/stakeholder_notes.md`](../02_requirements/stakeholder_notes.md).

## What got cut, and why that mattered as much as what got kept

- **Program-level funding breakdown** - nobody asked for it, and including it
  would have pushed past the 5-number cap the ED set. Cutting it wasn't a
  compromise; it was the correct scope.
- **Volunteer-level detail** - a version of this already existed as an
  internal report. Rebuilding it here would have created two sources of
  truth for the same numbers, which is a worse outcome than not having the
  detail on this slide at all.
- **Live refresh** - the ED never asked for real-time data for a slide shown
  once per quarter. Building that would have been effort spent on a
  requirement nobody had.

Each of these was a case where saying no to an unstated "nice to have" kept
the actual deliverable on schedule.

## What I'd do differently

- **Ask about reconciliation up front, not after Development mentioned the
  past incident.** It came up because I happened to ask about data trust in
  general - it should be a standard question for any board- or
  external-facing number, not something that surfaces by luck.
- **Get the "5 numbers max" constraint in writing earlier.** It shaped nearly
  every other decision (what to cut, how to show completion rate without
  blending it) and it came out almost as an aside in the ED conversation. If
  it had been the first question asked, the rest of requirements-gathering
  would have moved faster.

## Why this repo exists separately from the dashboard

[bi-dashboard-project](https://github.com/eliselbarton1/bi-dashboard-project)
shows the *output* - a working dashboard with clean KPIs. This repo shows the
*work before the output*: the ambiguity, the conflicting stakeholder
definitions, and the decisions that turned a one-sentence Slack message into
something reconciled, scoped, and defensible in front of a board. Both are
real parts of the same job; this is the part that doesn't show up in a
screenshot of the finished dashboard.
