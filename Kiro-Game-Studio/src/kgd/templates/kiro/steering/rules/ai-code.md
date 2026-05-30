---
inclusion: fileMatch
fileMatchPattern: 'src/ai/**'
---

# AI Code Rules

- AI parameters (ranges, weights, cooldowns, thresholds) are data-driven, never
  hardcoded — designers tune without touching code.
- Respect a per-frame performance budget. Spread expensive work (pathfinding,
  perception) across frames or onto worker threads.
- Behavior must be debuggable: expose current state, last decision, and the
  reasoning behind it for inspection.
- Deterministic where it matters — given the same inputs, produce the same
  decision, so behavior is reproducible in tests.
- State machines and behavior trees have explicit, documented states/nodes.
- No direct UI references — surface AI state through events.
