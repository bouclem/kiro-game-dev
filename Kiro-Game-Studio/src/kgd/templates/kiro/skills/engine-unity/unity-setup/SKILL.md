---
name: unity-setup
description: Configure a Unity project for the studio workflow. Use when the engine is Unity and you need project structure, render pipeline, and conventions decided. Pair with the unity-specialist agent.
---

# Unity Setup

Stand up a Unity project the studio way. Pair with `#unity-specialist`.

## Flow

1. **Version** — confirm the exact Unity LTS version; record it so agents avoid
   package APIs newer than the pinned version.
2. **Architecture** — MonoBehaviour/component composition (default) vs DOTS/ECS
   for scale. Decide where each applies; record it.
3. **Render pipeline** — URP vs HDRP vs built-in, chosen against target
   platforms. This is expensive to change later — decide early.
4. **Project structure** — assembly definitions per domain (gameplay, ui, core,
   ai) to enforce boundaries and speed compiles. ScriptableObjects for config.
5. **Conventions** — naming (PascalCase types/methods, camelCase fields), folder
   layout, and `.gitignore` for `Library/`, `Temp/`, `Obj/`.
6. **Tooling** — Unity Test Framework, Addressables if needed, version control
   settings (visible meta files, force text serialization).
7. **Record** — ask before writing `docs/tech-stack.md` with the decisions.

## Unity-specific notes

- ScriptableObjects keep designer-facing values out of code.
- Watch per-frame GC allocations; avoid LINQ/boxing in `Update`.
- Use assembly definitions to keep domains decoupled.

## Handoff

Sub-specialists when installed: DOTS/ECS, shaders/VFX, Addressables, UI Toolkit.
