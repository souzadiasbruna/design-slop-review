#!/usr/bin/env python3
"""Score every saved review in evals/outputs/ against its case in evals/cases.json.

Usage:
    python3 evals/run_all.py

Each file evals/outputs/<case id>.json is the latest review for that case.
Cases with no saved review are listed as "not reviewed yet".
Exit code 1 if any case fails, so it can run in CI before a release.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))["cases"]
    failed = 0
    print(f"{'Case':<20} {'Review version':<15} Result")
    for case in cases:
        out = HERE / "outputs" / f"{case['id']}.json"
        if not out.exists():
            print(f"{case['id']:<20} {'-':<15} not reviewed yet")
            continue
        version = json.loads(out.read_text(encoding="utf-8")).get("version", "?")
        run = subprocess.run([sys.executable, str(HERE / "score_eval.py"), str(HERE / "cases.json"), case["id"], str(out)],
                             capture_output=True, text=True)
        result = run.stdout.strip().splitlines()[-1] if run.stdout.strip() else "error"
        print(f"{case['id']:<20} {version:<15} {result}")
        if run.returncode != 0:
            failed += 1
    print(f"\n{failed} failing case(s). Details: python3 evals/score_eval.py evals/cases.json <case id> evals/outputs/<case id>.json")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
