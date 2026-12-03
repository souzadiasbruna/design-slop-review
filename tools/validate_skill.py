#!/usr/bin/env python3
"""Check the skill's structure. Needs no private test data."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skill" / "design-deslop-review"
REFS = SKILL_DIR / "references"
RULE_FILES = ["ai-tells.md", "accessibility.md", "typography.md", "layout.md", "color.md", "components.md", "imagery-motion.md"]
REQUIRED_FIELDS = ["- Type:", "- Severity:", "- Look for:", "- Fix:"]
SEVERITIES = {"High", "Medium", "Low"}


def fail(message):
    print(f"ERROR: {message}")
    sys.exit(1)


def main():
    for name in ("LICENSE.md", "COMMERCIAL-LICENSE.md", "VERSION", "CHANGELOG.md"):
        if not (ROOT / name).exists():
            fail(f"{name} is missing")
    version = (ROOT / "VERSION").read_text().strip()

    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\n") or "name: design-deslop-review" not in skill or "\ndescription: " not in skill:
        fail("SKILL.md frontmatter is invalid")
    m = re.search(r"Version: ([0-9.]+)\.", skill)
    if not m or m.group(1) != version:
        fail(f"SKILL.md version does not match VERSION ({version})")
    if f"## {version} " not in (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"):
        fail(f"CHANGELOG.md has no entry for {version}")

    for path in ("assets/report-template.html", "scripts/build_report.py", "scripts/measure.py", "references/lessons.md", "references/rules-index.md"):
        if not (SKILL_DIR / path).exists():
            fail(f"{path} is missing")

    ids = []
    for name in RULE_FILES:
        text = (REFS / name).read_text(encoding="utf-8")
        for block in re.split(r"\n(?=### )", text):
            head = re.match(r"### ([A-Z0-9]+-\d+) · .+", block)
            if not head:
                continue
            rule = head.group(1)
            ids.append(rule)
            for field in REQUIRED_FIELDS:
                if field not in block:
                    fail(f"{rule} has no '{field.strip('- :')}' line")
            sev = re.search(r"- Severity: (\w+)", block).group(1)
            if sev not in SEVERITIES:
                fail(f"{rule} has an unknown severity: {sev}")
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        fail("duplicate rule IDs: " + ", ".join(dupes))

    index = (REFS / "rules-index.md").read_text(encoding="utf-8")
    indexed = re.findall(r"^- ([A-Z0-9]+-\d+) · ", index, re.M)
    if sorted(indexed) != sorted(ids):
        fail("rules-index.md is out of date: run scripts/build_index.py")

    print(f"OK: version {version}, {len(ids)} rules")


if __name__ == "__main__":
    main()
