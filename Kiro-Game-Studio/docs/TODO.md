# TODO

## Done (v0.2.0)
- Skills layer in `.kiro/skills/<name>/SKILL.md`: 15 core + 3 engine-setup skills
- From-scratch / no-engine track: `--scratch` engine, 4 agents + 5 skills
- Engine filter extended to skills folders and the `scratch` track

## Done (v0.1.0)
- `kgd` CLI: install / uninstall / list, with --engine, --force, --dry-run, --target
- `--install` alias and `--godot` / `--unity` / `--unreal` shortcut flags
- Template payload: always-on steering, 11 path-scoped rules, 20 agent personas, 4 hooks
- Selective engine agent install (godot / unity / unreal / none)
- Zero-dependency, uv-installable package

## Next
- Port the remaining workflow skills (design-review, milestone-review,
  retrospective, content-audit, perf-profile, tech-debt, localize, team-* orchestration).
- Add engine sub-specialist agents (Godot: GDScript/C#/shader/GDExtension; Unity:
  DOTS/shader/addressables/UI; Unreal: GAS/Blueprint/replication/UMG) + their skills.
- Expand the Tier-3 specialist roster toward the full set (level, economy,
  technical-artist, sound-designer, writer, world-builder, ux-designer, etc.).
- Optional: document templates (GDD, ADR, sprint plan) under templates/kiro.
- Tests for the installer (engine filtering incl. scratch, conflict handling,
  dry-run, uninstall pruning).

## Known limitations
- Agent personas are steering files (loaded via `#name`), not native Kiro custom agents.
- Hooks use the documented `.kiro.hook` schema; verify in-IDE after first install.
