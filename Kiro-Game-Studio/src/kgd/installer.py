"""Filesystem operations for installing the Kiro Game Studio template payload.

The payload lives under ``kgd/templates/kiro`` inside the package. Installing
copies it into ``<target>/.kiro``. Engine-specialist agents are split into
per-engine folders so an install only pulls in the set the user asked for.
"""

from __future__ import annotations

import shutil
from dataclasses import dataclass, field
from importlib import resources
from pathlib import Path
from typing import Iterable

# Engine keys accepted on the CLI. "none" installs no engine specialists.
# "scratch" is the no-engine track (build a game in raw code).
VALID_ENGINES = ("godot", "unity", "unreal", "scratch", "none")

# Folders under the template payload that hold engine-specific content
# (both agents and skills live in matching engine-<name> subfolders). The core
# set is always installed; engine sets are opt-in via the selected engine.
_ENGINE_DIRS = {
    "godot": "engine-godot",
    "unity": "engine-unity",
    "unreal": "engine-unreal",
    "scratch": "engine-scratch",
}
_ALL_ENGINE_DIRS = set(_ENGINE_DIRS.values())


@dataclass
class InstallResult:
    """Outcome of an install run, used to build the terminal summary."""

    written: list[Path] = field(default_factory=list)
    skipped: list[Path] = field(default_factory=list)
    target_root: Path = Path(".")


def _payload_root() -> Path:
    """Return the on-disk path to the bundled ``kiro`` template payload."""
    # importlib.resources keeps this working whether running from source,
    # a wheel, or via `uvx`.
    return Path(str(resources.files("kgd"))) / "templates" / "kiro"


def _should_skip_for_engine(rel_path: Path, engine: str) -> bool:
    """Return True if a template file belongs to an engine set we are not installing.

    Engine-specific content lives under any ``engine-<name>`` directory (agents
    under ``steering/agents/engine-<name>/`` and skills under
    ``skills/engine-<name>/``). Any file under an engine dir other than the
    selected one is skipped. When engine is "none", all engine dirs are skipped.
    """
    parts = rel_path.parts
    # Locate an engine dir anywhere in the relative path.
    for part in parts:
        if part in _ALL_ENGINE_DIRS:
            if engine == "none":
                return True
            return part != _ENGINE_DIRS[engine]
    return False


def _iter_payload_files(payload: Path) -> Iterable[Path]:
    """Yield every file in the payload as a path relative to the payload root."""
    for path in sorted(payload.rglob("*")):
        if path.is_file():
            yield path.relative_to(payload)


def _dest_rel(rel_path: Path) -> Path:
    """Map a source payload path to its destination path inside ``.kiro``.

    Skills must live flat under ``.kiro/skills/<skill-name>/SKILL.md`` — Kiro
    treats each immediate child of ``skills/`` as one skill and requires the
    folder name to match the skill's ``name``. In the payload, engine-specific
    skills are grouped under ``skills/engine-<name>/`` so install filtering can
    select them; that grouping segment is stripped here so the installed skill
    folder name matches its ``name`` frontmatter.

    Agents under ``steering/agents/engine-<name>/`` keep their grouping — steering
    has no folder-name rule — so only the ``skills/`` tree is flattened.
    """
    parts = rel_path.parts
    if len(parts) >= 2 and parts[0] == "skills" and parts[1] in _ALL_ENGINE_DIRS:
        # Drop the engine-<name> grouping segment: skills/engine-x/foo/... -> skills/foo/...
        return Path(*parts[:1], *parts[2:])
    return rel_path


def install(
    target: Path,
    engine: str = "none",
    force: bool = False,
    dry_run: bool = False,
) -> InstallResult:
    """Copy the studio template into ``target/.kiro``.

    Args:
        target: Project directory that will receive the ``.kiro`` folder.
        engine: One of VALID_ENGINES — selects which engine agents to include.
        force: Overwrite files that already exist instead of skipping them.
        dry_run: Compute the plan and report it, but write nothing.

    Returns:
        InstallResult describing what was (or would be) written and skipped.
    """
    if engine not in VALID_ENGINES:
        raise ValueError(
            f"Unknown engine '{engine}'. Choose one of: {', '.join(VALID_ENGINES)}."
        )

    payload = _payload_root()
    if not payload.is_dir():
        raise FileNotFoundError(
            f"Template payload missing at {payload}. The package may be corrupted."
        )

    kiro_root = target / ".kiro"
    result = InstallResult(target_root=kiro_root)

    for rel_path in _iter_payload_files(payload):
        if _should_skip_for_engine(rel_path, engine):
            continue

        src = payload / rel_path
        dst = kiro_root / _dest_rel(rel_path)

        if dst.exists() and not force:
            result.skipped.append(dst)
            continue

        if not dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        result.written.append(dst)

    return result


def uninstall(target: Path, dry_run: bool = False) -> list[Path]:
    """Remove studio-managed files from ``target/.kiro``.

    Only files that ship in the payload are removed, so unrelated user files
    in ``.kiro`` are left untouched. Empty directories left behind are pruned.

    Returns:
        The list of files that were (or would be) removed.
    """
    payload = _payload_root()
    kiro_root = target / ".kiro"
    removed: list[Path] = []

    if not kiro_root.is_dir():
        return removed

    for rel_path in _iter_payload_files(payload):
        dst = kiro_root / _dest_rel(rel_path)
        if dst.exists():
            removed.append(dst)
            if not dry_run:
                dst.unlink()

    if not dry_run:
        _prune_empty_dirs(kiro_root)

    return removed


def _prune_empty_dirs(root: Path) -> None:
    """Delete empty directories under ``root``, deepest first. Keeps ``root``."""
    for path in sorted(root.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if path.is_dir() and not any(path.iterdir()):
            path.rmdir()


def list_payload() -> dict[str, list[str]]:
    """Group payload files by top-level category for the ``kgd list`` command."""
    payload = _payload_root()
    groups: dict[str, list[str]] = {}
    for rel_path in _iter_payload_files(payload):
        category = rel_path.parts[0] if len(rel_path.parts) > 1 else "(root)"
        groups.setdefault(category, []).append(rel_path.as_posix())
    return groups
