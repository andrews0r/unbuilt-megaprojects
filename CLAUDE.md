# Unbuilt Megaprojects

Static site: a map and list of 502 projects that never started or were never finished. No framework, server or database.

## Files
- `docs/index.html`: the page, its styles and its script. Edit it directly. The last style block is the current theme and overrides earlier ones.
- `docs/data.js`, `docs/geo.js`: generated. Do not edit.
- `data/projects.json`: the data. Edit this, then run `npm run build`.
- `scripts/build.mjs`: checks the data, projects coordinates, writes the generated files and refreshes the counts in `index.html` (`<span data-count="...">`).
- `data/source/`: the owner's original audit files. Reference only. Do not edit.

Run `npm install` once, then `npm run build`. `npm start` serves the site locally.

## Fields in projects.json
Empty fields are left out.

| Field | Meaning |
|---|---|
| `id` | Used in the page address, such as `#cape-wind`. Keep it stable |
| `name`, `place`, `what_it_was`, `what_happened` | Display text |
| `coordinates` | List of routes. Each route is a list of `[longitude, latitude]`. One point is a dot |
| `region` | `us`, `eu`, `world` or `off` (space, or no single place) |
| `group` | `n` never started, `s` started then stopped |
| `furthest_stage` | 0 idea, 1 studied, 2 design or review, 3 approved or contracted, 4 work began |
| `status` | `gone` abandoned before construction (from the audit), `said` reported cancelled, `repl` replaced, `hold` on hold, `idea` concept only, `live` may still go ahead, `part` work began |
| `outcome` | Label for the end year: cancelled, stalled, rejected and so on |
| `type`, `cause` | Allowed values are listed in `scripts/build.mjs`, labels in `index.html` |
| `cost_millions`, `currency` | Estimate quoted at the time, in millions |
| `cost_usd_millions` | Rough conversion, used for sorting |
| `cost_is_minimum` | Shown as "At least" |
| `source_reviewed` | A source someone has checked, often as an extract and not the full document |
| `link_unreviewed` | A lead nobody has checked. The page shows "Not checked yet" |

## Data rules
- Move a link from `link_unreviewed` to `source_reviewed` only after opening it and confirming that it supports the entry.
- Never invent a cost, date or source. Leave the field out.
- Do not call the dataset "verified". 181 of 502 entries have a reviewed source.
- Many short descriptions, map positions and end years were written from general knowledge and need checking.

## Design
- Matches appliedtheory.si: light grey page, Inter, thin lines, small corners, dark red accent.
- Yellow is only for map land and timeline bars.
- Dashed lines mean never started, solid lines mean work began, dark red marks the selected project.
- Light mode only. Check changes at 390 px and 1280 px wide.
- Copy is plain and short. No marketing phrases.

## Open tasks
- Check the 321 unreviewed entries.
- Decide on 6 entries that are funding awards or contracts, not construction: `moderna-h5-vaccine-awards`, `vaxgen-anthrax-vaccine`, `burnaby-hospital-phase-2`, `barda-mrna-vaccine-projects`, `project-nextgen-vaccine-awards`, `nih-research-grants`. Removing all 6 leaves 496, so the "500+" title would have to change.
- 10 entries have estimates under $500 million.
- In the project card, "Same cause" shows the four most expensive projects. Similar type or region first would be more useful.
- Live at https://megaprojects.appliedtheory.si since 29 December 2026: GitHub Pages from `docs/` (repo andrews0r/unbuilt-megaprojects), CNAME in `docs/`, HTTPS enforced. The page carries description and preview tags, JSON-LD (WebSite and Dataset), a content security policy in a meta tag (GitHub Pages sets no headers), `404.html`, `robots.txt`, `sitemap.xml`, and the Applied Theory analytics tag (`docs/analytics.js`, skipped on localhost). The site stands on its own: no Applied Theory wordmark or link on the page.
