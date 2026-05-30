---
name: bug-report
description: Write a precise, reproducible bug report. Use when a defect is found and needs to be documented for triage and fixing. Produces a structured report. Pair with the qa-tester agent.
---

# Bug Report

A bug without reliable reproduction is not yet a report — narrow it down first.
Pair with `#qa-tester`.

## Required fields

- **Title** — concise symptom (not the guessed cause).
- **Severity** — by player impact: crash/data-loss > blocker > major > minor >
  cosmetic.
- **Environment** — build/version, platform, settings.
- **Steps to reproduce** — numbered, minimal, deterministic.
- **Expected** vs. **Actual**.
- **Frequency** — always / intermittent (with rate if known).
- **Evidence** — log excerpt, screenshot, or clip.
- **Notes** — first bad build if known, suspected area (clearly marked as a
  guess).

## Principles

- Report what you observed, not what you assume caused it.
- Severity tracks player impact, not how easy it is to fix.
- If repro is flaky, say so and capture the conditions that raise the odds.
- Save to `production/qa/bugs/<id>.md` after approval.

## Handoff

`#qa-lead` for triage and routing to the owning programmer.
