---
name: setup-engine
description: Choose and configure the engine/tech track for the project. Use when starting a build and the engine isn't decided, or when recording the stack. Routes to the right specialist set (Godot, Unity, Unreal, or from-scratch).
---

# Setup Engine

Pick the build track and record it so every other skill routes correctly. Pair
with `#technical-director`.

## Flow

1. **Gather constraints** — target platforms, team familiarity, art style, scope,
   multiplayer needs, performance demands.
2. **Present options** with honest trade-offs:
   - **Godot 4** — lightweight, open-source, fast iteration; great for 2D and
     mid-scale 3D. → `#godot-specialist`, `#godot-setup`
   - **Unity** — huge ecosystem, strong mobile/cross-platform, DOTS for scale.
     → `#unity-specialist`, `#unity-setup`
   - **Unreal 5** — top-tier 3D rendering (Nanite/Lumen), C++/Blueprint, AAA
     pipelines. → `#unreal-specialist`, `#unreal-setup`
   - **From scratch / no engine** — full control, a learning project, or a very
     specific need; build the loop, renderer, and platform layer yourself.
     → `#custom-engine-architect`, `#from-scratch-setup`
3. **Recommend** one against the stated constraints; the user decides.
4. **Record** — ask before writing the choice to a project doc
   (`docs/tech-stack.md`): engine, language, render pipeline, target platforms,
   input methods.
5. **Install the matching agent/skill set** — if not already installed, suggest:
   `uvx --from . kgd install --<engine>` (or `--scratch`).

## Principle

The engine choice is hard to reverse later — weigh it against real constraints,
not familiarity alone.
