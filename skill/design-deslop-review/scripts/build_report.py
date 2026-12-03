#!/usr/bin/env python3
"""Build the HTML review report from a findings JSON file and screenshots.

Usage:
    python3 build_report.py findings.json report.html

Each finding has an "image" block:
    "image": {
        "file": "shots/hero.png",          # screenshot path, relative to the JSON file
        "crop": [x0, y0, x1, y1],          # optional, in screenshot pixels
        "highlights": [[x0, y0, x1, y1]],  # optional, in screenshot pixels
        "redact": [[x0, y0, x1, y1]],      # optional, personal data to blur
        "alt": "short description"
    }
The script crops each screenshot, embeds it in the page, and turns the
highlight boxes into percentages, so the report is one self-contained file.
"""
import base64
import io
import json
import sys
from pathlib import Path

from PIL import Image, ImageFilter

ASSETS = Path(__file__).resolve().parent.parent / "assets"
TEMPLATE = ASSETS / "report-template.html"
FEEDBACK_CONFIG = ASSETS / "feedback-config.json"
REQUIRED = ["n", "title", "severity", "rule", "where", "why", "fix", "image"]


def spot_image(base: Path, img: dict) -> dict:
    shot = Image.open(base / img["file"]).convert("RGB")
    for rx0, ry0, rx1, ry1 in img.get("redact", []):
        # Blur personal data: pixelate first, then blur, so text cannot be read.
        box = (int(rx0), int(ry0), int(rx1), int(ry1))
        part = shot.crop(box)
        small = part.resize((max(1, part.width // 12), max(1, part.height // 12)))
        part = small.resize(part.size).filter(ImageFilter.GaussianBlur(6))
        shot.paste(part, box)
    x0, y0, x1, y1 = img.get("crop") or [0, 0, shot.width, shot.height]
    crop = shot.crop((x0, y0, x1, y1))
    w, h = crop.size
    marks = []
    for hx0, hy0, hx1, hy1 in img.get("highlights", []):
        # Clamp to the crop, then convert to % of the crop size.
        hx0, hx1 = max(hx0, x0), min(hx1, x1)
        hy0, hy1 = max(hy0, y0), min(hy1, y1)
        marks.append([round((hx0 - x0) / w * 100, 2), round((hy0 - y0) / h * 100, 2),
                      round((hx1 - hx0) / w * 100, 2), round((hy1 - hy0) / h * 100, 2)])
    buf = io.BytesIO()
    crop.save(buf, "JPEG", quality=88)
    src = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    return {"src": src, "highlights": marks, "alt": img.get("alt", "")}


# Design grade: fewer AI habits, better grade. Quality problems (readability,
# broken parts) cost less than AI habits, because the grade measures slop.
QUALITY_RULES = {"AI-10", "AI-29", "LAYOUT-05", "LAYOUT-09", "LAYOUT-12", "TYPO-06", "TYPO-09", "TYPO-18", "LAYOUT-17", "IMG-08", "COMP-18", "LAYOUT-18", "COMP-20", "COMP-21", "TYPO-22", "LAYOUT-19"}
# Stars measure AI habits only: quality problems are reported but cost nothing.
PENALTY = {"slop": {"High": 20, "Medium": 12, "Low": 5},
           "quality": {"High": 0, "Medium": 0, "Low": 0}}
BANDS = [(80, 5), (70, 4), (60, 3), (50, 2), (0, 1)]
DEFAULT_LOOKS = {"AI-47", "AI-50"}  # a page wearing a default look gets at most 2 stars


def kind(rule: str) -> str:
    return "quality" if rule.startswith("A11Y-") or rule in QUALITY_RULES else "slop"


FIVE_STAR_CHECKS = ["palette", "brand", "visuals", "life", "consistent"]


def grade(findings: list, five_star: dict | None = None) -> dict:
    score = 100
    for f in findings:
        score -= PENALTY[kind(f["rule"])][f["severity"]]
    score = max(0, score)
    stars = next(n for floor, n in BANDS if score >= floor)
    if any(f["rule"] in DEFAULT_LOOKS for f in findings):
        stars = min(stars, 2)
    # Three or more big quality problems hold the grade at 3 stars: a page that is
    # hard to use can't score top marks, even with no AI habits.
    big_quality = sum(kind(f["rule"]) == "quality" and f["severity"] == "High" for f in findings)
    held = big_quality >= 3 and stars > 3
    if held:
        stars = 3
    slop = sum(kind(f["rule"]) == "slop" for f in findings)
    result = {"score": score, "stars": stars, "slop": slop, "quality": len(findings) - slop, "held": held}
    # The 5-star checklist: few AI habits is not enough for top marks. The page also
    # needs personality. Checked by the reviewer; "habits" is worked out here.
    if five_star is not None:
        checks = {"habits": not any(kind(f["rule"]) == "slop" and f["severity"] != "Low" for f in findings)}
        checks.update({k: bool(five_star.get(k)) for k in FIVE_STAR_CHECKS})
        met = sum(checks.values())
        result["checks"] = checks
        if result["stars"] == 5 and met < 5:
            result["stars"] = 4
        # A page with real personality (4 or more of the 5 personality checks) keeps
        # at least 3 stars, even when several template habits need fixing.
        if sum(checks[k] for k in FIVE_STAR_CHECKS) >= 4 and result["stars"] < 3 and not result["held"]:
            result["stars"] = 3
            result["floor"] = True
    return result


def main(data_path: str, out_path: str, template: str = "") -> None:
    data_file = Path(data_path)
    data = json.loads(data_file.read_text(encoding="utf-8"))
    for f in data["findings"]:
        missing = [k for k in REQUIRED if k not in f]
        if missing:
            sys.exit(f"Finding {f.get('n', '?')} is missing: {', '.join(missing)}")
        if f["severity"] not in ("High", "Medium", "Low"):
            sys.exit(f"Finding {f['n']}: severity must be High, Medium or Low")
        f["image"] = spot_image(data_file.parent, f["image"])
    if FEEDBACK_CONFIG.exists():
        data["feedback"] = json.loads(FEEDBACK_CONFIG.read_text(encoding="utf-8"))
    data["grade"] = grade(data["findings"], data.get("five_star"))
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = (Path(template) if template else TEMPLATE).read_text(encoding="utf-8").replace("/*__REPORT_DATA__*/null", payload)
    Path(out_path).write_text(html, encoding="utf-8")
    print(f"Report written: {out_path} ({len(data['findings'])} findings)")


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    main(*sys.argv[1:])
