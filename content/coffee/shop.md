# Dripster Coffee Co.: Shop

The Shop page is the "all products" collection (`/collections/all`). It shows a row of category buttons, then product carousels for each category. Each category is its own collection, which also gets a standard product grid page.

**Setup:** Shopify's built-in "all" collection can't be given a template, so create an automated collection with the handle `all` (condition: price is greater than 0) and set its theme template to **collection.shop**. Then create the collections listed below and pick each one in its carousel in the theme editor. A carousel with no collection, or an empty one, is hidden on the live site.

---

## Page heading

**Heading:** Shop (hidden on screen, read by screen readers and search engines)

**Category menu label:** Shop categories

---

## Category buttons

| Button       | Links to                    |
| ------------ | --------------------------- |
| Coffee       | `/collections/coffee`       |
| Tasting sets | `/collections/tasting-sets` |

---

## Carousels

Every carousel uses the same button label.

**Button:** See all

| Heading         | Collection handle | Tasting notes |
| --------------- | ----------------- | ------------- |
| Everyday coffee | `everyday-coffee` | Shown         |
| Single origins  | `single-origins`  | Shown         |
| Tasting sets    | `tasting-sets`    | Shown         |

**Everyday coffee** holds the blends and the decaf (Hilltop House Blend, Night Shift Espresso, Peru Swiss Water Decaf). **Single origins** holds the other five coffees, and **Tasting sets** holds the Tasting Set. **Coffee** is an automated collection of every product with the type "Coffee".

---

## Collection descriptions

Shown under the title on each category's own page.

**Coffee:** Everything we roast, from everyday blends to single origins that change with the harvest. Roasted on Tuesdays and Thursdays and posted the next working day.

**Tasting sets:** Three 100g bags, chosen to show you just how different coffee can be. A good place to start, and a good present.
