#!/usr/bin/env python3
"""Validate Productocracy opportunity, learning, pulse, or handoff artifacts."""

from __future__ import annotations

import re
import sys
from pathlib import Path


FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
STAGES = {
    "discovery",
    "evaluating",
    "validating",
    "designed",
    "launch-ready",
    "launched",
    "scaling",
    "archived",
}
DECISIONS = {
    "observe",
    "research",
    "validate",
    "prototype",
    "build",
    "productize",
    "launch",
    "scale",
    "pause",
    "reject",
    "archive",
}
REQUIRED_OPPORTUNITY_HEADINGS = {
    "## Goal Capsule",
    "## Problem Contract",
    "## Customer Contract",
    "## Evidence Ledger",
    "## Decision Log",
    "## Next Gate",
}


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("missing YAML frontmatter")
    values: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#") or line.startswith((" ", "\t")):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values, text[match.end() :]


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        text = path.read_text(encoding="utf-8")
        metadata, body = parse_frontmatter(text)
    except (OSError, UnicodeError, ValueError) as exc:
        return [str(exc)]

    contract = metadata.get("artifact_contract", "")
    if contract == "productocracy-opportunity/v1":
        for key in (
            "opportunity_id",
            "title",
            "stage",
            "decision_status",
            "created_at",
            "updated_at",
            "evidence_confidence",
        ):
            if not metadata.get(key):
                errors.append(f"missing opportunity metadata: {key}")
        if metadata.get("stage") not in STAGES:
            errors.append(f"invalid stage: {metadata.get('stage')!r}")
        if metadata.get("decision_status") not in DECISIONS:
            errors.append(f"invalid decision_status: {metadata.get('decision_status')!r}")
        try:
            confidence = float(metadata.get("evidence_confidence", ""))
            if not 0 <= confidence <= 1:
                raise ValueError
        except ValueError:
            errors.append("evidence_confidence must be between 0 and 1")
        headings = {line.strip() for line in body.splitlines() if line.startswith("## ")}
        for heading in sorted(REQUIRED_OPPORTUNITY_HEADINGS - headings):
            errors.append(f"missing required heading: {heading}")
    elif contract in {
        "productocracy-learning/v1",
        "productocracy-pulse/v1",
        "productocracy-handoff/v1",
        "productocracy-strategy/v1",
    }:
        if not body.strip():
            errors.append("artifact body is empty")
    else:
        errors.append(f"unsupported artifact_contract: {contract!r}")

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_product_artifact.py <artifact.md>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1]).expanduser()
    errors = validate(path)
    if errors:
        print(f"Productocracy artifact validation failed: {path}")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Productocracy artifact validation passed: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
