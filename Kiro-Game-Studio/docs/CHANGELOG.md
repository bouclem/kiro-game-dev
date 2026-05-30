# Changelog

All notable changes to this project are documented here.
Format based on Keep a Changelog; this project follows Semantic Versioning.

## [0.2.2] — 2026-05-30

### Added
- Always-on steering `studio-precedence.md`: inside a project that installed the
  studio config, the studio's steering/rules/agents/skills take precedence over
  global/user-level steering, which mostly does not apply there. User approval,
  safety guardrails, and anti-fabrication/licensing rules are always kept.

## [0.2.1] — 2026-05-30

### Fixed
- Engine-specific skills now install flat at `.kiro/skills/<skill-name>/SKILL.md`
  instead of `.kiro/skills/engine-<name>/<skill>/SKILL.md`. Kiro requires each
  immediate child of `skills/` to be a skill folder whose name matches the
  `name` frontmatter; the extra `engine-<name>` grouping segment triggered a
  "SKILL.md not for skill" warning. The payload stays grouped by engine for
  install filtering, but the grouping segment is stripped on install/uninstall.

## [0.2.0] — 2026-05-30

### Added
- **Skills layer** installed into `.kiro/skills/<name>/SKILL.md`:
  - 15 engine-agnostic core skills: `start`, `brainstorm`, `design-system`,
    `create-architecture`, `code-review`, `balance-check`, `scope-check`,
    `sprint-plan`, `qa-plan`, `bug-report`, `playtest-report`, `prototype`,
    `release-checklist`, `patch-notes`, `setup-engine`.
  - Engine-specific setup skills, filtered by engine: `godot-setup`,
    `unity-setup`, `unreal-setup`.
- **From-scratch / no-engine track** (new `scratch` engine, flag `--scratch`):
  - 4 agents: `custom-engine-architect`, `game-loop-programmer`,
    `rendering-programmer`, `platform-programmer`.
  - 5 skills: `from-scratch-setup`, `game-loop-design`, `build-ecs`,
    `rendering-pipeline`, `asset-loading`.

### Changed
- Engine filter now applies to any `engine-<name>` folder (agents and skills),
  so engine-specific skills install with their matching engine.
- `--engine` accepts `scratch`; added `--scratch` shortcut flag.

## [0.1.0] — 2026-05-30

### Added
- `kgd` terminal CLI to scaffold a Kiro game-studio config into any project.
- Commands: `install`, `uninstall`, `list`.
- Flags: `--engine {godot,unity,unreal,none}`, shortcut flags `--godot` /
  `--unity` / `--unreal`, `--force`, `--dry-run`, `--target`, `--version`.
- `kgd --install` alias for the `install` subcommand.
- Template payload installed into `.kiro/`:
  - Always-on steering: studio architecture, coding/design/testing standards,
    context management.
  - 11 path-scoped rules (fileMatch inclusion).
  - 20 agent personas (manual inclusion): 3 directors, 8 leads, 6 specialists,
    3 engine leads.
  - 4 automation hooks (`.kiro.hook`).
- Selective per-engine agent installation.
- uv-installable, zero runtime dependencies (standard library only).
- MIT license.
