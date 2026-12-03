# Report formats

Load this file when you write `findings.json`, a feedback summary or a memory file.

## findings.json

```json
{
  "id": "short-id",
  "version": "0.9.0",
  "site": "domain or file name",
  "date": "25 Nov 2026",
  "headline": "one-line verdict, max 8 words",
  "target": "product · audience · style · platform · tool · assumptions",
  "context": {"style": "...", "platform": "...", "input": "URL | screenshot | code"},
  "lang": "en, or pt for Portuguese (report labels follow it)",
  "roast": "one sarcastic line about the whole look, max 15 words",
  "summary": "1–2 sentences on the main problem",
  "works": ["2–3 deliberate choices to keep"],
  "findings": [{
    "n": 1,
    "severity": "High | Medium | Low",
    "rule": "LAYOUT-01",
    "status": "new | open",
    "viewport": "desktop | mobile",
    "title": "the issue",
    "where": "exact place",
    "why": "1–2 sentences",
    "fix": "one sentence",
    "measured": "exact numbers, kept in the data for checking and never shown in the report, or empty (for example: light blue on blue, contrast 3.8:1, minimum 4.5:1)",
    "prompt": "fix prompt, or empty",
    "resource": {"name": "Phosphor", "url": "link from resources.md", "why": "few words"},
    "image": {
      "file": "shots/desktop-1.png",
      "crop": [x0, y0, x1, y1],
      "highlights": [[x0, y0, x1, y1]],
      "redact": [[x0, y0, x1, y1]],
      "alt": "what the crop shows"
    }
  }],
  "fixed": ["titles of past findings that are now fixed"],
  "fix_all": "combined prompt for the High findings",
  "not_verified": ["..."],
  "run": {
    "screens": {"desktop": 4, "mobile": 3},
    "rules_checked": 38,
    "rules_skipped": [{"rule": "COLOR-01", "reason": "deliberate in memory file"}]
  },
  "memory": {}
}
```

- `crop`: the problem plus enough around it to recognise the place, usually 300–800 px wide.
- `highlights`: one box per problem area, in screenshot pixels.
- `redact`: one box per piece of personal data. The script blurs it.
- `resource`: optional, at most one, only from `references/resources.md`.
- `status`, `fixed`: only when a memory file was sent.
- `memory`: leave as `{}`.

## Feedback summary

One header line, then one line per answered finding:

```
design-deslop-review | 0.9.0 | [style] | [platform] | [input type]
[rule ID] | [severity] | agree or disagree | [reason type or empty] | [user's words or empty]
```

Reason types: `deliberate`, `not_there`, `wrong_severity`, `bad_fix`, `other`.
Never include the URL, product name, file names or personal data.

## Memory

There is no separate memory file. The `findings.json` of the last review of the same site is the memory: read its `target`, its findings, and any rule the user marked as deliberate in chat.
