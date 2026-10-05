# Placeholder content

Placeholder copy for the [COFFEE BRAND] site. Replace the `[COFFEE BRAND]` and address placeholders before going live. The phone number is in Ofcom's reserved drama range (01632 960xxx), and all email addresses use the `.example` domain, so neither will reach a real person.

## coffee/ ([COFFEE BRAND])

| File           | Contents                                       |
| -------------- | ---------------------------------------------- |
| `products.csv` | 8 coffees as a Shopify product import CSV      |
| `home.md`      | Homepage copy, section by section              |
| `about.md`     | About page                                     |
| `contact.md`   | Contact page, form copy and FAQs               |

### Importing the products

Before importing, create these product metafield definitions in **Settings > Custom data > Products**, all as single-line text:

- `custom.roast_level`
- `custom.origin`
- `custom.tasting_notes`

Then go to **Products > Import** and upload `products.csv`. Roast level and origin are also included as tags, so collection filtering works even without the metafields.
