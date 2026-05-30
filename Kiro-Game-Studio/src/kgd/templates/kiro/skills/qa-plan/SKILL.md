---
name: qa-plan
description: Define the test strategy for a feature, milestone, or release. Use when deciding what to automate vs. playtest and what evidence gates a story. Produces a QA plan. Pair with the qa-lead agent.
---

# QA Plan

Decide how quality gets verified. Pair with `#qa-lead`.

## Flow

1. **Scope** — what's being tested (feature, milestone, or release) and the risk
   profile.
2. **Classify by story type** and assign required evidence:
   - Logic (formulas, AI, state machines) → automated unit test (blocking)
   - Integration (multi-system) → integration test or documented playtest
     (blocking)
   - Visual/feel → screenshot + lead sign-off (advisory)
   - UI → manual walkthrough or interaction test (advisory)
   - Config/data → smoke check (advisory)
3. **Decide automation boundary** — what's worth automating vs. what's covered by
   playtesting (don't automate feel, fidelity, full sessions).
4. **Regression** — what enters the regression suite; what runs per change vs.
   per release.
5. **Save** — ask before writing `production/qa/qa-plan-<scope>.md`.

## Principles

- Match evidence to risk, not to convenience.
- Never disable a failing test to pass a gate — fix the cause.
- A blocking gate means blocking; advisory means documented and signed off.

## Handoff

`#bug-report` for findings; `#qa-tester` to write and run the cases.
