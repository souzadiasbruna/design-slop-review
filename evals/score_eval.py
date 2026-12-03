#!/usr/bin/env python3
"""Score one review (findings.json) against one eval case.

Usage:
    python3 evals/score_eval.py evals/cases.json <case id> <findings.json>

Prints what was found and missed, what broke a rule, and PASS or FAIL.
A case passes when it finds at least 80% of its must-find items and breaks no check.
"""
import json
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skill" / "design-deslop-review"
PASS_RECALL = 0.8


def known_rules() -> set:
    ids = set()
    for f in (SKILL / "references").glob("*.md"):
        ids |= set(re.findall(r"^### ([A-Z0-9]+-\d+) ·", f.read_text(encoding="utf-8"), re.M))
    return ids


def main(cases_path: str, case_id: str, findings_path: str) -> int:
    spec = json.loads(Path(cases_path).read_text(encoding="utf-8"))
    case = next((c for c in spec["cases"] if c["id"] == case_id), None)
    if not case:
        sys.exit(f"No case named {case_id}")
    g = spec["global_checks"]
    data = json.loads(Path(findings_path).read_text(encoding="utf-8"))
    findings = data.get("findings", [])
    rules_used = [f.get("rule", "") for f in findings]
    rules = known_rules()
    problems = []

    # 1. Must find
    found, missed = [], []
    for item in case["must_find"]:
        cand = findings
        if item.get("where_any"):
            keys = [k.lower() for k in item["where_any"]]
            cand = [f for f in findings if any(k in (f.get("where","")+" "+f.get("title","")).lower() for k in keys)]
        hit = sorted({f.get("rule") for f in cand if f.get("rule") in item["rules"]})
        (found if hit else missed).append((item["what"], hit or item["rules"]))
    total = len(case["must_find"])
    recall = len(found) / total if total else 1.0

    # 2. Must not find
    for item in case.get("must_not_find", []):
        bad = [r for r in item["rules"] if r in rules_used]
        if bad:
            problems.append(f"Reported {', '.join(bad)}, which should not be reported: {item['why']}")

    # 3. "Keep these" must not praise slop
    works = " ".join(data.get("works", [])).lower()
    for word in case.get("works_must_not_mention", []):
        if word.lower() in works:
            problems.append(f"\"Keep these\" praises \"{word}\"")

    # 4. Global checks
    main_count = sum(f.get("severity") in ("High", "Medium") for f in findings)
    details = sum(f.get("severity") == "Low" for f in findings)
    if main_count > g["max_main_findings"]:
        problems.append(f"{main_count} main findings (limit {g['max_main_findings']})")
    if details > g["max_details"]:
        problems.append(f"{details} details (limit {g['max_details']})")
    for f in findings:
        r = f.get("rule", "")
        if any(re.search(p, r) for p in g["forbidden_rule_patterns"]) or r not in rules:
            problems.append(f"Finding {f.get('n')}: rule \"{r}\" is not a real rule ID")
        if f.get("severity") not in ("High", "Medium", "Low"):
            problems.append(f"Finding {f.get('n')}: severity \"{f.get('severity')}\" is not High, Medium or Low")
        words = len(str(f.get("title", "")).split())
        if words > g["max_title_words"]:
            problems.append(f"Finding {f.get('n')}: title has {words} words (limit {g['max_title_words']})")
        text = f"{f.get('fix', '')} {f.get('prompt', '')}".lower()
        if any(re.search(p, text) for p in g["forbidden_fix_patterns"]):
            problems.append(f"Finding {f.get('n')}: the fix hides or removes product content")
    # Plain language (from version 0.12)
    try:
        ver = tuple(int(x) for x in str(data.get("version", "0")).split(".")[:2])
    except ValueError:
        ver = (0, 0)
    if ver >= (0, 12):
        tech = re.compile(r"#[0-9A-Fa-f]{6}\b|\b\d+(\.\d+)?:1\b|\b\d+\s?px\b|\b[A-Z]+[0-9]*-\d+\b|\b(contrast|hierarchy|radius|kerning|affordance)\b", re.I)
        for f in findings:
            for field in ("title", "why", "fix"):
                text = str(f.get(field, ""))
                m = tech.search(text)
                if m:
                    problems.append(f"Finding {f.get('n')}: {field} has a code, number or design word (\"{m.group(0)}\"); move it to \"measured\"")
                for sent in re.split(r"(?<=[.!?])\s+", text):
                    if len(sent.split()) > 20:
                        problems.append(f"Finding {f.get('n')}: {field} has a sentence of {len(sent.split())} words (limit 20)")
    # Short "Keep these" (from version 0.22)
    if ver >= (0, 22):
        works = data.get("works", [])
        if len(works) > 3:
            problems.append(f"\"Keep these\" has {len(works)} items (limit 3)")
        for w in works:
            if len(str(w).split()) > 15:
                problems.append(f"\"Keep these\" item has {len(str(w).split())} words (limit 15)")
    # Short, readable summary (from version 0.23)
    if ver >= (0, 23):
        summ = str(data.get("summary", ""))
        if len(summ.split()) > 80:
            problems.append(f"Summary has {len(summ.split())} words (limit 80)")
        for sent in re.split(r"(?<=[.!?])\s+", summ):
            if len(sent.split()) > 18:
                problems.append(f"Summary has a sentence of {len(sent.split())} words (limit 18)")
    # Summary gives the feeling, not a list (from version 0.25)
    if ver >= (0, 25):
        summ = str(data.get("summary", ""))
        sents = [x for x in re.split(r"(?<=[.!?])\s+", summ) if x.strip()]
        if len(summ.split()) > 45 or len(sents) > 3:
            problems.append(f"Summary must be at most 3 sentences and 45 words ({len(sents)} sentences, {len(summ.split())} words)")
        stop = set("the a an and of to in on with for is are your you this that it its o a os as de da do das dos e em um uma com para que no na se seu sua".split())
        def words(t): return {w for w in re.findall(r"[\wÀ-ÿ]+", t.lower()) if len(w) > 3 and w not in stop}
        sw = words(summ)
        for f in data.get("findings", []):
            common = sw & words(f.get("title", ""))
            if len(common) >= 3:
                problems.append(f"Summary repeats finding {f.get('n')}: {sorted(common)}")
    # Opening with a verdict and a roast (from version 0.17)
    if ver >= (0, 17):
        if len(str(data.get("headline", "")).split()) > 5:
            problems.append("Headline must be a plain verdict of 2 to 5 words")
        roast = str(data.get("roast", ""))
        if not roast or len(roast.split()) > 15:
            problems.append("Roast line missing or over 15 words")
    if g.get("style_must_be_not_stated_unless_given") and case.get("intended_style") is None:
        style = str(data.get("context", {}).get("style", "")).lower()
        if "not stated" not in style:
            problems.append(f"Intended style was taken from the page (\"{style}\"); it must be \"not stated\"")

    # Report
    bonus = [b["what"] for b in case.get("bonus", []) if any(r in rules_used for r in b["rules"])]
    print(f"Case: {case_id}  ·  review version {data.get('version', '?')}")
    if total:
        print(f"Found {len(found)} of {total} expected ({recall:.0%})")
        for what, r in found:
            print(f"  ✓ {what}  [{', '.join(r)}]")
        for what, r in missed:
            print(f"  ✗ {what}  [expected one of: {', '.join(r)}]")
    for b in bonus:
        print(f"  + bonus: {b}")
    if problems:
        print("Problems:")
        for p in problems:
            print(f"  ! {p}")
    ok = recall >= PASS_RECALL and not problems
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
