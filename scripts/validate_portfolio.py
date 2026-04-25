#!/usr/bin/env python3
"""Lightweight portfolio validation checks."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_ROOT_FILES = [
    "README.md",
    "PORTFOLIO_INDEX.md",
    "CASE_STUDY_TEMPLATE.md",
    "CONTRIBUTING.md",
    "LICENSE",
    ".gitignore",
    "docs/portfolio_principles.md",
    "docs/evidence_levels.md",
    "docs/audit_methodology.md",
    "docs/candidate_selection_criteria.md",
    "docs/expert_contact_policy.md",
    "docs/ai_operator_skill_map.md",
    "docs/future_targets.md",
    "backlog/candidate_papers.md",
    "backlog/candidate_repos.md",
    "backlog/scoring_rubric.md",
    "data/portfolio_cases.json",
]

REQUIRED_CASE_FILES = [
    "README.md",
    "case_study.md",
    "evidence.md",
    "workflow.md",
    "artifacts.md",
    "external_acknowledgment.md",
    "non_claims.md",
    "links.md",
]

DISALLOWED_CLAIMS = [
    re.compile(r"\bendorsed\b", re.IGNORECASE),
    re.compile(r"\bexpert-certified\b", re.IGNORECASE),
]

PRIVATE_QUOTE_PATTERN = re.compile(
    r"(private correspondence|private email|author email)\s*:\s*[\"'“”]",
    re.IGNORECASE,
)


def iter_text_files() -> list[Path]:
    skipped_dirs = {".git", "__pycache__"}
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if any(part in skipped_dirs for part in path.parts):
            continue
        if path.is_file() and path.suffix in {".md", ".py", ".json", ""}:
            files.append(path)
    return files


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    for rel in REQUIRED_ROOT_FILES:
        if not (ROOT / rel).exists():
            errors.append(f"missing required file: {rel}")

    cases_path = ROOT / "data/portfolio_cases.json"
    cases = []
    if cases_path.exists():
        try:
            cases = json.loads(cases_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"data/portfolio_cases.json does not parse: {exc}")

    if not isinstance(cases, list):
        errors.append("data/portfolio_cases.json must contain a list")
        cases = []

    for case in cases:
        case_id = str(case.get("id", "")).strip()
        slug = str(case.get("title", "")).lower().replace(" ", "-")
        if case_id == "001":
            case_dir = ROOT / "case_studies/001-eml-qualified-reproduction-audit"
        else:
            case_dir = ROOT / "case_studies" / f"{case_id}-{slug}"

        if not case_dir.exists():
            errors.append(f"missing case folder for case {case_id}: {case_dir.relative_to(ROOT)}")
            continue

        for filename in REQUIRED_CASE_FILES:
            if not (case_dir / filename).exists():
                errors.append(f"case {case_id} missing {filename}")

    placeholder = ROOT / "case_studies/002-placeholder/README.md"
    if not placeholder.exists():
        errors.append("missing placeholder case README")

    for path in iter_text_files():
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(ROOT)
        for pattern in DISALLOWED_CLAIMS:
            if pattern.search(text):
                errors.append(f"disallowed claim language in {rel}: {pattern.pattern}")
        if PRIVATE_QUOTE_PATTERN.search(text):
            warnings.append(f"possible private correspondence quote in {rel}")

    print("Portfolio validation")
    print("====================")
    print(f"Root: {ROOT}")
    print(f"Cases: {len(cases)}")
    for case in cases:
        print(
            "- {id}: {title} | {status}".format(
                id=case.get("id", "unknown"),
                title=case.get("title", "untitled"),
                status=case.get("status", "unknown status"),
            )
        )

    if warnings:
        print("\nWarnings:")
        for warning in warnings:
            print(f"- {warning}")
    else:
        print("\nWarnings: none")

    if errors:
        print("\nErrors:")
        for error in errors:
            print(f"- {error}")
        return 1

    print("\nValidation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
