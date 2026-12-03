#!/usr/bin/env python3
"""Build references/rules-index.md: one line per rule (ID, title, severity, what to look for).
Run after any rule change. tools/package.sh runs it automatically."""
import re, pathlib
ref = pathlib.Path(__file__).resolve().parent.parent / "references"
files = ["ai-tells.md", "accessibility.md", "typography.md", "layout.md", "color.md", "components.md", "imagery-motion.md"]
out = ["# Rules index", "",
       "One line per rule: ID, title, default severity, what to look for. Read this first.",
       "For each rule you plan to report or skip, open the full rule with: grep -A12 '### RULE-ID ' references/*.md", ""]
for f in files:
    text = (ref / f).read_text()
    out.append(f"## {f}")
    for block in re.split(r"\n(?=### )", text):
        m = re.match(r"### (\S+) · (.+)", block)
        if not m: continue
        sev = re.search(r"- Severity: ([^\n.]+)", block)
        look = re.search(r"- Look for: ([^\n]+)", block)
        lk = look.group(1) if look else ""
        lk = lk if len(lk) <= 160 else lk[:157].rsplit(" ", 1)[0] + "…"
        out.append(f"- {m.group(1)} · {m.group(2)} [{sev.group(1).split()[0] if sev else '?'}] {lk}")
    out.append("")
(ref / "rules-index.md").write_text("\n".join(out))
print(f"rules-index.md: {sum(l.startswith('- ') and '·' in l for l in out)} rules")
