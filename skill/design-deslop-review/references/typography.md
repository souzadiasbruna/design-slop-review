# Typography

Visual details of text: size, weight, spacing, line breaks and case. Load this file when the page has headings or paragraphs (almost always).

Rules use the same fields as `ai-tells.md`. "Measure" says what `measure.py` checks, so the finding can quote a number. Fonts themselves (default fonts, gradient text) are in `ai-tells.md` (AI-02, AI-11). Contrast, text size and heading order are in `accessibility.md`.

---

### TYPO-01 · Headings barely bigger than the text
- Type: measurable + visual
- Severity: Medium
- Applies: depends on target
- Measure: section heading size divided by body text size, and the weights of both.
- Look for: section headings less than about 1.25 times the body size, with the same or almost the same weight, so the eye can't find where sections start.
- Not a problem when: headings stand out in another clear way (much bolder, another color used only for headings, or a rule line above).
- Fix: make section headings clearly bigger (about 1.5 times the body size or more) or clearly bolder. Quote the current sizes and the new ones.

### TYPO-02 · Italic serif headline
- Type: visual + measurable (italic serif font at 64 px or more)
- Severity: Low
- Applies: depends on target
- Look for: a very large serif headline in italics, used as the main visual on the first screen, with no other link to the brand.
- Also look for: a whole line of the main headline in italic serif under an upright line ("Save what you want. / *Buy only what you need.*"). It looks like a wedding invitation and softens the line people should remember. Severity Low.
- Not a problem when: the italics cover only one or two words of the headline, and the rest of the page is set upright.
- Fix: set the headline upright, or keep italics for one or two words only.

### TYPO-03 · Letters squashed together
- Type: measurable
- Severity: Medium
- Applies: always when letters touch; depends on target otherwise
- Measure: letter-spacing on headings (in em) and whether letters touch at the rendered size.
- Look for: headings with tight negative letter spacing (tighter than about -0.03 em), where letters touch or merge (for example "rn" reads like "m").
- Not a problem when: the spacing is tight but no letters touch, at a very large size.
- Fix: loosen the letter spacing until no letters touch. Quote the current value and the new one.

### TYPO-04 · Tiny label above the heading
- Type: measurable + visual
- Severity: Medium when it sits above most section headings. Low when it appears once.
- Applies: depends on target
- Measure: small text (13 px or less), in capitals or with wide letter spacing, placed directly above a heading; count how many headings have one.
- Also look for: a small spaced-out capitals line (often in a typewriter font) above a section heading, like "THE REALITY · WHY IT EXISTS". Report it here, not as decorative monospace.
- Look for: a small uppercase word or a small pill ("HOW IT WORKS", "Features", "New") above a heading that already says the same thing.
- Not a problem when: it is plain small text (not a pill or badge) that adds information the heading does not have (a category, a date, a step number in a real process), inside the page, not above the main headline.
- Always a problem: a pill or badge above the main headline, even when it says something useful ("For speakers & presenters"). Put that information in the line under the headline instead.
- Fix: remove the labels that repeat the heading. For a pill above the main headline, remove the pill and move its words into the text under the headline. Quote each label and its heading.
- Also covers: small pill above the headline, tiny label above the heading

### TYPO-05 · Decorative monospace
- Type: measurable (monospace font outside code) + visual
- Severity: Low
- Applies: depends on target
- Look for: a typewriter or code font used for labels, tags, numbers or captions on a page that is not about code.
- Not a problem when: the product is for developers, or the monospace shows real data (codes, prices in a table) where equal-width digits help.
- Fix: use the body font for these labels.

### TYPO-06 · Lines too long to read
- Type: measurable
- Severity: Medium
- Applies: always for paragraphs of 3 lines or more
- Measure: characters per line in body paragraphs (container width divided by average character width).
- Look for: body text with more than about 80 characters per line. The eye loses the next line.
- Not a problem when: the text is one or two lines only (a short caption or note).
- Fix: limit the text column to about 65 to 75 characters (for example max-width: 65ch). Quote the current number.

### TYPO-07 · Lines packed too close
- Type: measurable
- Severity: Medium
- Applies: always for body text
- Measure: line height divided by font size, for body text and for multi-line headings.
- Look for: body text with a line height under 1.3, or multi-line headings under 1.0 where the lines almost touch.
- Not a problem when: the text is a single line (a button, a label).
- Fix: set body line height to about 1.4 to 1.6, and multi-line headings to about 1.05 to 1.2. Quote the current value.

### TYPO-08 · Headings floating between sections
- Type: measurable (space above a heading compared with space below it)
- Severity: Low
- Applies: depends on target
- Look for: a heading with as much space below it as above it, so it does not look attached to the content it introduces.
- Not a problem when: the heading is clearly closer to its own content.
- Fix: put clearly more space above each heading than below it (for example twice as much). Quote both values.

### TYPO-09 · Justified text full of gaps
- Type: measurable (text-align: justify on narrow columns)
- Severity: Medium
- Applies: depends on target
- Look for: justified text (both edges straight) in columns of fewer than about 50 characters, with big uneven gaps between words.
- Not a problem when: the column is wide and hyphenation is on, so the gaps stay small.
- Fix: align the text to the left.

### TYPO-10 · Headline broken in the wrong place
- Type: visual + measurable (where the heading wraps at the tested width)
- Severity: High for the main headline on the first screen. Medium for other headings.
- Applies: always
- Look for: a heading whose line break splits a phrase that belongs together, a name, or a highlighted part, or leaves one short word alone on the last line (for example "A big next" / "step.").
- Not a problem when: the break falls between two complete phrases.
- Fix: change the width of the heading box, use balanced wrapping (text-wrap: balance), or add a line break at the natural pause. Quote the heading and where it breaks, and say at which screen width.
- Also covers: a headline broken in the wrong place

### TYPO-11 · One word alone on the last line
- Type: visual + measurable
- Severity: Low
- Applies: depends on target
- Look for: a short paragraph or card text whose last line holds a single short word, mostly in short texts where it is very visible.
- Not a problem when: it is inside long running text (an article), where this is normal.
- Fix: use text-wrap: pretty on short texts, or edit a word so the line fills.
- Also covers: one word alone on the last line

### TYPO-12 · Lopsided headline
- Type: visual + measurable (length of each line of a multi-line heading)
- Severity: Low
- Applies: depends on target
- Look for: a two- or three-line heading where one line is much longer than the others, so the heading looks lopsided.
- Not a problem when: the uneven shape is clearly designed (for example a stepped layout repeated across the page).
- Fix: use balanced wrapping (text-wrap: balance) on headings.
- Also covers: a lopsided headline

### TYPO-13 · Headings in different fonts
- Type: measurable (font families used by headings across sections)
- Severity: Medium
- Applies: depends on target
- Look for: section headings that switch fonts from one section to the next with no clear role for each.
- Also look for: on one screen, some titles in a serif (letters with small feet) and other titles of the same level in a plain sans (for example the greeting and one section in serif, "Story length" in sans).
- Also look for: one short line, often a tagline, in a font used nowhere else on the page (for example a bold italic serif under a sans headline), so it looks borrowed from another site.
- Not a problem when: each font has one clear role used the same way everywhere (for example a display font for the main headline only).
- Fix: use one heading font, or two with clear roles. Quote the fonts and where each is used.
- Also covers: headings in different fonts

### TYPO-14 · Paragraphs in capitals
- Type: measurable (text-transform: uppercase or capital letters on text longer than about 6 words)
- Severity: Medium
- Applies: depends on target
- Look for: sentences or paragraphs set in capitals. They are slow to read and feel like shouting.
- Not a problem when: only short labels of one to three words are in capitals.
- Fix: use normal sentence case. Keep capitals for short labels only.
- Also covers: paragraphs in capitals

### TYPO-15 · Letters spaced too far apart
- Type: measurable (letter-spacing on lowercase and body text)
- Severity: Low
- Applies: depends on target
- Look for: lowercase words or body text with wide letter spacing (more than about 0.05 em), so words fall apart.
- Not a problem when: wide spacing is used on short labels in capitals only.
- Fix: set letter spacing to normal (0) on lowercase and body text.
- Also covers: letters spaced too far apart

### TYPO-16 · The same words over and over
- Type: measurable (the same word or phrase repeated in one card or section) + visual
- Severity: Low
- Applies: depends on target
- Look for: the same words three or more times inside one card or short section (for example the product name in the title, the text and the button).
- Not a problem when: the repeated word is a real label in a list (for example "EN" on each book).
- Fix: keep the word once, where it matters most. Quote the repeated words.
- Also covers: the same words over and over

### TYPO-17 · Script or thin text too light to read
- Type: measurable (color, size and stroke weight of script, handwriting or thin text) + visual
- Severity: Medium
- Applies: always
- Look for: handwriting, script or very thin text in a light or muted color, often small, so it looks faint even when the contrast ratio passes. Thin strokes make the ratio look better than the reading feels.
- Not a problem when: the text is dark, at least about 16 px, and its strokes are clearly visible at normal size.
- Fix: keep the font, and set it in the darkest color of the palette, a little larger (for example 16 to 18 px). Quote the current color and the color behind it.
- Also covers: handwritten asides fading into the background

### TYPO-18 · Body text in capitals
- Type: visual + measurable (text-transform uppercase on sentences)
- Severity: Medium
- Applies: always
- Look for: whole sentences, descriptions or paragraphs set in capital letters. Capitals are slower to read and feel like shouting.
- Not a problem when: it is a short label of one to three words.
- Fix: set the text in normal sentence case. Keep size and color.

### TYPO-19 · One font doing every job
- Type: visual + measurable (one family, one or two weights everywhere)
- Severity: Low
- Applies: depends on target
- Look for: the same font, at nearly the same weight, for the headline, the body, the buttons and the labels, so nothing on the page has a voice and the eye has no anchors.
- Not a problem when: one family is used with clear differences in size and weight, or a second font would add nothing.
- Fix: keep the font and create contrast: a heavier, larger headline, or one display font for headings only.

### TYPO-20 · A headline barely bigger than its paragraph
- Type: measurable (headline size vs the text under it)
- Severity: Medium
- Applies: always
- Look for: a main headline less than about 1.6 times the size of the paragraph under it, so nothing grabs the eye first and people must read to know what the page is for.
- Not a problem when: the headline is clearly the largest and heaviest text on the screen.
- Fix: make the headline at least twice the size of the paragraph, in the same font with a heavier weight. Keep the words.

### TYPO-22 · Descriptions shrunk under big headings
- Type: visual + measurable (description size against its heading)
- Severity: Low
- Applies: always
- Look for: a list of items where each bold heading is large and the description under it is small and light, so the descriptions look like an afterthought and are easy to skip.
- Not a problem when: the descriptions are optional details and the headings say everything.
- Fix: make the descriptions a size closer to body text and give each item a little more space.
