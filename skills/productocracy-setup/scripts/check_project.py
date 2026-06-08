#!/usr/bin/env python3
"""Check a repository for Productocracy OS project-local structure."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


MEMORY_DIRS = (
    "docs/productocracy/opportunities",
    "docs/productocracy/experiments",
    "docs/productocracy/pulses",
    "docs/productocracy/learnings",
    "docs/productocracy/handoffs",
)


def repo_root(start: Path) -> tuple[Path, bool]:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=start,
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return start.resolve(), False
    return Path(result.stdout.strip()).resolve(), True


def ignored_by_git(root: Path, relative: str) -> bool | None:
    if not (root / ".git").exists():
        return None
    try:
        result = subprocess.run(
            ["git", "check-ignore", "-q", relative],
            cwd=root,
            check=False,
        )
    except OSError:
        return None
    return result.returncode == 0


def check(start: Path) -> dict[str, object]:
    root, is_git = repo_root(start)
    local_config = ".productocracy/config.local.yaml"
    example_config = ".productocracy/config.local.example.yaml"

    return {
        "root": str(root),
        "git_repository": is_git,
        "strategy": {
            "path": "PRODUCT_STRATEGY.md",
            "exists": (root / "PRODUCT_STRATEGY.md").is_file(),
        },
        "concepts": {
            "path": "PRODUCT_CONCEPTS.md",
            "exists": (root / "PRODUCT_CONCEPTS.md").is_file(),
        },
        "config": {
            "example_exists": (root / example_config).is_file(),
            "local_exists": (root / local_config).is_file(),
            "local_gitignored": ignored_by_git(root, local_config),
        },
        "memory_directories": {
            relative: (root / relative).is_dir() for relative in MEMORY_DIRS
        },
        "instruction_files": {
            name: (root / name).is_file()
            for name in ("AGENTS.md", "CLAUDE.md", "README.md")
        },
    }


def main() -> int:
    start = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else Path.cwd()
    if not start.exists() or not start.is_dir():
        print(f"project path is not a directory: {start}", file=sys.stderr)
        return 2
    print(json.dumps(check(start), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
