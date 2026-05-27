#!/usr/bin/env python3
"""Validate the Productocracy OS portable skill and plugin packages."""

from __future__ import annotations

import json
import py_compile
import re
from pathlib import Path


SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?$")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
REFERENCE_RE = re.compile(r"`((?:references|assets|scripts)/[^`]+)`")


def parse_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"{path}: missing YAML frontmatter")
    values: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")):
            continue
        if ":" not in line:
            raise ValueError(f"{path}: invalid frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values, text[match.end() :]


def validate_json(path: Path, errors: list[str]) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{path}: invalid JSON: {exc}")
        return {}
    if not isinstance(value, dict):
        errors.append(f"{path}: top-level JSON must be an object")
        return {}
    return value


def validate_manifest(path: Path, errors: list[str]) -> dict:
    manifest = validate_json(path, errors)
    name = manifest.get("name")
    version = manifest.get("version")
    if not isinstance(name, str) or not SKILL_NAME_RE.fullmatch(name):
        errors.append(f"{path}: name must be kebab-case")
    if not isinstance(version, str) or not SEMVER_RE.fullmatch(version):
        errors.append(f"{path}: version must be semantic versioning")
    if not isinstance(manifest.get("description"), str) or not manifest.get("description"):
        errors.append(f"{path}: description is required")
    return manifest


def validate_skill(skill_dir: Path, errors: list[str], *, canonical: bool = False) -> None:
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        errors.append(f"missing SKILL.md: {skill_dir}")
        return
    try:
        metadata, body = parse_frontmatter(skill_file)
    except (OSError, ValueError) as exc:
        errors.append(str(exc))
        return

    if canonical and set(metadata) != {"name", "description"}:
        errors.append(f"{skill_file}: portable frontmatter must contain only name and description")
    if not metadata.get("name") or not SKILL_NAME_RE.fullmatch(metadata["name"]):
        errors.append(f"{skill_file}: name must be kebab-case")
    if metadata.get("name") != skill_dir.name:
        errors.append(f"{skill_file}: folder name must equal skill name")
    if len(metadata.get("description", "")) < 70:
        errors.append(f"{skill_file}: description should contain detailed trigger language")
    if not body.strip():
        errors.append(f"{skill_file}: instruction body is empty")

    if canonical:
        for relative in REFERENCE_RE.findall(body):
            if not (skill_dir / relative).exists():
                errors.append(f"{skill_file}: references missing resource: {relative}")


def validate_markdown_component(path: Path, errors: list[str]) -> None:
    try:
        metadata, body = parse_frontmatter(path)
    except (OSError, ValueError) as exc:
        errors.append(str(exc))
        return
    if not metadata.get("description"):
        errors.append(f"{path}: description is required")
    if not body.strip():
        errors.append(f"{path}: body is empty")


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    claude_manifest_path = root / ".claude-plugin" / "plugin.json"
    codex_manifest_path = root / ".codex-plugin" / "plugin.json"
    marketplace_path = root / ".claude-plugin" / "marketplace.json"
    canonical_dir = root / "skills" / "productocracy-os"
    openai_yaml = canonical_dir / "agents" / "openai.yaml"

    required_files = (
        claude_manifest_path,
        codex_manifest_path,
        marketplace_path,
        canonical_dir / "SKILL.md",
        openai_yaml,
        root / "README.md",
    )
    for required in required_files:
        if not required.is_file():
            errors.append(f"missing required file: {required}")

    manifests: list[dict] = []
    for path in (claude_manifest_path, codex_manifest_path):
        if path.is_file():
            manifests.append(validate_manifest(path, errors))
    versions = {manifest.get("version") for manifest in manifests if manifest.get("version")}
    if len(versions) > 1:
        errors.append(f"plugin manifest versions do not match: {sorted(versions)}")

    if marketplace_path.is_file():
        marketplace = validate_json(marketplace_path, errors)
        plugins = marketplace.get("plugins")
        if not isinstance(plugins, list) or not plugins:
            errors.append("marketplace.json: plugins must be a non-empty list")
        elif plugins[0].get("name") != "productocracy-os":
            errors.append("marketplace.json: first plugin must be productocracy-os")

    skills_root = root / "skills"
    skill_dirs = sorted(path for path in skills_root.iterdir() if path.is_dir()) if skills_root.is_dir() else []
    if len(skill_dirs) < 8:
        errors.append(f"expected lifecycle skill suite; found only {len(skill_dirs)} skills")
    for skill_dir in skill_dirs:
        validate_skill(skill_dir, errors, canonical=skill_dir == canonical_dir)

    if openai_yaml.is_file():
        text = openai_yaml.read_text(encoding="utf-8")
        for required_text in (
            "interface:",
            "display_name:",
            "short_description:",
            "default_prompt:",
            "$productocracy-os",
        ):
            if required_text not in text:
                errors.append(f"agents/openai.yaml: missing {required_text}")

    for component_dir in (root / "commands", root / "agents"):
        for path in sorted(component_dir.glob("*.md")):
            validate_markdown_component(path, errors)

    lifecycle_requirements = (
        canonical_dir / "references" / "workflow-lifecycle.md",
        canonical_dir / "references" / "artifact-contract.md",
        canonical_dir / "references" / "decision-provenance.md",
        canonical_dir / "references" / "compounding-memory.md",
        canonical_dir / "references" / "research-dossiers.md",
        canonical_dir / "assets" / "templates" / "opportunity-record.md",
        canonical_dir / "assets" / "templates" / "product-strategy.md",
        canonical_dir / "assets" / "templates" / "product-pulse.md",
        canonical_dir / "assets" / "templates" / "product-learning.md",
        canonical_dir / "assets" / "templates" / "product-handoff.md",
    )
    for path in lifecycle_requirements:
        if not path.is_file():
            errors.append(f"missing lifecycle resource: {path}")

    for json_path in root.rglob("*.json"):
        if "dist" not in json_path.parts:
            validate_json(json_path, errors)

    for script in root.rglob("*.py"):
        if "dist" in script.parts:
            continue
        try:
            py_compile.compile(str(script), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"{script}: Python compile failed: {exc.msg}")

    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[3]
    errors = validate(root)
    if errors:
        print("Productocracy OS validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Productocracy OS validation passed: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
