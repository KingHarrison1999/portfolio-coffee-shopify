# Dripster Coffee Co.: Shop

The Shop page is the "all products" collection (`/collections/all`). It shows a row of category buttons, then one product carousel per category. Each category is its own collection, which also gets a standard product grid page.

**Setup:** Shopify's built-in "all" collection can't be given a template, so create an automated collection with the handle `all` (condition: price is greater than 0) and set its theme template to **collection.shop**. Then create the collections listed below and pick each one in its carousel in the theme editor.

---

## Page heading

**Heading:** Shop (hidden on screen, read by screen readers and search engines)

**Category menu label:** Shop categories

---

## Category buttons

| Button        | Links to                     |
| ------------- | ---------------------------- |
| Coffee        | `/collections/coffee`        |
| Subscriptions | `/collections/subscriptions` |
| Tasting sets  | `/collections/tasting-sets`  |
| Open days     | `/collections/open-days`     |
| Brewing kit   | `/collections/brewing-kit`   |
| Merch         | `/collections/merch`         |

---

## Carousels

Every carousel uses the same button label.

**Button:** See all

| Heading                | Collection handle | Tasting notes |
| ---------------------- | ----------------- | ------------- |
| Everyday coffee        | `everyday-coffee` | Shown         |
| Single origins         | `single-origins`  | Shown         |
| Subscriptions          | `subscriptions`   | Hidden        |
| Tasting sets and gifts | `tasting-sets`    | Shown         |
| Open days              | `open-days`       | Hidden        |
| Brewing kit            | `brewing-kit`     | Hidden        |
| Merch                  | `merch`           | Hidden        |

**Everyday coffee** holds the blends and the decaf (Hilltop House Blend, Night Shift Espresso, Peru Swiss Water Decaf). **Single origins** holds the rest of `products.csv`. **Coffee** is an automated collection of every product with the type "Coffee".

---

## Collection descriptions

Shown under the title on each category's own page.

**Coffee:** Everything we roast, from everyday blends to single origins that change with the harvest. Roasted on Tuesdays and Thursdays and posted the next working day.

**Subscriptions:** Pick a coffee, or let us choose for you, and decide how often it arrives. Pause, skip or cancel whenever you like.

**Tasting sets:** Three 100g bags, chosen to show you just how different coffee can be. A good place to start, and a good present.

**Open days:** The roastery isn't open to the public, but a few times a year we open the doors for tastings and brewing demos. Places are limited.

**Brewing kit:** The kit we use at home: grinders, drippers, cafetières and scales.

**Merch:** Mugs, tote bags and other bits for people who like our coffee a little too much.
