# design-deslop-review

A Claude skill that reviews the design of a website or app screen for generic, default-looking habits ("AI slop"), and gives a fix prompt you can paste into your AI tool.

It is made for people who build with AI tools (Lovable, Bolt, v0, Cursor, Claude), most of them not designers.

## What you get

Send a link or a screenshot. The skill returns one page with:
- a short verdict and the choices worth keeping
- up to 6 main problems and 2 details, each with the problem outlined on a screenshot
- for each problem: why it matters for your visitors, the fix, and a prompt to copy into your AI tool

## Install

1. Download the latest ZIP from Releases, or build it with `sh tools/package.sh`.
2. In Claude, go to Customize > Skills, click "+", then "Create skill", then "Upload a skill", and choose the ZIP.
3. Ask Claude: "Review the design of [link]" or attach a screenshot.

## How it works

| Part | Where |
|---|---|
| Instructions | `skill/design-deslop-review/SKILL.md` |
| 112 rules, each with an ID, a severity and a "not a problem when" line | `skill/design-deslop-review/references/` |
| Report template and build script | `skill/design-deslop-review/assets/`, `scripts/` |
| Test cases that protect the skill's judgment | `evals/` |

## Evals

Every change to the skill must keep the eval cases passing:

```
python3 evals/run_all.py
```

Each case has an input (a link or screenshot), the source of the expected answer, what a good review must find, and what it must never report or praise. See `CONTRIBUTING.md` to add a case.

## Versions

See `CHANGELOG.md`.

## Sources of inspiration
- [deslopmydesign.com](https://deslopmydesign.com): the idea of a de-slop review.
- [impeccable.style/slop](https://impeccable.style/slop/): a catalog of AI design habits and the split between AI habits and quality problems. Our rules are written in our own words.
