"""Command-line interface for Kiro Game Studio (``kgd``).

Run inside a terminal (PowerShell, cmd, bash), not from within Kiro.

Examples:
    kgd install                 # scaffold .kiro/ into the current project
    kgd install --godot         # also install the Godot agent set
    kgd --install --unity       # alias form, same as `kgd install --unity`
    kgd install --engine none --dry-run
    kgd list
    kgd uninstall
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .installer import (
    VALID_ENGINES,
    install,
    list_payload,
    uninstall,
)

# Engine flags that act as shortcuts for `--engine <name>`.
_ENGINE_FLAGS = ("godot", "unity", "unreal", "scratch")


def _add_engine_args(parser: argparse.ArgumentParser) -> None:
    """Attach engine selection options shared by install-style commands."""
    parser.add_argument(
        "--engine",
        choices=VALID_ENGINES,
        default=None,
        help="Engine specialist set to include (default: none).",
    )
    for flag in _ENGINE_FLAGS:
        parser.add_argument(
            f"--{flag}",
            dest="engine_flag",
            action="store_const",
            const=flag,
            help=f"Shortcut for --engine {flag}.",
        )


def _resolve_engine(args: argparse.Namespace) -> str:
    """Pick the engine from either --engine or a shortcut flag.

    Raises SystemExit if both are given and disagree, to avoid silent surprises.
    """
    explicit = getattr(args, "engine", None)
    shortcut = getattr(args, "engine_flag", None)

    if explicit and shortcut and explicit != shortcut:
        raise SystemExit(
            f"Conflicting engine selection: --engine {explicit} vs --{shortcut}. "
            "Pick one."
        )
    return explicit or shortcut or "none"


def build_parser() -> argparse.ArgumentParser:
    """Construct the top-level argument parser with subcommands."""
    parser = argparse.ArgumentParser(
        prog="kgd",
        description="Kiro Game Studio — scaffold a game-dev studio config into a Kiro project.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"kgd {__version__}",
    )
    # Alias: `kgd --install` behaves like `kgd install`.
    parser.add_argument(
        "--install",
        action="store_true",
        help="Alias for the `install` subcommand.",
    )
    _add_engine_args(parser)
    parser.add_argument(
        "--target",
        type=Path,
        default=Path.cwd(),
        help="Project directory to install into (default: current directory).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite files that already exist.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would change without writing anything.",
    )

    sub = parser.add_subparsers(dest="command")

    p_install = sub.add_parser("install", help="Scaffold .kiro/ studio config into a project.")
    _add_engine_args(p_install)
    p_install.add_argument("--target", type=Path, default=Path.cwd(),
                           help="Project directory to install into (default: current directory).")
    p_install.add_argument("--force", action="store_true", help="Overwrite existing files.")
    p_install.add_argument("--dry-run", action="store_true",
                           help="Show what would change without writing anything.")

    p_uninstall = sub.add_parser("uninstall", help="Remove studio-managed files from .kiro/.")
    p_uninstall.add_argument("--target", type=Path, default=Path.cwd(),
                             help="Project directory to clean (default: current directory).")
    p_uninstall.add_argument("--dry-run", action="store_true",
                             help="Show what would be removed without deleting.")

    sub.add_parser("list", help="List the bundled agents, rules, and hooks.")

    return parser


def _cmd_install(args: argparse.Namespace) -> int:
    engine = _resolve_engine(args)
    result = install(
        target=args.target,
        engine=engine,
        force=getattr(args, "force", False),
        dry_run=getattr(args, "dry_run", False),
    )
    root = result.target_root
    verb = "Would write" if args.dry_run else "Wrote"

    print(f"Kiro Game Studio install -> {root}")
    print(f"  engine: {engine}")
    print(f"  {verb}: {len(result.written)} file(s)")
    print(f"  skipped (already exist): {len(result.skipped)} file(s)")

    if result.skipped and not args.force:
        print("  Re-run with --force to overwrite skipped files.")
    if args.dry_run:
        for path in result.written:
            print(f"    + {path.relative_to(root.parent)}")
    print("Done.")
    return 0


def _cmd_uninstall(args: argparse.Namespace) -> int:
    removed = uninstall(target=args.target, dry_run=args.dry_run)
    verb = "Would remove" if args.dry_run else "Removed"
    print(f"{verb} {len(removed)} studio file(s) from {args.target / '.kiro'}.")
    return 0


def _cmd_list(_: argparse.Namespace) -> int:
    groups = list_payload()
    if not groups:
        print("No template payload found.")
        return 1
    print("Bundled Kiro Game Studio payload:\n")
    for category, files in sorted(groups.items()):
        print(f"{category}/  ({len(files)} files)")
        for f in files:
            print(f"  {f}")
        print()
    return 0


def main(argv: list[str] | None = None) -> int:
    """Entry point referenced by the ``kgd`` console script."""
    parser = build_parser()
    args = parser.parse_args(argv)

    # Resolve which action to run: explicit subcommand, or the --install alias.
    command = args.command
    if command is None and getattr(args, "install", False):
        command = "install"

    if command == "install":
        return _cmd_install(args)
    if command == "uninstall":
        return _cmd_uninstall(args)
    if command == "list":
        return _cmd_list(args)

    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
