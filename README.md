# rb-mockups

UI mockups for [RopeBreak.net](https://github.com/ropebreakreferee/ropebreakdotnet-docs/), built with [rb-design](https://github.com/ropebreakreferee/rb-design) (rb-bootstrap).

## What's here

| Path | What it is |
| ---- | ---------- |
| `site/` | The mockups: static HTML, no JavaScript. Open `site/index.html` for the list of screens |
| `site/assets/rb-design/` | Compiled rb-bootstrap CSS and fonts from rb-design `baa2e59` |
| `site/assets/proposed.css` | Components the MVP needs that rb-design doesn't have yet (proposals) |
| `site/assets/mockup.css` | Mockup-only scaffolding (banner, yellow notes) |
| `src/` | Python that generates `site/*.html` |
| `RB-DESIGN-NOTES.md` | New requirements for rb-design, contradictions with the PRD, and open questions |

## Scope

Every screen the public beta (M3) needs: the Broadcast Calendar in all four views, event pages, calendar feeds, search, ads, shop link and tip jar. Also the AEW record pages it stands on (D1–D3: wrestler, character, team, roster, titles, match, coverage), and the M9 membership screens the PRD calls part of the MVP.

All data is sample data. Names other than Jon Moxley's are invented, and every page carries a "mockup" banner.

## Build

```bash
python3 src/build.py
```

To update the theme, run `npm ci && npm run build:css` in rb-design and copy `dist/rb-bootstrap.css` and `dist/fonts/` into `site/assets/rb-design/`.
