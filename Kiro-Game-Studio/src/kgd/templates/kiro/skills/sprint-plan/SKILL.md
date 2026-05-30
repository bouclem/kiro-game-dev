---
name: sprint-plan
description: Break approved design into sized, sequenced, testable tasks for a sprint. Use when moving from design to implementation. Produces a sprint plan with epics, stories, and acceptance criteria.
---

# Sprint Plan

Turn approved work into an ordered backlog. Pair with `#producer`.

## Flow

1. **Inputs** — confirm what's approved and ready: GDD entries, ADRs, the
   milestone goal.
2. **Epics → stories** — group work into epics; split each into stories small
   enough to finish and verify independently.
3. **For each story** define:
   - Goal (one sentence)
   - Acceptance criteria (testable)
   - Story type (logic / integration / visual / ui / config) → determines
     required test evidence
   - Rough size (S/M/L) and dependencies
   - Owning agent (`#gameplay-programmer`, `#ui-programmer`, etc.)
4. **Sequence** — order by dependency; flag the critical path and anything
   blocked.
5. **Save** — ask before writing `production/sprints/sprint-<n>.md`.

## Principles

- A story isn't ready until its acceptance criteria are testable.
- Independent stories can run in parallel — note which.
- Don't plan past what's actually designed; surface design gaps instead of
  guessing.

## Handoff

`#story-done` (verify evidence) and `#qa-plan` (test strategy) follow.
