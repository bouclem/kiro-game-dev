---
name: start
description: Entry point for a Kiro Game Studio session. Use when beginning a new game project or unsure where to start. Asks where you are (no idea, vague concept, clear design, existing code) and routes you to the right workflow and agents.
---

# Start

Guided onboarding. Do not assume — ask first, then route.

## Step 1 — Locate the user

Ask which best describes where they are:

1. **No idea yet** — want to explore concepts → route to `#brainstorm`.
2. **Vague concept** — have a seed, need to shape it → `#brainstorm` then
   `#design-system`.
3. **Clear design** — know the game, need to build → `#setup-engine`, then
   `#create-architecture`, then `#sprint-plan`.
4. **Existing project** — adopting code that already exists → scan `src/`,
   `design/`, `docs/`, report what exists and what's missing, suggest gaps to
   fill.

## Step 2 — Confirm engine track

Ask which build target applies, so the right specialist skills/agents are used:

- Godot 4 → `#godot-specialist`, `#godot-setup`
- Unity → `#unity-specialist`, `#unity-setup`
- Unreal 5 → `#unreal-specialist`, `#unreal-setup`
- From scratch / no engine → `#custom-engine-architect`, `#from-scratch-setup`

If unsure, use `#setup-engine` to choose.

## Step 3 — Set up structure

Confirm before creating anything. Offer to create the standard folders
(`design/gdd/`, `docs/architecture/`, `production/session-state/`, `src/`,
`tests/`) only if the user approves.

## Principles

- One question at a time when context is thin.
- Never scaffold files without explicit approval.
- Hand off to the most specific agent/skill rather than doing everything here.
