---
name: unreal-setup
description: Configure an Unreal Engine 5 project for the studio workflow. Use when the engine is Unreal and you need project structure, the C++/Blueprint boundary, and conventions decided. Pair with the unreal-specialist agent.
---

# Unreal Setup

Stand up an Unreal Engine 5 project the studio way. Pair with `#unreal-specialist`.

## Flow

1. **Version** — confirm the exact UE5 version; record it so agents avoid APIs
   newer than the pinned version.
2. **C++ / Blueprint boundary** — C++ for systems, performance, and stable APIs;
   Blueprint for designer-facing tuning and composition. Define and record the
   boundary per system.
3. **Gameplay framework** — GameMode/State, Pawn/Controller, and Subsystems for
   cross-cutting services. Decide whether GAS is worth its complexity.
4. **Project structure** — module layout, content folder conventions, naming
   (prefixes: `A`/`U`/`F`/`B` per UE convention), and a clear plugin strategy.
5. **Rendering budget** — Nanite/Lumen targets vs. target hardware; decide early.
6. **Tooling** — `.gitignore` for `Binaries/`, `Intermediate/`, `Saved/`,
   `DerivedDataCache/`; headless test runner with `-nullrhi`; source control
   provider for binary assets.
7. **Record** — ask before writing `docs/tech-stack.md` with the decisions.

## Unreal-specific notes

- Expose tuning to designers via `UPROPERTY` and data assets.
- Keep authoritative logic in C++ for multiplayer titles.
- Mind tick cost — use tick groups and disable tick where possible.

## Handoff

Sub-specialists when installed: GAS, Blueprint architecture, replication,
UMG/CommonUI.
