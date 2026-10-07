# Admin setup

Everything to do in the Shopify admin and theme editor so the theme looks finished. Work through it in order: later steps depend on earlier ones.

## Shopify admin

### Products

1. **Delete sample products:** Products > select all > Delete products (remove any sample or demo products so only Dripster products remain).
2. **Create metafield definitions:** Settings > Custom data > Products > Add definition, three times, each as **Single line text** with namespace and key:
   - Name `Roast level`, key `custom.roast_level`
   - Name `Origin`, key `custom.origin`
   - Name `Tasting notes`, key `custom.tasting_notes`
3. **Import products:** Products > Import > upload `content/coffee/products.csv` (8 coffees, type `Coffee`, vendor `Dripster Coffee Co.`).
4. **Check the import:** open one product and confirm Roast level, Origin and Tasting notes are filled in under Metafields.
5. **Add product images:** add at least one square image to each product: `hilltop-house-blend`, `night-shift-espresso`, `ethiopia-gedeo-washed`, `colombia-huila-las-flores`, `kenya-kirinyaga-aa`, `guatemala-huehuetenango`, `sumatra-gayo`, `peru-swiss-water-decaf` (placeholders are fine until brand photography exists).
6. **Create the tasting set:** Products > Add product:
   - Title `Tasting Set` (handle `tasting-set`), vendor `Dripster Coffee Co.`, type `Tasting set`, tag `Tasting set`.
   - Description: "Three 100g bags, chosen to show you just how different coffee can be. A good place to start, and a good present."
   - Option `Size`, value `3 x 100g`, a price of your choice, and a square image.
   - Optional: fill Tasting notes (`custom.tasting_notes`) so the card shows a line under the title.

### Collections

7. **Create these collections** in Products > Collections > Create collection (handles must match exactly; edit the handle under "Search engine listing"):

   | Title           | Handle            | Type      | Condition                                     | Theme template    |
   | --------------- | ----------------- | --------- | --------------------------------------------- | ----------------- |
   | Shop            | `all`             | Automated | Product price is greater than 0               | `collection.shop` |
   | Coffee          | `coffee`          | Automated | Product type is equal to `Coffee`             | Default           |
   | Everyday coffee | `everyday-coffee` | Automated | Tag is equal to `Blend` **or** tag is `Decaf` | Default           |
   | Single origins  | `single-origins`  | Automated | Tag is equal to `Single origin`               | Default           |
   | Tasting sets    | `tasting-sets`    | Automated | Tag is equal to `Tasting set`                 | Default           |

8. **Add collection descriptions** (from `content/coffee/shop.md`):
   - Coffee: "Everything we roast, from everyday blends to single origins that change with the harvest. Roasted on Tuesdays and Thursdays and posted the next working day."
   - Tasting sets: "Three 100g bags, chosen to show you just how different coffee can be. A good place to start, and a good present."
9. **Check the counts:** Everyday coffee has 3 products, Single origins 5, Coffee 8, Tasting sets 1, Shop 9.

### Pages

10. **Create the Contact page:** Online Store > Pages > Add page, title `Contact` (handle `contact`), and under Theme template choose `page.contact`. Leave the content empty: the template does not show it, and all the copy is edited in the theme editor. Form submissions are emailed to the store's contact email (Settings > General > Store details).

### Navigation

11. **Main menu** (handle `main-menu`, used by the header and the footer's "Shop" column): Online Store > Navigation > Main menu, replace the items with:
    - `Shop` > Collections: Shop (`/collections/all`), with `Coffee` (`/collections/coffee`) and `Tasting sets` (`/collections/tasting-sets`) nested under it
    - `Contact` > Pages: Contact
12. **Footer menu** (handle `footer`, used by the footer's "Help" column): replace the items with `Contact` (Pages: Contact), `Search` (`/search`), `Shipping policy` and `Refund policy` (Policies).
13. **Policies:** Settings > Policies > create the shipping and refund policies so step 12's links and the footer policy links work.

### Store details

14. **Rename the store:** Settings > General > Store name > `Dripster Coffee Co.`

## Theme editor

Online Store > Themes > Customise.

### Carousels

15. **Home page, "This week's coffees"** (Product carousel) > Collection > `Coffee`.
16. **Home page, "Single origins"** (Product carousel) > Collection > `Single origins`.
17. **Shop page:** switch the page selector at the top to Collections > `collection.shop`, then set:
    - "Everyday coffee" > Collection > `Everyday coffee`
    - "Single origins" > Collection > `Single origins`
    - "Tasting sets" > Collection > `Tasting sets`

### Logo

18. **Header logo:** Theme settings > Logo > Logo (and Favicon). Until then the text logo from Theme settings > Dripster brand (`Dripster` / `Coffee Co.`) is used.
19. **Footer logo:** Footer > Dripster footer > Logo for dark backgrounds (a light version of the logo; leave blank to use the text logo).

### Section images (Home page)

20. **Hero:** Image (and optionally Mobile image, or Background video instead).
21. **Feature banner:** the "Getting the most from your beans" slide > Image (and optionally Mobile image).
22. **Steps with image ("Never run out"):** Image, plus an optional Illustration beside the heading (transparent PNG or SVG).
23. **Link tiles ("Explore"):** an Image on each of the 5 tiles (`Shop coffee`, `Our story`, `Start a subscription`, `Read the guides`, `Get in touch`), and set the `Get in touch` tile's link to the Contact page (tiles with no link are not clickable).
24. **Contact page:** switch the page selector to Pages > `page.contact`, then Info with image ("Contact details") > Image (a portrait photo works best).
25. **Optional:** Product carousel > Background image (texture behind the cards), and Badge blocks in the Dripster footer for certification logos.
26. **Save**, then check Home, `/collections/all`, `/collections/coffee`, one product page and `/pages/contact` on desktop and mobile.
