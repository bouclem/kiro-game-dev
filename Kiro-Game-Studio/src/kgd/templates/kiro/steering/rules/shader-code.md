---
inclusion: fileMatch
fileMatchPattern: 'assets/shaders/**'
---

# Shader Code Rules

- Stay within the frame's GPU budget — document target hardware and cost.
- Expose tunable parameters as uniforms/material properties, not magic constants.
- Provide quality tiers or fallbacks for lower-end targets where feasible.
- Comment the intent of non-obvious math (the visual effect, not the syntax).
- Avoid dynamic branching in hot fragment paths unless measured and justified.
- Keep naming consistent with the project's shader/material conventions.
