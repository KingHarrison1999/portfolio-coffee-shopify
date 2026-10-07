# CLAUDE.md

## Project

A custom Shopify theme for Dripster Coffee Co., a specialty coffee roaster based in Bristol. It is a portfolio piece built on Shopify's Dawn theme (v16.0.0). Dawn's git history was removed, so this repo does not track upstream.

## Design reference

The layout and structure of this theme are based on darkwoodscoffee.co.uk, which has been imported into Figma as a layout reference. Figma links for each page will be provided as each page is built.

- **Match closely:** page structure, section order, spacing and layout.
- **Never use** its images, text, logo or brand name. All copy comes from `content/`, and images are placeholders until brand photography exists.
- **Colours and fonts** come from `BRAND.md` (not created yet). Until it exists, use neutral placeholder values and do not copy the reference site's colours or fonts.
- Map design tokens (colours, fonts, spacing) to theme settings in `config/settings_schema.json` and Dawn's colour schemes where possible, not hardcoded values.

## Rules

1. **Every section must stay editable in the Shopify theme editor.**
   - All merchant-facing content (text, images, links, colours, toggles) goes in the section `{% schema %}` as settings or blocks. Never hardcode copy or images in Liquid.
   - Give every section a `presets` entry so it can be added from the editor, unless it is a fixed section on purpose.
   - Use blocks for repeatable items so merchants can add, remove and reorder them.
   - Include `{{ block.shopify_attributes }}` on block wrappers so the editor can select them.
   - Any JavaScript must handle the editor events (`shopify:section:load`, `shopify:section:unload`, `shopify:block:select`) so sections work after being re-rendered in the editor.
2. **UK English** everywhere: copy, setting labels, comments and docs (colour, favourite, organise, centre, licence as a noun).
3. **No em dashes** (the long dash character) in any copy, labels, comments or docs. Use a comma, colon, full stop or brackets instead.

## Conventions

- Prefer creating new files (for example `sections/cb-hero.liquid`, `assets/cb-*.css`) over heavily editing Dawn's core files. This keeps the custom work easy to find.
- Put translatable strings in `locales/en.default.json` and schema labels in `locales/en.default.schema.json`.
- Run `npm run check` (Theme Check) and `npm run format` before committing.
- Preview locally with `shopify theme dev`.

## Commands

These keep commands matching the allow list in `.claude/settings.json`, so they run without a permission prompt.

- Always use the Bash tool, not PowerShell.
- Run every command from the project root. Never add a `cd` prefix.
- Run git commands as separate, simple commands: `git add`, then `git commit -m "..."`, then `git push`. Do not chain them with `&&` or `;`, and do not use heredocs for commit messages.
