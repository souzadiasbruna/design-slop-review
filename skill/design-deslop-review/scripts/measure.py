#!/usr/bin/env python3
"""Measure contrast and color strength on a screenshot in one call.
Usage: python3 measure.py shot.png "name:x0,y0,x1,y1" ["name:..."] [--sat "name:x0,y0,x1,y1"]
For each box: text color (lightest or darkest end), background, contrast ratio, and pass/fail
for normal text (4.5:1) and large text or interface parts (3:1).
Boxes on photos: the ratio uses the background pixels closest to the text in lightness (worst case).
Read the main number for flat backgrounds; the "worst" number matters only when the text sits on a photo.
--sat boxes print the average color strength (0 = gray, 1 = vivid)."""
import sys, colorsys
from PIL import Image
def lum(c):
    f = lambda v: v/12.92 if v <= 0.03928 else ((v+0.055)/1.055)**2.4
    r, g, b = (f(v/255) for v in c); return 0.2126*r + 0.7152*g + 0.0722*b
def ratio(a, b):
    x, y = sorted([lum(a), lum(b)], reverse=True); return (x+0.05)/(y+0.05)
hexc = lambda c: "#%02X%02X%02X" % c
def box(arg):
    name, nums = arg.split(":"); return name, [int(v) for v in nums.split(",")]
im = Image.open(sys.argv[1]).convert("RGB")
args, sat = sys.argv[2:], False
for a in args:
    if a == "--sat": sat = True; continue
    name, (x0, y0, x1, y1) = box(a)
    px = [im.getpixel((x, y)) for x in range(x0, x1) for y in range(y0, y1)]
    if sat:
        s = [colorsys.rgb_to_hsv(*(v/255 for v in p))[1] for p in px[::7]]
        print(f"{name}: color strength {sum(s)/len(s):.2f}"); sat = False; continue
    px.sort(key=lum)
    lo, hi = px[0], px[-1]
    mid = (lum(lo) + lum(hi)) / 2
    dark_bg = sum(lum(p) < mid for p in px) > len(px) / 2
    text = hi if dark_bg else lo
    # background: the most common color on the background side (ignores blurred letter edges)
    side = [p for p in px if (lum(p) < mid) == dark_bg]
    counts = {}
    for p in side:
        q = tuple(v // 6 * 6 for v in p); counts[q] = counts.get(q, 0) + 1
    common = max(counts, key=counts.get)
    bg = min(side, key=lambda p: sum(abs(a - b) for a, b in zip(p, common)))
    r = ratio(text, bg)
    line = f"{name}: text {hexc(text)} on {hexc(bg)} = {r:.2f}:1  normal text {'PASS' if r>=4.5 else 'FAIL'}, large/UI {'PASS' if r>=3 else 'FAIL'}"
    # uneven background (a photo): also give the worst case, the background 10% closest to the text
    n = len(side)
    spread = lum(side[n*85//100]) - lum(side[n*15//100]) if side else 0
    if spread > 0.04:
        ordered = sorted(side, key=lum)
        worst = ordered[int(len(ordered) * (0.9 if dark_bg else 0.1))]
        line += f"  | uneven background, worst {hexc(worst)} = {ratio(text, worst):.2f}:1"
    print(line)
