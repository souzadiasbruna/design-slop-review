#!/usr/bin/env python3
"""Count stored feedback per rule and flag the rules to review.

Usage:
    python3 feedback_summary.py feedback/            # a folder of .txt files
    python3 feedback_summary.py feedback/one.txt     # or one file

Each file holds one or more feedback summaries copied from reports:
    design-deslop-review | 0.4.0 | bold playful | web app | URL
    COLOR-01 | High | disagree | deliberate | neon is our brand
    LAYOUT-01 | High | agree | |

A rule is flagged when it has at least MIN_ANSWERS answers and fewer than
AGREE_TARGET of them agree.
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path

MIN_ANSWERS = 5
AGREE_TARGET = 0.70
REASONS = ["deliberate", "not_there", "wrong_severity", "bad_fix", "other"]

ADVICE = {
    "deliberate": "make the rule depend on the target style",
    "not_there": "the check gives false alarms: make the rule more precise",
    "wrong_severity": "change the rule's default severity",
    "bad_fix": "rewrite the fix and the prompt guidance",
    "other": "read the comments",
}


def read_lines(path: Path):
    files = sorted(path.glob("*.txt")) if path.is_dir() else [path]
    version, context = "?", "?"
    for f in files:
        for raw in f.read_text(encoding="utf-8").splitlines():
            parts = [p.strip() for p in raw.split("|")]
            if len(parts) >= 5 and parts[0] == "design-deslop-review":
                version, context = parts[1], " · ".join(parts[2:5])
            elif len(parts) >= 3 and parts[2] in ("agree", "disagree"):
                parts += [""] * (5 - len(parts))
                yield {"rule": parts[0], "severity": parts[1], "answer": parts[2],
                       "reason": parts[3], "comment": parts[4],
                       "version": version, "context": context}


def main(target: str) -> None:
    rows = list(read_lines(Path(target)))
    if not rows:
        sys.exit("No feedback lines found.")
    by_rule = defaultdict(list)
    for r in rows:
        by_rule[r["rule"]].append(r)

    print(f"{len(rows)} answers on {len(by_rule)} rules "
          f"(versions: {', '.join(sorted({r['version'] for r in rows}))})\n")
    print(f"{'Rule':<12}{'Answers':>8}{'Agree':>8}   Main reason to disagree")
    flagged = []
    for rule, items in sorted(by_rule.items()):
        agree = sum(i["answer"] == "agree" for i in items) / len(items)
        reasons = Counter(i["reason"] or "other" for i in items if i["answer"] == "disagree")
        top = reasons.most_common(1)[0][0] if reasons else "-"
        print(f"{rule:<12}{len(items):>8}{agree:>7.0%}   {top}")
        if len(items) >= MIN_ANSWERS and agree < AGREE_TARGET:
            flagged.append((rule, agree, top, [i["comment"] for i in items if i["comment"]]))

    print("\nRules to review" if flagged else "\nNo rule to review yet "
          f"(needs {MIN_ANSWERS}+ answers and under {AGREE_TARGET:.0%} agreement).")
    for rule, agree, top, comments in flagged:
        print(f"- {rule}: {agree:.0%} agree. Main reason: {top} → {ADVICE.get(top, 'read the comments')}")
        for c in comments[:5]:
            print(f"    “{c}”")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
