#!/bin/sh
# Build the ZIP that people upload to Claude (Customize > Skills > Upload a skill).
# Runs the evals first and stops if any case fails.
set -e
cd "$(dirname "$0")/.."
python3 skill/design-deslop-review/scripts/build_index.py
python3 tools/validate_skill.py
python3 -m unittest discover -s tests
if [ -f evals/cases.json ]; then python3 evals/run_all.py; else echo "No private test cases here: skipping evals."; fi
VERSION=$(grep -m1 '^Version:' skill/design-deslop-review/SKILL.md | sed 's/Version: \([0-9.]*\)\..*/\1/')
mkdir -p dist
cd skill
zip -qr "../dist/design-deslop-review-$VERSION.zip" design-deslop-review -x '*/__pycache__/*'
echo "Built dist/design-deslop-review-$VERSION.zip"
