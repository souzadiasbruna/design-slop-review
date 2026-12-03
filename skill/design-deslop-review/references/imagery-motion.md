# Imagery and motion

Photos, illustrations, decorations and animation. Load this file when the page has images, decorations or anything that moves.

Rules use the same fields as `ai-tells.md`. Related rules in `ai-tells.md`: 3D blobs (AI-12), stock portraits (AI-20), a different picture style in every section (AI-38), warm yellow cast (AI-40), watercolor (AI-41), unreadable words in images (AI-43), clipart (AI-44), image tool marks (AI-46).

Screenshots do not show motion. For motion rules, use what the script reads in the page (animations, transitions, elements that move on their own) and say so in the finding.

---

## Imagery

### IMG-01 · Fake doodles and grain
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: hand-drawn-looking squiggles, stars, arrows or a film-grain texture added over a clean digital design, with nothing else hand-made on the page.
- Not a problem when: the brand is hand-made or crafty and the drawings were made for it.
- Fix: remove the doodles and the grain. Keep the page clean, or commit to one real hand-made style.
- Also covers: fake doodles and grain

### IMG-02 · Photos in shaped frames
- Type: visual + measurable (photos clipped into circles, arches or other shapes)
- Severity: Low
- Applies: depends on target
- Look for: photos cut into arches, circles, pills or other shapes as decoration (not profile pictures).
- Not a problem when: it is a small profile picture, or one shape used the same way as part of the brand.
- Fix: show photos as plain rectangles with the same small corner radius as the cards.
- Also covers: photo shape frames

### IMG-03 · Blob-shaped photos
- Type: visual + measurable (photos clipped by an irregular shape)
- Severity: Low
- Applies: depends on target
- Look for: photos cut into soft, wavy blob shapes.
- Not a problem when: never as a default. Only when the blob is a documented brand shape.
- Fix: use plain rectangles.
- Also covers: blob-shaped photos

### IMG-04 · A photo buried under a dark layer
- Type: measurable (a dark semi-transparent layer of about 50% or more over a photo) + visual
- Severity: Medium
- Applies: depends on target
- Look for: a background photo covered by a heavy dark layer so the photo can hardly be seen, used only to make white text readable.
- Also look for: a flat gray or dark wash over the whole photo that drains its colors (sky and landscape look gray and muddy), when only the area behind the text needs help.
- Not a problem when: the photo keeps its colors and the layer is light, or the dark part covers only the area behind the text. "Still visible" is not enough: check that the colors survive.
- Fix: place the text next to the photo instead of on it, or darken only the part behind the text.
- Also covers: a photo buried under a dark layer

### IMG-05 · Stripes for no reason
- Type: visual + measurable (repeating stripe or line patterns in backgrounds)
- Severity: Low
- Applies: depends on target
- Look for: diagonal stripes, grid lines or dot patterns used as background decoration.
- Not a problem when: the pattern comes from the brand or the subject (for example a grid for an architecture or engineering product).
- Fix: remove the pattern and use a plain background.
- Also covers: stripes for no reason

### IMG-06 · Illustrations made of basic shapes
- Type: visual
- Severity: Low
- Applies: depends on target
- Look for: illustrations built from simple circles, squares and lines that do not show anything specific about the product.
- Not a problem when: the illustration explains something real (a process, a diagram) in a style made for the brand, or carries the product's idea with some character (a sapling growing into a tree for a budget that grows), even if it is simple and soft.
- Fix: show the real product or a real photo, or remove the illustration.
- Also covers: illustrations made of basic shapes

### IMG-07 · Borrowed stock photo
- Type: visual + judgment
- Severity: Medium (it hurts trust)
- Applies: depends on target
- Look for: a well-known stock photo that appears on many other sites (for example a team high-fiving at a desk), standing in for the real team, customers or product.
- Evidence note: describe what you see ("a generic stock-style photo of a team at a desk"). Never claim where the photo comes from unless the page says it.
- Not a problem when: the photo shows something generic on purpose (a city, a landscape) and is not presented as the real team or customers. Never flag a landscape only because it looks like a common stock shot or shows another place than the examples.
- Fix: use real photos, or photos with an open licence that fit the subject, and credit them.
- Resource: Wikimedia Commons
- Also covers: borrowed stock photo

## Motion

### MOTION-01 · Scattered animation
- Type: measurable (number of elements that animate when they appear or on scroll)
- Severity: Medium
- Applies: depends on target
- Look for: most sections, cards and headings fading or sliding in as the page scrolls, so the page feels busy and slow.
- Not a problem when: one or two animations explain something (a step that changes, a number that updates).
- Fix: remove scroll animations from text and cards. Keep at most one animation that explains something.
- Also covers: scattered animation

### MOTION-02 · Bouncy animation
- Type: measurable (animations with overshoot or spring timing, repeated)
- Severity: Low
- Applies: depends on target
- Look for: buttons, cards or icons that bounce, wobble or scale up and down, on load or on hover, across the page.
- Not a problem when: the product is playful (a game, a kids' product) and the bounce is used for one feedback moment.
- Fix: use short, simple transitions (about 150 to 250 ms, no bounce), or none.
- Also covers: bouncy animation

### MOTION-03 · Pulsing dot
- Type: measurable (an element that animates forever, such as a dot that grows and fades) + visual
- Severity: Low
- Applies: depends on target
- Look for: a small pulsing dot next to "Live", "Online" or a badge, which never stops and does not reflect a real live state.
- Not a problem when: it shows a real live state that can change (a live stream, an active call).
- Fix: remove the pulse, or tie it to real data.
- Also covers: pulsing dot

### MOTION-04 · Blinking cursor with nothing to type
- Type: measurable (blinking caret animation outside a text field) + visual
- Severity: Low
- Applies: depends on target
- Look for: a blinking text cursor after a headline or inside a fake terminal, where nothing is typed.
- Not a problem when: it is a real text field that has focus.
- Fix: remove the cursor.
- Also covers: blinking cursor with nothing to type

### MOTION-05 · Text that scrolls by itself
- Type: measurable (text that moves continuously, such as a ticker or marquee)
- Severity: Medium. Raise to High if it moves for more than 5 seconds with no way to pause it (see A11Y-06).
- Applies: depends on target
- Look for: rows of words, logos or claims that slide across the screen without stopping.
- Not a problem when: it is short, slow, can be paused, and shows something real (for example real partner names).
- Fix: show the items as a still row or list.
- Also covers: text that scrolls by itself

### IMG-08 · Small text on a busy part of a photo
- Type: measurable (contrast against the lightest and busiest parts behind the text) + visual
- Severity: Low. Medium when the text carries information people need to decide (a price, a promise, an error).
- Applies: depends on target
- Look for: a short line of small text placed straight on a detailed or uneven part of a photo (wood, leaves, a crowd), with no plain area behind it, so it almost disappears. Measure against the lighter parts: the ratio often drops under the minimum in places.
- Not a problem when: the text sits on a plain, even part of the photo or on its own solid strip.
- Fix: make the text larger and bolder, and give it a calm background: a darker strip, a soft shadow, or a place on the photo with less detail. Keep the words.

### MOTION-06 · A headline word that keeps changing
- Type: visual
- Severity: Low
- Applies: always
- Look for: one line of the main headline that types itself or flips through a list of words (categories, audiences, features) on a loop, so the headline never stays still long enough to read.
- Not a problem when: the change happens once and stops, or the words are the product's whole point (a translator showing languages).
- Fix: pick the one line that matters most and keep it still. Show the list as links or chips below.
