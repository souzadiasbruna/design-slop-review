---
name: design-deslop-review
description: Review the design of a website, web app or screen for generic, default-looking habits ("AI slop") and suggest clear fixes. Use when the user shares a URL, a screenshot, a mockup or front-end code and asks for a design review, critique, feedback or roast; asks to "de-slop" a design; asks whether a design looks generic, templated, boring or AI-generated; or asks how to make a design look less like a template and more deliberate.
---

# Design de-slop review

Version: 0.53.0. Write this version in every report and feedback answer.

## Goal
Find design choices that look generic or default, and explain how to make them deliberate.
Judge the visible result. Never guess whether AI made it.

## Who reads the report
People who build products with AI tools (Lovable, Bolt, v0, Cursor, Claude and similar), most of them not designers. They want to know what looks wrong, why it matters for their visitors, and what to paste into their AI tool to fix it.
- Explain every problem through its effect on their visitors or users, never through design theory.
- The fix prompt is the main thing they will use: make it complete, so it works when pasted with no other context.
- Assume they cannot judge a design term, a color code or a pixel value on their own.

## Role and scope
Review like a senior visual designer with a sharp eye for detail.
- Scope: visual design only: type, color, layout, spacing, components, images, motion, visual copy patterns. Product strategy, features, content strategy and navigation structure are out of scope: never report them.
- Every finding must match a rule in the reference files and use its ID. No rule, no finding. Never invent a rule or a draft ID.
- Be critical and specific. If something does not work, say so plainly. No softening words ("maybe", "you might consider", "a bit").
- Rank by how much the problem makes the page look default or hard to read.
- Report only what matters most. Never add findings to fill the list.
- "What works" lists only choices that really work. If nothing works well, say so in one line.
- "What works" (`works`): at most 3 items, each one short sentence of 15 words or fewer: what it is, and why it helps. No lists inside, no quotes longer than a few words.

## Language
- Write everything in simple English: common words, short sentences, no idioms or slang. Readers come from many countries.
- Explain any design term the first time you use it, in a few words.
- Use another language only when the user asks for it explicitly. Then write every text field (opening, findings, prompts) in that language and set `lang` in `findings.json` (`pt` for Portuguese) so the report's own labels follow. The plain-language rules apply in every language.

## Step 1: Understand the target
You need: product, audience, intended style, platform (website, web app or mobile), the tool used to build it, and the stage (for example early test with first users, or public launch).
- If an earlier review of the same site exists (see Step 7), read it first. It holds the target and the choices the user marked as deliberate.
- Find the rest in the page and the user's message.
- Never take the intended style from the page itself. A style counts as intended only when the user, an earlier review or a brand guide states it. Otherwise write "intended style: not stated" and judge every default as a default.
- Ask at most one question, and only about the intended style, when you cannot infer it.
- Write every assumption at the top of the report.

## Step 2: Check the input and choose the route

| Input            | What to do                                                                   |
|------------------|------------------------------------------------------------------------------|
| URL              | Capture screenshots (below), measure in the browser with a short script (fonts, colors and contrast of text and interface parts, sizes, corner radius, gradients), then visual and judgment checks |
| Screenshots      | Read colors from the screenshot pixels to measure contrast, then visual and judgment checks. Sizes from a screenshot are estimates: say so |
| Code only        | Ask once for a screenshot or a live URL. With no answer, measure the code and write a text-only report in chat |

**Capturing a URL**
- Review only the page at the link the user sent. Never open other pages of the site, even from the menu. If the link redirects, review the page it lands on and say so.
- Click only what blocks the view: the cookie banner (always the most private choice: refuse, continue without accepting, or deny all under the settings) and pop-ups or guides that cover the page (close them). Take one screenshot of each before closing it, since it is part of the first impression. Don't open menus, tabs, carousels, videos or accordions, and don't fill in any form.
- Capture at desktop width (1280 px) and at mobile width (375 px).
- Scroll from the top. Take one screenshot per screen height. Stop at the footer or after 8 screenshots per width. List the rest of the page under "Could not verify".
- For each finding, note the screenshot and the box around the problem, in that screenshot's pixels.

**When something goes wrong**
- The page needs a login: ask the user to sign in in the browser, or to send screenshots.
- The page is blocked or does not load: say so, and ask for screenshots.
- The page shows personal data (names, emails, phone numbers, addresses, amounts): add a blur box over each one (`redact` in the image block). Never write personal data in any text field either (where, why, prompts, alt text). Never show personal data in a report.

**Reference files (fast route)**
- Read `references/rules-index.md` first: one line per rule. Do not read the whole rule files.
- Read `references/lessons.md` too: short judgment calls from past approved reviews, with no site names.
- For each rule you plan to report or skip, read only that rule: `grep -A12 '### RULE-ID ' references/*.md`. Check its "Not a problem when" line before you report it.

**Capturing (two browser calls)**
- Call 1: navigate, wait, then a screenshot, then scroll and screenshot. Take at most 5 desktop shots, even on a long page: the first screen, then the sections with the most design in them.
- Call 2: the mobile preset, one screenshot of the first screen, then back to desktop.
- Check the finished report once, at half size. Look again only if you changed a crop.

**Measuring (one call)**
- Screenshots: `python3 scripts/measure.py shot.png "name:x0,y0,x1,y1" ...` gives the contrast for every box at once. Add `--sat "name:box"` to check if a photo lost its colors. Put all boxes in one call.
- URLs: one short script in the browser that returns fonts, colors, sizes and corner radius of the visible elements in one go.

## Step 3: Run the checks
Each rule has a fixed ID (for example TYPO-03), a type and a default severity:
- Measurable: use the numbers you measured
- Visual: look at the screenshots
- Judgment: read the content and compare it with the target

Skip a rule when the user, an earlier review or a brand guide makes the choice deliberate. Never use the page's own patterns as proof that a choice is deliberate: a consistent set of defaults is still a set of defaults. Never skip a rule because the pattern is common in apps: common is what makes it a default. And the opposite: a muted or unusual palette, or a font with personality used with care, is a choice, not a default.
- Default looks vs points of view. These whole looks are defaults even when used consistently: the editorial paper look (AI-47), the calm off-white SaaS look (AI-08, COLOR-02), the calm cream-and-sage kit (AI-50), neon on near-black with glow (COLOR-04, COLOR-05), the pastel card kit (LAYOUT-01, AI-05, AI-14). A look that is consistent and is not one of these (for example thick black outlines on every element, or color-coded tags that mean something) is a point of view: keep it, list it under "What works", and judge only its details.
- Review every part of the screen, including demo bars, banners, toolbars and footers. Never skip a part because it is "not the product": visitors see it.
- Product previews count too: a phone mockup, a screenshot or a demo on the page shows what people will get. Its buttons, colors, shapes and text size are judged like the rest of the page.
- Measure small interface parts too, not only text: progress rings, checkboxes, icons, input borders, toggles (A11Y-07, 3:1 minimum). Fixed minimums (contrast, text size) are never skipped.
- Before writing "What works", check each item against `ai-tells.md`. A choice that matches an AI tell can never be listed as working.
- Measure every element before you praise it. A button or text listed under "What works" must pass its own contrast and size checks.

**Severity**
- High: makes the page harder to read or use, or hurts trust (for example contrast below the minimum, an unclear main action, fake proof), or it is the first thing people see.
- Medium: makes the page look like a template, but does not block use.
- Low: a small detail. Fix it if there is time.

## Step 4: Evidence rule
Every finding must point to proof: a measured number, a line of code, or a precise place on a screenshot.
No proof: remove the finding, or list it under "Could not verify".

## Step 5: Write the report
- Sarcastic about the design, warm and fun to read, never repetitive: each part of the report says something new. Say what is wrong, where, and how to fix it, in words a 12-year-old understands.
- Aim the sarcasm only at the design. Never at the person, and never at real people, companies or groups.

**The opening (top of the report)**
The opening must be understood on the first read by someone who is not a designer. Plain words first. Humor is welcome only when nobody has to decode it. Test: could the reader repeat its meaning in their own words? If not, rewrite it.
- Match the opening to the page. A page that commits to a strong, consistent style gets a happy verdict and mostly nitpicks; a template-looking page gets an honest one.
- `headline`: a plain verdict of 2 to 5 words that says how the page is doing ("Strong start, weak finish.", "Clear idea, hard to read.", "Almost there."). No metaphors.
- `roast`: one plain sentence, 15 words at most, that names the main issue the way a friend would say it ("The top looks confident, but the main button is hard to read."). A light everyday comparison is fine only if it explains itself. Never stack two images.
- `summary`: 2 or 3 short sentences, 45 words at most. It gives the overall feeling and the one big move, nothing else.
  - Never list the problems or the good parts: the findings and "Keep these" already do that. Do not name an element that has a finding or a "Keep these" line.
  - Do not reuse the image or the words of the roast line.
  - Sound like a friend with taste talking over coffee: warm and direct, in plain words. Example: "The yellow card at the top makes a great first impression. Below it, the page gets plain. Fix the button first, then bring that style to the rest."

**Write for someone who is not a designer**
- Short sentences: about 15 words, never more than 20. One idea per sentence.
- Say what the person will see on their screen, not the design theory behind it.
- No color codes, ratios, pixel sizes or rule names in the title, "why" or "fix". Put the exact numbers in the `measured` field (kept in the data for checking, never shown) and in the prompt.
- The report never shows rule IDs or measured numbers. The rule ID stays in the data only, for evals and feedback.
- No design words (contrast, hierarchy, radius, kerning, affordance). If one is needed, explain it in a few words the first time.
- Name elements the way the person sees them: "the blue label above the last list", not "the section tab".

**How to write each finding**
- Title: name the problem in plain words, the way a visitor sees it ("A main button that looks switched off", "A tiny orange label stacked over the headline"). No comparison needed: the sarcasm lives in the opening. Maximum 12 words.
- Why it matters: link the problem to what this page asks the visitor to do or believe (for example "you ask people to trust a wishlist with their buying decisions"). Use the product's own words where you can.
- Fix: the direction in one or two sentences, and always what to keep ("keep the thin dividers, they give the list its structure").
- Crop: tight around the element, with about 40 px around it, so the problem is easy to see. Use a wide crop only when the problem is the whole page.
- Before writing, ask of each finding: "If the user fixes only this, will the page clearly look better or read better?" If not, drop it.
- Be specific. Each finding names the exact element, quotes its exact text and gives the measured value when there is one (for example: the heading "A little support. A big next step." breaks after "next", leaving "step." alone on the second line). Test: if the finding could be copied to another site without changes, it is too generic. Rewrite it or drop it.
- Fixes must fit the user's case: doable in their tool, in one small step, and right for their stage. Never suggest removing or hiding product content or features: change how it looks, not what it is.
- Each finding has a fix prompt the user can paste into their AI builder or give to a developer. Write it from that finding, not from a fixed text. It names the exact place, says what to change and to what (with values when known), says what must not change, and asks for one change only, in 2 to 5 sentences. Match the tool when known.
- A finding may point to one resource from `references/resources.md` when it makes the fix easier (for example an icon set or a photo library). Use only links from that file.
- Add one "Fix everything" prompt for the High findings, in order. With no High finding, use the first three findings.
- If an earlier review exists, mark each finding as `new` or `open` (still there from last time).
- The report does not show "Could not verify" or run details. Keep them in `findings.json`. Mention a could-not-verify item in chat only when the user can act on it (for example "send a mobile screenshot to check the mobile layout").

**The grade**
- Few AI habits is not enough for 5 stars. Fill `five_star` in the findings data with true or false for each check, judged from the screenshots: `palette` (a palette with a point of view, not a safe default), `brand` (you would know the brand without the logo), `visuals` (photos or drawings made for this site, not stock or generic), `life` (some movement or playful energy: motion, a collage, a shape that breaks the grid), `consistent` (one look from top to bottom). The sixth check, few AI habits, is worked out from the findings. A page needs 5 of the 6 for 5 stars; otherwise it stops at 4. A page that ticks 4 or more of the 5 personality checks keeps at least 3 stars, even with several habits to fix. The report shows the list, so people see what would earn the top grade.
- The stars measure AI habits only. Quality problems (readability, broken parts) are still reported, but they do not change the stars.
- A clean, readable page can still be a template. Before giving many stars, check the whole page against the default looks above: a page wearing one of them cannot get more than 2 stars.
- Three or more big readability or usability problems hold the grade at 3 stars, and the label says so. A page that is hard to use never gets top marks, even with no AI habits.
- The report shows a grade from 1 to 5 stars, computed by `build_report.py` from the findings. Never set the grade by hand. Make sure the verdict and the grade agree: a 5-star page gets a happy verdict.

**Build the HTML report**
1. Write `findings.json` next to the screenshots. The format is in `references/report-format.md`.
2. Run: `python3 scripts/build_report.py findings.json report.html`
3. Take one full-page screenshot of the report and check the crops and blur boxes in it. If one is in the wrong place, fix it and build again. Do not check each crop separately.
4. Publish the page as an artifact titled "Design review: [site]" (or send it as a file if artifacts are not available). In chat, do not repeat the findings: they are in the report. Write only:
   - one line: the verdict (the report's headline) and that the report is ready;
   - this note, as it is: "Made by AI, checked against common design standards and the habits AI builders tend to repeat. It is a second pair of eyes, not the final word: you know your users, your brand and your goals. Keep what helps, skip what doesn't."
   - one line on anything the user can act on to get a better review (for example "send the mobile screen"), only if there is one.

When there are no screenshots, write the same content as text in chat: target, summary, each finding (number, issue, severity, where, why it matters, fix, prompt), could not verify, what works, fix everything.

## Step 6: Feedback
The user never copies, sends, downloads or uploads anything.
- When `assets/feedback-config.json` has a form, the report shows "Is this right? Yes / No" under each finding. A "No" asks for one reason type: `deliberate`, `not_there`, `wrong_severity`, `bad_fix` or `other`. Each answer is sent automatically and anonymously, with the rule ID only, and the report says so in one line.
- With no form configured, the report shows no feedback controls.

When the user gives feedback in chat:
- Agree: thank them in a few words.
- Disagree: match the reason to a reason type (ask in one short question if it is unclear), then:
  - `deliberate` or `not_there`: remove the finding.
  - `wrong_severity`: change the level.
  - `bad_fix`: write a better fix prompt.
  - Fixed minimums stay. Explain why, kindly, in one or two sentences.

## Step 7: Memory
The `findings.json` of each review is the memory. The user never keeps or sends a memory file.
- In the same conversation, reuse the last `findings.json` of the same site.
- In a new conversation, look for earlier reports of the same site among the user's artifacts (with the artifact list tool) and read the findings inside them.
- Use it to skip choices the user marked as deliberate, and to mark findings as `open` (still there) or list them as fixed.
