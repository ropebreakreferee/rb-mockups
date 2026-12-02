# rb-mockups

Clickable Phase 1 mockups of RopeBreak.net, built on the [rb-design](https://github.com/ropebreakreferee/rb-design) theme. Everything is static HTML pre-rendered from labelled sample data. Nothing here is a real schedule, source observation or claim.

Live site: https://ropebreakreferee.github.io/rb-mockups/ (published from the `gh-pages` branch).

## What is in it

| Screen | Path | Notes |
| --- | --- | --- |
| Home | `/` | Today's shows, week grid chart, a conflict example, latest changes |
| Broadcast Calendar | `/events/` | Agenda, month, week and day views, promotion and event-type filters, mini calendar, viewer time zone |
| Event detail | `/event/<slug>/` | Cited values, conflicts, announced card, how the card was built, change history, source agreement table. Variants: start-time, venue and network conflicts, Time TBA, cancelled, taped |
| Subscriptions | `/subscribe/` | One feed per promotion and a combined one. Sample `.ics` files in `/feeds/` follow the PRD rules for Time TBA and disputed times |
| Conflict explorer | `/conflicts/` | Open and resolved conflicts, chart by source and field |
| What changed | `/changes/` | Filterable change log |
| Sources | `/sources/`, `/sources/<id>/` | Freshness table and one page per source |
| Coverage | `/coverage/` | Grid by promotion and quarter |
| Membership | `/membership/` | Visitors against members, invite links, sign-in form, member preview that hides ads |
| Index | `/mockups/` | Every screen, grouped by requirement |

## Build and test

```sh
npm install
npm run build      # compiles rb-design, then renders site/
npm run serve      # http://localhost:4173
npm test           # link check, console errors, axe audit, behaviour checks
BASE=/rb-mockups npm test   # same, served under the GitHub Pages sub-path
```

`npm run demo` records a walkthrough video into `/opt/cursor/artifacts` (set `ARTIFACTS` to change it).

Layout:

- `vendor/rb-design/` is a copy of the theme at the commit in `vendor/rb-design/VERSION`. It is not edited here.
- `data/` holds the sample promotions, sources and events.
- `scripts/` holds the generator, page modules and tests.
- `assets/site.css` holds the few styles rb-design does not cover, plus the workarounds below.
- `assets/state.js` is the only script.

All links are relative, so the site works at the root and under `/rb-mockups/`.

## How state works without a server

GitHub Pages cannot run a server, so every calendar view is its own pre-rendered page: `/events/month/2026-12/`, `/events/week/<Monday>/`, `/events/day/<date>/` and `/events/agenda/<Monday>/`. The data covers 2026-11-01 to 2027-01-31, and the mock date is Wednesday, December 2, 2026.

`state.js` keeps the production URL contract working:

- `/events/?view=month&date=2026-12-15` redirects to the matching page.
- Promotion and event-type filters are plain checkboxes that rb-design hides with CSS. The script writes them to `?promotion=` and `?type=` and carries them across links.
- `?tz=` and a saved choice convert times on agenda and event pages. Grid views stay in Eastern time.
- Without JavaScript every view, filter, popover, citation and the navbar still work.

## Deviations from the PRD and design system

- rb-design follows the OS for light and dark mode, so there is no dark-mode toggle.
- `state.js` also handles the viewer time zone and a copy-citation button on event pages.
- Ads load only with JavaScript in production, so the placeholder says so. Members never see them.
- Archived copies of source pages are not served publicly, so source pages only describe them.
- The `.ics` files and the `Subscribe` links use sample addresses.

## rb-design workarounds

These live at the end of `assets/site.css` and can be deleted once fixed upstream (rb-design issues #12, #14 and #15):

- Calendar chips in the month view are 20px tall, below the 24px target size. They get `min-height: 1.5rem`.
- `.is-past`, `.is-cancelled` and the dimmed `.calendar-event-meta` use opacity, which drops text below 4.5:1. They use a filter instead.
- Outside days in the mini calendar use `--bs-secondary-color` at full opacity.
- Citation markers get a 24px minimum size.
- Filter labels and footer links get padding to reach 24px.

## Test coverage

`npm test` checks every internal link and anchor, unique ids and one `h1` per page, console errors and horizontal overflow at 390, 768, 1280 and 1536px, an axe audit (WCAG 2.2 AA and best practice, including target size) in light and dark mode at 390 and 1280px, and a 24px tap-target sweep. It also checks view redirects, filters, view switching, popovers, time zones, the no-JavaScript paths and the `.ics` files.
