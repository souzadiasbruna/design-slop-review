# Accessibility

Fixed minimums that make a page readable and usable for everyone. Load this file for every review. These rules always apply: no style or memory file can skip them.

Rules use the same fields as `ai-tells.md`. Related fixed minimums in other files: text too faint to read (AI-10), placeholder text instead of labels (AI-25), text hidden behind things (LAYOUT-05), text spilling out of its box (LAYOUT-09), text touching the side of the screen (LAYOUT-08).

The numbers below come from the Web Content Accessibility Guidelines (WCAG 2.2). Quote the measured value in every finding.

---

### A11Y-01 · Headings out of order
- Type: measurable (heading levels in the page code)
- Severity: Medium
- Applies: always
- Look for: heading levels that skip (for example H1 then H3), more than one H1, or no H1. Screen reader users move through a page by its headings.
- Not a problem when: never. This needs the page code: with screenshots only, list it under "Could not verify".
- Fix: use one H1 and keep levels in order (H2 under H1, H3 under H2). Quote the levels found.
- Also covers: headings out of order

### A11Y-02 · Tiny text
- Type: measurable (font size of body text)
- Severity: High when body text is under 12 px. Medium when the main body text is under 16 px on mobile.
- Applies: always
- Look for: paragraphs or important information set in very small text.
- Also look for: text inside a product screenshot or mockup on the page (labels, items, buttons) so small it cannot be read without zooming, often under 10 px on screen. The preview is the proof of the product: people should read it.
- Also look for: text people must read to start (prompts, suggestion chips, sentence starters) set far smaller than the page's other text, about a third of the headline's height or less on a screenshot.
- Not a problem when: it is a short legal note or caption, and it is at least 12 px.
- Fix: set body text to 16 px where possible, and never below 12 px. Quote the current size.
- Also covers: tiny text

### A11Y-03 · Tiny buttons and labels
- Type: measurable (size of buttons, links and their text)
- Severity: High when a main action is too small to tap on mobile. Medium otherwise.
- Applies: always
- Look for: buttons, links or menu labels with text under 11 px, or tap areas smaller than 24 × 24 px (the WCAG 2.2 minimum).
- Not a problem when: a small link sits inside a sentence of normal text.
- Fix: make text in buttons and labels at least 11 px (14 px or more is easier), and tap areas at least 24 × 24 px, ideally 44 × 44 px on mobile. Quote the current size.
- Also covers: tiny buttons and labels

### A11Y-04 · Images with no text alternative
- Type: measurable (images without an alt attribute, or with a file name as alt text)
- Severity: Medium
- Applies: always
- Look for: images that carry information (product screens, book covers, people, charts) with no alt text, or alt text like "image" or "IMG_2034.jpg".
- Not a problem when: the image is pure decoration and has an empty alt (alt="").
- Fix: add a short description of what the image shows. Quote the images that miss it.

### A11Y-05 · No visible focus
- Type: measurable (focus style on links, buttons and fields when moving with the keyboard)
- Severity: Medium
- Applies: always
- Look for: links, buttons or fields that show no visible change when reached with the Tab key (the outline was removed and nothing replaces it).
- Not a problem when: a clear custom focus style replaces the outline.
- Fix: show a clear focus ring (for example a 2 px outline in the brand color with a small gap) on every interactive element.

### A11Y-06 · Movement that can't be stopped
- Type: measurable (animations that loop or last more than 5 seconds; whether the page follows the "reduce motion" setting)
- Severity: Medium
- Applies: always
- Look for: carousels, tickers or animations that move for more than 5 seconds with no pause button, or a page that keeps its animations when the visitor's device asks for reduced motion.
- Not a problem when: the movement stops by itself within 5 seconds, or there is a visible pause control and the page respects reduced motion.
- Fix: add a pause control to anything that moves for more than 5 seconds, and turn off non-essential animation when the device asks for reduced motion (prefers-reduced-motion).

### A11Y-07 · Interface parts too faint to see
- Type: measurable (contrast of icons, borders and controls against what is behind them)
- Severity: Medium. High when it is the main action.
- Applies: always
- Look for: icons, input borders, toggles or progress bars that people need to see, with a contrast under 3:1 against the background (the WCAG 2.2 minimum for interface parts). A main button that looks disabled is the most common case. Also check help, safety and contact buttons: an outline in nearly the same tone as its bar makes help hard to find. Also check suggestion chips and tags: a pale fill on a white box (often under 1.5:1) makes them read like placeholder text, not things to click.
- Not a problem when: the control is really disabled, or the part is pure decoration.
- Fix: darken the part or the background until it reaches 3:1. Quote the measured value.
