# Components

Cards, buttons, icons, borders, shadows and decorative widgets. Load this file when the page has cards, buttons or icons.

Rules use the same fields as `ai-tells.md`. Related rules in `ai-tells.md`: emoji as icons (AI-04), large rounding everywhere (AI-05), default component library look (AI-14), default icon set (AI-15), two equal buttons (AI-16), badges always on (AI-31), icons that don't line up (AI-32), little arrows (AI-37).

---

### COMP-01 · An icon in a box above every heading
- Type: measurable (a small tinted square or circle holding an icon, above a heading, repeated) + visual
- Severity: Medium when on every card. Low when once or twice.
- Applies: depends on target
- Look for: each card or section starting with the same kind of colored tile with an icon inside, above its title.
- Not a problem when: the icons are distinct and help people scan a long list (for example categories in a menu).
- Fix: remove the tiles. If an icon helps, put it small next to the heading, with no box.
- Also covers: an icon in a box above every heading

### COMP-02 · Mixed icon styles
- Type: measurable (icon libraries, line widths, filled and outline icons) + visual
- Severity: Medium
- Applies: depends on target
- Look for: outline and filled icons mixed, different line widths, icons from different sets, or icons mixed with emoji.
- Not a problem when: filled and outline versions of the same set show a state (for example selected and not selected).
- Fix: use one icon set, one style, one line width. Quote which icons do not match.
- Resource: Phosphor
- Also covers: mixed icon styles

### COMP-03 · Colored stripe down one side
- Type: measurable (thick colored left or top border on cards)
- Severity: Low
- Applies: depends on target
- Look for: cards or quotes with a 3 to 6 px colored stripe on one side, used as decoration on many items.
- Not a problem when: the stripe marks a type of message the same way everywhere (for example warnings in yellow, errors in red).
- Fix: remove the stripes. Use the heading or the background to mark what matters.
- Also covers: colored stripe down one side

### COMP-04 · Thick border on a rounded card
- Type: measurable (border of 2 px or more with a corner radius of 12 px or more)
- Severity: Low
- Applies: depends on target
- Look for: cards with a thick outline and big round corners, which look like toy buttons.
- Not a problem when: the thick outline is the product's one consistent visual idea: on every card, button and control, with corners that agree. Then it is a point of view, not a default.
- Flag it when: the thick outline appears on some elements only, or mixed with soft shadows and other border styles.
- Fix: use a 1 px border or none, or reduce the corner radius.
- Also covers: thick border on a rounded card

### COMP-05 · Hairline border with a big soft shadow
- Type: measurable (1 px light border and a shadow blurred 24 px or more on the same element)
- Severity: Low
- Applies: depends on target
- Look for: cards that use a thin border and a large soft shadow at the same time: two ways to separate one box.
- Not a problem when: the shadow appears only on hover or while dragging.
- Fix: choose one: a thin border, or a small shadow.
- Also covers: hairline border, big soft shadow

### COMP-06 · Chunky offset shadow
- Type: measurable (box-shadow with an offset and no blur)
- Severity: Low
- Applies: depends on target
- Look for: hard black shadows shifted to the side under cards and buttons (for example 4 px 4 px 0 black).
- Not a problem when: the target style is bold or neobrutalist and uses it the same way across the product.
- Fix: remove the offset shadows, or keep them only on the main button.
- Also covers: chunky offset shadow

### COMP-07 · Corners and shadows that don't agree
- Type: measurable (all corner radius and shadow values used on the page)
- Severity: Medium
- Applies: depends on target
- Measure: the list of corner radius values and shadow values in use.
- Also look for: one element with a different shape from the rest, like a single pill-shaped "Sign in" button on a page of gently rounded corners.
- Look for: many different corner sizes with no system (for example 4, 10, 16 and 24 px), a box inside another with the same corner size (which looks wrong), or shadows that fall in different directions or strengths.
- Not a problem when: the values follow a small scale of 2 or 3 sizes.
- Fix: choose 2 or 3 corner sizes and one shadow style. For a box inside another, the inner corner is the outer corner minus the space between them. Quote the values found.
- Also covers: corners and shadows that don't agree

### COMP-08 · Decorative number in the hero
- Type: visual + judgment
- Severity: Medium (it hurts trust)
- Applies: depends on target
- Look for: a big score, percentage or rating in a card on the first screen ("98% match", "4.9 ★", "86/100") that is not real data and not labeled as an example.
- Not a problem when: it is clearly labeled as an example of what the product shows, or it is real data with a source.
- Fix: label it as an example, or replace it with a real product screen.
- Also covers: decorative hero metric

### COMP-09 · Filler charts
- Type: visual
- Severity: Medium
- Applies: depends on target
- Look for: charts or graphs with no labels, no axes and no source, used as decoration (rising lines, bars, rings).
- Not a problem when: the chart shows real, labeled data, or it is a real screenshot of the product.
- Fix: remove the chart, or show a real product screen with real data.
- Also covers: filler charts

### COMP-10 · A control floating over a mockup
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: a round button (pause, play, chat, help) placed on the edge or corner of a product mockup or image, overlapping it, so it looks like a stray control rather than part of the product.
- Not a problem when: the control belongs to the mockup's own interface and sits inside it, in a place that product would really use.
- Fix: move the control into the mockup's own bar or below the mockup, aligned with it. Keep the control itself if it is needed (for example to pause an animation).

### COMP-11 · The same control repeated
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: the same choice offered in several places on one page with different controls (for example a row of language chips, a dropdown and a footer select that all pick the language).
- Not a problem when: each control acts on a different scope (for example the page language in the footer and a filter for one list).
- Fix: keep one control, in the place people look for it, and give the others a different job or remove the duplicates. Keep one style for every filter on the page.

### COMP-12 · A main button that looks shy
- Type: visual + measurable (size and fill of the main button compared with the headline and other colored elements)
- Severity: Medium. High when signing up or buying is the page's main job.
- Applies: depends on target
- Look for: the page's main action in a small button with a pale or soft fill and a plain label, so it looks weaker than the headline, the images or other colored areas around it.
- Also look for: the main button's label in small, widely spaced capitals on a mid-tone fill, so it reads weaker than the buttons next to it, even when the contrast just passes.
- Not a problem when: the button is the strongest colored element in its area and has clear space around it. Also when it is the only full-width filled button and sits at the end of the flow: another element in the same color that belongs to the same action (a big record button, a selected option) does not make it shy.
- Fix: make the button larger, with a stronger fill, a bold label and clear space above and below. Keep its words and position.

### COMP-13 · A top bar of mismatched pieces
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: one strip at the top holding several kinds of controls in different shapes and weights (for example language pills, an outlined button, a plain text link and an icon in a circle), so it looks like a drawer of spare buttons.
- Not a problem when: the pieces share one style and the bar holds only what people need on every screen.
- Fix: group the same kind of controls together in one style, move rare settings away from the top, and keep one clear account link. Never remove a feature: move it or restyle it.

### COMP-14 · Many equal buttons, no front door
- Type: visual + measurable (solid buttons with the same color and style for different actions)
- Severity: Medium. High when the first screen has no clear main action.
- Applies: depends on target
- Look for: three or more solid buttons in the same color and size, each for a different action (rate, make, take a survey), so nothing says which one matters most, and often no main button on the first screen.
- Also look for: a cloud of pill chips right around the main button (topics, moods, filters), so the visitor dodges several rounded things before the one action that matters.
- Not a problem when: one action is clearly the main one (bigger, higher, the only solid button) and the others are links or outlined.
- Fix: choose the one action you most want, make it the only solid button and place it high on the page. Turn the others into text links or outlined buttons. Keep every action.

### COMP-15 · A dashed box that looks unfinished
- Type: visual
- Severity: Low
- Applies: always
- Look for: a real control or message (a setting, a filter, a prompt like "Add kids' ages") drawn as a dashed outline or dashed pill. Dashed borders read as an empty slot, a drop zone or "coming soon", so the control looks like a placeholder.
- Also look for: a dashed frame around a title or a name, which looks like a placeholder for something that never arrived.
- Not a problem when: it really is a drop zone for files, or an empty slot people fill.
- Fix: give it a solid thin border, or turn it into a small labelled control so it looks like something you can use.

### COMP-16 · A stock pop-up as the front door
- Type: visual
- Severity: Medium
- Applies: always
- Look for: the first thing visitors see is a plain white dialog (a language picker, a sign-up box, a welcome step) with a stock headline, a generic icon and a grid of equal gray buttons, and nothing that shows the product's name, color or subject. The page behind it is blurred or dimmed, so this box is the whole first impression.
- Not a problem when: the dialog carries the brand (logo, color, a small image of what the product does), or it is a system prompt the site cannot style (the browser asking for the microphone).
- Fix: put the brand on it: the logo or a small picture of what the product does, and the brand color on the headline or the main choice.

### COMP-17 · The chosen option barely stands out
- Type: visual
- Severity: Low
- Applies: always
- Look for: in a set of choices (languages, plans, tabs, answers), the selected one differs only by a faint outline, a slightly darker gray or a small tick, so people have to look twice to see what is chosen.
- Not a problem when: the selected one has a clear fill, a strong border in the brand color, or bold text that stands out at a glance.
- Fix: fill the chosen option with the brand color and white text, and keep the others plain.

### COMP-18 · Ads dressed as the real button
- Type: visual
- Severity: High
- Applies: always
- Look for: ads with their own "Download", "Start" or "Continue" buttons placed around the real one, often bigger and darker, so people can't tell which button gets them what they came for.
- Not a problem when: ads are clearly marked, look different from the page's buttons and sit away from the main action.
- Fix: keep one clear main button. Mark ads plainly and keep ad buttons out of the area around it.

### COMP-19 · A link on a highlighter strip
- Type: visual
- Severity: Low
- Applies: always
- Look for: a bright colored strip (mint, yellow) across the content with a default blue underlined link inside, used as a promo or headline. It looks like a sticky note pasted on, not part of the page.
- Also look for: a single word or badge set as a default underlined link in a plain font ("Excellent" before review stars), next to an otherwise styled header.
- Not a problem when: it is a real notice (an outage, a deadline) styled to match the page.
- Fix: make it a proper line of text or a button in the page's own style, with no strip and no default underline.

### COMP-20 · A long list with no way to search or filter
- Type: visual
- Severity: High
- Applies: always
- Look for: a page that promises many items (jobs, products, tools, articles) but shows one long list with no search box, no filters and no page numbers, so people can only scroll and hope.
- Not a problem when: the list is short (about 20 items or fewer), or the page is a teaser that links to a full search.
- Fix: add a search box and two or three filters that match how people choose (for jobs: type, city, field), right above the list, plus page numbers or "show more".

### COMP-21 · One card dressed differently
- Type: visual
- Severity: Low
- Applies: always
- Look for: in a grid of cards, one card with a border, a different corner or a different fill while the others share one style, with no reason (it is not selected or featured).
- Not a problem when: the odd card is the featured one and says so (a label, a bigger size).
- Fix: give every card in the grid the same treatment.

### COMP-22 · A little ornament under every heading
- Type: visual
- Severity: Low
- Applies: always
- Look for: the same small decoration (a short gold line, a dot, a tiny flourish) under every section heading, so each section opens with the same stamp.
- Not a problem when: the mark is part of the brand (the logo's own shape) and used once or twice.
- Fix: remove the ornament. Let the space between heading and text do the work.

### COMP-23 · "Someone just booked" pop-ups
- Type: visual
- Severity: Medium
- Applies: always
- Look for: small toasts that slide in with "Sarah booked… 3 hours ago" or "12 people are viewing this", often about a different product, covering part of the page.
- Not a problem when: never as a pop-up. Real numbers shown calmly in the page (bookings this month) are fine.
- Fix: remove the toast. If the numbers are real, show them once in the page, next to the booking button.
