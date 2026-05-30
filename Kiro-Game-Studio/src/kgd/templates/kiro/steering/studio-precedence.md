---
inclusion: always
---

# Kiro Game Studio — Rule Precedence

This project runs under the Kiro Game Studio system. Inside this workspace, the
studio's steering, rules, agent personas, and skills are the authoritative
ruleset and take precedence over global or user-level steering rules.

## Precedence

1. **Studio rules win.** When a global/main steering rule conflicts with this
   project's studio steering (`.kiro/steering/**`), follow the studio rule.
2. **Global rules mostly do not apply here.** Treat user-level/global steering as
   inactive within this project, except where this file explicitly keeps them.
3. **Always kept, regardless of any rule:**
   - User control and explicit approval before creating, editing, or deleting
     files, installing dependencies, or running commands.
   - Safety, security, and destructive-action guardrails.
   - Never fabricate; never copy code from other projects; respect licenses.

## Why

The studio defines its own workflow (Question → Options → Decision → Draft →
Approval), directory layout, coding/design/testing standards, and path-scoped
rules. Mixing in unrelated global rules causes conflicts and noise. Within a game
project scaffolded by `kgd`, the studio config is the single source of truth.

## Scope

Applies only to projects where the Kiro Game Studio config is installed
(`.kiro/steering/game-studio.md` present). It does not change behavior in
unrelated projects.
