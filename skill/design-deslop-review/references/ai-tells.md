# AI tells

The most common default habits of AI-built pages. Check these in every review.

## How to read a rule

- **ID**: fixed. Never reuse an ID for a different rule. If a rule changes its meaning, give it a new ID.
- **Type**: measurable (use script numbers), visual (look at screenshots) or judgment (read the content and compare with the target).
- **Severity**: the default level. Change it only by the severity definitions in SKILL.md.
- **Applies**: "always" (a fixed minimum, never skipped) or "depends on target" (skip when the choice is deliberate).
- **Look for**: what counts as evidence.
- **Not a problem when**: cases that must not be flagged. Read this before every finding.
- **Fix**: what to tell the user. Turn it into a fix prompt for the exact place.
- **Also covers**: similar items, so the same problem is reported once.
- **Common in**: the AI tool where this habit is often seen. Background for you only: never write it in a report, and never use it to guess who made the page.

---

### AI-01 · Purple-to-blue gradient on a light background
- Type: measurable + visual
- Severity: Medium
- Applies: depends on target
- Also look for: an arrow or icon button placed at the far edge of a row, far from the words it belongs to, so it looks like a stray button.
- Look for: a linear or radial gradient that goes from purple to blue (or violet to indigo) on a white or very light page, used on the hero, buttons or headings.
- Not a problem when: purple and blue are the documented brand colors, and the gradient appears in one place only, for one reason.
- Fix: pick one solid brand color for the main actions. Keep a gradient only if it is part of the brand, and use it once.
- Resource: Coolors
- Also covers: purple gradients on white (Claude habit)

### AI-02 · The same default font everywhere
- Type: measurable
- Severity: Medium
- Applies: depends on target
- Look for: one very common default sans-serif font (for example Inter or Poppins, or the device's own system font such as Segoe UI, San Francisco or Roboto) used for both headings and body text, with nothing else giving the headings their own character.
- Not a problem when: the brand guide sets this font, or the headings get a clear character from another font, size or weight.
- Fix: give the headings a font that fits the product's personality, and keep a plain, readable font for body text.
- Also covers: default Inter typography (Claude habit), overused font, default headline fonts

### AI-03 · The standard template page
- Type: visual
- Severity: Medium
- Applies: depends on target
- Look for: the page follows the same order as countless templates: big hero, a row of 3 feature cards, a call to action, a footer, with nothing specific to this product in the structure.
- Not a problem when: the product really has 3 equal, parallel features and the rest of the page has its own structure.
- Fix: order the sections by what the visitor needs to decide, and give the most important point more space than the rest.
- Resource: One Page Love
- Also covers: every section built the same way (when it is the whole page)

### AI-04 · Emoji used as icons
- Type: visual + measurable (emoji characters in headings, buttons, labels and feature titles)
- Severity: Medium
- Applies: depends on target
- Look for: emoji (🚀 ✨ 💡 ⚡) placed where icons should be: before feature titles, in buttons, in navigation, as list bullets.
- Not a problem when: the emoji are part of real messages or user content (chat, comments), or a playful brand uses one or two inside sentences, not as interface icons.
- Fix: replace them with icons from one icon set, in one style and one weight.
- Resource: Phosphor

### AI-05 · The same large rounding on everything
- Type: measurable
- Severity: Low
- Applies: depends on target
- Look for: most cards, buttons, inputs and images share the same large corner radius (16 px or more), or every button is a full pill (radius at least half its height).
- Also look for: one fully round element (often a text field or a search bar) among elements with soft corners, so its shape disagrees with the rest of the screen.
- Not a problem when: soft, round shapes are part of the brand, the radius changes with element size (smaller elements get smaller corners), and the shapes agree with each other. Never skip this rule because the pattern is common in apps: common is what makes it a default.
- Fix: choose a small corner scale on purpose, for example a small radius for inputs and buttons and a larger one for cards. Use pills only for small tags.
- Also covers: large pill shapes, pill-shaped buttons (Claude habit)

### AI-06 · Frosted-glass blur with no purpose
- Type: measurable (backdrop-filter: blur) + visual
- Severity: Low. Raise to High if text on the glass fails the contrast check (see AI-10).
- Applies: depends on target
- Look for: semi-transparent panels with a blur behind them, used on cards or sections that sit on a plain or static background.
- Not a problem when: the panel floats over content that moves or changes (a sticky menu over photos, a sheet over a map), and the blur helps people keep their place.
- Fix: use a solid background. Keep glass only for elements that float over changing content.
- Also covers: decorative blur

### AI-07 · Vague hype copy
- Type: judgment
- Severity: High in the main headline (first thing people see). Medium elsewhere.
- Applies: always for the main headline; depends on target elsewhere
- Look for: phrases that could describe any product: "unlock your potential", "revolutionize the way you work", "seamless experience", "next-generation platform", "supercharge your workflow". The visitor still can't say what the product does after reading it.
- Not a problem when: the phrase is a short supporting line and a specific claim sits right next to it (what it does, for whom, with a concrete detail).
- Fix: say what the product does, for whom, and one concrete detail (a number, a feature, a result). Example shape: "[Product] helps [who] [do what] in [how long / how]."

### AI-08 · Everything centered
- Type: measurable (text-align on text blocks) + visual
- Severity: Medium
- Applies: depends on target
- Look for: most sections centered, including paragraphs longer than 2 lines, lists and feature text.
- Not a problem when: only short items are centered (a short hero, one call to action, a quote), or the page is a deliberate poster-like design with very little text.
- Fix: left-align body text and most sections. Keep centering for short, single items.
- Also covers: off-white page with everything centered (Claude habit)

### AI-09 · Numbers and quotes with no source
- Type: judgment
- Severity: High (it hurts trust)
- Applies: always
- Look for: round numbers with no source ("10,000+ users", "99% satisfaction", "4.9 stars"), testimonials with only a first name, a stock-looking face, no role or company, or praise that could fit any product.
- Not a problem when: the source is shown (a link, a full name with role and company, a named review site), or the user confirms the numbers and quotes are real.
- Evidence note: you cannot know if they are fake. Report what you can see: "no source shown". Never write "fake".
- Fix: show the source, replace with real numbers and quotes, or remove them and show the product itself instead.
- Also covers: fake stats and testimonials. For client logos, see AI-27.

### AI-10 · Text too faint to read
- Type: measurable
- Severity: High
- Applies: always (fixed minimum)
- Look for: a contrast ratio below 4.5:1 for normal text, or below 3:1 for large text (24 px and up, or about 19 px and up in bold). Light gray on white and gray on gray are the most common cases.
- Not a problem when: the text is part of a logo, on a disabled control, or purely decorative and carries no information.
- Fix: darken the text (or lighten the background) until it meets the ratio. Give the exact color pair and the measured ratio.
- Also covers: gray-on-gray low contrast, text too faint to read, gray text on colored backgrounds

### AI-11 · Gradient text in headings
- Type: measurable (background-clip: text with a gradient) + visual
- Severity: Medium
- Applies: depends on target
- Look for: headings or key words filled with a color gradient, often on more than one heading.
- Not a problem when: one word or the logo uses a gradient that is part of the brand identity, once on the page.
- Fix: use one solid color. To stress a word, use weight or one accent color.
- Also covers: gradient text (fine print)

### AI-12 · Generic 3D shapes and blobs
- Type: visual
- Severity: Medium
- Applies: depends on target
- Look for: glossy 3D spheres, abstract blobs or floating shapes that show nothing about the product, usually in the hero.
- Not a problem when: the 3D images were made for this product and show something real (the product, its parts, what it does).
- Fix: show the product (a real screen, a real photo), or remove the decoration and give the space to the message.

### AI-13 · The same spacing everywhere
- Type: measurable (gaps inside groups compared with gaps between groups) + visual
- Severity: Low
- Applies: depends on target
- Look for: the same gap between items that belong together and items that do not, or every section with the same padding, so the eye can't see which things are related.
- Not a problem when: the page uses a spacing scale where related items are closer than unrelated ones.
- Fix: tighten spacing inside each group and add more space between sections.
- Also covers: the same gap everywhere (fine print)

### AI-14 · Default component library look, unchanged
- Type: visual + measurable (theme colors, corner radius, borders and shadows match the library's starter theme)
- Severity: Medium
- Applies: depends on target
- Look for: buttons, cards, inputs and menus that keep the starter theme of a popular component library (for example shadcn/ui): neutral grays, the same thin border and soft shadow, no brand color beyond one button.
- Not a problem when: it is an internal tool or admin screen where speed matters more than brand, or the theme was clearly changed (brand colors, fonts, corners).
- Fix: change the theme settings: brand color, font, corner scale and one shadow style. Do it once, in the theme, not per component.
- Also covers: default shadcn look untouched

### AI-15 · Default icon set, unchanged
- Type: visual + measurable (icon library classes, stroke width, size)
- Severity: Low
- Applies: depends on target
- Look for: all icons from one default library at the default size and line width, with no link to the weight of the text around them (thin icons next to bold headings), or generic icons where an icon from the subject is obvious (a heart for "My bottles" in a wine app, where a bottle would say it). In tab bars, also check that labels are at least 12 px.
- Not a problem when: the icon size and line weight were set to match the text, and icons are few and useful.
- Fix: set one icon size and a line weight that matches the font weight, or choose an icon set with several weights.
- Resource: Phosphor
- Also covers: default icon set untouched

### AI-16 · Two equal buttons side by side
- Type: measurable (two neighbouring buttons with the same fill and size) + visual
- Severity: High in the hero (the main action is unclear). Medium elsewhere.
- Applies: depends on target
- Look for: two buttons next to each other, both filled, same size and same weight, so neither one is the main action.
- Not a problem when: the two buttons serve two different audiences equally and say so (for example "I want to hire" and "I want to work").
- Fix: keep one filled main button. Turn the other into an outline button or a text link.
- Also covers: two equal buttons in the hero

### AI-17 · Bento grid right after the hero
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: a grid of tiles in mixed sizes, each with an icon and a short phrase, placed right below the hero, where the tiles repeat claims instead of showing something.
- Not a problem when: each tile shows a real product screen, real data or a real example.
- Fix: lead with the one most important point, then the details. If a grid stays, put real content in each tile.

### AI-18 · Weightless headlines
- Type: measurable (font weight and size of headings compared with body text) + visual
- Severity: Medium
- Applies: depends on target
- Look for: large headings in a thin or regular weight (300–400) that look faint, or headings with the same weight as the body text.
- Not a problem when: the heading font is a display face designed for light weights, shown large and with strong contrast.
- Fix: raise the heading weight (for example 600–700) or use a display font made for headings.

### AI-19 · Gradient buttons
- Type: measurable (background gradient on buttons)
- Severity: Low
- Applies: depends on target
- Look for: buttons filled with a color gradient, often on every button.
- Not a problem when: the brand gradient is used on the single main button only.
- Fix: use a solid brand color. Show the hover and pressed states with a darker shade, not a gradient.

### AI-20 · Too-perfect stock portraits
- Type: visual
- Severity: Medium (it hurts trust)
- Applies: depends on target
- Look for: smiling people with flawless skin, even studio light and blank backgrounds, all photos lit the same way, with no link to real customers or the real team.
- Evidence note: you cannot know if a photo is AI-made or stock. Report what you can see: "looks staged and generic". Never write "AI-generated" or "fake".
- Not a problem when: the photos show the real team or real customers, even if a professional took them.
- Fix: use real photos of real people or of the product, or remove the photos.
- Resource: Wikimedia Commons
- Also covers: glossy, perfect, staged photography (ChatGPT habit)

### AI-21 · Crossed-out price with a "Save 50%" badge
- Type: visual + judgment
- Severity: Medium (it hurts trust)
- Applies: depends on target
- Look for: a higher price struck through next to a lower one, a "Save X%" badge, often with a countdown, and no date or reason for the sale.
- Evidence note: you cannot know if the old price was ever charged. Report what you can see: "no date or reason shown for the discount".
- Not a problem when: it is a real, time-limited sale with dates shown, and the old price was really charged. Price-cut claims are regulated in some places (for example the EU), so the user should check the rules where they sell.
- Fix: show the real price. If there is a real sale, show its end date and why.

### AI-22 · All-caps claims strung together with symbols
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: a row of short claims in capitals separated by ✦, •, ★ or similar marks, often scrolling by on its own ("FAST ✦ SECURE ✦ SIMPLE").
- Not a problem when: the row lists real things (client names, cities, categories) in a brand that uses capitals on purpose.
- Fix: replace it with one clear sentence in normal case that says something specific.
- Also covers: all-caps claims strung with ✦

### AI-23 · "Most popular" badge on the middle plan
- Type: judgment
- Severity: Low
- Applies: depends on target
- Look for: the middle pricing plan marked "Most popular" or "Best value" with no data behind it, often on a new product.
- Not a problem when: the label comes from real data, or it says who the plan is for (for example "For teams of 5 to 20").
- Fix: remove the badge, or replace it with who the plan fits best.

### AI-24 · Clutter pinned to the screen
- Type: visual
- Severity: Medium. Low when it is one small builder badge or chat bubble that covers nothing. Medium when it covers a button on one screen size only (often the phone). High when it covers content on every screen.
- Applies: depends on target
- Look for: several elements that stay fixed on screen while scrolling: chat bubble, promo bar, cookie banner, floating buttons, "back to top", builder badges ("Edit with…").
- Not a problem when: there is one fixed element that people need (a short sticky menu, or a cookie banner until it is answered).
- Fix: keep at most one floating element. Remove builder badges and anything that is not needed on every screen.
- Also covers: clutter pinned to the screen

### AI-25 · Placeholder text instead of labels
- Type: measurable (form fields with no label element or accessible name, only placeholder text) + visual
- Severity: High (people lose the question as soon as they type, and screen readers may not read it)
- Applies: always
- Look for: form fields that show their name only as gray text inside the field, which disappears when typing.
- Not a problem when: a single search field has a search icon and an accessible name.
- Fix: add a visible label above each field. Use placeholder text only for an example of the format ("e.g. 06 12 34 56 78").

### AI-26 · The same button several times on one screen
- Type: measurable (same button text repeated within one screen height) + visual
- Severity: Low
- Applies: depends on target
- Look for: the same call to action 3 or more times in one screen (menu, hero, card), so the page feels pushy and no position stands out.
- Not a problem when: each item in a list has its own action (for example "Add to cart" on each product), or the repeats are far apart on a long page.
- Fix: keep one main button per screen.
- Also covers: same button three times on one screen

### AI-27 · Client logos that can't be confirmed
- Type: visual + judgment
- Severity: High (it hurts trust)
- Applies: depends on target
- Look for: a "Trusted by" row with generic logos (simple shapes with made-up names), gray logos with no link, or very well-known company logos on a new product with no case study.
- Evidence note: you cannot know if a company is a real customer. Report what you can see: "no link or case study confirms these clients". Never write "fake".
- Not a problem when: the logos are real customers, ideally linked to a case study, or the user confirms them.
- Fix: remove the row, or keep only confirmed clients. Use their real logo files, never a redrawn look-alike.
- Resource: Simple Icons
- Also covers: made-up client logos

### AI-28 · Card text cut off with "…"
- Type: measurable (text-overflow: ellipsis or line-clamp on titles and key text) + visual
- Severity: Medium
- Applies: depends on target
- Look for: titles or descriptions in cards cut off in the middle of a sentence, so key information is hidden.
- Not a problem when: it is a long list of user content, a click opens the full text, and the cut does not hide what people need to choose.
- Fix: shorten the text itself, or let the card grow to fit it.
- Also covers: card text cut off with "…"

### AI-29 · Leftover template text
- Type: visual + judgment
- Severity: High (the page looks unfinished)
- Applies: always on a live page
- Look for: "Lorem ipsum", "Your Company", "John Doe", "Feature one", example.com links, an old default copyright year, buttons or links that go nowhere ("#").
- Not a problem when: the screen is a draft mockup, and the user said so.
- Fix: replace every piece with real content and remove or connect dead links.
- Also covers: leftover template text, the prompt left in the copy (when the text is an instruction to an AI)

### AI-30 · A different color for everything
- Type: measurable (number of different accent colors) + visual
- Severity: Medium. Low when the colors come from the page's own consistent palette, so the result is busy rather than random (for example a row of jump links each in a different palette color).
- Applies: depends on target
- Look for: each card, icon box or section in its own color, with no meaning behind the colors.
- Also look for: category tags in a stock pastel set (pink, orange, purple, blue) all at the same strength. The colors label categories but add noise more than meaning.
- Not a problem when: the colors carry meaning (status, categories, urgency such as red for overdue) and stay the same across the product, even if the meaning of each color is learned in a second.
- Fix: use one accent color. Add other colors only when they mean something, and use them the same way everywhere.
- Also covers: a different color for everything

### AI-31 · Badges that are always on
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: "New", "Beta", "Hot" or "Live" badges and notification dots on many items, which never change.
- Not a problem when: the badge shows a real state that changes (an unread count, an item that is new for a limited time).
- Fix: remove badges that never change. Tie the rest to real data.
- Also covers: badges that are always on

### AI-32 · Icons that don't line up with their text
- Type: measurable (offset between the icon's center and the text line's center; icon sizes in one list) + visual
- Severity: Low
- Applies: always
- Look for: icons that sit higher or lower than the text next to them, or icons of different sizes in the same list or menu.
- Not a problem when: the offset is too small to see at normal size (about 1 px).
- Fix: center each icon on the first line of its text, and use one icon size per context (menus, lists, buttons).
- Also covers: icons that don't line up

### AI-33 · Code as decoration
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: code-style labels or fake code on a page that is not for developers: "// features", "<about>", "$ get-started", blinking terminal boxes.
- Not a problem when: the product is for developers and the code shown is real and works.
- Fix: use plain words for labels. Show code only when the reader will use it.
- Also covers: code comments as decoration

### AI-34 · Two-tone headline
- Type: measurable (one heading with two text colors) + visual
- Severity: Low. Medium when it is the main headline at the top of the page.
- Applies: depends on target
- Look for: headlines where part of the words are in an accent color, repeated on several headings, or with the color change in the middle of a phrase.
- Not a problem when: it is used once on the page, the colored words are the key idea, and the change falls at a natural break in the phrase. A bold marker block behind one word, used once, is attitude: praise it in "Keep these".
- Fix: use one color. Stress the key idea with the wording or the weight. If you keep two colors, use them once.
- Also covers: two-tone headline

### AI-35 · A sentence under every heading
- Type: visual + judgment
- Severity: Low
- Applies: depends on target
- Look for: every section heading followed by one smaller gray sentence that repeats the heading in other words, or that does not match it.
- Not a problem when: the sentence adds information the heading does not have.
- Fix: delete the sentences that repeat the heading. Keep only those that add something new.
- Also covers: a sentence under every heading

### AI-36 · Every section built the same way
- Type: visual
- Severity: Medium
- Applies: depends on target
- Look for: section after section with the same pattern (small label, heading, sentence, grid of cards), whatever the content is.
- Not a problem when: it is a reference or documentation page, where a repeated pattern helps people scan.
- Fix: give each section a layout that fits its content: a list, a comparison, one large image, a quote, a step-by-step.
- Resource: Godly
- Also covers: every section built the same way. For the whole-page template, see AI-03.

### AI-37 · Little arrows on everything
- Type: measurable (number of links and buttons ending in an arrow) + visual
- Severity: Low
- Applies: depends on target
- Look for: an arrow (→, ›, ↗) after most links and buttons, "Learn more →" repeated many times.
- Not a problem when: arrows appear only on the main action, or only on links that lead to another page, and always the same way.
- Fix: keep arrows only where they show moving forward. Remove the others.
- Also covers: little arrows on everything, orange arrows
- Common in: Claude

### AI-38 · A different picture style in every section
- Type: visual
- Severity: Medium
- Applies: depends on target
- Look for: a photo in the hero, 3D icons in the features, flat illustrations in the steps, line drawings somewhere else.
- Not a problem when: the brand uses two styles with clear roles (for example photos for people, line icons for features), the same way everywhere.
- Fix: choose one picture style, or two with clear roles, and use them across the page.
- Also covers: a different picture style in every section

### AI-39 · Highlighter scribble under one word
- Type: visual + measurable (a drawn underline, circle or marker shape behind a word in a heading)
- Severity: Low
- Applies: depends on target
- Look for: a hand-drawn underline, circle or highlighter mark behind one word of a headline, repeated in several headings.
- Not a problem when: it appears once, on the key idea, in a playful brand that uses hand-drawn marks elsewhere too.
- Fix: remove it, or keep it once on the most important word.
- Also covers: highlighter scribble under one word

### AI-40 · Warm yellow cast and sunset light in photos
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: photos with a yellow, orange or sepia tint and low golden light, with every image in the same warm tone, unrelated to the brand colors.
- Not a problem when: warm photography is a deliberate brand choice, used the same way across the product. Also not for an illustration that shows the subject's own place or scene (a village, a street, a bar) and gives the page a local feel: judge photos, not drawings.
- Fix: use photos with natural color, or adjust them to the brand palette.
- Also covers: warm yellow or sepia cast, golden-hour lighting
- Common in: ChatGPT images

### AI-41 · Watercolor decorations
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: soft watercolor splashes, washes or flowers used as backgrounds or dividers, with no link to the product.
- Not a problem when: the art was made for the brand and fits the subject (for example an artist's or a florist's site).
- Fix: remove them, or use a decoration style that comes from the brand.
- Also covers: watercolor decorations
- Common in: ChatGPT images

### AI-42 · Slanted handwritten fonts
- Type: measurable (script or handwriting font in use) + visual
- Severity: Low
- Applies: depends on target
- Look for: a cursive or handwriting font for headings or accent words, often slanted, on a product with no personal or handmade angle.
- Not a problem when: handwriting carries the product's personality, is used for a few short lines only (asides, notes), and is easy to read. If it is too light or too small, report TYPO-17 instead, not this rule.
- Fix: use the main heading font instead.
- Also covers: slanted handwritten fonts
- Common in: ChatGPT

### AI-43 · Unreadable words inside images
- Type: visual
- Severity: Medium. Raise to High in the hero.
- Applies: always
- Look for: images with text inside them (signs, screens, labels, book covers) that is misspelled, mixed up or impossible to read.
- Evidence note: report what you see ("the text in the image is misspelled"), not how the image was made.
- Not a problem when: the text in the image is real and readable.
- Fix: replace the image with one without text, or a real photo. Put any needed words in the page text, not in the image.
- Also covers: words inside photos

### AI-44 · Clipart
- Type: visual
- Severity: Medium
- Applies: depends on target
- Look for: generic flat cartoons of people, objects or scenes used as illustrations, in a style found on countless sites.
- Not a problem when: the illustrations were made for this brand, in one style used across the product.
- Fix: show the real product or real photos, or use one illustration style made for the brand.
- Also covers: clipart
- Common in: Gemini

### AI-45 · Too many words
- Type: measurable (word count per block) + judgment
- Severity: Medium
- Applies: depends on target
- Look for: a hero subtitle longer than about 30 words, paragraphs that repeat the same idea, button labels longer than about 4 words, cards with full paragraphs.
- Not a problem when: reading is the point of the page (articles, documentation, legal text).
- Fix: cut each block to its key point. One idea per paragraph. Short button labels that say what happens.
- Also covers: too many words
- Common in: Gemini

### AI-46 · An image tool's mark left on an image
- Type: visual
- Severity: Medium
- Applies: depends on target
- Look for: a small logo or sparkle mark from an image tool in a corner of an image.
- Evidence note: describe the mark you see and where it is.
- Not a problem when: the page is about that tool, or the mark is a required credit.
- Fix: replace the image with one without the mark.
- Also covers: visible sparkle logo
- Common in: Gemini images

### AI-47 · The default "editorial" look
- Type: visual + measurable (background color, rule lines, label case and letter spacing, accent colors)
- Severity: Medium. Raise to High when the look covers the whole page and nothing on it comes from the product's subject.
- Applies: depends on target (only a style stated by the user, a memory file or a brand guide counts)
- Look for: several of these together: a cream or off-white "paper" background, thin black rule lines under the menu and headings, a heavy tight-set headline, small uppercase labels with wide letter spacing for most interface text, one red or orange accent, counters like "01 / 10", and outlined black boxes for buttons. Together they imitate a newspaper or museum look that has nothing to do with the product.
- Not a problem when: the user or the brand states this style, and some of it comes from the product's own subject.
- Fix: build the look from the product's subject instead (its colors, materials, images and typical type), and keep only the parts of the print look that do a job.
- Also covers: cream by default (COLOR-02) and tiny labels (TYPO-04) when they are part of this look. Report this rule once instead of each part.

### AI-48 · Long dashes everywhere
- Type: judgment (count the em dashes in headings and short texts)
- Severity: Low
- Applies: always
- Look for: the long dash (—) used again and again to join phrases in headings, taglines, buttons and cards. It is one of the most common writing habits of AI text.
- Not a problem when: it appears once or twice in long-form text, where a person would use it too.
- Fix: replace most dashes with a period, a comma or a colon. Keep the words.

### AI-49 · Stock AI phrases
- Type: judgment
- Severity: Low. Medium when it is in the main headline.
- Applies: always
- Look for: words and turns of phrase that AI tools reach for on every page: "theater" for things that only look useful ("productivity theater"), "seamless", "unlock", "elevate", "supercharge", "game-changer", "not X, it's Y".
- Not a problem when: the word is the plain name of the thing (a real theater, a real seam).
- Fix: say what the product does in plain, specific words. Keep the meaning.

### AI-50 · The calm cream-and-sage kit
- Type: visual
- Severity: High
- Applies: always
- Look for: several of these together: a cream or beige page, sage or forest green accents, a serif headline over a plain sans, rounded white cards with soft borders, and a pill-shaped button somewhere. It is the default "trustworthy and calm" look of AI-built health, wellness and community pages.
- Not a problem when: the brand guide sets this look, or one strong element of its own (a photo style, an illustration, a bold or rounded type choice) clearly takes over. Then report only the cream background (COLOR-02) as a nitpick.
- Fix: keep what works (often the main button and the main card), and replace the background and the card kit with one choice that belongs to this product.

### AI-51 · The cozy cream-and-terracotta kit
- Type: visual
- Severity: Medium
- Applies: always
- Look for: several of these together: a warm cream page, a serif title (often Fraunces), a terracotta, clay or burnt-orange accent, everything rounded into pills, and an emoji in front of most lines. It is the default "warm and friendly" look of AI-built family, food and lifestyle apps.
- Not a problem when: the serif title and the one warm accent are used with care and the rest stays plain: then they are the charm, so praise them in "Keep these" and flag the template details (emoji icons, pills, dashed boxes) instead. Also fine when the brand guide sets this look, or one strong element of its own (a photo style, an illustration, a bold type choice) clearly takes over. Then report only the cream background (COLOR-02) as a nitpick.
- Fix: keep the product's real content and interactions, and replace the palette and the pill kit with one choice that belongs to this product.

### AI-52 · The closing banner
- Type: visual
- Severity: Low
- Applies: always
- Look for: a large rounded box with a dark gradient right before the footer, holding a centered two- or three-line slogan and two buttons side by side (one filled, one outlined). It closes nearly every AI-built page the same way.
- Not a problem when: the last box carries something specific to the product (a real number, a picture, a person) or a single clear next step.
- Fix: end with one specific next step in the page's own style: one button and a line that says what happens after the click.

### AI-53 · Logos that don't agree
- Type: visual
- Severity: Low
- Applies: always
- Look for: a list or grid of company logos shown in mixed ways: some in boxes, some floating, some as a single letter in a circle, in full color next to gray, at different sizes.
- Not a problem when: logos all sit in the same frame at the same size, or there is only one or two.
- Fix: show every logo the same way: same frame, same size, one tone if needed, and a matching letter placeholder for missing logos.
