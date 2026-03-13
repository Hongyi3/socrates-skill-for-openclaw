#!/usr/bin/env python3

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "socrates" / "SKILL.md"
OPENAI_YAML = ROOT / "socrates" / "agents" / "openai.yaml"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\n(.*?)\n---\n\n(.*)$", text, re.DOTALL)
    if not match:
        fail("SKILL.md must start with YAML frontmatter followed by a blank line.")
    raw_frontmatter, body = match.groups()
    fields: dict[str, str] = {}
    for line in raw_frontmatter.splitlines():
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            fail(f"Invalid frontmatter line: {line!r}")
        fields[key.strip()] = value.strip()
    return fields, body


def validate_skill() -> None:
    text = SKILL.read_text(encoding="utf-8")
    fields, body = parse_frontmatter(text)
    if set(fields) != {"name", "description"}:
        fail("SKILL.md frontmatter must contain only 'name' and 'description'.")
    if fields["name"] != "socrates":
        fail("SKILL.md name must be 'socrates'.")
    if len(fields["description"]) < 80:
        fail("SKILL.md description should be specific enough to guide implicit invocation.")
    required_headings = [
        "# Socrates",
        "## Quick Trigger Guide",
        "## Core Protocol",
        "## Compression Rules",
        "## Delegation Rules",
        "## Guardrails",
        "## References",
    ]
    for heading in required_headings:
        if heading not in body:
            fail(f"Missing heading in SKILL.md: {heading}")
    section_order = [
        "Socratic Pass",
        "Action Plan",
        "Delegation Contract",
    ]
    positions = [body.find(token) for token in section_order]
    if positions != sorted(positions):
        fail("SKILL.md must keep the public output contract in order.")


def validate_openai_yaml() -> None:
    lines = OPENAI_YAML.read_text(encoding="utf-8").splitlines()
    required_prefixes = {
        "  display_name:": '"Socrates"',
        "  short_description:": None,
        "  icon_small:": '"./assets/icon-small.svg"',
        "  icon_large:": '"./assets/icon-large.svg"',
        "  brand_color:": '"#0F766E"',
        "  default_prompt:": None,
        "  allow_implicit_invocation:": "true",
    }
    seen: dict[str, str] = {}
    for line in lines:
        stripped = line.rstrip()
        for prefix in required_prefixes:
            if stripped.startswith(prefix):
                seen[prefix] = stripped[len(prefix) :].strip()
    missing = [prefix for prefix in required_prefixes if prefix not in seen]
    if missing:
        fail(f"Missing fields in openai.yaml: {', '.join(missing)}")
    for prefix, expected in required_prefixes.items():
        value = seen[prefix]
        if expected is not None and value != expected:
            fail(f"Unexpected value for {prefix} {value!r}")
        if prefix != "  allow_implicit_invocation:" and not re.match(r'^".*"$', value):
            fail(f"String values in openai.yaml must be quoted: {prefix}")
    if "$socrates" not in seen["  default_prompt:"]:
        fail("default_prompt must explicitly mention $socrates.")


def main() -> None:
    validate_skill()
    validate_openai_yaml()
    print("Skill metadata is valid.")


if __name__ == "__main__":
    main()
