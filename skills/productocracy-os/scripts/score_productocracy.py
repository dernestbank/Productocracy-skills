#!/usr/bin/env python3
"""Calculate confidence-adjusted Productocracy scorecards.

Input JSON example:
{
  "weights": {"need": 0.25, "market": 0.15},
  "categories": {
    "need": [
      {"name": "severity", "score": 8, "confidence": 0.6},
      {"name": "frequency", "score": 7, "confidence": 0.8}
    ]
  }
}
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Criterion:
    name: str
    score: float
    confidence: float

    @property
    def adjusted(self) -> float:
        return self.score * self.confidence


def _number(value: Any, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{label} must be a number")
    return float(value)


def _criterion(raw: dict[str, Any], category: str, index: int) -> Criterion:
    name = str(raw.get("name", f"criterion-{index + 1}")).strip()
    score = _number(raw.get("score"), f"{category}.{name}.score")
    confidence = _number(raw.get("confidence"), f"{category}.{name}.confidence")
    if not 0 <= score <= 10:
        raise ValueError(f"{category}.{name}.score must be between 0 and 10")
    if not 0 <= confidence <= 1:
        raise ValueError(f"{category}.{name}.confidence must be between 0 and 1")
    return Criterion(name=name, score=score, confidence=confidence)


def calculate(payload: dict[str, Any]) -> dict[str, Any]:
    raw_categories = payload.get("categories")
    if not isinstance(raw_categories, dict) or not raw_categories:
        raise ValueError("categories must be a non-empty object")

    raw_weights = payload.get("weights", {})
    if not isinstance(raw_weights, dict):
        raise ValueError("weights must be an object")

    categories: dict[str, dict[str, Any]] = {}
    for category, rows in raw_categories.items():
        if not isinstance(rows, list) or not rows:
            raise ValueError(f"categories.{category} must be a non-empty array")
        criteria = [_criterion(row, category, i) for i, row in enumerate(rows)]
        raw_average = sum(item.score for item in criteria) / len(criteria)
        adjusted_average = sum(item.adjusted for item in criteria) / len(criteria)
        average_confidence = sum(item.confidence for item in criteria) / len(criteria)
        categories[category] = {
            "raw_score": round(raw_average, 3),
            "confidence": round(average_confidence, 3),
            "adjusted_score": round(adjusted_average, 3),
            "criteria": [
                {
                    "name": item.name,
                    "score": item.score,
                    "confidence": item.confidence,
                    "adjusted": round(item.adjusted, 3),
                }
                for item in criteria
            ],
        }

    weights: dict[str, float] = {}
    for category in categories:
        if category in raw_weights:
            weight = _number(raw_weights[category], f"weights.{category}")
            if weight < 0:
                raise ValueError(f"weights.{category} cannot be negative")
            weights[category] = weight
        else:
            weights[category] = 1.0

    total_weight = sum(weights.values())
    if total_weight <= 0:
        raise ValueError("the total category weight must be greater than zero")

    normalized = {name: value / total_weight for name, value in weights.items()}
    raw_total = sum(categories[name]["raw_score"] * normalized[name] for name in categories)
    adjusted_total = sum(
        categories[name]["adjusted_score"] * normalized[name] for name in categories
    )

    return {
        "raw_total": round(raw_total, 3),
        "confidence_adjusted_total": round(adjusted_total, 3),
        "normalized_weights": {k: round(v, 4) for k, v in normalized.items()},
        "categories": categories,
    }


def render_markdown(result: dict[str, Any]) -> str:
    lines = [
        "| Category | Weight | Raw | Confidence | Adjusted |",
        "|---|---:|---:|---:|---:|",
    ]
    for name, values in result["categories"].items():
        lines.append(
            f"| {name} | {result['normalized_weights'][name]:.1%} | "
            f"{values['raw_score']:.2f} | {values['confidence']:.2f} | "
            f"{values['adjusted_score']:.2f} |"
        )
    lines.extend(
        [
            "",
            f"**Raw total:** {result['raw_total']:.2f}/10",
            f"**Confidence-adjusted total:** {result['confidence_adjusted_total']:.2f}/10",
        ]
    )
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON file; omit to read stdin")
    parser.add_argument(
        "--format", choices=("json", "markdown"), default="json", help="Output format"
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        text = Path(args.input).read_text(encoding="utf-8") if args.input else sys.stdin.read()
        payload = json.loads(text)
        if not isinstance(payload, dict):
            raise ValueError("top-level JSON value must be an object")
        result = calculate(payload)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.format == "markdown":
        print(render_markdown(result))
    else:
        print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
