---
name: balance-check
description: Analyze game balance — economies, progression curves, damage/health, loot, difficulty. Use when tuning numbers or validating that a system's math produces the intended experience. Produces analysis and recommendations.
---

# Balance Check

Check that the numbers deliver the intended feel. Pair with `#economy-designer`
or `#game-designer`.

## Flow

1. **Source the values** — read the GDD formulas and the config/data files.
   Balance is checked against intent, so confirm the target experience first.
2. **Model the curves** — plot or tabulate the key progressions: cost vs. power,
   time-to-acquire, damage-per-second vs. survivability, reward vs. effort.
3. **Find the breaks**:
   - Dominant strategies (one option strictly better than all others).
   - Dead content (options never worth picking).
   - Runaway loops (rich-get-richer with no brake).
   - Difficulty spikes/valleys vs. the intended curve.
4. **Recommend** — propose value changes tied to the formula/rationale, and note
   what to playtest to confirm.

## Principles

- Balance serves the experience target, not "fairness" in the abstract.
- Change one variable at a time when validating.
- Tune the knobs in data, never by editing code.
- Some imbalance is intentional (power fantasy moments) — confirm intent before
  "fixing" it.
