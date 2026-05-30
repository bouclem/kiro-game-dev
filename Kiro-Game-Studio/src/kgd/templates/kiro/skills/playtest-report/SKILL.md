---
name: playtest-report
description: Structure observations from a playtest session into actionable findings. Use after watching someone play. Produces a report separating observation from interpretation, ranked by impact.
---

# Playtest Report

Capture what actually happened, then interpret. Pair with `#game-designer` and
`#ux-designer`.

## Flow

1. **Setup** — note the build, the player profile (new/experienced), and what you
   wanted to learn (the test question).
2. **Observe** — record concrete events: where they got stuck, what they ignored,
   what they said aloud, where they smiled or sighed, time-on-task. Keep
   observation separate from your theory of why.
3. **Interpret** — group observations into findings. For each: what was observed,
   your interpretation, confidence, and the affected system.
4. **Rank by impact** — confusion at the core loop outranks a cosmetic nitpick.
5. **Recommend** — concrete next actions tied to findings; note what to re-test.

## Principles

- Players are never wrong about their experience — but their proposed fixes
  often are. Capture the problem, design the fix yourself.
- One playtester is a signal, not proof. Don't overfit to a single session.
- Watch behavior over opinions; what they do beats what they say.
- Save to `production/qa/playtests/<date>.md` after approval.
