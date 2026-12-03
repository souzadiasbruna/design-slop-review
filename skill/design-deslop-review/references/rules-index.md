# Rules index

One line per rule: ID, title, default severity, what to look for. Read this first.
For each rule you plan to report or skip, open the full rule with: grep -A12 '### RULE-ID ' references/*.md

## ai-tells.md
- AI-01 · Purple-to-blue gradient on a light background [Medium] a linear or radial gradient that goes from purple to blue (or violet to indigo) on a white or very light page, used on the hero, buttons or headings.
- AI-02 · The same default font everywhere [Medium] one very common default sans-serif font (for example Inter or Poppins, or the device's own system font such as Segoe UI, San Francisco or Roboto) used for…
- AI-03 · The standard template page [Medium] the page follows the same order as countless templates: big hero, a row of 3 feature cards, a call to action, a footer, with nothing specific to this…
- AI-04 · Emoji used as icons [Medium] emoji (🚀 ✨ 💡 ⚡) placed where icons should be: before feature titles, in buttons, in navigation, as list bullets.
- AI-05 · The same large rounding on everything [Low] most cards, buttons, inputs and images share the same large corner radius (16 px or more), or every button is a full pill (radius at least half its height).
- AI-06 · Frosted-glass blur with no purpose [Low] semi-transparent panels with a blur behind them, used on cards or sections that sit on a plain or static background.
- AI-07 · Vague hype copy [High] phrases that could describe any product: "unlock your potential", "revolutionize the way you work", "seamless experience", "next-generation platform",…
- AI-08 · Everything centered [Medium] most sections centered, including paragraphs longer than 2 lines, lists and feature text.
- AI-09 · Numbers and quotes with no source [High] round numbers with no source ("10,000+ users", "99% satisfaction", "4.9 stars"), testimonials with only a first name, a stock-looking face, no role or…
- AI-10 · Text too faint to read [High] a contrast ratio below 4.5:1 for normal text, or below 3:1 for large text (24 px and up, or about 19 px and up in bold). Light gray on white and gray on…
- AI-11 · Gradient text in headings [Medium] headings or key words filled with a color gradient, often on more than one heading.
- AI-12 · Generic 3D shapes and blobs [Medium] glossy 3D spheres, abstract blobs or floating shapes that show nothing about the product, usually in the hero.
- AI-13 · The same spacing everywhere [Low] the same gap between items that belong together and items that do not, or every section with the same padding, so the eye can't see which things are related.
- AI-14 · Default component library look, unchanged [Medium] buttons, cards, inputs and menus that keep the starter theme of a popular component library (for example shadcn/ui): neutral grays, the same thin border and…
- AI-15 · Default icon set, unchanged [Low] all icons from one default library at the default size and line width, with no link to the weight of the text around them (thin icons next to bold…
- AI-16 · Two equal buttons side by side [High] two buttons next to each other, both filled, same size and same weight, so neither one is the main action.
- AI-17 · Bento grid right after the hero [Low] a grid of tiles in mixed sizes, each with an icon and a short phrase, placed right below the hero, where the tiles repeat claims instead of showing something.
- AI-18 · Weightless headlines [Medium] large headings in a thin or regular weight (300–400) that look faint, or headings with the same weight as the body text.
- AI-19 · Gradient buttons [Low] buttons filled with a color gradient, often on every button.
- AI-20 · Too-perfect stock portraits [Medium] smiling people with flawless skin, even studio light and blank backgrounds, all photos lit the same way, with no link to real customers or the real team.
- AI-21 · Crossed-out price with a "Save 50%" badge [Medium] a higher price struck through next to a lower one, a "Save X%" badge, often with a countdown, and no date or reason for the sale.
- AI-22 · All-caps claims strung together with symbols [Low] a row of short claims in capitals separated by ✦, •, ★ or similar marks, often scrolling by on its own ("FAST ✦ SECURE ✦ SIMPLE").
- AI-23 · "Most popular" badge on the middle plan [Low] the middle pricing plan marked "Most popular" or "Best value" with no data behind it, often on a new product.
- AI-24 · Clutter pinned to the screen [Medium] several elements that stay fixed on screen while scrolling: chat bubble, promo bar, cookie banner, floating buttons, "back to top", builder badges ("Edit…
- AI-25 · Placeholder text instead of labels [High] form fields that show their name only as gray text inside the field, which disappears when typing.
- AI-26 · The same button several times on one screen [Low] the same call to action 3 or more times in one screen (menu, hero, card), so the page feels pushy and no position stands out.
- AI-27 · Client logos that can't be confirmed [High] a "Trusted by" row with generic logos (simple shapes with made-up names), gray logos with no link, or very well-known company logos on a new product with no…
- AI-28 · Card text cut off with "…" [Medium] titles or descriptions in cards cut off in the middle of a sentence, so key information is hidden.
- AI-29 · Leftover template text [High] "Lorem ipsum", "Your Company", "John Doe", "Feature one", example.com links, an old default copyright year, buttons or links that go nowhere ("#").
- AI-30 · A different color for everything [Medium] each card, icon box or section in its own color, with no meaning behind the colors.
- AI-31 · Badges that are always on [Low] "New", "Beta", "Hot" or "Live" badges and notification dots on many items, which never change.
- AI-32 · Icons that don't line up with their text [Low] icons that sit higher or lower than the text next to them, or icons of different sizes in the same list or menu.
- AI-33 · Code as decoration [Low] code-style labels or fake code on a page that is not for developers: "// features", "<about>", "$ get-started", blinking terminal boxes.
- AI-34 · Two-tone headline [Low] headlines where part of the words are in an accent color, repeated on several headings, or with the color change in the middle of a phrase.
- AI-35 · A sentence under every heading [Low] every section heading followed by one smaller gray sentence that repeats the heading in other words, or that does not match it.
- AI-36 · Every section built the same way [Medium] section after section with the same pattern (small label, heading, sentence, grid of cards), whatever the content is.
- AI-37 · Little arrows on everything [Low] an arrow (→, ›, ↗) after most links and buttons, "Learn more →" repeated many times.
- AI-38 · A different picture style in every section [Medium] a photo in the hero, 3D icons in the features, flat illustrations in the steps, line drawings somewhere else.
- AI-39 · Highlighter scribble under one word [Low] a hand-drawn underline, circle or highlighter mark behind one word of a headline, repeated in several headings.
- AI-40 · Warm yellow cast and sunset light in photos [Low] photos with a yellow, orange or sepia tint and low golden light, with every image in the same warm tone, unrelated to the brand colors.
- AI-41 · Watercolor decorations [Low] soft watercolor splashes, washes or flowers used as backgrounds or dividers, with no link to the product.
- AI-42 · Slanted handwritten fonts [Low] a cursive or handwriting font for headings or accent words, often slanted, on a product with no personal or handmade angle.
- AI-43 · Unreadable words inside images [Medium] images with text inside them (signs, screens, labels, book covers) that is misspelled, mixed up or impossible to read.
- AI-44 · Clipart [Medium] generic flat cartoons of people, objects or scenes used as illustrations, in a style found on countless sites.
- AI-45 · Too many words [Medium] a hero subtitle longer than about 30 words, paragraphs that repeat the same idea, button labels longer than about 4 words, cards with full paragraphs.
- AI-46 · An image tool's mark left on an image [Medium] a small logo or sparkle mark from an image tool in a corner of an image.
- AI-47 · The default "editorial" look [Medium] several of these together: a cream or off-white "paper" background, thin black rule lines under the menu and headings, a heavy tight-set headline, small…
- AI-48 · Long dashes everywhere [Low] the long dash (—) used again and again to join phrases in headings, taglines, buttons and cards. It is one of the most common writing habits of AI text.
- AI-49 · Stock AI phrases [Low] words and turns of phrase that AI tools reach for on every page: "theater" for things that only look useful ("productivity theater"), "seamless", "unlock",…
- AI-50 · The calm cream-and-sage kit [High] several of these together: a cream or beige page, sage or forest green accents, a serif headline over a plain sans, rounded white cards with soft borders,…
- AI-51 · The cozy cream-and-terracotta kit [Medium] several of these together: a warm cream page, a serif title (often Fraunces), a terracotta, clay or burnt-orange accent, everything rounded into pills, and…
- AI-52 · The closing banner [Low] a large rounded box with a dark gradient right before the footer, holding a centered two- or three-line slogan and two buttons side by side (one filled, one…
- AI-53 · Logos that don't agree [Low] a list or grid of company logos shown in mixed ways: some in boxes, some floating, some as a single letter in a circle, in full color next to gray, at…

## accessibility.md
- A11Y-01 · Headings out of order [Medium] heading levels that skip (for example H1 then H3), more than one H1, or no H1. Screen reader users move through a page by its headings.
- A11Y-02 · Tiny text [High] paragraphs or important information set in very small text.
- A11Y-03 · Tiny buttons and labels [High] buttons, links or menu labels with text under 11 px, or tap areas smaller than 24 × 24 px (the WCAG 2.2 minimum).
- A11Y-04 · Images with no text alternative [Medium] images that carry information (product screens, book covers, people, charts) with no alt text, or alt text like "image" or "IMG_2034.jpg".
- A11Y-05 · No visible focus [Medium] links, buttons or fields that show no visible change when reached with the Tab key (the outline was removed and nothing replaces it).
- A11Y-06 · Movement that can't be stopped [Medium] carousels, tickers or animations that move for more than 5 seconds with no pause button, or a page that keeps its animations when the visitor's device asks…
- A11Y-07 · Interface parts too faint to see [Medium] icons, input borders, toggles or progress bars that people need to see, with a contrast under 3:1 against the background (the WCAG 2.2 minimum for interface…

## typography.md
- TYPO-01 · Headings barely bigger than the text [Medium] section headings less than about 1.25 times the body size, with the same or almost the same weight, so the eye can't find where sections start.
- TYPO-02 · Italic serif headline [Low] a very large serif headline in italics, used as the main visual on the first screen, with no other link to the brand.
- TYPO-03 · Letters squashed together [Medium] headings with tight negative letter spacing (tighter than about -0.03 em), where letters touch or merge (for example "rn" reads like "m").
- TYPO-04 · Tiny label above the heading [Medium] a small uppercase word or a small pill ("HOW IT WORKS", "Features", "New") above a heading that already says the same thing.
- TYPO-05 · Decorative monospace [Low] a typewriter or code font used for labels, tags, numbers or captions on a page that is not about code.
- TYPO-06 · Lines too long to read [Medium] body text with more than about 80 characters per line. The eye loses the next line.
- TYPO-07 · Lines packed too close [Medium] body text with a line height under 1.3, or multi-line headings under 1.0 where the lines almost touch.
- TYPO-08 · Headings floating between sections [Low] a heading with as much space below it as above it, so it does not look attached to the content it introduces.
- TYPO-09 · Justified text full of gaps [Medium] justified text (both edges straight) in columns of fewer than about 50 characters, with big uneven gaps between words.
- TYPO-10 · Headline broken in the wrong place [High] a heading whose line break splits a phrase that belongs together, a name, or a highlighted part, or leaves one short word alone on the last line (for…
- TYPO-11 · One word alone on the last line [Low] a short paragraph or card text whose last line holds a single short word, mostly in short texts where it is very visible.
- TYPO-12 · Lopsided headline [Low] a two- or three-line heading where one line is much longer than the others, so the heading looks lopsided.
- TYPO-13 · Headings in different fonts [Medium] section headings that switch fonts from one section to the next with no clear role for each.
- TYPO-14 · Paragraphs in capitals [Medium] sentences or paragraphs set in capitals. They are slow to read and feel like shouting.
- TYPO-15 · Letters spaced too far apart [Low] lowercase words or body text with wide letter spacing (more than about 0.05 em), so words fall apart.
- TYPO-16 · The same words over and over [Low] the same words three or more times inside one card or short section (for example the product name in the title, the text and the button).
- TYPO-17 · Script or thin text too light to read [Medium] handwriting, script or very thin text in a light or muted color, often small, so it looks faint even when the contrast ratio passes. Thin strokes make the…
- TYPO-18 · Body text in capitals [Medium] whole sentences, descriptions or paragraphs set in capital letters. Capitals are slower to read and feel like shouting.
- TYPO-19 · One font doing every job [Low] the same font, at nearly the same weight, for the headline, the body, the buttons and the labels, so nothing on the page has a voice and the eye has no anchors.
- TYPO-20 · A headline barely bigger than its paragraph [Medium] a main headline less than about 1.6 times the size of the paragraph under it, so nothing grabs the eye first and people must read to know what the page is for.
- TYPO-22 · Descriptions shrunk under big headings [Low] a list of items where each bold heading is large and the description under it is small and light, so the descriptions look like an afterthought and are easy…

## layout.md
- LAYOUT-01 · Identical card rows [Medium] a row of 3 or 4 cards that look exactly alike, each with an icon and a short claim, so the eye slides over them and no card stands out.
- LAYOUT-02 · Cards inside cards [Medium] a card that sits inside another card, sometimes three levels deep, each with its own border or shadow. The page looks heavy and the structure is hard to read.
- LAYOUT-03 · Numbers on every section [Low] big numbers ("01", "02", "03") on sections or features whose order does not matter.
- LAYOUT-04 · Cards cut off at the screen edge [Medium] a row of cards where the last card is cut by the edge of the screen on desktop, or on mobile with no other sign that the row can scroll.
- LAYOUT-05 · Text hidden behind things [High] text covered by a sticky header, an image, a badge, a floating button or another card, at any screen width.
- LAYOUT-06 · A lopsided screen [Medium] a first screen with all the content pressed to one side and a large empty area on the other, or a decoration much heavier than the message, so the eye does…
- LAYOUT-07 · Text crammed against the edge of its box [Medium] text in a card, button, banner or table cell with less than about 12 px between the text and the visible edge of the box.
- LAYOUT-08 · Text touching the side of the screen [Medium] text that starts less than 16 px from the left or right edge of the screen, mostly on mobile.
- LAYOUT-09 · Text spilling out of its box [High] words, links or labels that run outside their card, button or column, long words or links that do not wrap, or button labels that overflow on mobile.
- LAYOUT-12 · A section stuck on loading or left empty [High] a section that shows only "Loading…", a spinner, an empty box, or a faded panel with a "soon" tag, so the page looks unfinished where people expect…
- LAYOUT-13 · Cards stretched with a hole inside [Low] cards in a row forced to the same height, so a card with short content has a big empty gap between its text and its footer (a quote, then air, then the name).
- LAYOUT-14 · A heading closer to the section above [Medium] a section heading with less space above it than below it, so it seems to belong to the previous section instead of the content it introduces.
- LAYOUT-15 · Cards stuck to the edge of a sideways scroller [Low] a horizontal row of cards that scrolls sideways where the first or last card touches the screen edge or is cut with no margin, so it looks like a mistake…
- LAYOUT-16 · A pop-up sits on the main content on arrival [Medium] a guide, welcome box, newsletter or tips pop-up that opens on arrival and covers the one thing people came for (the card, the tool, the product), so the…
- LAYOUT-17 · The whole page scrolls sideways [Medium] a sideways scrollbar at the bottom of the page, or a page you can drag left and right, because one element is wider than the screen (a decoration, a slider,…
- LAYOUT-18 · The desktop page shrunk onto a phone [High] on a phone, the whole desktop layout shown in miniature, with text too small to read until people pinch to zoom.
- LAYOUT-19 · Cards in a row that don't line up [Medium] product or content cards side by side where names, prices or buttons sit at different heights, because one card has a badge or a line the others don't. The…

## color.md
- COLOR-01 · The default AI palette [Medium] a white or near-black page with one saturated indigo, violet or purple accent taken straight from a default palette, or neon accents on black, with no link…
- COLOR-02 · Cream background by default [Low] an off-white, cream or beige background used as a safe "tasteful" choice, with nothing else on the page that relates to it.
- COLOR-03 · Dark or light mode with no reason [Medium] a dark page for a product people use in daylight and mostly read, or a marketing page in one mode while the product itself uses the other.
- COLOR-04 · Glowing shadows [Medium] buttons or cards with a colored glow around them (for example a pink shadow blurred 30 px or more), often on several elements.
- COLOR-05 · Colored haze on a dark page [Medium] big soft clouds of color (pink, purple, blue) floating in the background of dark sections.
- COLOR-06 · Glow behind the hero [Medium] a halo of light or color behind the hero image, product screenshot or headline.
- COLOR-07 · Gray text on colored backgrounds [Low] neutral gray text on a colored or tinted background. Even when readable, it looks dull and dirty.
- COLOR-08 · One color that belongs nowhere [Low] one color used once that appears nowhere else in the palette (for example a teal button on a plum, lavender and cream screen), so it reads like a second brand.
- COLOR-09 · Two accent colors fighting [Medium] two strong accent colors from different families on one screen (for example a green headline word and a purple banner), each big enough to pull the eye,…

## components.md
- COMP-01 · An icon in a box above every heading [Medium] each card or section starting with the same kind of colored tile with an icon inside, above its title.
- COMP-02 · Mixed icon styles [Medium] outline and filled icons mixed, different line widths, icons from different sets, or icons mixed with emoji.
- COMP-03 · Colored stripe down one side [Low] cards or quotes with a 3 to 6 px colored stripe on one side, used as decoration on many items.
- COMP-04 · Thick border on a rounded card [Low] cards with a thick outline and big round corners, which look like toy buttons.
- COMP-05 · Hairline border with a big soft shadow [Low] cards that use a thin border and a large soft shadow at the same time: two ways to separate one box.
- COMP-06 · Chunky offset shadow [Low] hard black shadows shifted to the side under cards and buttons (for example 4 px 4 px 0 black).
- COMP-07 · Corners and shadows that don't agree [Medium] many different corner sizes with no system (for example 4, 10, 16 and 24 px), a box inside another with the same corner size (which looks wrong), or shadows…
- COMP-08 · Decorative number in the hero [Medium] a big score, percentage or rating in a card on the first screen ("98% match", "4.9 ★", "86/100") that is not real data and not labeled as an example.
- COMP-09 · Filler charts [Medium] charts or graphs with no labels, no axes and no source, used as decoration (rising lines, bars, rings).
- COMP-10 · A control floating over a mockup [Low] a round button (pause, play, chat, help) placed on the edge or corner of a product mockup or image, overlapping it, so it looks like a stray control rather…
- COMP-11 · The same control repeated [Low] the same choice offered in several places on one page with different controls (for example a row of language chips, a dropdown and a footer select that all…
- COMP-12 · A main button that looks shy [Medium] the page's main action in a small button with a pale or soft fill and a plain label, so it looks weaker than the headline, the images or other colored areas…
- COMP-13 · A top bar of mismatched pieces [Low] one strip at the top holding several kinds of controls in different shapes and weights (for example language pills, an outlined button, a plain text link…
- COMP-14 · Many equal buttons, no front door [Medium] three or more solid buttons in the same color and size, each for a different action (rate, make, take a survey), so nothing says which one matters most, and…
- COMP-15 · A dashed box that looks unfinished [Low] a real control or message (a setting, a filter, a prompt like "Add kids' ages") drawn as a dashed outline or dashed pill. Dashed borders read as an empty…
- COMP-16 · A stock pop-up as the front door [Medium] the first thing visitors see is a plain white dialog (a language picker, a sign-up box, a welcome step) with a stock headline, a generic icon and a grid of…
- COMP-17 · The chosen option barely stands out [Low] in a set of choices (languages, plans, tabs, answers), the selected one differs only by a faint outline, a slightly darker gray or a small tick, so people…
- COMP-18 · Ads dressed as the real button [High] ads with their own "Download", "Start" or "Continue" buttons placed around the real one, often bigger and darker, so people can't tell which button gets…
- COMP-19 · A link on a highlighter strip [Low] a bright colored strip (mint, yellow) across the content with a default blue underlined link inside, used as a promo or headline. It looks like a sticky…
- COMP-20 · A long list with no way to search or filter [High] a page that promises many items (jobs, products, tools, articles) but shows one long list with no search box, no filters and no page numbers, so people can…
- COMP-21 · One card dressed differently [Low] in a grid of cards, one card with a border, a different corner or a different fill while the others share one style, with no reason (it is not selected or…
- COMP-22 · A little ornament under every heading [Low] the same small decoration (a short gold line, a dot, a tiny flourish) under every section heading, so each section opens with the same stamp.
- COMP-23 · "Someone just booked" pop-ups [Medium] small toasts that slide in with "Sarah booked… 3 hours ago" or "12 people are viewing this", often about a different product, covering part of the page.

## imagery-motion.md
- IMG-01 · Fake doodles and grain [Low] hand-drawn-looking squiggles, stars, arrows or a film-grain texture added over a clean digital design, with nothing else hand-made on the page.
- IMG-02 · Photos in shaped frames [Low] photos cut into arches, circles, pills or other shapes as decoration (not profile pictures).
- IMG-03 · Blob-shaped photos [Low] photos cut into soft, wavy blob shapes.
- IMG-04 · A photo buried under a dark layer [Medium] a background photo covered by a heavy dark layer so the photo can hardly be seen, used only to make white text readable.
- IMG-05 · Stripes for no reason [Low] diagonal stripes, grid lines or dot patterns used as background decoration.
- IMG-06 · Illustrations made of basic shapes [Low] illustrations built from simple circles, squares and lines that do not show anything specific about the product.
- IMG-07 · Borrowed stock photo [Medium] a well-known stock photo that appears on many other sites (for example a team high-fiving at a desk), standing in for the real team, customers or product.
- MOTION-01 · Scattered animation [Medium] most sections, cards and headings fading or sliding in as the page scrolls, so the page feels busy and slow.
- MOTION-02 · Bouncy animation [Low] buttons, cards or icons that bounce, wobble or scale up and down, on load or on hover, across the page.
- MOTION-03 · Pulsing dot [Low] a small pulsing dot next to "Live", "Online" or a badge, which never stops and does not reflect a real live state.
- MOTION-04 · Blinking cursor with nothing to type [Low] a blinking text cursor after a headline or inside a fake terminal, where nothing is typed.
- MOTION-05 · Text that scrolls by itself [Medium] rows of words, logos or claims that slide across the screen without stopping.
- IMG-08 · Small text on a busy part of a photo [Low] a short line of small text placed straight on a detailed or uneven part of a photo (wood, leaves, a crowd), with no plain area behind it, so it almost…
- MOTION-06 · A headline word that keeps changing [Low] one line of the main headline that types itself or flips through a list of words (categories, audiences, features) on a loop, so the headline never stays…
