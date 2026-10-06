# Build plan

This plan comes from the layout reference exports in `images/` (`home.png`, `collection.png`, `product.png`, `about.png`, `contact.png`). Each export shows desktop on the left and mobile on the right. It covers structure and layout only: copy comes from `content/`, and colours and fonts will come from `BRAND.md` once that file exists.

Key:

- **Adapt `name`**: build on the Dawn section `sections/name.liquid`, ideally as a copy saved as `sections/cb-*.liquid` so Dawn's core files stay untouched.
- **New**: a new custom section, `sections/cb-*.liquid`.
- **Shared**: built once and reused across pages (see the list below).

## Shared

Build these first. Every page uses them.

| # | Component | Layout | Approach |
|---|-----------|--------|----------|
| S1 | Announcement bar | Full-width accent strip with one centred uppercase message and previous/next arrows. On mobile the text wraps onto two lines. | Adapt `announcement-bar` (already supports multiple announcements in a slider). Restyle only. |
| S2 | Header | Logo on the left, a horizontal menu with vertical dividers between links (one dropdown), a vertical rule, then search, account and cart icons. Pale background with a thin bottom border. On mobile: hamburger on the left, logo in the centre, search and cart on the right. | Adapt `header`. The menu divider and vertical rule are CSS only. |
| S3 | Footer | Dark full-width block. Left column: stacked logo, "Get the latest news" heading, email field, and a full-width accent "Join now" button. Right side: 7 link columns (heading plus links), with a row of 6 certification badges below. A thin divider, then a bottom bar with 3 policy links and copyright. On mobile it stacks: logo, newsletter, link columns two across, badges in a wrapped row, bottom bar. | Adapt `footer`. Use link-list blocks for the columns, the built-in newsletter for signup, and add an **image block** (or a badges block with repeatable images) for the certification logos. |
| S4 | Product card | White framed square image (card padding with a white border), then a row with the title (uppercase, left) and price (right). Below that, a dark rule, then a one-line tasting note in small text. Supports a "Sold out" pill. | Adapt `snippets/card-product.liquid` as `snippets/cb-card-product.liquid`. Take the tasting note from a product metafield (e.g. `custom.tasting_note`) so it stays editable. |
| S5 | Product carousel | A dark label-box heading (white uppercase text on a dark block), an optional short uppercase intro beside it, a "Shop all" button on the right, then a row of product cards (3 on Home, 4 on Collection) with round accent arrows overlapping the outer cards. On mobile it shows 1 card at a time with arrows over the image, and the heading, intro and button stack. | **New** `cb-product-carousel`, based on `featured-collection` (which already has a slider). Settings: collection, heading, intro, button label and link, cards per row, background colour scheme, optional decorative background shape or image. |
| S6 | Explore link tiles | Dark background with a large accent circle shape behind the left side. A label-box heading, then 5 equal portrait image tiles, each with a centred accent button label near the bottom (duotone images). On mobile the tiles stack one per row, full width. | **New** `cb-link-tiles` (blocks: image, label, link). It could be adapted from `collection-list` or `multicolumn`, but the overlaid button and decorative circle make a new section cleaner. Used on Home, Product and About. |
| S7 | Label-box heading and buttons | The dark rectangular heading style, the small dark "Shop all" button and the accent buttons are used everywhere. | Not a section. Put them in `assets/cb-base.css` as utility classes, driven by colour scheme settings. |
| S8 | Decorative shapes | Large accent circles and quarter circles sit behind several sections (Home core range, Product top, link tiles). | A shared CSS helper plus a section setting (`decorative_shape`: none, circle left, circle right) so merchants can toggle it. |

## Home (`templates/index.json`)

| # | Section | Layout | Approach |
|---|---------|--------|----------|
| 1 | Announcement bar | See S1. | Shared S1 |
| 2 | Header | See S2. | Shared S2 |
| 3 | Hero | Full-width, very tall dark media area (video or image), with a full-width darker strap along the bottom carrying a spaced-out accent tagline. On mobile it is shorter, with the tagline overlaid at the bottom. | **New** `cb-hero`, adapted from `video` and `image-banner`: image or video, plus a tagline strap with its own colour scheme. |
| 4 | Core range carousel | Pale background with a large accent circle shape on the right. Label-box heading, intro text, "Shop all", 3 product cards. | Shared S5 |
| 5 | Producer & reserve carousel | Accent background with a faint illustrated texture. Same layout as section 4. | Shared S5 (background image setting) |
| 6 | Events slideshow | Full-width photo slide, with a centred white heading, subheading and white outlined button over a dimmed image. Small previous/next arrows sit in a pale strip under the slide. On mobile the text sits in a dark panel below the image. | Adapt `slideshow`. Mostly restyling: put the controls below, and use a mobile layout with text below the image (Dawn already supports this). |
| 7 | Subscriptions | Two columns. Left (pale): heading with a small illustration top right, a rule, an intro line, then 3 rows, each with an accent dot plus a bold label on the left, a vertical divider, and a description on the right. Right: a full-height image with an accent button near the bottom. On mobile the image comes first, then the text with rows stacked (label, rule, description). | **New** `cb-steps-with-image` (blocks: step label and description; settings: heading, intro, illustration, image, button). Could start from `image-with-text`, but the step rows are custom. |
| 8 | Explore link tiles | See S6. | Shared S6 |
| 9 | Footer | See S3. | Shared S3 |

## Collection / Shop (`templates/collection.json` or `templates/list-collections.json`)

This page is a shop landing page: category buttons followed by one carousel per collection. It is not a single collection grid. The plan below treats it as the main Shop page. A standard single-collection grid page for each category still needs designing later (Dawn's `main-collection-product-grid` would be the base).

| # | Section | Layout | Approach |
|---|---------|--------|----------|
| 1 | Announcement bar | See S1. | Shared S1 |
| 2 | Header | See S2 (with the active link underlined). | Shared S2 |
| 3 | Category buttons | A centred row of 6 equal dark buttons (Coffee, Courses, Events, Bundles, Equipment, Merch), then a thin horizontal rule. On mobile it becomes a 2-column grid of buttons. | **New** `cb-category-buttons` (blocks: label and link). Small and simple. |
| 4 | Core range & subscriptions carousel | Label box, "Shop all", 4 cards. | Shared S5 |
| 5 | Producer & reserve carousel | Same, with a "Sold out" badge visible on one card. | Shared S5 |
| 6 | Courses carousel | Same, with no tasting note line. | Shared S5 (the card hides the note when it is empty) |
| 7 | Events carousel | Same, 3 cards. | Shared S5 |
| 8 | Bundles carousel | Same. | Shared S5 |
| 9 | Equipment carousel | Same. | Shared S5 |
| 10 | Merch carousel | Same. | Shared S5 |
| 11 | Footer | See S3. | Shared S3 |

## Product (`templates/product.json`)

| # | Section | Layout | Approach |
|---|---------|--------|----------|
| 1 | Announcement bar | See S1. | Shared S1 |
| 2 | Header | See S2. | Shared S2 |
| 3 | Main product | "Go back" link above. Left: a large white-framed main image with a thumbnail strip and arrows below it, with a large accent circle shape behind the bottom left. Right: small uppercase tasting note and rule, then title and price on one row, tax note, then Type and Size dropdowns side by side, Quantity stepper with accent round buttons, a radio group for an optional add-on, purchase option cards (one-time or subscribe with a "Save 5%" pill), subscription detail link, a full-width dark "Add to cart" button, more payment options, pickup availability, a "The information" collapsible row, and a Share link. On mobile everything stacks: image, then info. | Adapt `main-product`. Most of this already exists as blocks (title, price, variant picker, quantity, buy buttons, pickup, collapsible tab, share). Additions: a "Go back" link, the tasting note text block (metafield), the circle decoration, and restyled dropdowns and stepper. The subscribe options come from a subscriptions app block (`@app`), not custom code. |
| 4 | About this coffee | Accent circle on the left holding a heading, a rule and 2 paragraphs. A large illustration on the right on a pale background. On mobile it becomes an accent panel with the text, and the illustration is hidden. | Adapt `image-with-text`. Body text from a product metafield so each product can differ. |
| 5 | How to brew & tasting notes | Full-width textured background image, with a pale card on the right holding "How to brew" (heading, rule, paragraphs, a row of 6 brew-method icons) and "Tasting notes" (heading, rule, paragraph). On mobile the card sits inside the image with a border of image showing. | **New** `cb-content-card-over-image` (blocks: heading and text, icon row). Text from product metafields. |
| 6 | You may also like | Plain heading, then 3 product cards (no carousel arrows on desktop; stacked on mobile). | Adapt `related-products`, using the shared card S4. |
| 7 | Explore link tiles | See S6. | Shared S6 |
| 8 | Footer | See S3. | Shared S3 |

## About (`templates/page.about.json`)

| # | Section | Layout | Approach |
|---|---------|--------|----------|
| 1 | Announcement bar | See S1. | Shared S1 |
| 2 | Header | See S2. | Shared S2 |
| 3 | Page hero | Full-width photo with a large white lowercase page title bottom left (centred on mobile), then a full-width accent strap with a spaced-out dark tagline. | Shared with Home: reuse **`cb-hero`** (image mode, title setting, strap). |
| 4 | Intro split | Two equal columns: dark panel with a large-text paragraph on the left, photo on the right. On mobile: photo, then text. | Adapt `image-with-text` (image right, dark scheme). |
| 5 | Philosophy split | Two equal columns: photo on the left, dark panel on the right with a bold uppercase heading, several paragraphs and an accent button. | Adapt `image-with-text` (image left). The same section as 4, with different settings. |
| 6 | History | Two columns: pale panel on the left with a bold uppercase heading and long text (several paragraphs, inline link), landscape photo on the right that does not fill the full height. On mobile: photo, then text. | Adapt `image-with-text` (pale scheme, image top-aligned). |
| 7 | Our awards intro | Plain uppercase heading on the left, 2 paragraphs offset to the right. On mobile they stack. | Adapt `rich-text`, or a small **new** `cb-heading-with-text` two-column layout. Rich text with a layout setting is enough. |
| 8 | Awards grid (2026, 2025, 2024) | For each year: an uppercase heading, then a 6-column grid of items (1 to 3 star icons, product or origin name in larger text, small detail line). 2 columns on mobile. | **New** `cb-awards-grid` (settings: heading; blocks: stars 1 to 3, name, detail). One instance per year, so merchants can add new years from the editor. |
| 9 | Photo slideshow | Full-width landscape photo, with small previous/next arrows in a pale strip below. | Adapt `slideshow` (same restyle as Home section 6, image only). |
| 10 | Explore link tiles | See S6. | Shared S6 |
| 11 | Footer | See S3. | Shared S3 |

## Contact (`templates/page.contact.json`)

| # | Section | Layout | Approach |
|---|---------|--------|----------|
| 1 | Announcement bar | See S1. | Shared S1 |
| 2 | Header | See S2. | Shared S2 |
| 3 | Contact form | Narrow centred column on a pale background: large page title, then Name and Email side by side, Phone full width, an enquiry-type dropdown, a Comment textarea, a terms checkbox with a link, and an accent "Send" button. On mobile the fields stack. | Adapt `contact-form`. Add the enquiry-type select and terms checkbox, with editable labels and options in the schema. |
| 4 | Opening hours & address | Two columns on a dark background: left has an "Opening hours" heading, several bold uppercase subheadings with text (inline links), then a bold address block, phone and email links. Right has a tall photo. On mobile: photo, then text. | Adapt `image-with-text` with rich text content, or a **new** `cb-info-with-image` (blocks: subheading and rich text) if the multiple subheadings are awkward in a single rich text field. Blocks are preferred so each part stays separately editable. |
| 5 | Footer | See S3. | Shared S3 (this page has no explore link tiles section) |

## Suggested build order

1. **Foundations**: colour schemes and typography in `config/settings_schema.json` / `settings_data.json` with neutral placeholders (until `BRAND.md` exists), plus `assets/cb-base.css` with the label-box heading, buttons and decorative shape helpers (S7, S8).
2. **Announcement bar and header** (S1, S2).
3. **Footer** including the newsletter and certification badges (S3).
4. **Product card** (S4) and the **product carousel** (S5). This unlocks most of Home and all of the Shop page.
5. **Explore link tiles** (S6). Used on 3 pages.
6. **Home**: `cb-hero`, slideshow restyle, `cb-steps-with-image`, then assemble `index.json`.
7. **Shop / Collection**: `cb-category-buttons`, then assemble the template from S5 instances. Then design and style the single-collection grid.
8. **Product**: `main-product` adaptations (start with the subscription app choice), `image-with-text` about block, `cb-content-card-over-image`, related products. Set up the product metafields (tasting note, about text, brewing text) at the same time.
9. **About**: reuse `cb-hero`, `image-with-text` variants, `cb-awards-grid`, slideshow.
10. **Contact**: contact form additions, opening hours section.
11. **Polish**: mobile pass on every page, theme editor checks (presets, `shopify:section:load`/`unload`/`block:select` for the carousels and slideshows), `npm run check`, `npm run format`.
