# Stakeholder notes

Three short conversations, held before writing a single line of a spec.
Goal was to find out where definitions actually conflict, not just collect a
metric wishlist.

## Program Director

- "Impact" = reach and outcomes: **students served**, **program completion
  rate**, broken down by program.
- Cares about showing growth year-over-year, and does *not* want completion
  rate shown as a single blended number - wants it clear that some programs
  run leaner than others (worried a single low number would look like a
  program is failing when it's actually a harder cohort).
- Doesn't track or care about funding source for this slide.

## Development Director

- "Impact" = fundraising performance: **total funding raised**, **funding by
  source**, and increasingly, **cost/funding per outcome** (are we getting
  more efficient per student served or per volunteer hour).
- Explicitly flagged a past incident: a board deck once showed a funding
  total that didn't match the CRM total, because the report had been pulled
  a couple of days before month-end and missed late-arriving gifts. Wants
  whatever number goes on this slide to be checked against the CRM export,
  not just trusted from a dashboard.
- Doesn't want a raw list of every donor source - wants the story to be "are
  we diversified or exposed," not a full breakdown table.

## Executive Director

- Wants **one slide**, reusable for the newsletter, "board-friendly" - a
  trend, not a wall of numbers.
- Explicitly does NOT want every metric each team tracks internally - if it's
  more than 4-5 numbers, it stops being a slide and becomes a report nobody
  reads at the actual meeting.
- Cares that whatever ships is *defensible* if a board member asks "where did
  this come from" - doesn't want to be caught without an answer.

## Where the definitions actually conflicted

| Question | Program Director | Development Director | ED |
|---|---|---|---|
| What does "impact" mean? | Reach + outcomes | Funding + efficiency | Whatever fits one slide |
| How many numbers is too many? | Didn't have an opinion | Wanted 3-4 funding metrics | Wanted 4-5 total, combined |
| Does completion rate need a caveat? | Yes - don't blend across programs | N/A | Wants it simple, no caveats |

## Clarifying questions asked (and answers)

1. **"Impact for whom - donors, the board, or internal program review?"**
   → The board specifically. Internal program review already has its own
     reporting; this doesn't need to replace that.
2. **"Does this need to reconcile exactly to the CRM, or is 'close enough for
   a slide' acceptable?"**
   → Must reconcile exactly - the ED does not want a repeat of the past
     mismatch incident Development mentioned.
3. **"If we can only fit 4-5 numbers, which does each of you consider
   non-negotiable?"**
   → Program: students served, completion rate. Development: funding raised,
     funding by source (or at least "top source %"). ED: whatever's left has
     to fit on one slide with a single clear headline number.

## Resolved definition of "impact" for this deliverable

A single slide combining **reach** (students served, YoY trend) with
**funding health** (total raised + top-source concentration), and a
**completion rate** shown per-program (never blended into one number, per the
Program Director's explicit ask) - capped at 5 numbers total, with the
underlying data reconciled to source systems before anything ships.

This directly produced the functional requirements in
[`functional_requirements.md`](functional_requirements.md).
