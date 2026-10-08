# Dripster Coffee Co.: a custom Shopify theme

**Live store:** [LIVE LINK]
**Code:** [GitHub repository](https://github.com/KingHarrison1999/portfolio-coffee-shopify)

![Homepage on desktop and phone](SCREENSHOT: homepage)

## The brief

Dripster Coffee Co. is a concept specialty coffee roaster in Bristol. It needed a shop that feels like an independent roaster, not a template: bold navy and yellow branding, editorial layouts and product pages built around tasting notes and origin. The owner also had to be able to edit everything without a developer.

## Approach

I built on Shopify's Dawn theme, using an existing roaster's site as a layout reference for page structure, spacing and section order, with all copy and branding written from scratch. Each custom section lives in its own files, so Dawn's core stays close to stock. Every section has settings, blocks and presets in the theme editor, so text, images, links and colours change without touching code.

## What I built

- 12 custom sections, including a video hero, product carousels, duotone link tiles, a subscription steps layout and a contact form.
- A restyled product page and product cards that show roast level, origin and tasting notes from product metafields.
- A product import file for nine products, with metafields, SEO text and automated collections driven by tags.
- A custom header and footer, with social links managed in one place in the theme settings.

![Product page](SCREENSHOT: product page)

## Technical decisions

- I reused Dawn's slider and slideshow components rather than adding JavaScript libraries.
- Brand colours, spacing and button styles are theme settings, not hard-coded values.
- Each script handles the theme editor's reload events, so sections keep working while they are being edited.
- Theme Check and Prettier run before every commit, with Prettier limited to files I created or changed.

## Accessibility and performance

- The brand colour pairings used on the site pass WCAG AA contrast.
- Icon-only links have labels for screen readers, and every link and button shows a visible keyboard focus ring.
- The hero video can be paused, and it starts paused for visitors who prefer reduced motion.
- Form fields have labels, and dropdowns use 16px text so iPhones don't zoom in when they are tapped.
- Only images at the top of the page load straight away. Everything else loads as visitors scroll, and the shared font is preloaded once.

![Footer and mobile menu](SCREENSHOT: footer and mobile menu)
