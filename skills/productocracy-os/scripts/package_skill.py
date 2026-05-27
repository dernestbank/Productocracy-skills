#!/usr/bin/env python3
"""Create installable ZIP packages for ChatGPT/Codex and Claude Code."""

from __future__ import annotations

import shutil
import sys
import zipfile
from pathlib import Path


EXCLUDED_PARTS = {"dist", ".git", "__pycache__", ".pytest_cache"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}


def should_include(path: Path) -> bool:
    return not any(part in EXCLUDED_PARTS for part in path.parts) and path.suffix not in EXCLUDED_SUFFIXES


def add_tree(archive: zipfile.ZipFile, source: Path, archive_root: Path) -> None:
    for path in sorted(source.rglob("*")):
        relative = path.relative_to(source)
        if not should_include(relative) or not path.is_file():
            continue
        archive.write(path, (archive_root / relative).as_posix())


def package(root: Path) -> tuple[Path, Path, Path]:
    skill_dir = root / "skills" / "productocracy-os"
    if not (skill_dir / "SKILL.md").is_file():
        raise FileNotFoundError(f"missing skill: {skill_dir / 'SKILL.md'}")
    if not (root / ".claude-plugin" / "plugin.json").is_file():
        raise FileNotFoundError("missing Claude plugin manifest")

    dist = root / "dist"
    if dist.exists():
        shutil.rmtree(dist)
    dist.mkdir(parents=True)

    chatgpt_zip = dist / "productocracy-os-chatgpt.zip"
    with zipfile.ZipFile(chatgpt_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        add_tree(archive, skill_dir, Path("productocracy-os"))

    claude_zip = dist / "productocracy-os-claude-plugin.zip"
    with zipfile.ZipFile(claude_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(root.rglob("*")):
            relative = path.relative_to(root)
            if not should_include(relative) or not path.is_file():
                continue
            archive.write(path, (Path("productocracy-os") / relative).as_posix())

    codex_zip = dist / "productocracy-os-codex-plugin.zip"
    with zipfile.ZipFile(codex_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for relative_root in (
            Path(".codex-plugin"),
            Path("skills"),
            Path("README.md"),
            Path("CONCEPTS.md"),
            Path("CHANGELOG.md"),
            Path("docs"),
        ):
            source = root / relative_root
            if source.is_dir():
                add_tree(archive, source, Path("productocracy-os") / relative_root)
            elif source.is_file():
                archive.write(source, (Path("productocracy-os") / relative_root).as_posix())

    return chatgpt_zip, claude_zip, codex_zip


def main() -> int:
    root = Path(__file__).resolve().parents[3]
    try:
        outputs = package(root)
    except (OSError, ValueError) as exc:
        print(f"packaging failed: {exc}", file=sys.stderr)
        return 1
    for output in outputs:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
