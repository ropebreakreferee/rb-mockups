"""M3b: trust, sharing and first charts.

Announced card (F5), Taped vs. live (F6), What changed (F25), Conflict explorer (F24),
Source pages (F26), Freshness labels (F27), Copy citation (F29), On this day (F16),
share cards (F51), event markup (F52), ticket links (F53), and the chart module (TR6).
"""

from __future__ import annotations

from charts import bars, chart, columns, data_table, legend, timeline
from event_pages import breadcrumb, watch_block, watch_row
from lib import (AEW_EVENT, AEW_EVENTS, AEW_PPV, AEW_PREVIEW, AEW_RESULTS, AEW_TITLES, CAGE, HBO, PFDB, TBS, TNT, ad,
                 badge_cited, calc, cite, conflict, copy_cite, coverage_note, esc, fresh, glue, no_img, note, page, val)

# Card-build timeline runs from Nov 16 (day 0) to Dec 19 (day 33).
D0 = {"Nov 16": 0, "Nov 18": 2, "Nov 21": 5, "Nov 25": 9, "Nov 28": 12, "Dec 1": 15, "Dec 2": 16, "Dec 3": 17, "Dec 19": 33}


def trust_bar(fact: str, srcs, changes: str = "changes.html") -> str:
    return (
        f'<p class="d-flex flex-wrap align-items-center column-gap-3 row-gap-1 small mb-0">{fresh()}'
        f'<a href="{changes}">What changed</a>{copy_cite(fact, srcs, label="Cite this page")}'
        f'<a href="share.html">Share</a></p>'
    )


# ------------------------------------------------------------------ event with announced card


def page_event_announced():
    head = f"""
<section class="bg-navy fx-scanlines px-3 px-lg-5 py-5" data-bs-theme="dark">
  <div class="container-xl">
    {breadcrumb(("Calendar", "events-month.html"), ("AEW", "promotion.html"), ("AEW Worlds End", ""))}
    <p class="stat small text-uppercase ls-wide text-body-secondary mb-2">AEW · PPV · {val("Saturday, December 19, 2026", [HBO, AEW_PPV], "date")}</p>
    <h1 class="display-3 text-gold-ramp rule-hard d-inline-block mb-3">AEW Worlds End{cite([HBO, AEW_PPV], "event name")}</h1>
    <p class="lead text-cream mb-1">{val("Minneapolis, Minnesota", [HBO, AEW_PPV, AEW_EVENTS], "city and state")}</p>
    <p class="mb-3 text-cream"><span class="cite-badges">{badge_cited("PPV", "text-bg-primary", [AEW_PPV], "event type")}{badge_cited("Live", "badge-live", [AEW_EVENT], "live or taped")}</span></p>
    {trust_bar("AEW Worlds End airs on Saturday, December 19, 2026 at 8:00 PM ET on HBO Max.", [HBO, AEW_PREVIEW])}
  </div>
</section>"""

    bc = f"""
<section class="mb-4" aria-labelledby="bc"><h2 class="h3" id="bc">Broadcasts</h2>
<div class="table-responsive"><table class="table align-middle cite-quiet table-nowrap">
<thead><tr><th scope="col">Service</th><th scope="col">Show</th><th scope="col">Start</th><th scope="col">Ends</th></tr></thead>
<tbody>
<tr><th scope="row">{val("HBO Max", [HBO], "service")}</th><td>{val("Zero Hour", [AEW_PREVIEW], "pre-show name")} <span class="small text-body-secondary">pre-show</span></td>
<td>{val('<time datetime="2026-12-20T00:00Z">7:00 PM ET</time>', [AEW_PREVIEW], "pre-show start")}</td><td class="small absent">Not stated</td></tr>
<tr><th scope="row">{val("HBO Max", [HBO], "service")}</th><td>{val("AEW Worlds End", [HBO], "show")}</td>
<td>{val('<time datetime="2026-12-20T01:00Z">8:00 PM ET</time>', [HBO, AEW_PREVIEW], "start time")}</td><td class="small absent">Not stated</td></tr>
</tbody></table></div></section>"""

    m = [
        # (title, srcs, added, status, extra)
        ("Jon Moxley vs. Calder Brooks", "AEW World Championship", [AEW_EVENT, AEW_PREVIEW], "Nov 18", ""),
        ("Mara Quinn (c) vs. Ivy Sterling", "AEW Women's World Championship", [AEW_EVENT, AEW_PREVIEW, CAGE], "Nov 21", ""),
        ("The Night Shift vs. Ortega &amp; Bloom", "", [AEW_PREVIEW], "Dec 2", "stip"),
        ("Rex Calloway vs. Dante Vale", "", [AEW_EVENT], "Nov 25", "single"),
    ]
    rows = []
    for t, title, srcs, added, extra in m:
        badge = f' <span class="badge text-bg-gold">Title match</span>{cite(srcs[:1], "title at stake")}' if title else ""
        sub = []
        if title:
            sub.append(f'<a href="title.html">{title}</a>')
        if extra == "stip":
            sub.append("Stipulation: " + conflict("stipulation", [("Street Fight", [AEW_PREVIEW]), ("Tornado tag", [AEW_EVENT])]))
        if extra == "single":
            sub.append('<span class="badge badge-single">One source</span> Only AEW\'s event page lists this match so far.')
        sub.append(f"First listed {added}")
        rows.append(
            f'<li class="list-group-item"><div class="fw-semibold">{glue(f"<a href=match.html>{t}</a>", cite(srcs, "announced match"))}{badge}</div>'
            f'<div class="small text-body-secondary d-flex flex-wrap column-gap-3">{"".join(f"<span>{x}</span>" for x in sub)}</div></li>'
        )
    removed = (
        f'<li class="list-group-item bg-body-tertiary"><div><s>Jon Moxley vs. Rex Calloway</s>{cite([AEW_EVENT], "announced match")} '
        f'<span class="badge badge-unlisted">No longer listed</span></div>'
        f'<div class="small text-body-secondary">AEW\'s event page listed this from Nov 18 and stopped on Nov 25. No source says it was cancelled. '
        f'<a href="changes.html">See the change</a></div></li>'
    )
    card = f"""
<section class="my-4" aria-labelledby="card"><div class="card frame-bracket">
  <div class="card-header d-flex flex-wrap justify-content-between align-items-baseline gap-2">
    <h2 class="text-marquee fs-3 mb-0" id="card">Announced card</h2><span class="stat small text-body-secondary">4 matches announced so far</span></div>
  <ul class="list-group list-group-flush">{"".join(rows)}{removed}</ul>
</div>
<p class="small text-body-secondary mt-2">Matches appear as AEW's event page and previews list them, in the order the sources give. After the show, the results replace this card.</p></section>"""

    lanes = [
        {"label": "Moxley vs. Brooks", "href": "match.html", "segs": [{"a": 2, "b": None, "kind": "a", "label": "Listed from Nov 18 (AEW event page, preview)", "href": "changes.html"}]},
        {"label": "Quinn vs. Sterling", "href": "match.html", "segs": [{"a": 5, "b": None, "kind": "a", "label": "Listed from Nov 21", "href": "changes.html"}]},
        {"label": "Calloway vs. Vale", "href": "match.html", "segs": [{"a": 9, "b": None, "kind": "d", "label": "Listed from Nov 25 (one source)", "href": "changes.html"}]},
        {"label": "Night Shift vs. O&amp;B", "href": "match.html", "segs": [{"a": 16, "b": None, "kind": "conflict", "label": "Listed from Dec 2; sources differ on the stipulation", "href": "changes.html"}]},
        {"label": "Moxley vs. Calloway", "segs": [{"a": 2, "b": 9, "kind": "muted", "label": "Listed Nov 18 to Nov 25, then no longer listed", "href": "changes.html"}]},
    ]
    for lane in lanes:
        lane["label"] = lane["label"].replace("&amp;", "&")
    build = chart(
        "How the card was built",
        timeline(lanes, 0, 33, [(0, "Nov 16"), (5, "Nov 21"), (12, "Nov 28"), (19, "Dec 5"), (26, "Dec 12"), (33, "Dec 19")],
                 "How the AEW Worlds End card was built", "Each bar is one announced match, from the day a source first listed it.", now=17),
        data_table(["Match", "First listed", "Last listed", "Sources"], [
            ["Moxley vs. Brooks", val("Nov 18", [AEW_EVENT], "first listed"), "Still listed", f"2{cite([AEW_EVENT, AEW_PREVIEW], 'announced match')}"],
            ["Quinn vs. Sterling", val("Nov 21", [AEW_EVENT], "first listed"), "Still listed", f"3{cite([AEW_EVENT, AEW_PREVIEW, CAGE], 'announced match')}"],
            ["Calloway vs. Vale", val("Nov 25", [AEW_EVENT], "first listed"), "Still listed", f"1{cite([AEW_EVENT], 'announced match')}"],
            ["Night Shift vs. Ortega &amp; Bloom", val("Dec 2", [AEW_PREVIEW], "first listed"), "Still listed", f"1{cite([AEW_PREVIEW], 'announced match')}"],
            ["Moxley vs. Calloway", val("Nov 18", [AEW_EVENT], "first listed"), val("Nov 25", [AEW_EVENT], "last listed"), f"1{cite([AEW_EVENT], 'announced match')}"],
        ]),
        legend_html=legend([("a", "Listed by two or more sources"), ("d", "One source"), ("conflict", "Sources disagree on a detail"), ("muted", "No longer listed")]),
        caption="Dates are fetch dates: the day RopeBreak.net first saw a source list the match. Bars end at today, not at the show.",
    )

    tickets = f"""
<section class="my-4" aria-labelledby="tix"><h2 class="h3" id="tix">Tickets</h2>
<ul class="watch-list">
<li><div><strong>{val("Ticketmaster", [AEW_EVENT], "ticket seller")}</strong><div class="small text-body-secondary">As AEW's event page links it · Target Center</div></div>
<div class="d-flex gap-2 align-items-center"><span class="badge badge-affiliate">Affiliate link</span><a class="btn btn-sm btn-primary" href="#!" rel="nofollow noopener sponsored">Tickets on Ticketmaster</a></div></li>
</ul>
<p class="small text-body-secondary">RopeBreak.net earns a commission if you buy through an affiliate link. The calendar stays broadcasts only; tickets are on event pages.</p></section>"""

    body = (head + '<div class="container-xl py-4">' + bc
            + watch_block([watch_row("HBO Max", "Pay-per-view purchase, as AEW's PPV page lists it", [AEW_PPV, HBO], "#!", affiliate=True)])
            + ad("banner", "After where-to-watch") + card + build + tickets + ad("banner", "Foot of page") + coverage_note()
            + note("<strong>Event with announced card (M3b).</strong> F5 announced card: each match cited; a match one source lists carries a <em>One source</em> badge (N18); "
                   "a stipulation the sources disagree on is a full conflict; a match that left the listing stays, struck through and marked <em>No longer listed</em>, "
                   "the same rule the calendar uses, never 'cancelled'. "
                   "<em>Live</em> is a cited badge (F6); a taped show gets <em>Taped</em> with its cited taping date (see Tonight). "
                   "The trust bar under the title holds the freshness label (F27), What changed (F25), Cite this page (F29) and Share (F51). "
                   "The card-build chart is the first chart module chart (N17). Ticket links (F53) are affiliate-labeled and sit below the card, never in the calendar. "
                   "Ads: two, per the Ad policy; the chart counts as a card of matches, so no ad sits inside it.")
            + "</div>")
    return page("event-announced.html", "AEW Worlds End — Dec 19, 2026", body, active="events", container=False)


# ------------------------------------------------------------------ what changed


def page_changes():
    items = [
        ("Dec 3, 2026 · 9:12 AM ET", "", "Start time listed",
         f'HBO Max now lists the start: <ins>8:00 PM ET</ins>{cite([HBO], "start time")}. Was Time TBA.', ""),
        ("Dec 2, 2026 · 4:40 PM ET", "is-conflict", "Conflict opened: stipulation",
         f'AEW\'s preview says {glue("<strong>Street Fight</strong>", cite([AEW_PREVIEW], "stipulation"))}; AEW\'s event page says {glue("<strong>Tornado tag</strong>", cite([AEW_EVENT], "stipulation"))}. Both are shown on the page.', ""),
        ("Dec 2, 2026 · 4:40 PM ET", "", "Match added",
         f'The Night Shift vs. Ortega &amp; Bloom{cite([AEW_PREVIEW], "announced match")}', ""),
        ("Nov 25, 2026 · 6:05 AM ET", "is-gone", "No longer listed",
         f'AEW\'s event page stopped listing <del>Jon Moxley vs. Rex Calloway</del>{cite([AEW_EVENT], "announced match")}. Not called cancelled: no source says so.', ""),
        ("Nov 25, 2026 · 6:05 AM ET", "", "Match added", f'Rex Calloway vs. Dante Vale{cite([AEW_EVENT], "announced match")}', ""),
        ("Nov 21, 2026 · 12:00 PM ET", "", "Match added", f'Mara Quinn (c) vs. Ivy Sterling{cite([AEW_EVENT, AEW_PREVIEW], "announced match")}', ""),
        ("Nov 18, 2026 · 6:00 AM ET", "", "Event first seen",
         f'HBO Max listed AEW Worlds End for Saturday, December 19{cite([HBO], "date")}, with no time.', ""),
    ]
    lis = "".join(
        f'<li class="{c}"><div class="change-when">{w}</div><div class="fw-semibold">{t}</div><div class="change-diff">{d}</div></li>'
        for w, c, t, d, _ in items
    )
    body = f"""
{breadcrumb(("Calendar", "events-month.html"), ("AEW Worlds End", "event-announced.html"), ("What changed", ""))}
<h1 class="display-6 mb-1">What changed</h1>
<p class="lead mb-1"><a href="event-announced.html">AEW Worlds End</a> · Dec 19, 2026</p>
<p class="mb-3">{fresh()}</p>
<ul class="nav nav-pills small mb-3"><li class="nav-item"><a class="nav-link active" aria-current="page" href="changes.html">This event</a></li>
<li class="nav-item"><a class="nav-link" href="changes.html?scope=all">All records, last 24 hours</a></li></ul>
<details class="filter-details mb-3"><summary>Filter changes</summary>
<form class="filter-bar" action="changes.html" method="get"><fieldset><legend>Kind of change</legend>
<div class="form-check"><input class="form-check-input" type="checkbox" name="kind" value="added" id="k1" checked><label class="form-check-label" for="k1">Added</label></div>
<div class="form-check"><input class="form-check-input" type="checkbox" name="kind" value="changed" id="k2" checked><label class="form-check-label" for="k2">Changed</label></div>
<div class="form-check"><input class="form-check-input" type="checkbox" name="kind" value="conflict" id="k3" checked><label class="form-check-label" for="k3">Conflicts</label></div>
<div class="form-check"><input class="form-check-input" type="checkbox" name="kind" value="unlisted" id="k4" checked><label class="form-check-label" for="k4">No longer listed</label></div>
</fieldset><button class="btn btn-sm btn-primary" type="submit">Apply</button></form></details>
<ol class="change-log">{lis}</ol>
<p class="small text-body-secondary mt-3">Claims are never edited or deleted, so this history is complete. Times are when RopeBreak.net fetched the source, not when the source published.</p>
{note("<strong>What changed (F25).</strong> A record's claim history, newest first, built from the append-only claims (TR4). "
      "Each entry is cited. Three entry styles (N20): a change, a conflict opening (amber dot) and <em>no longer listed</em> (dashed dot). "
      "Ad policy: none on what-changed pages. The 'All records' tab is the site-wide feed; its shape is open (Q25).")}
"""
    return page("changes.html", "What changed — AEW Worlds End", body, active="events", ads=False)


# ------------------------------------------------------------------ conflict explorer


def page_conflicts():
    rows = [
        ("AEW Dynamite · Dec 2", "event-past.html", "Broadcast length", conflict("length", [("120 min", [TBS]), ("3 hours", [AEW_EVENT])]), "Nov 29"),
        ("AEW Collision · Dec 12", "event.html", "Start time", conflict("start time", [("8:00 PM ET", [TNT]), ("7:00 PM ET", [AEW_PREVIEW])]), "Dec 1"),
        ("AEW Worlds End", "event-announced.html", "Stipulation", conflict("stipulation", [("Street Fight", [AEW_PREVIEW]), ("Tornado tag", [AEW_EVENT])]), "Dec 2"),
        ("AEW World Championship · reign 4", "title.html", "Reign start", conflict("reign start", [("[date A]", [AEW_TITLES]), ("[date B]", [CAGE])]), "Oct 14"),
        ("Rex Calloway def. Dante Vale", "match.html", "Duration", conflict("duration", [("14:52", [CAGE]), ("14:50", [PFDB])]), "Dec 3"),
    ]
    trs = "".join(
        f'<tr><td class="cell-wrap"><a href="{h}">{r}</a></td><td>{f}</td><td class="cell-wrap">{c}</td><td class="small">{d}</td></tr>'
        for r, h, f, c, d in rows
    )
    by_src = bars([
        ("AEW event pages ↔ TBS", 41, calc("41", "conflicts between AEW event pages and TBS", "<p class=mb-0>Count of open conflicts where these two sources state different values for the same field.</p>"), "conflicts.html?a=aew-event&b=tbs", "b"),
        ("Cagematch ↔ ProFightDB", 33, calc("33", "conflicts between Cagematch and ProFightDB", "<p class=mb-0>Open conflicts between the two.</p>"), "conflicts.html?a=cagematch&b=profightdb", "b"),
        ("AEW titles page ↔ Cagematch", 12, calc("12", "conflicts between AEW's title histories and Cagematch", "<p class=mb-0>Open conflicts between the two.</p>"), "conflicts.html?a=aew-titles&b=cagematch", "b"),
        ("AEW preview ↔ TNT", 4, calc("4", "conflicts between AEW previews and TNT", "<p class=mb-0>Open conflicts between the two.</p>"), "conflicts.html?a=aew-preview&b=tnt", "b"),
    ], 41, "Open conflicts by source pair")
    agree = data_table(["Source", "Fields shared with another source", "Agrees", "Share agreeing"], [
        ["TBS program guide", "1,204", "1,163", calc("96.6%", "TBS agreement share", "<p class=mb-0>1,163 agreeing fields ÷ 1,204 fields another source also states. Counts come from the claims; no source is ranked.</p>")],
        ["Cagematch", "38,410", "37,688", calc("98.1%", "Cagematch agreement share", "<p class=mb-0>37,688 ÷ 38,410.</p>")],
        ["ProFightDB", "35,972", "35,121", calc("97.6%", "ProFightDB agreement share", "<p class=mb-0>35,121 ÷ 35,972.</p>")],
    ])
    body = f"""
<h1 class="display-6 mb-1">Conflicts</h1>
<p class="lead mb-2">Every open disagreement between sources. We show all values; we never pick one.</p>
<p class="mb-3">{fresh()} · <strong>{calc("1,318", "open conflicts", "<p class=mb-0>Count of fields where approved sources currently state different values, across every AEW record.</p>")}</strong> open conflicts</p>
<details class="filter-details mb-3"><summary>Filter conflicts</summary>
<form class="filter-bar" action="conflicts.html" method="get">
<fieldset><legend>Record</legend><select class="form-select form-select-sm" name="kind" aria-label="Kind of record"><option>All</option><option>Events and broadcasts</option><option>Matches</option><option>Titles and reigns</option><option>People</option></select></fieldset>
<fieldset><legend>Field</legend><select class="form-select form-select-sm" name="field" aria-label="Field"><option>All</option><option>Start time</option><option>Length</option><option>Duration</option><option>Reign dates</option></select></fieldset>
<fieldset><legend>Source</legend><select class="form-select form-select-sm" name="source" aria-label="Source"><option>Any</option><option>TBS program guide</option><option>Cagematch</option><option>ProFightDB</option></select></fieldset>
<button class="btn btn-sm btn-primary" type="submit">Apply</button></form></details>
<div class="table-responsive"><table class="table align-middle cite-quiet table-nowrap">
<thead><tr><th scope="col">Record</th><th scope="col">Field</th><th scope="col">What the sources say</th><th scope="col">Since</th></tr></thead>
<tbody>{trs}</tbody></table></div>
<nav aria-label="More conflicts"><ul class="pagination pagination-sm"><li class="page-item active"><a class="page-link" href="#!" aria-current="page">1</a></li><li class="page-item"><a class="page-link" href="#!">2</a></li><li class="page-item"><a class="page-link" href="#!">Next</a></li></ul></nav>
<h2 class="h3 mt-4">Where sources disagree</h2>
{chart("Open conflicts by source pair", by_src, agree, scroll=False,
       caption="Each bar links to that pair's conflicts. The table under it gives each source's agreement share (F30): a count, not a ranking of sources.")}
{note("<strong>Conflict explorer (F24).</strong> Every value of every open conflict is visible in the list (Conflict badge, rb-design). "
      "The conflicts chart (TR6) holds the source agreement stats (F30), as the technical requirements recommend, worded as counts so it does not read as a ranking. "
      "Filters are in the URL. Ad policy: none on conflict pages. Open: does a conflict ever close, for example when a source corrects itself (Q26)?")}
"""
    return page("conflicts.html", "Conflicts", body, ads=False)


# ------------------------------------------------------------------ source page


def page_source():
    fetches = "".join(
        f'<tr><td class="small">{t}</td><td>{s}</td><td class="stat">{n}</td><td class="small">{x}</td></tr>'
        for t, s, n, x in [
            ("Dec 3 · 3:10 PM ET", '<span class="badge text-bg-success">OK</span>', "4", "1 start time changed"),
            ("Dec 3 · 9:10 AM ET", '<span class="badge text-bg-success">OK</span>', "4", "No changes"),
            ("Dec 3 · 3:10 AM ET", '<span class="badge text-bg-warning">Retried</span>', "4", "Timed out once, then fetched"),
            ("Dec 2 · 9:10 PM ET", '<span class="badge text-bg-success">OK</span>', "6", "Collision Dec 16 added"),
        ]
    )
    body = f"""
{breadcrumb(("How sources work", "sources.html"), ("TBS program guide", ""))}
<p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Approved source · Broadcaster</p>
<h1 class="display-6 mb-2">TBS program guide</h1>
<p class="mb-3"><a href="https://www.tbs.com/tv-schedule" rel="nofollow noopener">tbs.com/tv-schedule</a> · {fresh("Checked 2 hours ago")}</p>
<div class="row g-4">
<div class="col-lg-7">
<dl class="row mb-0">
<dt class="col-sm-5 text-body-secondary fw-normal">Kind</dt><dd class="col-sm-7">Broadcaster (TV network)</dd>
<dt class="col-sm-5 text-body-secondary fw-normal">Used for</dt><dd class="col-sm-7">Air dates, start times, lengths and first-run flags of AEW broadcasts on TBS</dd>
<dt class="col-sm-5 text-body-secondary fw-normal">Looks ahead</dt><dd class="col-sm-7">About 3 weeks</dd>
<dt class="col-sm-5 text-body-secondary fw-normal">Checked</dt><dd class="col-sm-7">Every 6 hours</dd>
<dt class="col-sm-5 text-body-secondary fw-normal">On the site since</dt><dd class="col-sm-7">M1</dd>
</dl></div>
<div class="col-lg-5"><div class="card"><div class="card-body">
<p class="mb-1"><span class="fs-3 fw-bold stat">{calc("1,204", "claims from this source", "<p class=mb-0>Count of published claims citing this source.</p>")}</span> claims</p>
<p class="mb-1"><span class="fs-5 fw-bold stat">{calc("412", "records citing this source", "<p class=mb-0>Count of broadcast records with at least one claim from this source.</p>")}</span> broadcasts cite it</p>
<p class="mb-0"><a href="conflicts.html?source=tbs">{calc("41", "open conflicts with this source", "<p class=mb-0>Open conflicts where this source is one side.</p>")} open conflicts</a> · <a href="coverage.html">Coverage</a></p>
</div></div></div></div>
<h2 class="h3 mt-4">Recent checks</h2>
<div class="table-responsive"><table class="table table-sm align-middle table-nowrap">
<thead><tr><th scope="col">Fetched</th><th scope="col">Result</th><th scope="col">AEW airings</th><th scope="col">What changed</th></tr></thead><tbody>{fetches}</tbody></table></div>
<p class="small text-body-secondary">Each check is archived. Archives are kept for our records and are not shown publicly; the source link above goes to the live page.</p>
{note("<strong>Source page (F26).</strong> What the source covers, how often it is checked, when it was last checked (F27), how many claims and records cite it, and its recent checks. "
      "Counts are calculated values (f(x)). No archived copies are linked: archives are never public. Ad policy: none on source pages. "
      "Open: should failed checks be public (Q27)? They are shown here because hiding them would make the freshness label misleading.")}
"""
    return page("source.html", "TBS program guide — source", body, ads=False)


# ------------------------------------------------------------------ on this day


def page_on_this_day():
    years = [
        ("2025", "AEW Dynamite", "Mara Quinn won the AEW Women's World Championship", "title"),
        ("2023", "AEW Collision", "Jon Moxley def. Calder Brooks", "match"),
        ("2021", "AEW Rampage", "First AEW match of Ivy Sterling", "debut"),
        ("2019", "AEW Dynamite", "The Night Shift's first match as a team", "match"),
    ]
    lis = "".join(
        f'<li class="list-group-item"><div class="d-flex flex-wrap justify-content-between gap-2"><span class="fw-semibold stat">{y}</span>'
        f'<a href="event-past.html">{e}</a></div><div>{glue(f"<a href=match.html>{w}</a>", cite([CAGE, AEW_RESULTS], "result"))}</div></li>'
        for y, e, w, _ in years
    )
    pts = [{"label": "AEW events on Dec 3", "segs": [], "points": [
        {"a": 2019.92, "kind": "a", "label": "2019: AEW Dynamite", "href": "event-past.html"},
        {"a": 2021.92, "kind": "a", "label": "2021: AEW Rampage", "href": "event-past.html"},
        {"a": 2023.92, "kind": "a", "label": "2023: AEW Collision", "href": "event-past.html"},
        {"a": 2025.92, "kind": "a", "label": "2025: AEW Dynamite", "href": "event-past.html"}]},
        {"label": "Title changes", "segs": [], "points": [{"a": 2025.92, "kind": "b", "label": "2025: Women's World Championship changed hands", "href": "title.html"}]},
        {"label": "Debuts", "segs": [], "points": [{"a": 2021.92, "kind": "d", "label": "2021: Ivy Sterling's first AEW match", "href": "wrestler.html"}]}]
    tl = chart(
        "December 3 across AEW's history",
        timeline(pts, 2019, 2026.2, [(y, str(y)) for y in range(2019, 2027)], "December 3 across AEW's history",
                 "Points mark events, title changes and first matches on December 3 of each year."),
        data_table(["Year", "What happened", "Sources"], [[y, w, f"2{cite([CAGE, AEW_RESULTS], 'result')}"] for y, _, w, _ in years]),
        legend_html=legend([("a", "Event"), ("b", "Title change"), ("d", "First AEW match")]),
    )
    post = "On this day in AEW: 2025, Mara Quinn won the Women's World Championship; 2023, Moxley def. Brooks on Collision. ropebreak.net/on-this-day/12-03"
    body = f"""
<h1 class="display-6 mb-1">On this day</h1>
<p class="lead mb-1">December 3 in AEW history</p>
<p class="small mb-3"><a href="on-this-day.html?date=12-02">← Dec 2</a> · <a href="on-this-day.html?date=12-04">Dec 4 →</a></p>
<div class="card mb-4"><ul class="list-group list-group-flush">{lis}</ul></div>
{ad("banner", "After the first section")}
{tl}
<section class="my-4" aria-labelledby="post"><h2 class="h5" id="post">Short enough to post</h2>
<p class="code-block mb-1" style="white-space: pre-wrap">{esc(post)}</p>
<p class="small text-body-secondary">Select to copy. With JavaScript, a Copy button and a share card are added. The link carries the sources.</p></section>
{coverage_note()}
{note("<strong>On this day (F16).</strong> What happened on today's date across years, each line cited, plus the On this day timeline chart (D5 in the chart catalog; drawn here early). "
      "'Short enough to post' is plain text built from cited facts with no adjectives (no editorial). Which facts make the list, and how many, is not specified (Q28).")}
"""
    return page("on-this-day.html", "On this day — December 3", body)


# ------------------------------------------------------------------ share cards and event markup


def page_share():
    week = timeline(
        [{"label": "Wed", "segs": [{"a": 20, "b": 22, "kind": "a", "label": "Dynamite, TBS", "href": "#!", "text": "Dynamite"}]},
         {"label": "Sat", "segs": [{"a": 20, "b": 22, "kind": "b", "label": "Collision, TNT", "href": "#!", "text": "Collision"}]}],
        18, 24, [(18, "6p"), (20, "8p"), (22, "10p"), (24, "12a")], "This week's broadcasts", "Two broadcasts", label_w=60, lane_h=40)
    jsonld = """{
  "@context": "https://schema.org",
  "@type": "BroadcastEvent",
  "name": "AEW Worlds End",
  "startDate": "2026-12-19T20:00:00-05:00",
  "isLiveBroadcast": true,
  "publishedOn": {"@type": "BroadcastService", "name": "HBO Max"},
  "broadcastOfEvent": {
    "@type": "SportsEvent",
    "name": "AEW Worlds End",
    "startDate": "2026-12-19",
    "location": {"@type": "Place", "address": "Minneapolis, Minnesota"}
  },
  "url": "https://ropebreak.net/events/aew-worlds-end-2026"
}"""
    body = f"""
<h1 class="display-6 mb-1">Sharing</h1>
<p class="lead mb-4">What a shared link shows, and what search engines read. Every value here is a cited value from the page.</p>
<div class="row g-4">
<div class="col-lg-6"><h2 class="h5">Event page card</h2>
<div class="share-card" role="img" aria-label="Share card: AEW Worlds End, Saturday December 19, 8:00 PM ET on HBO Max">
<div><div class="sc-kicker">AEW · PPV</div><div class="sc-title">AEW Worlds End</div><div class="sc-line">Sat, Dec 19 · 8:00 PM ET · HBO Max</div></div>
<div class="sc-foot"><span>Minneapolis, Minnesota</span><span>ropebreak.net · every fact cited</span></div></div>
<p class="small text-body-secondary mt-2">1200 × 630. Drawn by the chart module's PNG renderer from the page's cited values.</p></div>
<div class="col-lg-6"><h2 class="h5">With a conflict</h2>
<div class="share-card" role="img" aria-label="Share card: AEW Collision, Saturday December 12, start time disputed, 8:00 or 7:00 PM ET on TNT">
<div><div class="sc-kicker">AEW · Weekly show</div><div class="sc-title">AEW Collision</div><div class="sc-line">Sat, Dec 12 · TNT · <span class="sc-badge">Start time disputed</span></div><div class="sc-line">8:00 PM ET (TNT) / 7:00 PM ET (AEW)</div></div>
<div class="sc-foot"><span>Sources disagree: both shown</span><span>ropebreak.net</span></div></div>
<p class="small text-body-secondary mt-2">A card never picks a value: it shows the conflict as the page does.</p></div>
<div class="col-lg-6"><h2 class="h5">A chart card</h2>
<div class="share-card"><div><div class="sc-kicker">This week in AEW</div></div>{week}<div class="sc-foot"><span>Nov 30 – Dec 6</span><span>ropebreak.net</span></div></div>
<p class="small text-body-secondary mt-2">Every chart's "Share this chart" link opens its card.</p></div>
<div class="col-lg-6"><h2 class="h5">Search engine markup (F52)</h2>
<pre class="code-block" tabindex="0" aria-label="schema.org JSON-LD for the event page">{esc(jsonld)}</pre>
<p class="small text-body-secondary">Only cited values go in. A disputed start time is left out of <code>startDate</code> rather than picked (Q29).</p></div>
</div>
{note("<strong>Share cards (F51) and event markup (F52).</strong> Open Graph images from the TR6 renderer, one per event page, Tonight and each chart. "
      "The disputed card shows both times, as the page does. The JSON-LD carries BroadcastEvent and SportsEvent (TR11). "
      "Open: what markup a disputed start time gets, if any (Q29). This page is a reference for design and engineering, not a public page.")}
"""
    return page("share.html", "Sharing: cards and markup", body, ads=False)


# ------------------------------------------------------------------ charts hub


def page_charts():
    lanes = []
    for day, segs in [
        ("Mon", []),
        ("Tue", []),
        ("Wed", [dict(a=20, b=22, kind="a", label="AEW Dynamite, TBS, 8–10 PM ET", href="event-past.html", text="Dynamite · TBS", rows=2),
                 dict(a=20, b=22.25, kind="a", label="AEW Dynamite, HBO Max, 8–10:15 PM ET", href="event-past.html", text="Dynamite · HBO Max", row=1, rows=2),
                 dict(a=22, b=23, kind="b", label="AEW Collision, TBS, 10–11 PM ET", href="event-past.html", rows=2)]),
        ("Thu", []),
        ("Fri", []),
        ("Sat", [dict(a=20, b=22, kind="b", label="AEW Collision, TNT, 8–10 PM ET", href="event.html", text="Collision · TNT")]),
        ("Sun", []),
    ]:
        lanes.append({"label": day, "segs": segs})
    grid = chart(
        "Broadcast week grid · Nov 30 – Dec 6",
        timeline(lanes, 17, 24, [(h, f"{h - 12 if h > 12 else h}{'p' if h < 24 else 'a'}") for h in range(17, 25)],
                 "Broadcast week grid", "AEW broadcasts by day and hour, Eastern time.", label_w=60, lane_h=46),
        data_table(["Day", "Show", "Service", "Start", "End"], [
            ["Wed", "AEW Dynamite", "TBS", val("8:00 PM", [TBS], "start time"), val("10:00 PM", [TBS], "end")],
            ["Wed", "AEW Dynamite", "HBO Max", val("8:00 PM", [HBO], "start time"), val("10:15 PM", [HBO], "end")],
            ["Wed", "AEW Collision", "TBS", val("10:00 PM", [TBS], "start time"), val("11:00 PM", [TBS], "end")],
            ["Sat", "AEW Collision", "TNT", conflict("start time", [("8:00 PM", [TNT]), ("7:00 PM", [AEW_PREVIEW])]), val("10:00 PM", [TNT], "end")],
        ]),
        legend_html=legend([("a", "AEW Dynamite"), ("b", "AEW Collision")]),
        caption="End times appear only where a source states a length or an end. A broadcast with only a start is drawn as a short tick.",
    )
    cov_rows = [("AEW", [3, 3, 3, 3, 3, 3, 3, 3]), ("ROH", [0, 0, 0, 0, 0, 0, 0, 1]), ("WWE", [0] * 8), ("TNA", [0] * 8), ("NWA", [0] * 8)]
    yrs = list(range(2019, 2027))
    cov = '<div class="table-responsive"><table class="table table-sm coverage-grid mb-0"><thead><tr><th scope="col">Promotion</th>' + "".join(
        f'<th scope="col">{y}</th>' for y in yrs) + "</tr></thead><tbody>" + "".join(
        f'<tr><th scope="row">{p}</th>' + "".join(
            f'<td class="cov-{c}">' + ({0: '<span aria-label="Not covered">–</span>', 1: '<a href="coverage.html">Archived</a>', 3: '<a href="coverage.html">Full</a>'}.get(c, "")) + "</td>"
            for c in cs) + "</tr>" for p, cs in cov_rows) + "</tbody></table></div>"
    covchart = chart("Coverage grid · promotion × year", cov, data_table(["Promotion", "Records", "Sources"], [
        ["AEW", calc("48,211", "AEW records", "<p class=mb-0>Count of AEW records on the site.</p>"), "8"],
        ["ROH", calc("0", "ROH records", "<p class=mb-0>ROH pages are archived on first sight and produce records from M4.</p>"), "—"],
    ]), legend_html=legend([("cov-3", "Full: every source's listing is on the site or counted unresolved"), ("cov-1", "Archived, no records yet")]), scroll=False)
    lens = bars([
        ("AEW Worlds End 2025", 21.4, calc("21:24", "average match length, Worlds End 2025", "<p class=mb-1>Mean of 9 cited match durations.</p><p class=mb-0>Matches with no stated duration are left out (2).</p>"), "event-past.html", "a"),
        ("AEW Dynamite", 13.1, calc("13:06", "average match length, Dynamite 2026", "<p class=mb-0>Mean of 212 cited durations in 2026.</p>"), "event-past.html", "a"),
        ("AEW Collision", 12.2, calc("12:12", "average match length, Collision 2026", "<p class=mb-0>Mean of 176 cited durations.</p>"), "event-past.html", "a"),
    ], 21.4, "Average match length by show")
    body = f"""
<h1 class="display-6 mb-1">Charts</h1>
<p class="lead mb-4">Stories the AEW database tells. Every bar and point links to the records and claims behind it.</p>
{grid}
{covchart}
{chart("Match length by show · 2026", lens, data_table(["Show", "Matches with a stated duration", "Left out"], [["Worlds End 2025", "9", "2"], ["Dynamite", "212", "31"], ["Collision", "176", "18"]]), scroll=False,
       caption="Averages use only durations a source states. Is an average on the allowed list of calculated values? See notes Q30.")}
{ad("banner", "Chart pages: one, below the chart")}
<h2 class="h4 mt-4">More charts</h2>
<ul class="list-unstyled small">
<li><a href="event-announced.html#card">How the card was built</a> · on event pages</li>
<li><a href="conflicts.html">Conflicts by source pair</a> · on the conflict explorer</li>
<li><a href="title-lineage.html">Title lineage and longest reigns</a> · D4</li>
<li><a href="head-to-head.html">Head-to-head over time</a> · D4</li>
<li><a href="wrestler-full.html">Career strip, win/loss by year, mention trend</a> · D5, N2</li>
<li><a href="roster-moves.html">Roster moves per month</a> · D5</li>
<li><a href="most-mentioned.html">Most mentioned over time</a> · N2</li>
<li><a href="on-this-day.html">On this day timeline</a> · D5</li>
<li><a href="match-community.html">Fan rating distribution</a> · N5</li>
</ul>
{note("<strong>Chart module (TR6, proposed N17).</strong> Timelines and columns are server-rendered SVG in a box that scrolls sideways on phones; rankings are HTML bars so labels stay readable at 320px (Q24). "
      "Each chart has a closed <em>Data and sources</em> table that holds its citations, so no source text crowds the marks. "
      "Conflicts are hatched amber, never resolved: the disputed Collision start is in the table as a conflict. "
      "Averages (match length) are calculated values; whether they are on the allowed list is Q30. Ad: one, below the chart.")}
"""
    return page("charts.html", "Charts", body)


PAGES = [page_event_announced, page_changes, page_conflicts, page_source, page_on_this_day, page_share, page_charts]
