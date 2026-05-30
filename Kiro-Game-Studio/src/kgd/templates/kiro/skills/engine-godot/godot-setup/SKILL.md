---
name: godot-setup
description: Configure a Godot 4 project for the studio workflow. Use when the engine is Godot and you need project structure, conventions, and tooling decided. Pair with the godot-specialist agent.
---

# Godot Setup

Stand up a Godot 4 project the studio way. Pair with `#godot-specialist`.

## Flow

1. **Version** — confirm the exact Godot 4.x version; record it so agents avoid
   APIs newer than the pinned version.
2. **Language** — GDScript (default for gameplay), C#/.NET, or GDExtension for
   hot paths. Decide per-system; record the policy.
3. **Project structure** — agree on a scene/script layout that mirrors the studio
   directories (gameplay, ui, core, ai under `src/` or `scenes/`).
4. **Conventions** — naming (PascalCase nodes, snake_case methods/vars), signal
   naming, and `Resource`-based config for data-driven values.
5. **Tooling** — `.gitignore` for `.godot/`, headless test runner (e.g. gdUnit4),
   export presets.
6. **Record** — ask before writing `docs/tech-stack.md` with the decisions.

## Godot-specific notes

- Prefer `Resource` files for tunable data so values stay out of code.
- Static typing in GDScript for clarity and speed.
- Use `_physics_process` for gameplay logic that must be frame-rate independent.

## Handoff

Sub-specialists when installed: GDScript, C#, shaders, GDExtension.
