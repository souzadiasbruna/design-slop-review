# design-deslop-review

**Current version: 1.0.0**

**Created and maintained by Bruna Dias.**

A Claude skill that reviews the design of a website or app screen. It looks for generic, default-looking habits that AI tools tend to repeat ("AI slop"), and gives a fix for each one, with a prompt you can paste into your AI tool.

It is made for people who build with AI tools, most of them not designers. They can see that something looks off, but not always what or why.

## What you get

Send a link or a screenshot. The skill returns one page with:

- a grade from 1 to 5 stars, based on AI habits, with a short checklist of what a 5-star page needs
- a plain verdict and up to three things worth keeping
- up to 6 main problems and 3 nitpicks, each outlined on a screenshot
- for each problem: why it matters for visitors, the fix, and a prompt to copy into your AI tool

## How it works

Each review follows the same steps:

1. Capture the page at the link only, on desktop and mobile. Cookie banners get the most private choice; pop-ups are closed after one screenshot.
2. Measure text against its background where readability is in doubt.
3. Check the screenshots against the rules, and against the lessons learned from earlier reviews.
4. Keep only findings that match a written rule. No rule, no finding.
5. Build the report and grade the page.

The grade counts AI habits only. Readability and usability problems are reported, but do not cost stars, unless there are three or more big ones.

## Structure

```
skill/design-deslop-review/
├── SKILL.md              # instructions: how to capture, judge and write the review
├── references/           # 144 rules in 7 files, a rules index and lessons learned
├── scripts/              # measuring, report building and index building
└── assets/               # report template
tools/                    # packaging and structure check
tests/                    # unit tests
evals/                    # scoring tools (test cases are kept private)
```

## Install

1. Build the ZIP with `sh tools/package.sh`, or download it from Releases.
2. In Claude, open Customize > Skills, click "+", then "Create skill", then "Upload a skill", and choose the ZIP.
3. Ask Claude: "Review the design of [link]", or attach a screenshot.

## Quality and tests

To check the structure and run the unit tests (needs Python 3.10+ and Pillow):

```bash
python3 -m pip install -r requirements.txt
python3 tools/validate_skill.py
python3 -m unittest discover -s tests -v
```

GitHub Actions runs the same checks on each push and pull request.

The skill is also trained against private test cases: real reviews compared with expected findings. They stay on the maintainer's machine and run before each build when present.

## License

The source files are licensed under the [PolyForm Internal Use License 1.0.0](LICENSE.md): personal use and internal company use are allowed, including internal changes. Redistribution, publishing modified copies, including the skill in a product, sublicensing and resale need written permission. See [commercial licensing](COMMERCIAL-LICENSE.md).

The license does not claim ownership of the reviews or reports the skill produces for you.

## What it does not do

The review is a second pair of eyes, not the final word. It judges what it can see on one page; it does not know your users, your brand guide or your goals. A rule applied without that context can still be wrong. Keep what helps, skip what doesn't.
