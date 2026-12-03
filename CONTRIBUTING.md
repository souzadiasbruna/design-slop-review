# Contributing: how the skill is trained

The skill improves through eval cases. A case is a real page plus the expected judgment. Rules change only when a case shows they are wrong.

## The loop

1. **Add a case** to `evals/cases.json`:
   - `input`: the link and/or a screenshot in `evals/inputs/`
   - `source`: where the expected answer comes from (a reference review, or the maintainer's verdict)
   - `must_find`: the rule IDs a good review must use, with `where_any` words when the place matters
   - `must_not_find`: rules that must not be reported, with the reason (choices to keep)
   - `works_must_not_mention`: words "Keep these" must never praise
2. **Run the skill** on the input and save its `findings.json` as `evals/outputs/<case id>.json`.
3. **Score it**: `python3 evals/score_eval.py evals/cases.json <case id> evals/outputs/<case id>.json`
4. **If it fails, fix the rule or the instructions**, not the case. Run the review again.
5. **Run every case**: `python3 evals/run_all.py`. A fix that breaks an older case is not done.
6. **Bump the version** in `SKILL.md`, add a line to `CHANGELOG.md`, and build with `sh tools/package.sh`.

## Rules for rules

- IDs are fixed. A rule that changes meaning gets a new ID.
- Every rule has a "Not a problem when" line. It is what keeps false alarms low.
- No finding without proof: a measured value, a line of code, or a precise place on a screenshot.

## Privacy and rights

- Screenshots in `evals/inputs/` must not show personal data (crop or blur it).
- Reference reviews from other tools stay out of the public repository (`evals/references-private/` is ignored by git). Write the expected findings in your own words in `cases.json`.
