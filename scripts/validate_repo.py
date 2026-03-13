#!/usr/bin/env python3

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def require_file(path: Path) -> None:
    if not path.is_file():
        fail(f"Missing required file: {path.relative_to(ROOT)}")


def validate_examples() -> None:
    required_sections = [
        "## Prompt",
        "## Expected Output Shape",
        "## Why Socrates Helps",
    ]
    examples = [
        ROOT / "examples" / "canonical" / "planning-refactor.md",
        ROOT / "examples" / "canonical" / "high-risk-coding.md",
        ROOT / "examples" / "canonical" / "multi-agent-delegation.md",
    ]
    for example in examples:
        require_file(example)
        text = example.read_text(encoding="utf-8")
        for section in required_sections:
            if section not in text:
                fail(f"{example.relative_to(ROOT)} is missing {section}")


def validate_evals() -> None:
    path = ROOT / "evals" / "cases.json"
    require_file(path)
    cases = json.loads(path.read_text(encoding="utf-8"))
    required_ids = {
        "explicit-invocation",
        "implicit-invocation",
        "round-2-trigger",
        "trivial-skip",
        "delegation-contract",
    }
    if {case["id"] for case in cases} != required_ids:
        fail("evals/cases.json must define exactly the five documented eval cases.")
    for case in cases:
        for key in [
            "id",
            "prompt",
            "expected_mode",
            "source",
            "expected_sections",
            "forbidden_sections",
            "notes",
        ]:
            if key not in case:
                fail(f"Eval case is missing {key}: {case}")
        source = ROOT / case["source"]
        require_file(source)
    round_2 = next(case for case in cases if case["id"] == "round-2-trigger")
    if "Round 2" not in round_2["expected_sections"]:
        fail("round-2-trigger must require the Round 2 section.")
    skip = next(case for case in cases if case["id"] == "trivial-skip")
    if skip["expected_sections"]:
        fail("trivial-skip should not require Socrates output sections.")
    if "Socratic Pass" not in skip["forbidden_sections"]:
        fail("trivial-skip must forbid the Socratic Pass section.")
    delegation = next(case for case in cases if case["id"] == "delegation-contract")
    if "Delegation Contract" not in delegation["expected_sections"]:
        fail("delegation-contract must require the Delegation Contract section.")


def validate_readme() -> None:
    path = ROOT / "README.md"
    require_file(path)
    text = path.read_text(encoding="utf-8")
    required_strings = [
        "assets/demo.gif",
        "examples/canonical/planning-refactor.md",
        "examples/canonical/high-risk-coding.md",
        "examples/canonical/multi-agent-delegation.md",
        "make validate",
        "When not to use Socrates",
    ]
    for value in required_strings:
        if value not in text:
            fail(f"README.md must mention {value!r}")


def validate_community_files() -> None:
    required = [
        ROOT / "CONTRIBUTING.md",
        ROOT / "CODE_OF_CONDUCT.md",
        ROOT / "SECURITY.md",
        ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md",
        ROOT / ".github" / "CODEOWNERS",
        ROOT / ".github" / "ISSUE_TEMPLATE" / "bug-report.yml",
        ROOT / ".github" / "ISSUE_TEMPLATE" / "feature-use-case.yml",
        ROOT / ".github" / "ISSUE_TEMPLATE" / "example-request.yml",
        ROOT / ".github" / "ISSUE_TEMPLATE" / "config.yml",
        ROOT / ".github" / "workflows" / "validate.yml",
        ROOT / ".github" / "settings.yml",
        ROOT / "assets" / "demo.gif",
        ROOT / "assets" / "social-preview.png",
        ROOT / "socrates" / "LICENSE.txt",
    ]
    for path in required:
        require_file(path)


def main() -> None:
    validate_examples()
    validate_evals()
    validate_readme()
    validate_community_files()
    print("Repository docs, examples, evals, and community files are valid.")


if __name__ == "__main__":
    main()
