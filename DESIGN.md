# FitSpark design

FitSpark's line is "True specs. Nothing fake." The design has one job: let people check that claim. Compare tables, plain prices and other people's test videos come before decoration.

Values live in `site/tokens.css`. This file explains how to use them.

## Colour

- White paper (`#ffffff`), warm near-black ink (`#1b1a19`), light grey `#f5f5f5` behind products. Product pictures are shot on white, so the paper stays white.
- Orange `#d13c00` is the brand's `#fc4c01` made darker, so white text on it passes 4.5:1. Use it for the button that buys. Links in text are `#b83400`.
- The bright `#fc4c01` fills one section only, "What the Creator Pack adds", with ink text and a dark button on it.
- Each category has a photograph and one colour taken from it: action cameras blue `#123f66`, dash cameras yellow `#f2ae1c`, projectors red `#7d1d12`. They appear at the top of the category page and on its homepage tile, nowhere else.
- Near-black `#161514` is for the proof section, the footer and the top strip.
- No gradients, glows or glass, except the dark fade behind the hero words.

## Type

- Archivo for everything. Headings use its wide cut (`--wide`) at weight 650. Body text uses the normal width.
- Nothing a buyer needs is below 16px. The top strip and the cart count are 14px. On a product card the price (24px) is the largest text.
- Sentence case. No small capital labels above headings.

## Layout

- Container 1360px. Corners 10px. Text is left-aligned.
- The homepage hero is a widescreen scene from the Dolphin 2.0 campaign, full width, with the words on its empty side and a dark bar under it for the name, price, Buy now and the scene tabs. Three scenes, one claim each. On phones the words sit under the picture.
- The compare table is the signature. Every model answers the same questions. Phones show two models, each picked from a list.
- On phones, product pages keep price and Add to cart along the bottom edge, except while the page's own button is on screen.

## Pictures

- No words printed on feature pictures or category photographs, except labels that are part of a diagram, such as 130° and 120°. `CROP` and `ERASE` in `tools/content.py` say how each store picture is cleaned.
- Every product picture is 4:3. The two Dolphin 2.0 packs have different main photos: the Creator Pack shows its mic.

## Buying

- The return rule sits next to the Add to cart button, not only on the policy page.
- "Best for" lines come from the specs. Do not claim more than the spec table shows.
- Never show a struck-through price or a rating that the store does not list.

## Motion

Only these, and only when the reader has not asked for reduced motion:

| What | How |
|---|---|
| Main heading | Lines rise once, 0.5s |
| Hero scenes | The next scene opens through a circle from the lens or lamp in it, 1.1s. Plays one round on its own, 6s a scene, with a pause button; a pick ends it. Still with reduced motion |
| Cards below the first screen | Fade in once, 0.4s |
| Add to cart | The photo flies to the cart, if the cart is on screen |
| Tabs, cart rows | The underline slides; rows close the gap |
| Menu bar | Hides on scroll down, on wide screens |

Do not add a preloader, page curtain, pinned cards, sideways scrolling, moving text strip, tilt or cursor effects. Everything must work when a script fails to load.
