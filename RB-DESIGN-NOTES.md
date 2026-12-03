# Notes for rb-design from the MVP mockups

December 3, 2026. Written while building the mockups in `site/` against rb-design `baa2e59` and the PRD on `ropebreakdotnet-docs` `main` (`e796af1`).

Two lists:

- **N — new requirements for rb-design.** Components or rules the MVP needs that rb-design does not have. Each has a working proposal in `site/assets/proposed.css` and is shown on `site/components.html`.
- **Q — unclear or undecided.** Things the PRD does not settle, or where rb-design and the PRD disagree. Most need the owner or a docs change; a few are design calls flagged for review.

Numbers match the yellow notes on each mockup page.

## Where rb-design contradicts the PRD today

These are fixes in rb-design, not open questions. The PRD wins (see the docs README).

| # | In rb-design | PRD rule | Fix |
| - | ------------ | -------- | --- |
| C1 | Citations docs show an **"Archived copy"** link in every source item (`components/citations.html`, `cited-values.html`) | "Archives are never served publicly"; operators open them from the admin | Drop the archived-copy link from the public examples; the meta line keeps the observed date only. The mockups use "Observed {date}" |
| C2 | Showcase has a **"Submit a correction"** form | F47 is Trash; nothing is fixed by hand, and there is no review queue | Remove the form from the showcase, or replace it with an example that fits (a feed-subscribe block) |
| C3 | Calendar filters are **checkboxes that hide events client-side** | "Filters (promotion, event type) and the date in view are in the URL" (R1) | Document a GET-form filter pattern as the primary one (N11). The CSS-only filter can stay for non-URL uses |
| C4 | A cited agenda row must be an `<article>`, but the docs' plain agenda rows are links | Every calendar field is cited (R6) | Document "title is the link" for cited agenda rows (done in the mockups) |
| C5 | `site.webmanifest` has no `start_url`, `scope`, `display: standalone` or `id` | Installs to the iPhone home screen and behaves like an app (R7) | Add them (`display: standalone`, `start_url: "/"`, `scope: "/"`). Also check `icon-maskable-512.png` exists in every consumer |
| C6 | Time grid always draws an end time (`--bs-calendar-end` required) | "An entry's length comes only from a source. With no stated length, the entry has a start and no duration" (R3) | Add a start-only chip (N2) |
| C7 | Time grid's all-day row is labelled "All day" | A dated broadcast with no time is "Time TBA", not all-day, on the site | Let the label be set; the site uses "Time TBA" |
| C8 | Brand overview says the era is 1985–2002, and examples use WWF and WCW events | Coverage is AEW at the beta, and pages never imply promotions we don't cover | Fine for brand docs, but site templates must not borrow those examples. No change needed; noted so nobody copies them |

## N — new requirements for rb-design

### N1. Small conflict marker ("give")

The PRD's "How much give a conflict has": when sources agree on the broad part and differ on the fine part, show the agreed part as the value with a **small marker** that reveals the finer values and their sources on **hover, keyboard focus and tap, without JavaScript**. rb-design has only the full conflict (`.cite-conflict`).

Proposal (`.cite-give`, `.cite-give-marker`, `.cite-give-preview`):

- A ≈ glyph in a dashed warning-tinted box, 24×24 hit area, after the value's normal cite marker.
- Hover and focus show a CSS-only preview listing each finer value and its sources.
- Click/tap opens a `.cite-popover` (Popover API) with each finer value and its own cite marker. The wrapper also carries `.cite` so rb-design's popover, phone-sheet and fallback styles apply.
- Without the Popover API: should fall back to inline text like `.cite` does ("city: Cincinnati (Cagematch); Dayton (ProFightDB)"). Not built in the proposal.

Needs from rb-design: final glyph (≈ is a placeholder), colour (warning-subtle may read as too alarming for something meant to be "discovered, not put in the reader's face"), the no-Popover fallback, forced-colours check, and the rule for where it sits relative to the cite marker.

### N2. Calendar states

| State | Proposal | Used on |
| ----- | -------- | ------- |
| Time TBA | `.badge-tba`: dashed outline badge. In the time grid, the all-day row is relabelled "Time TBA" | Month (`TBA` time), week/day (all-day row), agenda, event pages |
| No longer listed by {source} | `.badge-unlisted` plus `.is-unlisted` (hatched, slightly faded) on the chip/row. Not "cancelled": no strike-through | Month, agenda, ICS text |
| Disputed start time | Agenda/event: full `.cite-conflict`. Month chip: earliest time with an asterisk and a legend line (Q4) | All views |
| Start only, no stated length | `.is-start-only`: short fixed height, no bottom border, fades out at the bottom | Week, day |
| Cancelled (only on an explicit source claim) | rb-design's `.is-cancelled` + cited `Cancelled` badge; event stays on its day | Agenda |
| Pre-show | Existing `Pre-show` badge with citation; own colour (secondary) | Agenda |
| Grouped services | One chip/row per event and start time, services listed (`TBS · HBO Max`), each service's own end time in the meta line (Q3) | All views |

### N3. Ad slots

`.ad-slot` (reserved size, "Advertisement" label, hatched so it cannot pass for content), `.ad-wrap` spacing, `.ad-slot-rect` for 300×250 on phones, and `.ad-anchor` for the phone anchor-bar experiment. Sizes are placeholders until a provider is chosen. See Q15 for the no-JS reserved-space contradiction.

### N4. Tip jar

`.tip-jar`: a small gold button-style link in the footer's Support column, under Shop and Membership, with one line saying what it is. It does not float or stay fixed on screen. Shown to everyone, members included. Needs a final treatment (gold fill vs. gold outline on the navy footer).

**PRD change needed:** R8 / F65 say "small tip jar link in the bottom corner". The site owner has decided it goes in the footer and does not float, so those lines should read "in the footer".

### N5. Licensed image and no-image states

- `.figure-licensed`: image with licence or public-domain status, author and source link **beside it** (R6, information policy). The licence/author are themselves claims, so the caption carries a cite marker.
- `.img-none`: deliberate empty state with initials and "No licensed image". About half the roster starts without a photo, so this must look designed, not broken.
- Needs: crop rules (portrait 4:5 for people, 16:9 for events, 1:1 for teams), and the short-attribution form for grid tiles (Q10).

### N6. Coverage note

`.coverage-note`: one line on every page ("Covers AEW only during the public beta… What we cover"), linking to Coverage. Required by the non-functional requirements. Placement in the mockups: above the footer on every page, and in the calendar.

### N7. Calculated value disclosure

The PRD requires every calculated value (reign length, Time TBA, times in the viewer's zone, agreement markers…) to "show the cited inputs it comes from". rb-design has nothing for this. Proposal: `.calc-value` + `.calc-marker` ("f(x)") opening a popover that lists the inputs. Needs a better glyph and wording that a fan understands.

### N8. Where to watch, affiliates

`.watch-list` rows (service, detail, action) and `.badge-affiliate` ("Affiliate link"). Paying affiliates are listed first and labelled; every service a source names is listed. The primary button style goes to affiliate rows only, which is a design call (it may read as favouring a service: Q-adjacent, see Q21).

### N9. Roster grid

`.roster-grid` / `.roster-tile`: responsive photo grid with stretched links. Mix of licensed photos and `.img-none` tiles.

### N10. Site header with search

Search on every public page (R13). The showcase navbar has a search form but no pattern for: search inside the collapsed phone menu (mockups put it there, so phones need two taps to search), a search icon button, and the result page's grouped list with "matched alias" (`.result-alias` with `<mark>`). Consider a search field that stays visible on phones.

### N11. Filter form in the URL

`.filter-bar` inside a `<details>`: promotion and type checkboxes, GET submit ("Apply"). Promotions not yet covered are shown disabled with "(later)". Needs: how the summary line describes the active filters, and whether ROH/WWE/TNA/NWA should be shown at all before they're covered (Q22).

### N12. Verified badge (M9)

`.badge-verified`: gold with a check. Only for accounts made from an owner's invite link.

### N13. Gap row in lineage tables

`.row-gap-vacant`: hatched, italic row for a stretch no source records a reign. The wording must only say what sources say ("No reign recorded by any source"; "One source calls the title vacated").

### N14. Claim qualifier label

`.q-label`: tiny outlined uppercase label after a value: **Billed**, **Storyline**, **Real life** (schema qualifiers).

### N15. Things rb-design will need soon after the MVP

Not mocked, but on the M3b roadmap and dependent on rb-design: chart styles and colour tokens for server-rendered SVG charts in light and dark (TR6), share-card templates (F51; marketing's "Card rules" already exist), freshness labels (F27), and the conflict explorer list (F24).

## Q — unclear or undecided

**Calendar**

- **Q1. What is the home page?** The PRD gives home only an ad rule ("one, below the calendar"); Tonight (F1) and the countdown (F3) are Maybes. The mockup's home is the next seven days of the agenda, the next PPV as a plain row, explore links and an install hint. Is home `/events` itself?
- **Q3. One entry per broadcast, or per event?** "Each service's listing is its own broadcast." Drawing one chip per service made Wednesday Dec 2 unreadable (three lanes). The mockups group same event + same start time into one chip listing every service, drawn to the latest stated end, with each service's own end in the meta line. Separate start times stay separate. Does grouping count as "adjusting" a broadcaster's listing? ICS feeds also need an answer: one entry per service or one per event-time?
- **Q4. How does a month chip show a disputed time?** A chip has room for one time. The mockup shows the earliest with an asterisk (the ICS rule), which risks looking like a choice. Alternative: "7p/8p" or "?".
- **Q22. Week starts Monday (rb-design default) or Sunday (US convention)?** Mockups use Monday. Also: should uncovered promotions appear (disabled) in filters?
- **Colour coding.** Event colour can encode one dimension. The mockups encode event type (weekly navy, special info, PPV gold solid, pre-show secondary). Once five promotions are covered, filters need promotion too; should colour switch to promotion?
- **Time-grid hour range.** Mockups show 5 PM–midnight ET. The server should widen it when a listing falls outside (an afternoon-ET PPV from Liverpool). Confirm.

**Integrity**

- **Q5. When is a near-miss a small conflict vs a full one?** e.g. match durations 14:52 vs 14:25. The PRD leaves it to each field's tolerance rule; design needs the list of fields that can show ≈ so the marker is used consistently.
- **Q6. Values the mockups wanted that are not on the allowed list of calculated values:** a broadcast's length from its stated start and end (HBO Max gives end times, not lengths); "x% of fields stated by more than one source" on Coverage; counts of records on a promotion page. Add them, or confirm the plain counts are not "calculated values".
- **Q7. Title tables.** Whose reign number is shown when only some sources number reigns? Are "days held" shown when one of the dates is disputed (mockup: no, "Disputed")? Order: newest first (mockup) or oldest first?
- **Q14. A key to the marks.** Fans will meet the quote mark, Conflict, ≈, Time TBA and f(x). The mockups add a "How sources work" page linked from every citation popover. Not in the PRD; Source pages (F26) are M3b. OK to add at M3?

**Records and images**

- **Q8. What heads a person page?** Person and Character are separate records, and no source profiled so far states legal names. The mockup titles the person page with the current billed ring name. Confirm.
- **Q9. Characters outside coverage.** Should an AEW-only site publish a character page for a gimmick used only in WWE (Dean Ambrose)? R13 search matches every alias, which suggests yes.
- **Q10. Attribution in grid tiles.** Is "CC BY 2.0 · author" with a link to the person page enough for CC BY-SA attribution on roster tiles, or does every tile need the full credit?
- **Q2. What a promotion page holds.** Search returns promotions (R13), but no page content is specified.

**Search**

- **Q11. Misspelling results.** "Jon Moxly" finds Jon Moxley. Should the page say "Close match" (mockup) or "Showing results for Jon Moxley"? The PRD says search never suggests a name no source gives; a "did you mean" would be fine since the name exists.

**Ads and money**

- **Q12. Ads on pages the policy table doesn't list:** search with no results, calendar feeds page, How sources work, offline page. Mockups show none on these.
- **Q15. No-JS reserved space.** "Ads load only with JavaScript; without it the page has no ads" vs "every ad slot has its space reserved before the ad loads". Reserving in the HTML leaves an empty hatched box for no-JS visitors. Proposal: the slot is in the HTML but collapsed (`display: none`) until a tiny inline class flips it on before first paint, which is itself JS. Needs engineering + design agreement.
- **Q21. Affiliate emphasis.** Placing paying affiliates first is decided; giving them the filled primary button as well is not. Mockup does both; may be too much.
- **Q20. Tip jar on the paywall page** and sign-in page: shown or not? Mockups hide it on both.

**Feeds**

- **Q13. ICS text.** Where does "disputed" go: SUMMARY (visible in every calendar app) or DESCRIPTION only? Mockup proposes DESCRIPTION with every stated time and its source. Also the exact wording of a "no longer listed" entry.

**PWA**

- **Q16. Offline behaviour** is not specified. Mockup proposes caching the agenda and recently viewed pages and an offline fallback page (JS-on installs only).

**Membership (M9)**

- **Q17. Is membership in the MVP?** The roadmap puts it at M9, after the database gate; the monetization section says "MVP: membership turns off ads". The mockups include it as a separate group. Which is right?
- **Q18. Account recovery with no email.** Email and push are "trashed for good", but password sign-in needs a reset path. Options: recovery codes shown at sign-up, sign-in via the payment provider, or passkeys (need JavaScript). Owner decision.
- **Q19. Invite link errors.** Used, expired and revoked links each need a page. Wording not specified.

**Theme**

- **Dark mode.** rb-design supports it; the PRD doesn't say whether the site follows the OS setting. Mockups are light only; `components.html` has a dark check of the new pieces.
