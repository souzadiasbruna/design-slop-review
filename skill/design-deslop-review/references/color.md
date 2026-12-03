# Color

Palettes, backgrounds, glows and light or dark mode. Load this file for every page.

Rules use the same fields as `ai-tells.md`. Related rules in `ai-tells.md`: purple-to-blue gradient (AI-01), gradient text (AI-11), gradient buttons (AI-19), a different color for everything (AI-30), text too faint to read (AI-10).

---

### COLOR-01 · The default AI palette
- Type: measurable (accent colors compared with common framework default colors) + visual
- Severity: Medium
- Applies: depends on target
- Measure: the main accent colors in hex, and whether they match default framework palettes unchanged (for example Tailwind indigo-500 #6366F1, violet-500 #8B5CF6, purple-500 #A855F7, blue-500 #3B82F6).
- Look for: a white or near-black page with one saturated indigo, violet or purple accent taken straight from a default palette, or neon accents on black, with no link to the product's subject.
- Not a problem when: these are the documented brand colors, or the palette is clearly chosen: muted or unusual mixes (for example plum, cream and lavender) that set a mood linked to the product. Purple alone is not a default. Flag it only when the hex codes match a framework default, or when it is the bright indigo or violet accent of generic SaaS pages.
- Fix: build the palette from the product's subject (a photo, a material, the product itself) and adjust the default hues. Quote the current hex codes.
- Resource: Figma palette generator
- Also covers: the AI color palette

### COLOR-02 · Cream background by default
- Type: measurable (background color) + visual
- Severity: Low
- Applies: depends on target
- Look for: an off-white, cream or beige background used as a safe "tasteful" choice, with nothing else on the page that relates to it.
- Not a problem when: a warm paper tone fits the subject (books, paper, food, craft) and the rest of the palette works with it. Also when the paper is part of a concept the page commits to (graph paper with collage and tape, a notebook, a pinboard): then it belongs in "Keep these", not in a nitpick.
- Fix: choose the background from the brand: pure white with warm accents, or a tone taken from the product's own colors.
- Also covers: cream by default

### COLOR-03 · Dark or light mode with no reason
- Type: judgment
- Severity: Medium
- Applies: depends on target
- Look for: a dark page for a product people use in daylight and mostly read, or a marketing page in one mode while the product itself uses the other.
- Not a problem when: the product is used at night, shows photos, video or code, the brand is dark, or people can switch modes.
- Fix: use the mode the product itself uses, or offer a switch.
- Also covers: unmotivated light or dark mode

### COLOR-04 · Glowing shadows
- Type: measurable (colored box-shadow with a large blur, often with no offset)
- Severity: Medium on buttons, when bright, or when its color belongs to no other part of the page (a purple haze on a black-and-yellow page). Low when it is a dim halo around containers on a dark page.
- Applies: depends on target
- Look for: buttons or cards with a colored glow around them (for example a pink shadow blurred 30 px or more), often on several elements.
- Not a problem when: one glow marks a focus or active state, or the brand is neon-themed and uses glow once.
- Fix: remove the glow. Use a solid fill, or a small neutral shadow. Quote the current shadow value.
- Also covers: glowing shadows

### COLOR-05 · Colored haze on a dark page
- Type: measurable (large blurred radial gradients or blurred shapes in backgrounds) + visual
- Severity: Medium
- Applies: depends on target
- Look for: big soft clouds of color (pink, purple, blue) floating in the background of dark sections.
- Not a problem when: the background is a real photo or art made for the brand.
- Fix: use a flat background and let the content carry the color.
- Also covers: colored haze on a dark page

### COLOR-06 · Glow behind the hero
- Type: measurable (radial gradient or blur behind the main image or headline) + visual
- Severity: Medium
- Applies: depends on target
- Look for: a halo of light or color behind the hero image, product screenshot or headline.
- Not a problem when: the light is part of a real photo.
- Fix: remove the halo. If the image needs to stand out, give it a plain background or a thin border.
- Also covers: glow behind the hero

### COLOR-07 · Gray text on colored backgrounds
- Type: measurable (neutral gray text on a tinted or colored background) + visual
- Severity: Low (when the contrast passes; when it fails, report AI-10 instead)
- Applies: depends on target
- Look for: neutral gray text on a colored or tinted background. Even when readable, it looks dull and dirty.
- Not a problem when: the background is white or a neutral gray.
- Fix: use a darker shade of the background's own color for the text, instead of gray.
- Also covers: gray on color

### COLOR-08 · One color that belongs nowhere
- Type: measurable (colors used on the page) + visual
- Severity: Low. Raise to Medium when it is the main action.
- Applies: depends on target
- Look for: one color used once that appears nowhere else in the palette (for example a teal button on a plum, lavender and cream screen), so it reads like a second brand.
- Not a problem when: the color has a clear meaning used the same way everywhere (for example red for errors). Also when it is the main action and the only saturated color on the screen, so it guides the eye to the next step. Still check its text contrast (AI-10).
- Fix: recolor the element with a color from the palette (often the darkest one), and keep its icon or text easy to see. Quote both colors.

### COLOR-09 · Two accent colors fighting
- Type: visual + measurable (strong colors used for headings, buttons and large areas)
- Severity: Medium
- Applies: depends on target
- Look for: two strong accent colors from different families on one screen (for example a green headline word and a purple banner), each big enough to pull the eye, with no clear brand color.
- Also look for: a loud promo bar in a color the rest of the page never uses (a saturated blue strip on a black and white site).
- Not a problem when: one color is clearly the brand on headings and buttons, and the other appears only in small, real content (a photo, a logo, a user's own content in a preview) without competing in size.
- Fix: pick one accent for headings and buttons. Let the other color appear only where it belongs, and smaller. Quote both colors.
