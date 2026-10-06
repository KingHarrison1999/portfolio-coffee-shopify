# Dripster Coffee Co. Shopify Theme

A custom Shopify theme for Dripster Coffee Co., a specialty coffee roaster based in Bristol. Built as a portfolio project on top of Shopify's [Dawn](https://github.com/Shopify/dawn) theme (v16.0.0).

## Getting started

Requirements: [Shopify CLI](https://shopify.dev/docs/api/shopify-cli) and Node.js 18 or later.

```bash
npm install
shopify theme dev --store your-store.myshopify.com
```

## Scripts

| Command                | What it does                                  |
| ---------------------- | --------------------------------------------- |
| `npm run dev`          | Runs a local preview with hot reload          |
| `npm run check`        | Runs Shopify Theme Check                      |
| `npm run format`       | Formats the code with Prettier                |
| `npm run format:check` | Checks formatting without changing any files  |

## Structure

Standard Shopify theme layout: `assets/`, `config/`, `layout/`, `locales/`, `sections/`, `snippets/` and `templates/`.

## Licence

Based on Dawn by Shopify, released under the MIT licence. See [LICENSE.md](LICENSE.md).
