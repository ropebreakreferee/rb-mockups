# Notes for rb-design from the mockups

December 3, 2026. Written while building the mockups in `site/` against rb-design `baa2e59` and the PRD on `ropebreakdotnet-docs` `main` (`e796af1`).

Two lists:

- **N — new requirements for rb-design.** Components or rules the MVP needs that rb-design does not have. Each has a working proposal in `site/assets/proposed.css` and is shown on `site/components.html`.
- **Q — unclear or undecided.** Things the PRD does not settle, or where rb-design and the PRD disagree. Most need the owner or a docs change; a few are design calls flagged for review.

Numbers match the yellow notes on each mockup page. N1–N16 and Q1–Q23 come from the MVP screens; N17–N26 and Q24–Q46 from the later-feature screens (M3b to P2), listed in their own groups on `index.html`.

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
- The hover preview is anchored to its own marker (`anchor-scope` + `position-try-fallbacks: flip-inline`), so it flips left near the right edge and never widens the page. It is clamped to `100vw - 2rem` where anchor positioning is missing.
- Phones (under 576px) get no hover preview: a tap opens the bottom sheet, which has room. The review found the preview running off a 390px screen.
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
| Short broadcast (under 45 min) | `.is-short`: one line, "11p · Collision · TBS". The three-line chip lost its time and network at 30 minutes | Week, day |

Phones also need rules rb-design doesn't have:

- **Month view when the grid is under 36rem.** rb-design's chips shrink to 5px bars (its own `@container calendar-month (width < 36rem)`) that hide the time, the disputed `*`, TBA and "no longer listed", which breaks "conflicts always visible". Proposal: the grid keeps a dot per day with broadcasts, and a list below it (`.calendar-month-list`) gives every broadcast with its time and state. The switch must use the same container width as rb-design's, not a screen width: a first version keyed to 576px screens left bars with no list at 576–609px.
- **Agenda under 26rem.** Badges wrap under the row instead of squeezing the title into a narrow column (container query on `calendar-agenda`).
- **Week view on phones.** Only two or three days fit, so the grid scrolls sideways. `scroll-initial-target: nearest` on today's column opens it at today with no JavaScript (Chromium; other browsers open at Monday). A phone-only line says the week scrolls and links to Day and Agenda.
- **Overlapping listings in the week grid.** A grouped chip is drawn to the latest stated end but takes a lane only up to the earliest one, so Collision at 10:00 isn't pushed into a half-width lane by HBO Max's 10:15 end for Dynamite.

### N3. Ad slots

`.ad-slot` (reserved size, "Advertisement" label, hatched so it cannot pass for content), `.ad-wrap` spacing, `.ad-slot-rect` for 300×250 on phones, and `.ad-anchor` for the phone anchor-bar experiment. Sizes are placeholders until a provider is chosen. See Q15 for the no-JS reserved-space contradiction.

Rules the review added:

- **A slot must be at least its creative's size.** At 320 the page gutters left 296px for a 320×100 ad. On phones the slot now runs edge to edge (`.ad-wrap { margin-inline: calc(50% - 50vw) }`); the anchor bar has no side padding. Inside a padded box (`.ad-contained`) it stays in the box, and `html { overflow-x: clip }` on phones stops a scrollbar-width sideways scroll.
- **A 728×90 slot can't sit in an 8-column layout.** At 1024 home's 8/12 column is 661px wide. Leaderboards go in full-width rows; home's moved below the two columns.
- **The hatching must survive dark mode.** It is now drawn with `color-mix()` from the text colour, so it stays visible on both themes.
- **With the anchor bar, `scroll-padding-bottom`** keeps keyboard focus from landing under it.

### N4. Tip jar

`.tip-jar`: a small gold button-style link in the footer's Support column, under Shop and Membership, with one line saying what it is. It does not float or stay fixed on screen. Shown to everyone, members included. Needs a final treatment (gold fill vs. gold outline on the navy footer).

**PRD change needed:** R8 / F65 say "small tip jar link in the bottom corner". The site owner has decided it goes in the footer and does not float, so those lines should read "in the footer".

### N5. Licensed image and no-image states

- `.figure-licensed`: image with licence or public-domain status, author and source link **beside it** (R6, information policy). The licence/author are themselves claims, so the caption carries a cite marker.
- `.img-none`: deliberate empty state with initials and "No licensed image". About half the roster starts without a photo, so this must look designed, not broken. The first version (dashed border, initials in the border colour) read as an empty slot; it now has a filled background, a solid border and gold initials.
- On phones a lead image is capped at 40% of the screen height (`.lead-media`), so the name and facts stay on the first screen. On event pages the image comes after the name on phones.
- Every licence caption carries its own citation, roster and match tiles included, and links the licence.
- Needs: crop rules (portrait 4:5 for people, 16:9 for events and titles, 1:1 for teams), and the short-attribution form for grid tiles (Q10).

### N6. Coverage note

`.coverage-note`: one line on every page ("Covers AEW only during the public beta… What we cover"), linking to Coverage. Required by the non-functional requirements. Placement in the mockups: above the footer on every page, and in the calendar.

### N7. Calculated value disclosure

The PRD requires every calculated value (reign length, Time TBA, times in the viewer's zone, agreement markers…) to "show the cited inputs it comes from". rb-design has nothing for this. Proposal: `.calc-value` + `.calc-marker` ("f(x)") opening a popover that lists the inputs. Needs a better glyph and wording that a fan understands.

The popover must be an rb-design `.cite-popover` inside a `.cite` wrapper, not a popover of its own. The first version centred itself on screen, had no phone bottom sheet and picked up the monospace, right-aligned type of the table cell it sat in. Reusing `.cite-popover` gives it the anchoring, the type reset and the sheet; only its accent colour differs.

**Time TBA** is on the allowed list of calculated values, so its badge carries f(x) too: "A broadcaster lists the date [cite]. No source states a start time yet."

Every input inside the popover carries its own citation ("Won Aug 30, 2026 [cite]"); a calculated value is only as good as its cited inputs.

The agenda used to show "(135 min)" for HBO Max, worked out from its start and end. That's a calculated value not on the allowed list, so HBO Max rows now show its stated end ("to 10:15 PM", cited) and only TBS and TNT, which state lengths, show minutes (Q6).

### N8. Where to watch, affiliates

`.watch-list` rows (service, detail, action) and `.badge-affiliate` ("Affiliate link"). Paying affiliates are listed first and labelled; every service a source names is listed. The primary button style goes to affiliate rows only, which is a design call (it may read as favouring a service: Q-adjacent, see Q21).

### N9. Roster grid

`.roster-grid` / `.roster-tile`: responsive photo grid with stretched links. Mix of licensed photos and `.img-none` tiles. Two columns at any phone width (`minmax(min(9.5rem, calc(50% - .5rem)), 1fr)`); a fixed 9.5rem minimum dropped a 320 phone to one 430px-tall tile per row. Name above credit, so names line up across a row whether or not a tile has a photo.

### N10. Site header with search

Search on every public page (R13). The showcase navbar has a search form but no pattern for: search inside the collapsed phone menu (mockups put it there, so phones need two taps to search), a search icon button, and the result page's grouped list with "matched alias" (`.result-alias` with `<mark>`). Consider a search field that stays visible on phones.

Below `lg` (wherever the collapsed menu is used, not just on phones) the search field must be 16px and 44px tall with a 44px button: the `form-control-sm` version was 14px, which makes iOS zoom in when it's tapped. The menu toggler and menu links are 44px tall. The placeholder must fit a 320 phone ("Wrestler, title or show").

### N11. Filter form in the URL

`.filter-bar` inside a `<details>`: promotion and type checkboxes, GET submit ("Apply"). Promotions not yet covered are shown disabled with "(later)". Needs: how the summary line describes the active filters, and whether ROH/WWE/TNA/NWA should be shown at all before they're covered (Q22).

### N12. Verified badge (M9)

`.badge-verified`: gold with a check. Only for accounts made from an owner's invite link.

### N13. Gap row in lineage tables

`.row-gap-vacant`: hatched, italic row for a stretch no source records a reign. The wording must only say what sources say ("No reign recorded by any source"; "One source calls the title vacated").

### N14. Claim qualifier label

`.q-label`: tiny outlined uppercase label after a value: **Billed**, **Storyline**, **Real life** (schema qualifiers).

### N15. Things rb-design will need soon after the MVP

Now mocked: see N17–N26 below (charts, share cards, freshness, the conflict explorer and the rest).

### N16. Layout rules the review turned up

From the review at six screen sizes (320 to 1920):

- **Footer at the bottom of short pages.** `body` is a flex column with `min-height: 100dvh`; `main` grows. Short pages left a cream band under the footer at 1440 and up.
- **44px controls on phones.** Bootstrap's 38px buttons and fields are under Apple's 44px; radios and checkboxes get a 44px row. Citation markers already meet the 24px floor through rb-design's `::after` hit area.
- **Wide data tables.** Values stay on one line (`.table-nowrap`, with `.cell-wrap` for prose cells) and the table scrolls. Letting cells wrap broke "8:00 PM ET" over three lines and lengths letter by letter. A one-line hint (`.table-scroll-hint`) shows only when the table really scrolls, at any width, using a `scroll-state(scrollable: inline)` container query (below 768px where that isn't supported). Rows that span the table (gaps, conflicts) keep their text in view with a sticky `.span-note`. `.table-responsive` must be `position: relative`, or screen-reader-only text inside it escapes the clip and widens the page.
- **A marker never starts a line alone.** After plain text, the last word and the marker share a no-wrap span. After a link that doesn't work in Chrome, which breaks before the marker even inside a no-wrap span when the link may wrap; instead the link reserves the marker's width at its end (`.cite-glue::after`) and the marker pulls back into it (`.cite-pull`). The mockups apply this to every page when it's built; rb-design should offer it as part of `.cite`.
- **A conflict value is one inline span.** rb-design's `.cite-conflict-value` is `inline-flex`, which drops a space that sits directly inside it ("8:00 PMET"). Its content needs a plain inner span.
- **Footer links and other stacked links on phones** get a 40px row; the filter toggle (`<summary>`) is 44px.
- **rb-design's citation popover can fall off the bottom** of a short window between 576 and about 720px, when neither its left nor right span fits and it can't flip. Proposal: add centred `top` and `bottom` as last fallbacks (`position-try-fallbacks: flip-block, flip-inline, flip-block flip-inline, top, bottom`). Applied in `proposed.css` until rb-design has it.
- **"Not stated" and "None" look absent, not like links** (`.absent`: italic, secondary colour).

## N — later features (M3b to P2)

Each has a proposal in `site/assets/proposed.css` under "LATER FEATURES" and is used on the later-feature screens.

### N17. Chart module (TR6)

`charts.html`, `event-announced.html`, `title-lineage.html`, `wrestler-full.html` and others.

- **Two renderers.** Timelines and columns are inline SVG (`.chart-svg`, viewBox 960 wide). Rankings and distributions are HTML bars (`.chart-bars`), because SVG labels shrink with the chart and can't be read at 320px. TR6 says SVG; Q24 asks whether HTML bars are allowed.
- **Phones.** The SVG sits in `.chart-scroll` and keeps a minimum width (40rem, 48rem below 768px with larger type), scrolling sideways like a wide table. HTML bars put the bar under its label below 576px.
- **Every mark is a link** (`<a>` around each `rect` or `circle`, with a `<title>`) to the record behind it. The citations live in a closed **Data and sources** table under each chart, so no source text crowds the marks.
- **Conflicts are hatched amber** (an SVG pattern per chart; a CSS gradient for HTML bars and legend keys). A disputed date is drawn as the range between the stated values. A vacancy is a dashed empty box (`.mk-gap`); a "no longer listed" item is muted.
- **Tokens:** four series colours (`--chart-a` navy, `-b` gold, `-c` red, `-d` light blue), a muted grey, gridlines and a "today" line. rb-design should define these for dark mode too.
- **Chrome:** title, a "Share this chart" link (F51), legend (`.chart-legend`), caption, and the data table. Each chart is a `figure`; the SVG has `role="img"` with `title` and `desc`.
- **Coverage grid** is a shaded table (`.coverage-grid`), not SVG: it is a table of words.

### N18. Trust labels

`.fresh` (F27: "Checked 2 hours ago", green dot; amber `.is-stale`), `.badge-taped` (F6, always with its cited taping date), `.badge-live`, `.badge-single` ("One source": a dashed outline, used for single-source announced matches and live results), `.badge-media` (article, video, podcast, press release).

### N19. Copy citation (F29)

A link-styled button opening an rb-design `.cite-popover` with the formatted citation in a selectable block (`.copy-cite-text`, `user-select: all`). Without JavaScript you select it; with JavaScript a Copy button is added. Format: the fact, its sources with observed dates, the RopeBreak.net URL and retrieval date. On event pages it sits in a **trust bar** under the title with freshness, What changed and Share.

### N20. Change log (F25)

`.change-log`: a vertical rule with a dot per entry. Plain dot for a change, amber for a conflict opening, dashed for "no longer listed". `del` and `ins` show old and new values.

### N21. News list and mentions (R10, R11)

`.news-list` rows (media badge, source, time, headline link, mentions) and `.mention-list` pills (entity name plus kind, 44px tall on phones). Each mention is a cited claim, so each pill carries a marker on the item page; in lists they don't (same question as Q23).

### N22. Live results and spoiler shield (F8, F7)

`.live-feed` (time column and result). `.spoiler-shield` is a `details` with a dark summary ("Results are hidden. 3 results so far.") and a Show results button; it opens to the normal feed. The shield is a cookie setting, so a plain form turns it on or off.

### N23. Member-opinion zone (TR9)

`.member-zone`: a dashed cream panel labeled **Member opinion**, always last on the page and below every cited field. It holds the rating (`.stars` to show, `.rating-input` radios styled as stars to enter, 44px targets), the rating distribution (plain HTML bars, no rank numbers) and comments (`.comment-list`, an "Error report" badge, a hidden-comment stub). Verified badge (N12) appears beside names.

### N24. Share card (F51)

`.share-card`: 1200×630 proportions, navy with a gold rule, sized in container units so the preview scales. Variants: event, disputed (shows both times and a "Start time disputed" badge: a card never picks a value) and chart. Marketing's card rules should be checked against it. `.code-block` for JSON-LD and API samples.

### N25. Countdown and same-night flag (F3, F2)

`.countdown` (large number, rendered on the server as a calculated value, ticks only with JavaScript) and `.overlap-flag` ("Same night as …") placed under the agenda row's meta. It does not go in the badge column, which squeezes the title.

### N26. Embeds (F54, F55)

`.embed-frame` (widget preview with a header linking back) and `.bot-post` (a Discord message preview). Links in the widget open the site in the top window.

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
- **Q20. Tip jar on the paywall page** and sign-in page: shown or not? Mockups hide it on both, and both pages' notes ask.

**Citations**

- **Q23. Calendar chips and search results have no citation markers.** Agenda rows cite every field; month, week and day chips (no room) and search result lines ("Wrestler · AEW", "portrayed by Jon Moxley") do not. Is a chip or a result line exempt because it links to a page where every field is cited, or does it need a marker?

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

**Later features (M3b to P2)**

- **Q24. Charts as HTML.** TR6 says charts are SVG. Rankings and distributions are mocked as HTML bars so their labels stay readable on phones, and the PNG share renderer would need to draw them too. Allowed?
- **Q25. Site-wide "What changed".** F25 is per record. Is there an all-records feed (mocked as a tab), and how is it filtered and paged?
- **Q26. Does a conflict ever close?** When a source corrects itself so all sources agree, does the conflict leave the explorer, and does What changed log "conflict closed"?
- **Q27. Failed checks on source pages.** Mocked as public (a hidden failure would make the freshness label misleading). Owner's call.
- **Q28. On this day: which facts.** Every event, match and title change on the date is too many for AEW's weekly shows. Is there a rule (title changes and PPVs first?) that isn't editorial?
- **Q29. Event markup for a disputed start.** schema.org `startDate` takes one value. Leave it out, use the earliest (as the ICS feed does), or skip the BroadcastEvent?
- **Q30. Averages.** "Average match length by show" (chart catalog) is a calculated value. Is an average on the allowed list?
- **Q31. Ads on the news feed and other later pages.** The Ad policy's table covers news item pages but not the feed, most mentioned, tonight, finder, head-to-head, records or media pages. Mockups assume one below the list or chart.
- **Q32. Spoiler shield scope.** Does it hide only the live page, or also title changes and new reigns on title and wrestler pages, and for how long after air?
- **Q33. Name fields without JavaScript.** The match finder's wrestler and opponent boxes need suggestions to be usable; without JS that means a results page to pick from. Acceptable?
- **Q34. Counting disputed results.** When sources disagree on a winner, does the match count in head-to-head and win/loss? Mocked: counted under neither, with a note.
- **Q35. Streaks across gaps.** An event with no recorded results inside a streak: does the streak continue, end, or carry a mark?
- **Q36. Ranking a disputed reign.** Mocked: by its shortest length, drawn as a range. Alternatives: by each value, or left out.
- **Q37. Current reigns in longest-reign rankings.** Mocked: included, counted to today and marked Current.
- **Q38. Roster moves from news sites only.** Listed as single-source, or left out until AEW states it ("official sources only" in the brainstorm)?
- **Q39. Five promotion colours.** Mocked with rb-design's calendar colours (AEW navy, ROH light blue, WWE gold, TNA red, NWA green). Need checking for contrast and colour-blind distinctness, and for not reading as brand colours.
- **Q40. Age gate.** TR9 requires 13+ to post. Where is it asked: at join, or on first post?
- **Q41. Editing and deleting comments.** Not specified.
- **Q42. Renamed venues.** One venue with name variants (mocked with ≈) or one record per name?
- **Q43. Undated faction membership.** Drawing a bar from the earliest match together is an inference. Mocked as a dashed "date not stated" box. Allowed?
- **Q44. Ads in embeds.** Is the embeddable calendar a public page under the Ad policy? Mocked with no ads.
- **Q45. Which filters are "advanced"?** The membership table makes saved views and advanced filters member-only, but the match finder is a public researcher tool. Where is the line?
- **Q46. Claims API terms.** Pricing, keys, rate limits and which sources' data can be passed on are undecided (P2).
- **Navigation.** The header has Calendar, Roster, Titles, Subscribe. News (N1), Charts and the researcher tools have no place in it yet; the mockups link them from the index only.
