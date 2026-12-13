---
name: DJI (from getdesign.md, slug "dji")
source: https://getdesign.md/dji/design-md
note: Trimmed copy of the catalog DESIGN.md. Tokens are applied in site/tokens.css.
colors:
  primary: "#d93f00"        # every action, always a pill (FitSpark orange, deepened for white text)
  spark: "#fc4c01"          # brand orange, glow and decoration only
  amber: "#ffb000"          # glow partner
  store-blue: "#0060ef"
  store-blue-tint: "#deeafd"
  on-primary: "#ffffff"
  link: "#d93f00"
  tier-orange: "#be4e04"    # small rank labels only, never a fill
  canvas: "#ffffff"
  canvas-soft: "#f7f9fa"    # feature-link band, panels
  fog: "#f5f5f5"            # product tile backdrop
  announce: "#fafafa"
  media-black: "#000000"    # store feature media tiles
  footer: "#272727"
  footer-link: "#b3b3b3"
  footer-divider: "#414141"
  ink: "#262626"            # never pure black text
  ink-secondary: "#595959"
  ink-tertiary: "#8c8c8c"
  steel: "#9fa3a6"          # spec captions
  hairline: "#f0f0f0"
  divider: "#e8e8e8"
  card-border: "#d9d9d9"
typography:
  family: Open Sans, the only family. Weights 400 (body, buttons), 500 (feature titles), 600 (headings). Tracking always negative and tighter as type grows: -0.01em body, -0.02em titles (h3, card and video names), -0.03em section and display heads.
  display-xl: 48px/1.08 600
  display: 40px/1.2 600
  spec-value: 40px/1.2 400
  heading: 32px/1.125 600
  title-md: 24px/1.17 600
  price: 20px/1.2 600
  body: 16px/1.5 400
  ui: 14px/1.43 400
  caption: 12px/1.33 400
rounded: { none: 0, xs: 4px, sm: 8px, xl: 60px, xxl: 64px, pill: 100px, full: 9999px }
spacing: { xxs: 4, xs: 8, sm: 12, md: 16, lg: 20, xl: 24, xxl: 32, xxxl: 40, huge: 48, section: 64 }
---

## Overview
A brightly lit product showroom. White canvas tiled edge to edge with studio photography: a full-height hero of one product, then square-cornered product tiles split by thin white gutters, each a soft grey render with its name set large above it. Type is Open Sans in near-black ink at stepped opacities, tracked slightly tight.

Colour is used almost only for action: every primary action is a pill in one FitSpark orange; secondary actions are 1px ink outline pills; hero actions over photography are white ghost pills. A small burnt-orange label marks product rank and is the only warm accent.

Page rhythm: announcement bar, white nav, photographic hero, product tiles, centred section heading with a comparison or editorial grid, a pale grey feature-link band, a charcoal footer.

## Key components
- product-tile: fog backdrop, 0 radius, 16px white gutters, centred name, tagline and two pills above the render.
- comparison-tabs: inactive tabs ink-secondary, active tab ink with an ink underline on a hairline track.
- spec-column: render, model name (24px/400), orange pill, then spec rows with the value at 40px/400 and a steel caption.
- media-tile: black background, white heading over product or lifestyle photography, square corners.
- feature-link-band: canvas-soft, 64px vertical padding, three centred columns.
- footer: charcoal, white column heads, links in footer-link grey, divider rules.

## Do
- Let photography fill square, gutter-separated tiles.
- Use the one orange for every primary action, always as a pill; pair it with a 1px ink outline pill.
- Keep shadows for floating elements only.

## Don't
- Don't round photo tiles, cards or media tiles.
- Don't use orange for buttons or large fills.
- Don't use pure black text, headings heavier than 600, or positive tracking.
