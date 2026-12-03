# Layout

How elements are placed: rows, cards, margins, overlaps and the balance of the first screen. Load this file for every page with more than one section.

Rules use the same fields as `ai-tells.md`. Whole-page patterns are in `ai-tells.md`: the standard template page (AI-03), every section built the same way (AI-36), bento grid after the hero (AI-17), the same spacing everywhere (AI-13) and clutter pinned to the screen (AI-24).

---

### LAYOUT-01 · Identical card rows
- Type: visual + measurable
- Severity: Medium
- Applies: depends on target
- Measure: sibling cards in one row with the same size and the same inner pattern (icon, title, short text, link).
- Also look for: 3 or more identical boxes stacked as a list (same size, same layout, same gap, a gray detail on the right), so the list reads like a menu where nothing stands out. Good names inside do not fix the layout.
- Look for: a row of 3 or 4 cards that look exactly alike, each with an icon and a short claim, so the eye slides over them and no card stands out.
- Not a problem when: the cards show real, comparable items that people choose between in a grid (products, plans, books, people, events). A grid of book covers is fine. A vertical stack of feature or tool cards is not covered by this exception, even when each card has its own preview.
- Long lists are not an exception either: when 20 or more real items sit in identical boxes and people come to find one item (their name) or the leader, the wall of boxes makes it a hunt. Fix it by featuring the top items and making the name the strongest text in each box.
- A real sequence of steps is not an exception: three identical step cards with a number bubble each are still the template. Fix them by joining the steps into one line or path, with the product's own pictures as markers.
- Fix: make the most important item bigger, or turn the row into a short list, or show a real example in each card. Quote the card titles.
- Also covers: identical card rows

### LAYOUT-02 · Cards inside cards
- Type: measurable (a box with a border, shadow or background inside another one) + visual
- Severity: Medium
- Applies: depends on target
- Look for: a card that sits inside another card, sometimes three levels deep, each with its own border or shadow. The page looks heavy and the structure is hard to read.
- Not a problem when: the inner box is a real object inside another one (a quoted message inside a post, a form inside a dialog).
- Fix: remove the outer card and group the content with spacing or one thin divider.
- Also covers: cards inside cards

### LAYOUT-03 · Numbers on every section
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: big numbers ("01", "02", "03") on sections or features whose order does not matter.
- Not a problem when: the numbers mark real steps that people follow in that order.
- Fix: remove the numbers where order does not matter. Keep them only for real steps.
- Also covers: numbers on every section

### LAYOUT-04 · Cards cut off at the screen edge
- Type: visual + measurable (a row wider than the screen, with the last item partly outside)
- Severity: Medium
- Applies: depends on target
- Look for: a row of cards where the last card is cut by the edge of the screen on desktop, or on mobile with no other sign that the row can scroll.
- Not a problem when: it is a mobile row that people swipe, the cut card is a clear hint, and desktop shows arrows or fits the row.
- Fix: fit the row inside the page on desktop, or add visible controls (arrows) to scroll it. Say at which screen width it happens.
- Also covers: cards cut off at the screen edge

### LAYOUT-05 · Text hidden behind things
- Type: measurable (a text box covered by another element) + visual
- Severity: High (people cannot read it)
- Applies: always
- Look for: text covered by a sticky header, an image, a badge, a floating button or another card, at any screen width.
- Also look for: overlaps inside a product preview (a phone or desktop mockup): a chip or label sitting on top of a row or a bar, so the demo looks broken at its key moment.
- Not a problem when: the hidden text is a decoration that carries no information (a giant faded word in the background).
- Fix: move or resize the covering element. For headings hidden under a sticky header after a jump link, add top space for the header (scroll-margin-top). Say which element covers which text, and at which width.
- Also covers: text hidden behind things. For floating badges and bubbles, see AI-24.

### LAYOUT-06 · A lopsided screen
- Type: visual
- Severity: Medium
- Applies: depends on target
- Look for: a first screen with all the content pressed to one side and a large empty area on the other, or a decoration much heavier than the message, so the eye does not know where to start. In apps and dashboards: one column that stops halfway while the other keeps going, leaving a large empty block.
- Also look for: a large card or panel where most of the width is empty next to small text, so the biggest box on the page says the least.
- Also look for: a small decoration placed right against a line of text or the main button, so the hero looks crowded where the next step should be clear.
- Also look for: a dead strip of empty background between the last section and the footer, so the page trails off instead of ending.
- Not a problem when: the empty space is clearly designed to frame the message, with one strong focal point.
- Fix: balance the screen: put the product image or a real example in the empty area, or center the composition, or reduce the height of the first section. In apps: give the short column a useful block (a summary, upcoming items) or let the long column use the full width below it.
- Also covers: a lopsided first screen

### LAYOUT-07 · Text crammed against the edge of its box
- Type: measurable (space between the text and the edge of a filled or bordered box) + visual
- Severity: Medium
- Applies: depends on target
- Look for: text in a card, button, banner or table cell with less than about 12 px between the text and the visible edge of the box.
- Not a problem when: the box has no visible edge (no fill, no border, no shadow).
- Fix: add inner space: at least 16 px in cards and banners, at least 12 px left and right in buttons. Quote the current value.
- Also covers: text crammed against the edge

### LAYOUT-08 · Text touching the side of the screen
- Type: measurable (distance from text to the screen edge) + visual
- Severity: Medium
- Applies: always
- Look for: text that starts less than 16 px from the left or right edge of the screen, mostly on mobile.
- Not a problem when: the element is a full-width image or a colored band with its own inner margin.
- Fix: set a side margin of at least 16 to 20 px on mobile for all text. Quote the current value and the screen width.
- Also covers: text touching the side of the screen

### LAYOUT-09 · Text spilling out of its box
- Type: measurable (text wider or taller than its box, or overlapping a neighbour) + visual
- Severity: High (text is cut or overlaps other content)
- Applies: always
- Look for: words, links or labels that run outside their card, button or column, long words or links that do not wrap, or button labels that overflow on mobile.
- Not a problem when: never, on a live page.
- Fix: let the box grow with its text, allow long words and links to wrap (overflow-wrap: anywhere), or shorten the label. Say which element and at which width.
- Also covers: text spilling out of its box

### LAYOUT-12 · A section stuck on loading or left empty
- Type: visual
- Severity: High when it is the section where people take the main action. Medium otherwise.
- Applies: always on a live page
- Look for: a section that shows only "Loading…", a spinner, an empty box, or a faded panel with a "soon" tag, so the page looks unfinished where people expect something to do.
- Also look for: placeholder cards for things that don't exist yet ("Coming soon") shown at the same full size as the real ones, often with a dashed or faded border, so they look like empty boxes.
- Not a problem when: the empty state is designed: it says what will appear and gives one clear action.
- Fix: give the section a designed state: a short line on what will appear here, and one clear button. Change how the section looks, never hide it. If it is stuck on loading, say so: it is a bug to report, not a design choice.

### LAYOUT-13 · Cards stretched with a hole inside
- Type: visual
- Severity: Low
- Applies: always
- Look for: cards in a row forced to the same height, so a card with short content has a big empty gap between its text and its footer (a quote, then air, then the name).
- Not a problem when: the contents are about the same length, or the cards are clearly a grid of same-size tiles on purpose.
- Fix: let each card take the height of its own content, or put the footer (name, role) right under the text. Keep the cards side by side.

### LAYOUT-14 · A heading closer to the section above
- Type: measurable (space above a heading vs space below it)
- Severity: Medium
- Applies: always
- Look for: a section heading with less space above it than below it, so it seems to belong to the previous section instead of the content it introduces.
- Not a problem when: the space above the heading is clearly larger than the space below it.
- Fix: put at least twice as much space above each heading as below it. Keep the headings.

### LAYOUT-15 · Cards stuck to the edge of a sideways scroller
- Type: visual
- Severity: Low
- Applies: always
- Look for: a horizontal row of cards that scrolls sideways where the first or last card touches the screen edge or is cut with no margin, so it looks like a mistake rather than an invitation to scroll.
- Not a problem when: the row has the same side margin as the page and the cut card clearly signals more to scroll.
- Fix: give the scroller the page's side margin at the start and end. Keep the cards.

### LAYOUT-16 · A pop-up sits on the main content on arrival
- Type: visual
- Severity: Medium
- Applies: always
- Look for: a guide, welcome box, newsletter or tips pop-up that opens on arrival and covers the one thing people came for (the card, the tool, the product), so the first view is instructions instead of content. Judge the first view as a visitor meets it, before closing anything.
- Not a problem when: it asks for something the page cannot work without (age check, cookie choice), or it is a small note that leaves the main content visible.
- Fix: show the tips as a small first-visit note, or move them behind a "How it works" link, and let the main content be fully visible on the first screen.

### LAYOUT-17 · The whole page scrolls sideways
- Type: visual + measurable (page width larger than the screen width)
- Severity: Medium
- Applies: always
- Look for: a sideways scrollbar at the bottom of the page, or a page you can drag left and right, because one element is wider than the screen (a decoration, a slider, a full-width band with extra padding).
- Not a problem when: only one row of cards scrolls sideways on purpose, inside the page.
- Fix: find the element wider than the screen and stop it from overflowing; the page should never move sideways.

### LAYOUT-18 · The desktop page shrunk onto a phone
- Type: visual + measurable (no viewport setting; the page keeps its desktop width on a phone)
- Severity: High
- Applies: always
- Look for: on a phone, the whole desktop layout shown in miniature, with text too small to read until people pinch to zoom.
- Not a problem when: never, for a public page.
- Fix: add a mobile layout: the viewport setting, one column, and text at least 16px.

### LAYOUT-19 · Cards in a row that don't line up
- Type: visual
- Severity: Medium
- Applies: always
- Look for: product or content cards side by side where names, prices or buttons sit at different heights, because one card has a badge or a line the others don't. The row looks crooked.
- Not a problem when: the cards are a masonry grid on purpose.
- Fix: reserve the same space for optional parts (badges, discounts) on every card, so names, prices and buttons share one line.
