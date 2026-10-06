# Brand: Dripster Coffee Co.

Design tokens for the theme. Colours were sampled with Python (Pillow) from the layout reference export `images/home.png` (with the award stars sampled from `images/about.png`). Contrast was checked against WCAG 2.1 AA (4.5:1 for normal text, 3:1 for large text and icons).

Every token here is a theme setting, so merchants can change it in the theme editor. Change the setting, not the CSS.

## Colours

| Token     | Hex       | Sampled from                                         | Use                                            |
| --------- | --------- | ---------------------------------------------------- | ---------------------------------------------- |
| Cream     | `#FCF3E0` | Header and default page background                   | Main background                                |
| Navy      | `#002857` | Label-box headings, text, footer, tagline strap      | Text, headings, primary buttons, dark sections |
| Deep navy | `#001834` | Home hero video area                                 | Hero and media backgrounds                     |
| Yellow    | `#FCB600` | Announcement bar, accent buttons, decorative circles | Accent backgrounds and buttons                 |
| Gold      | `#786D55` | Award stars (sampled `#9A8C6D`, darkened, see below) | Secondary accent: stars, small details         |
| White     | `#FFFFFF` | Product card frames, contact inputs                  | Card backgrounds, text on dark sections        |

Muted body text is not a separate colour. Dawn renders body copy at 75% opacity of the scheme's text colour, which gives `#3F5B79` on cream. That matches the reference exactly.

The charcoal `#242833` seen on the mobile events slide is Dawn's default dark scheme left over in the reference, not a brand colour, so it is not used.

### Colour schemes (Theme settings > Colours)

| Scheme                     | Background | Text  | Button | Button label | Use                                                   |
| -------------------------- | ---------- | ----- | ------ | ------------ | ----------------------------------------------------- |
| `scheme-1` Cream (default) | Cream      | Navy  | Navy   | White        | Most sections                                         |
| `scheme-2` White           | White      | Navy  | Navy   | White        | Product, collection and blog cards                    |
| `scheme-3` Navy            | Navy       | White | Yellow | Navy         | Footer, dark split panels, link tiles, sold-out badge |
| `scheme-4` Yellow          | Yellow     | Navy  | Navy   | White        | Announcement bar, accent panels, sale badge           |
| `scheme-5` Deep navy       | Deep navy  | White | White  | Deep navy    | Hero and media sections                               |

### Contrast results (WCAG AA)

| Pairing                            | Ratio | Result                                  |
| ---------------------------------- | ----- | --------------------------------------- |
| Navy on cream                      | 13.21 | Pass                                    |
| Navy body text (75%) on cream      | 6.38  | Pass                                    |
| Navy on white                      | 14.57 | Pass                                    |
| Navy body text (75%) on white      | 6.70  | Pass                                    |
| White on navy                      | 14.57 | Pass                                    |
| White body text (75%) on navy      | 8.70  | Pass                                    |
| Navy on yellow                     | 8.21  | Pass                                    |
| Navy body text (75%) on yellow     | 5.10  | Pass                                    |
| Yellow on navy (tagline strap)     | 8.21  | Pass                                    |
| White on deep navy                 | 17.79 | Pass                                    |
| White body text (75%) on deep navy | 10.23 | Pass                                    |
| Sampled gold `#9A8C6D` on cream    | 3.00  | **Fail** for text, borderline for icons |
| Adjusted gold `#786D55` on cream   | 4.62  | Pass (adjusted, 22% darker)             |

**Rules**

- Never put yellow text on cream or white (1.61:1). Yellow is only for backgrounds, buttons and shapes, or text on navy.
- Use gold for stars and small accents, never for long body copy.

## Typography

The reference site uses Zeist N1, a paid font. The reference exports render in a humanist sans with open shapes and even stroke widths, and the closest free match is **Source Sans 3** (Google Fonts, listed as Source Sans Pro in Shopify's font library). It is used for both headings and body to match the reference, which is a single family in different weights and cases.

| Role                                      | Font          | Weight                                         | Theme setting                          |
| ----------------------------------------- | ------------- | ---------------------------------------------- | -------------------------------------- |
| Headings                                  | Source Sans 3 | Regular (400)                                  | `type_header_font: source_sans_pro_n4` |
| Body                                      | Source Sans 3 | Regular (400), bold (700) loaded automatically | `type_body_font: source_sans_pro_n4`   |
| Label-box headings, uppercase subheadings | Source Sans 3 | Bold (700) via the body bold face              | `.cb-label-box`, `.cb-heading-caps`    |

Fallback if a heavier display face is wanted later: Fira Sans (also in Shopify's library).

### Sizes

| Element                                     | Mobile | Desktop | Source                                                                                                                                                                    |
| ------------------------------------------- | ------ | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Body                                        | 15px   | 16px    | Dawn default (`body_scale` 100%). The reference renders closer to 14px, but Dawn's body scale also scales every rem-based spacing, so it is kept at 100% for readability. |
| h1 (page titles, e.g. "Contact")            | 36px   | 48px    | `heading_scale` 120%                                                                                                                                                      |
| h2 (e.g. "About [product]")                 | 24px   | 29px    | `heading_scale` 120%                                                                                                                                                      |
| h3                                          | 20px   | 22px    | `heading_scale` 120%                                                                                                                                                      |
| Label-box heading                           | 18px   | 22px    | `--cb-font-size-label`                                                                                                                                                    |
| Tagline strap                               | 16px   | 22px    | `--cb-font-size-tagline`, letter spacing 0.3em                                                                                                                            |
| Small caps text (nav, card titles, buttons) | 13px   | 14px    | `--cb-font-size-caps`                                                                                                                                                     |

## Spacing

| Token                    | Value                                           | Setting                                                   |
| ------------------------ | ----------------------------------------------- | --------------------------------------------------------- |
| Page width               | 1200px (1100px content)                         | `page_width`                                              |
| Section vertical padding | 64px desktop, 40px mobile                       | `cb_section_spacing_desktop`, `cb_section_spacing_mobile` |
| Grid gap                 | 28px horizontal, 40px vertical (half on mobile) | `spacing_grid_horizontal`, `spacing_grid_vertical`        |
| Space scale              | 4, 8, 16, 24, 40, 64, 96px                      | `--cb-space-1` to `--cb-space-7`                          |

## Buttons and shapes

- Square corners everywhere (`buttons_radius` 0, `inputs_radius` 0, `variant_pills_radius` 0). Badges stay as pills (`badge_corner_radius` 40).
- Buttons are uppercase with 1px letter spacing (`cb_buttons_uppercase`, `cb_buttons_letter_spacing`).
- Primary button: navy with white label. Accent button: yellow with navy label (any button in the Navy or Yellow scheme, or `.cb-button--accent`).
- Small button (`.cb-button--small`): the compact "Shop all" style next to section headings, 32px tall.
- Product cards: standard style, white frame (`card_color_scheme: scheme-2`), 18px image padding, no border or shadow. Title, price and note sit below the frame on the section background.
- Inputs: 1px navy border at 75% opacity, square.
