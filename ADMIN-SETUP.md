# Admin setup

Everything to do in the Shopify admin and theme editor so the theme looks finished. Work through it in order: later steps depend on earlier ones.

## Shopify admin

### Products

1. **Delete sample products:** Products > select all > Delete products (remove any sample or demo products so only Dripster products remain).
2. **Create metafield definitions:** Settings > Custom data > Products > Add definition, three times, each as **Single line text** with namespace and key:
   - Name `Roast level`, key `custom.roast_level`
   - Name `Origin`, key `custom.origin`
   - Name `Tasting notes`, key `custom.tasting_notes`
3. **Import products:** Products > Import > upload `content/coffee/products.csv` (9 products, vendor `Dripster Coffee Co.`: 8 coffees with type `Coffee`, and the Tasting Set with type `Tasting set`).
4. **Check the import:** open one coffee and confirm Roast level, Origin and Tasting notes are filled in under Metafields, and that Search engine listing shows its SEO title and description (these come from the CSV, so there is nothing to paste).
5. **Add product images:** add at least one square image to each product: `tasting-set`, `hilltop-house-blend`, `night-shift-espresso`, `ethiopia-gedeo-washed`, `colombia-huila-las-flores`, `kenya-kirinyaga-aa`, `guatemala-huehuetenango`, `sumatra-gayo`, `peru-swiss-water-decaf` (placeholders are fine until brand photography exists).
6. **Check the tasting set:** the import creates it with the full description, option `Size` / `3 x 100g` and a placeholder price of £15.00. Change the price if needed. Its metafields are left blank because it changes every week, so the product page hides the Origin, Roast and Tasting notes blocks. Optional: fill Tasting notes (`custom.tasting_notes`) so the card shows a line under the title.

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

### Product page

Switch the page selector to Products > Default product. Every product uses this one template, so changes here apply to all of them.

18. **Product information** (main section):
    - **Back link:** on by default with the label "Back to the shop". Leave Back link blank so it returns shoppers to the collection they came from, or pick a page to always send them there.
    - **Tasting notes** and **Origin and roast** blocks: nothing to fill in here. They show the `custom.tasting_notes`, `custom.origin` and `custom.roast_level` metafields from step 2, and hide themselves on products without them.
    - **The information** (collapsible tab): delivery and packaging copy. Update it if your delivery times, free delivery threshold or packaging change.
    - **Decorative shape:** "Circle on the left" draws a circle that carries on into the About section below. Turn it off in both sections or neither, or the circle looks cut off.
    - **Media:** thumbnail slider with lightbox zoom. Images are shown whole, not cropped, so keep product photos square (see the image table).
19. **Disclosures:** Dawn's section for product disclosures (`shopify.disclosure` metafields). It shows nothing unless you add disclosures in the admin, so leave it as it is.
20. **About** (About this product): leave Text blank to show each product's own description. Add an Illustration if you want one beside the text (see the image table).
21. **How to brew** (Content card over image):
    - Edit the "How to brew" text block if your brewing advice changes.
    - Brew method blocks: add, remove or reorder the six methods. Each uses a built-in icon; upload a Custom icon only to replace it. Turn on Show method labels to print the name under each icon.
    - Tasting notes block: shows the `custom.tasting_notes` metafield. Extra text is optional and appears after the notes on every product.
    - Add a Background image (see the image table). Without one, the section uses its colour scheme.
22. **You may also like** (Related products): shows 3 products picked automatically by Shopify. To choose them yourself, install the free Shopify Search & Discovery app and set product recommendations there.
23. **Explore** (Link tiles): the same 5 tiles as the home page, set separately. Add an image to each tile and set the links for `Our story`, `Start a subscription`, `Read the guides` and `Get in touch` once those pages exist (`Get in touch` goes to the Contact page). Tiles with no link are not clickable.

### Logo

24. **Header logo:** Theme settings > Logo > Logo (and Favicon). Until then the text logo from Theme settings > Dripster brand (`Dripster` / `Coffee Co.`) is used.
25. **Footer logo:** Footer > Dripster footer > Logo for dark backgrounds (a light version of the logo; leave blank to use the text logo).

### Images

26. **Upload every image below.** In the theme editor, select the section or block, then click Select image on the setting named in the table. Uploads go to Content > Files, so an image used in two places only needs uploading once. Most images are cropped to fill their space, so keep the subject near the centre.

    | Image                        | Where to upload it                                                                    | Shape                                    | Needed?  |
    | ---------------------------- | ------------------------------------------------------------------------------------- | ---------------------------------------- | -------- |
    | Product photos (9)           | Admin: Products > each product > Media (step 5 and step 6)                            | Square                                   | Yes      |
    | Logo                         | Theme settings > Logo > Logo                                                          | Landscape (transparent PNG or SVG)       | Optional |
    | Favicon                      | Theme settings > Logo > Favicon                                                       | Square, at least 32 x 32px               | Optional |
    | Footer logo                  | Footer > Dripster footer > Logo for dark backgrounds                                  | Landscape (light, transparent PNG / SVG) | Optional |
    | Footer badges                | Footer > Dripster footer > Badge blocks > Image                                       | Square (transparent PNG or SVG)          | Optional |
    | Hero                         | Home page > Hero > Image                                                              | Landscape, at least 2400px wide          | Yes      |
    | Hero (mobile)                | Home page > Hero > Mobile image                                                       | Square                                   | Optional |
    | Feature banner               | Home page > Feature banner > "Getting the most from your beans" slide > Image         | Landscape, at least 2400px wide          | Yes      |
    | Feature banner (mobile)      | Home page > Feature banner > same slide > Mobile image                                | Square                                   | Optional |
    | "Never run out" photo        | Home page > Steps with image > Image                                                  | Landscape                                | Yes      |
    | "Never run out" illustration | Home page > Steps with image > Illustration                                           | Square (transparent PNG or SVG)          | Optional |
    | Carousel background          | Home page and Shop page > Product carousel > Background image                         | Landscape                                | Optional |
    | Explore tiles (5)            | Home page > Link tiles > each tile > Image                                            | Portrait                                 | Yes      |
    | Explore tiles (5)            | Default product > Link tiles > each tile > Image (the same 5 images as the home page) | Portrait                                 | Yes      |
    | About illustration           | Default product > About > Illustration                                                | Portrait (transparent PNG)               | Optional |
    | How to brew background       | Default product > Content card over image > Background image                          | Landscape, at least 2400px wide          | Yes      |
    | Brew method icons (6)        | Default product > Content card over image > each Brew method > Custom icon            | Square (transparent PNG or SVG)          | Optional |
    | Contact photo                | Pages > `page.contact` > Info with image > Image                                      | Portrait (4:5)                           | Yes      |

    Optional images can be left blank: the section falls back to its colour scheme, the text logo or the built-in icons. The Hero can use a Background video instead of an image.

    **Preparing the images:** `tools/prep_images.py` crops and resizes everything in the table. Put the raw files in `images-raw/` (in the project root), named as below with any of .jpg, .jpeg, .png, .webp, .tif or .tiff, then run `py tools/prep_images.py`. The results go to `images-ready/`: photos as compressed JPGs, and logos, icons, badges and illustrations as transparent PNGs. Run `py tools/prep_images.py --list` to print the names and sizes. Both folders are ignored by git. The script needs Pillow (`py -m pip install -r tools/requirements.txt`).
    - Product photos: `product-tasting-set`, `product-hilltop-house-blend`, `product-night-shift-espresso`, `product-ethiopia-gedeo-washed`, `product-colombia-huila-las-flores`, `product-kenya-kirinyaga-aa`, `product-guatemala-huehuetenango`, `product-sumatra-gayo`, `product-peru-swiss-water-decaf`
    - Logos: `logo`, `favicon`, `footer-logo`, and `badge-<name>` for each footer badge (for example `badge-organic`)
    - Home page: `hero`, `hero-mobile`, `feature-banner`, `feature-banner-mobile`, `never-run-out`, `never-run-out-illustration`, `carousel-background`
    - Explore tiles (home and product page): `tile-shop-coffee`, `tile-our-story`, `tile-start-a-subscription`, `tile-read-the-guides`, `tile-get-in-touch`
    - Product page: `about-illustration`, `how-to-brew-background`, `icon-pour-over`, `icon-espresso`, `icon-aeropress`, `icon-moka-pot`, `icon-cafetiere`, `icon-chemex`
    - Contact page: `contact`

27. **Save**, then check Home, `/collections/all`, `/collections/coffee`, one product page and `/pages/contact` on desktop and mobile.

## Launch tests

Click through these by hand before publishing, on desktop and on a phone. Turn on test payments first (Settings > Payments > Bogus Gateway, or Shopify Payments test mode) so checkout can be completed.

28. **Header:** the logo goes to the homepage, and every menu link (Shop, Coffee, Tasting sets, Contact) opens the right page.
29. **Header dropdown:** Shop opens its submenu on hover and with the keyboard (Tab, then Enter), and Escape closes it.
30. **Header icons:** search shows suggestions as you type, account opens the login page, and the cart count updates after adding a product.
31. **Mobile menu:** the menu button opens the drawer, Shop opens its submenu, the back button returns, and the account link and social icons are at the bottom.
32. **Keyboard:** Tab from the top of the page shows the "Skip to content" link first, then a visible focus ring on every link and button.
33. **Hero:** the image (or video) fills the space, the tagline strap shows, and on mobile the tagline sits over the bottom of the image.
34. **Homepage carousels:** both show products from the right collection, the arrows move one card at a time, and "Shop all" opens the collection.
35. **Feature banner:** the text and button sit over the image on desktop and below it on mobile, and the button link works.
36. **Never run out and Explore:** the subscription button and all five Explore tiles go where they should, and tiles without a link do nothing.
37. **Shop page:** the category buttons go to Coffee and Tasting sets, and each of the three carousels shows the right products.
38. **Collection pages:** `/collections/coffee` shows 8 products, filters and sorting change the grid, and pagination works if there is more than one page.
39. **Product page details:** title, price, tasting notes, origin and roast show, and the back link returns to the collection you came from.
40. **Product variants:** the Size dropdown shows the right value, and the price matches the admin.
41. **Product quantity:** the minus and plus buttons change the number, minus stops at 1, and typing a number works.
42. **Add to cart:** the button adds the chosen quantity, the cart pop-up shows the product, and "View cart" opens the cart.
43. **Product extras:** "The information" opens and closes, the image zooms in the lightbox, and the Tasting Set page hides its empty origin and roast blocks.
44. **Cart:** changing the quantity updates the totals, the remove icon deletes the line, and an empty cart shows the "Continue shopping" link.
45. **Checkout:** a test order with test card number 1 (Bogus Gateway) completes, delivery is free over £30 and £3.95 under it, and the confirmation email arrives.
46. **Contact form:** submitting without an email shows an error, a full submission shows the success message, and the email reaches the store's inbox.
47. **Footer newsletter:** signing up shows the success message, and the address appears in Customers with email marketing subscribed.
48. **Footer links:** every menu and policy link works, Get in touch shows hello@dripstercoffee.example, and the copyright year is correct.
49. **Footer social icons:** Facebook, Instagram, LinkedIn, TikTok and YouTube show in that order, each opens your real profile (not the placeholder homepage), hover turns them yellow, Tab shows a focus ring, and on a phone they wrap onto two centred rows.
50. **Theme editor, editing:** change a heading and an image on the homepage, and the preview updates without a reload.
51. **Theme editor, sections:** add, move, hide and remove a section, and add, reorder and delete blocks inside one (for example a carousel or Explore tile).
52. **Theme editor, scripts:** after moving the carousels and feature banner, their arrows still work in the preview.
53. **Theme editor, social links:** changing a link in Theme settings > Social media updates its footer icon, and turning off Footer > Show social media icons hides the row.
