"""Search (R13), calendar feeds (R3), coverage, sources, components gallery, errors, membership (M9)."""

from __future__ import annotations

from calendar_pages import B, TODAY, agenda_item
from lib import (AEW_EVENT, AEW_EVENTS, AEW_PPV, AEW_PREVIEW, AEW_ROSTER, AEW_TITLES, CAGE, COMMONS, HBO, PFDB, TBS, TNT, ad,
                 badge_cited, calc, cite, conflict, coverage_note, esc, give, img, no_img, note, page, tba, val)
from datetime import date


# ------------------------------------------------------------------ search


def result(kind_items: list[tuple[str, str, str, str]]) -> str:
    return "".join(
        f'<li class="list-group-item"><a class="fw-semibold" href="{h}">{n}</a>'
        f'<div class="small text-body-secondary">{sub}</div>{alias}</li>'
        for n, h, sub, alias in kind_items
    )


def page_search():
    groups = [
        ("People", [
            ("Jon Moxley", "wrestler.html", "Wrestler · AEW",
             '<div class="result-alias">Matched other ring name: <mark>Dean Ambrose</mark></div>'),
        ]),
        ("Characters", [
            ("Dean Ambrose", "character.html", "Character · portrayed by Jon Moxley", ""),
        ]),
    ]
    sections = "".join(
        f'<section class="mb-4" aria-labelledby="g-{i}"><h2 class="h5 text-uppercase ls-wide text-body-secondary" id="g-{i}">{g} '
        f'<span class="badge text-bg-secondary">{len(items)}</span></h2><ul class="list-group">{result(items)}</ul></section>'
        for i, (g, items) in enumerate(groups)
    )
    body = f"""
<h1 class="h2 mb-3">Search</h1>
<form class="d-flex gap-2 mb-4" role="search" action="search.html" method="get" style="max-width: 36rem">
  <label class="visually-hidden" for="q-page">Search</label>
  <input class="form-control" type="search" id="q-page" name="q" value="Dean Ambrose">
  <button class="btn btn-primary" type="submit">Search</button>
</form>
<p class="text-body-secondary">2 results for <strong>Dean Ambrose</strong></p>
{sections}
{ad("banner", "Below the results")}
{coverage_note()}
{note("<strong>Search results (R13).</strong> URL <code>/search?q=Dean+Ambrose</code>, rendered on the server, <code>noindex</code>. "
      "Grouped by kind (people, characters, teams and factions, titles, events, promotions); empty groups are not shown. "
      "An alias match shows the name it matched. A near-miss like 'Jon Moxly' finds Jon Moxley the same way; should it say 'Showing results for Jon Moxley'? (Q11).")}
"""
    return page("search.html", "Search: Dean Ambrose", body, q="Dean Ambrose")


def page_search_typo():
    body = f"""
<h1 class="h2 mb-3">Search</h1>
<form class="d-flex gap-2 mb-4" role="search" action="search.html" method="get" style="max-width: 36rem">
  <label class="visually-hidden" for="q-page">Search</label>
  <input class="form-control" type="search" id="q-page" name="q" value="Jon Moxly">
  <button class="btn btn-primary" type="submit">Search</button>
</form>
<p class="text-body-secondary">1 result for <strong>Jon Moxly</strong></p>
<section class="mb-4"><h2 class="h5 text-uppercase ls-wide text-body-secondary">People <span class="badge text-bg-secondary">1</span></h2>
<ul class="list-group">{result([("Jon Moxley", "wrestler.html", "Wrestler · AEW", '<div class="result-alias">Close match for <mark>Jon Moxly</mark></div>')])}</ul></section>
{ad("banner", "Below the results")}
{coverage_note()}
"""
    return page("search-typo.html", "Search: Jon Moxly", body, q="Jon Moxly")


def page_search_empty():
    body = f"""
<h1 class="h2 mb-3">Search</h1>
<form class="d-flex gap-2 mb-4" role="search" action="search.html" method="get" style="max-width: 36rem">
  <label class="visually-hidden" for="q-page">Search</label>
  <input class="form-control" type="search" id="q-page" name="q" value="Hulk Hogan">
  <button class="btn btn-primary" type="submit">Search</button>
</form>
<div class="py-4">
  <p class="h4">Nothing matched <strong>Hulk Hogan</strong>.</p>
  <p class="text-body-secondary mb-1">Search covers the names and other ring names our sources give for AEW people, teams, titles, shows and events.</p>
  <p class="text-body-secondary">Other promotions are not covered yet. <a href="coverage.html">See what we cover</a>.</p>
</div>
{coverage_note()}
{note("<strong>No match.</strong> Says so plainly and suggests nothing in its place (R13). "
      "The coverage line explains why a famous non-AEW name returns nothing. Ad below results only appears when there are results? Not specified (Q12).")}
"""
    return page("search-empty.html", "Search: Hulk Hogan", body, q="Hulk Hogan")


# ------------------------------------------------------------------ subscribe (R3)


def page_subscribe():
    def feed(name, slug, desc, primary=False):
        url = f"https://ropebreak.net/feeds/{slug}.ics"
        web = url.replace("https://", "webcal://")
        return f"""
<div class="col-md-6"><div class="card frame-bracket h-100"><div class="card-body">
  <h2 class="h4 card-title">{name}</h2><p class="small text-body-secondary">{desc}</p>
  <div class="d-flex flex-wrap gap-2 mb-3">
    <a class="btn btn-sm {'btn-primary' if primary else 'btn-outline-primary'}" href="{web}">Apple Calendar</a>
    <a class="btn btn-sm btn-outline-primary" href="https://calendar.google.com/calendar/r?cid={web}">Google Calendar</a>
  </div>
  <label class="form-label small mb-1" for="u-{slug}">Feed address (any iCal or CalDAV app)</label>
  <input class="form-control form-control-sm font-monospace" id="u-{slug}" value="{url}" readonly>
</div></div></div>"""

    later = "".join(
        f'<li class="list-group-item d-flex justify-content-between align-items-baseline"><span>{p}</span><span class="text-body-secondary">Later</span></li>'
        for p in ["ROH", "WWE", "TNA", "NWA"]
    )
    body = f"""
<h1 class="display-6 text-marquee mb-2">Add wrestling to your calendar</h1>
<p class="lead" style="max-width: 44rem">Subscribe once. New broadcasts appear on their own, and a changed time or network updates the entry you already have.</p>
<div class="row g-4 mb-4">
  {feed("AEW", "aew", "Every first-run AEW broadcast: Dynamite, Collision, specials, PPVs and listed pre-shows.", True)}
  {feed("Everything we cover", "all", "One feed for every covered promotion. Today that is AEW; others join it as they are covered.")}
</div>
<div class="row g-4">
  <div class="col-lg-7">
    <h2 class="h4">What an entry looks like</h2>
    <div class="card mb-3"><div class="card-body font-monospace small">
      <div class="fw-bold">AEW Collision</div>
      <div>Sat Dec 12, 2026 · 7:00 PM ET</div>
      <div class="mt-2">DISPUTED START TIME. Sources state:<br>· 8:00 PM ET — TNT program guide<br>· 7:00 PM ET — allelitewrestling.com preview<br>This entry uses the earliest stated time.</div>
      <div class="mt-2">Promotion: AEW<br>How to watch: https://ropebreak.net/events/aew-collision-2026-12-12</div>
    </div></div>
    <div class="card mb-3"><div class="card-body font-monospace small">
      <div class="fw-bold">AEW Worlds End (Time TBA)</div><div>Sat Dec 19, 2026 · all day</div>
      <div class="mt-2">Promotion: AEW<br>How to watch: https://ropebreak.net/events/aew-worlds-end-2026</div>
    </div></div>
  </div>
  <div class="col-lg-5">
    <h2 class="h4">How the feed behaves</h2>
    <ul class="small">
      <li>Entries carry the show name, promotion, time and a link back here. Where to watch stays on the site.</li>
      <li>A date with no time yet is an all-day entry marked Time TBA. It becomes a timed entry when a source gives the time.</li>
      <li>If sources disagree on a start time, the entry uses the earliest one and lists every stated time.</li>
      <li>An entry has a length only if a source states one.</li>
      <li>Cancellations need a source to say so; the entry stays, marked cancelled.</li>
      <li>Reruns and encores are never added.</li>
    </ul>
    <h2 class="h5 mt-4">Per-promotion feeds coming later</h2>
    <ul class="list-group list-group-flush small">{later}</ul>
  </div>
</div>
<div class="mt-4">{coverage_note()}</div>
{note("<strong>Calendar feeds (R3).</strong> No ads (feeds and this setup page are utility; the Ad policy table doesn't list it, Q12). "
      "The <code>webcal://</code> link opens Apple Calendar on iPhone/Mac; Google needs its 'add by URL' flow. "
      "'Copy' buttons need JavaScript, so the address is a read-only field the user can select. "
      "Per-network feeds were not asked for. Entry text above is a proposal for the ICS DESCRIPTION; marking 'disputed' in SUMMARY vs DESCRIPTION is open (Q13).")}
"""
    return page("subscribe.html", "Calendar feeds", body, active="subscribe")


# ------------------------------------------------------------------ coverage, sources


def page_coverage():
    def row(src, kind, events, matches, people, reigns, unres):
        return f"<tr><th scope='row'>{src}</th><td>{kind}</td><td class='stat text-end text-nowrap'>{events}</td><td class='stat text-end text-nowrap'>{matches}</td><td class='stat text-end text-nowrap'>{people}</td><td class='stat text-end text-nowrap'>{reigns}</td><td class='stat text-end text-nowrap'>{unres}</td></tr>"

    rows = "".join([
        row('<a href="sources.html">allelitewrestling.com</a>', "Promotion", "[n] / [n]", "[n] / [n]", "[n] / [n]", "[n] / [n]", "[n]"),
        row('<a href="sources.html">Cagematch</a>', "Database", "[n] / 1,245", "[n] / [n]", "[n] / 261", "[n] / [n]", "[n]"),
        row('<a href="sources.html">ProFightDB</a>', "Database", "[n] / 1,143", "[n] / [n]", "[n] / [n]", "—", "[n]"),
        row('<a href="sources.html">TBS program guide</a>', "Broadcaster", "—", "—", "—", "—", "[n]"),
        row('<a href="sources.html">TNT program guide</a>', "Broadcaster", "—", "—", "—", "—", "[n]"),
        row('<a href="sources.html">HBO Max</a>', "Broadcaster", "—", "—", "—", "—", "[n]"),
        row('<a href="sources.html">Wikimedia Commons</a>', "Images", "—", "—", "[n] photos", "—", "[n]"),
    ])
    body = f"""
<h1 class="display-6 text-marquee mb-2">Coverage</h1>
<p class="lead" style="max-width: 46rem">What RopeBreak.net covers, from which sources, and how much of what each source lists is on the site.</p>
<div class="row g-4 mb-4">
  <div class="col-md-4"><div class="card frame-bracket h-100"><div class="card-body"><h2 class="h5">Promotions</h2>
    <p class="mb-1"><strong>AEW</strong>, from its first event (May 25, 2019) to today.</p>
    <p class="small text-body-secondary mb-0">Later: ROH, WWE, TNA, NWA, one at a time.</p></div></div></div>
  <div class="col-md-4"><div class="card frame-bracket h-100"><div class="card-body"><h2 class="h5">What's left out</h2>
    <p class="small mb-0">House shows, reruns and encores, non-US broadcasts, and any fact no source states. Missing facts stay missing.</p></div></div></div>
  <div class="col-md-4"><div class="card frame-bracket h-100"><div class="card-body"><h2 class="h5">Corroboration</h2>
    <p class="small mb-0">[n]% of published AEW fields are stated by more than one source. Every value shows how many sources back it.</p></div></div></div>
</div>
<h2 class="h3">By source</h2>
<p class="small text-body-secondary">Each cell: <em>on the site</em> / <em>listed by the source</em>. Unresolved items are ones our parsers could not yet place; they are counted, never guessed.</p>
<div class="table-responsive"><table class="table align-middle">
<thead><tr><th scope="col">Source</th><th scope="col">Kind</th><th scope="col" class="text-end">Events</th><th scope="col" class="text-end">Matches</th><th scope="col" class="text-end">People</th><th scope="col" class="text-end">Reigns</th><th scope="col" class="text-end">Unresolved</th></tr></thead>
<tbody>{rows}</tbody></table></div>
{note("<strong>Coverage (R9, F28).</strong> No ads (Ad policy). Every page's coverage note links here. "
      "R9 asks for 'listed vs on the site' per source and kind, and the gate adds 'unresolved'; the three numbers should sum: listed = on site + unresolved. "
      "The coverage grid chart (promotion × year) is M3b and not shown. Is the corroboration percentage a calculated value that needs to be on the allowed list? (Q6).")}
"""
    return page("coverage.html", "Coverage", body, ads=False)


def page_sources():
    srcs = [
        ("allelitewrestling.com", "Official promotion site", "Events, roster, titles, previews, results"),
        ("TBS and TNT program guides", "Broadcaster", "Air dates, times, length, first-run flag"),
        ("HBO Max", "Broadcaster (streaming)", "Weekly schedule, PPV dates, replays"),
        ("Cagematch", "Database", "AEW history: events, matches, people, titles"),
        ("ProFightDB", "Database", "AEW history: cards and matches"),
        ("Wikimedia Commons", "Media", "Creative Commons and public-domain photos"),
    ]
    rows = "".join(f"<tr><th scope='row'><a href='#!'>{a}</a></th><td>{b}</td><td class='cell-wrap'>{c}</td></tr>" for a, b, c in srcs)
    body = f"""
<h1 class="display-6 text-marquee mb-2">How sources work</h1>
<div class="row g-4">
  <div class="col-lg-7">
    <p class="lead">Every fact on this site comes from a source we name. Tap the quote mark beside any value to see which sources state it.</p>
    <h2 class="h4">Reading a value</h2>
    <dl class="row">
      <dt class="col-md-5 col-xl-4">{val("8:00 PM ET", [TBS, HBO], "start time")}</dt><dd class="col-md-7 col-xl-8">Two sources state this value.</dd>
      <dt class="col-md-5 col-xl-4">{conflict("start time", [("8:00 PM", [TNT]), ("7:00 PM", [AEW_PREVIEW])])}</dt><dd class="col-md-7 col-xl-8">Sources disagree. Every value is shown, in no preferred order.</dd>
      <dt class="col-md-5 col-xl-4">{give("Ohio", [CAGE, PFDB], "birthplace", "city", [("Cincinnati", [CAGE]), ("Dayton", [PFDB])])}</dt><dd class="col-md-7 col-xl-8">Sources agree on the broad part. The ≈ mark shows where they differ on the detail.</dd>
      <dt class="col-md-5 col-xl-4">{tba()}</dt><dd class="col-md-7 col-xl-8">A broadcaster confirmed the date; no source gives a time yet.</dd>
      <dt class="col-md-5 col-xl-4">{calc("95", "days held", f"<p class='mb-1'>From the cited dates:</p><ul class='mb-0'><li>Won {val("Aug 30, 2026", [AEW_TITLES, CAGE], "won")}</li><li>Current reign: counted to today, Dec 3, 2026</li></ul>")}</dt><dd class="col-md-7 col-xl-8">A value we work out from cited ones. f(x) shows the inputs.</dd>
    </dl>
    <h2 class="h4">What we never do</h2>
    <ul><li>Pick one source over another.</li><li>Fill in a fact no source states.</li><li>Rate, rank by opinion or comment on anything.</li><li>Republish what sources write. We link to them.</li></ul>
  </div>
  <div class="col-lg-5"><h2 class="h4">Approved sources</h2>
    <div class="table-responsive"><table class="table table-sm table-nowrap"><thead><tr><th scope="col">Source</th><th scope="col">Kind</th><th scope="col">Used for</th></tr></thead><tbody>{rows}</tbody></table></div>
    <p class="small"><a href="coverage.html">How much each source covers</a></p></div>
</div>
{note("<strong>How sources work.</strong> Every cite popover's footer links here. Not a feature in the PRD, but someone meeting a quote mark, a Conflict badge or ≈ for the first time needs a key (Q14). "
      "Source pages (F26) are M3b; source names link nowhere until then. No ads: this sits with Coverage and source pages, which the Ad policy keeps ad-free.")}
"""
    return page("sources.html", "How sources work", body, ads=False)


# ------------------------------------------------------------------ components gallery


def page_components():
    tbc = B("AEW Collision", date(2026, 12, 26), "TNT", [TNT], 20, 22, href="event.html")
    cancelled = (
        '<li><article class="calendar-agenda-item calendar-event-navy is-cancelled" aria-label="AEW Collision, cancelled">'
        f'<span class="calendar-agenda-time"><span>8:00 PM ET{cite([TNT], "start time")}</span></span>'
        f'<span class="calendar-agenda-body"><span class="calendar-agenda-title"><a href="event.html">AEW Collision</a>{cite([TNT], "event name")}</span>'
        f'<span class="calendar-agenda-meta"><span>{val("TNT", [TNT], "network")}</span></span></span>'
        f'<span class="cite-badges">{badge_cited("Cancelled", "text-bg-danger", [TNT], "cancelled")}</span></article></li>'
    )
    preshow = (
        '<li><article class="calendar-agenda-item calendar-event-secondary" aria-label="Pre-show">'
        f'<span class="calendar-agenda-time"><span>7:00 PM ET{cite([HBO], "start time")}</span></span>'
        f'<span class="calendar-agenda-body"><span class="calendar-agenda-title"><a href="event-ppv.html">[Pre-show name]</a>{cite([AEW_EVENT], "pre-show name")}</span>'
        f'<span class="calendar-agenda-meta"><span>{val("HBO Max", [HBO], "service")}</span></span></span>'
        f'<span class="cite-badges">{badge_cited("Pre-show", "text-bg-secondary", [AEW_EVENT], "pre-show")}</span></article></li>'
    )
    agenda_demo = (
        '<div class="calendar-agenda"><section class="calendar-agenda-day" aria-label="Examples"><h3 class="calendar-agenda-date">'
        '<span class="calendar-date">26</span><span class="calendar-agenda-dayname">Saturday<small>Examples</small></span></h3>'
        f'<ul class="calendar-agenda-list">{agenda_item([tbc])}{cancelled}{preshow}</ul></section></div>'
    )
    body = f"""
<h1 class="h2 mb-1">Proposed components</h1>
<p class="text-body-secondary">Patterns the MVP needs that rb-design does not have yet. Each maps to an item in <code>RB-DESIGN-NOTES.md</code>. Styles live in <code>site/assets/proposed.css</code>.</p>

<h2 class="h4 mt-4" id="n1">N1 · Small conflict marker (give)</h2>
<p>Born in {give("Ohio", [CAGE, PFDB], "birthplace", "city", [("Cincinnati", [CAGE]), ("Dayton", [PFDB])])} · Duration {give("14 min", [CAGE], "duration", "seconds", [("14:52", [AEW_EVENT]), ("14:25", [CAGE])])}</p>
<p class="small text-body-secondary">Hover or focus shows a preview (CSS only). Click or tap opens the full list with each value's own sources (Popover API, no JS).</p>
<p class="mb-0">Compare with rb-design's full conflict: {conflict("start time", [("8:00 PM ET", [TNT]), ("7:00 PM ET", [AEW_PREVIEW])])}</p>

<h2 class="h4 mt-5" id="n2">N2 · Calendar states</h2>
<p><span class="cite-badges">{tba()}{badge_cited("No longer listed by TNT", "badge-unlisted", [TNT], "listing status")}{badge_cited("Cancelled", "text-bg-danger", [TNT], "cancelled")}{badge_cited("Pre-show", "text-bg-secondary", [AEW_EVENT], "pre-show")}{badge_cited("PPV", "text-bg-primary", [AEW_PPV], "event type")}</span></p>
{agenda_demo}
<p class="small text-body-secondary mt-2">Time-grid chip with no stated length (start only, open fading lower edge):</p>
<div class="calendar-timegrid" style="--bs-calendar-days: 2; --bs-calendar-day-start: 19; --bs-calendar-day-end: 23;" role="region" aria-label="Start-only example" tabindex="0">
  <div class="calendar-timegrid-head"><div class="calendar-timegrid-row"><div class="calendar-timegrid-corner">ET</div>
    <div class="calendar-column-header"><span class="calendar-column-weekday">Stated length</span></div><div class="calendar-column-header"><span class="calendar-column-weekday">No length</span></div></div></div>
  <div class="calendar-timegrid-body"><div class="calendar-times" aria-hidden="true"><div class="calendar-time">7 PM</div><div class="calendar-time">8 PM</div><div class="calendar-time">9 PM</div><div class="calendar-time">10 PM</div></div>
    <div class="calendar-column" role="group" aria-label="Stated length"><a class="calendar-event calendar-event-navy" href="#!" style="--bs-calendar-start: 20; --bs-calendar-end: 22;"><span class="calendar-event-title">AEW Dynamite</span><span class="calendar-event-time">8:00 – 10:00 PM</span><span class="calendar-event-meta">TBS</span></a></div>
    <div class="calendar-column" role="group" aria-label="No length"><a class="calendar-event calendar-event-navy is-start-only" href="#!" style="--bs-calendar-start: 20;"><span class="calendar-event-title">AEW Dynamite</span><span class="calendar-event-time">8:00 PM · length not stated</span></a></div>
  </div>
</div>

<h2 class="h4 mt-5" id="n3">N3 · Ad slots</h2>
{ad("banner")}
{ad("rect")}
<p class="small text-body-secondary">Reserved size before load, labelled "Advertisement", hatched so it can't be mistaken for content. Without JavaScript the slot is not rendered at all (ads are a progressive enhancement), so the reserved box must be added by the same script, or the space collapses cleanly (Q15).</p>

<h2 class="h4 mt-5" id="n4">N4 · Tip jar</h2>
<p>A gold button in the footer's Support column on every public page, not floating. Plain link to a hosted payment page. Shown to everyone, members included.</p>
<p class="mb-0"><a class="tip-jar" href="#!">Tip jar</a></p>

<h2 class="h4 mt-5" id="n5">N5 · Licensed image and no-image</h2>
<div class="row g-3" style="max-width: 40rem"><div class="col-6">{img("Example wrestler photo")}</div><div class="col-6">{no_img("JM")}</div></div>

<h2 class="h4 mt-5" id="n6">N6 · Coverage note</h2>
{coverage_note()}

<h2 class="h4 mt-5" id="n7">N7 · Calculated value</h2>
<p>Days held: {calc("95", "days held", f"<p class='mb-1'>From the cited dates:</p><ul class='mb-0'><li>Won {val("Aug 30, 2026", [AEW_TITLES, CAGE], "won")}</li><li>Current reign: counted to today, Dec 3, 2026</li></ul>")}</p>

<h2 class="h4 mt-5" id="n8">N8 · Where to watch, with affiliate label</h2>
<ul class="watch-list" style="max-width: 40rem">
  <li><div><strong>{val("HBO Max", [HBO], "service")}</strong><div class="small text-body-secondary">{val("PPV purchase", [AEW_PPV], "how to watch")}</div></div><div class="d-flex gap-2 align-items-center"><span class="badge badge-affiliate">Affiliate link</span><a class="btn btn-sm btn-primary" href="#!">Go to HBO Max</a></div></li>
  <li><div><strong>{val("TNT", [TNT], "service")}</strong><div class="small text-body-secondary">{val("Cable", [TNT], "how to watch")}</div></div><a class="btn btn-sm btn-outline-primary" href="#!">Go to TNT</a></li>
</ul>

<h2 class="h4 mt-5" id="n12">N12 · Verified badge (M9)</h2>
<p>Account name <span class="badge badge-verified">Verified</span></p>

<h2 class="h4 mt-5" id="n14">N14 · Qualifier label</h2>
<p>Height {val("6 ft 4 in", [CAGE], "height")}<span class="q-label">Billed</span> · Injury {val("[injury]", [AEW_EVENT], "storyline injury")}<span class="q-label">Storyline</span> · Injury {val("[injury]", [CAGE], "real-life injury")}<span class="q-label">Real life</span></p>

<h2 class="h4 mt-5" id="dark">Dark mode check</h2>
<div data-bs-theme="dark" class="bg-body text-body p-4 border ad-contained">
  <p class="d-flex flex-wrap column-gap-4 row-gap-2 align-items-baseline"><span>Born in {give("Ohio", [CAGE, PFDB], "birthplace", "city", [("Cincinnati", [CAGE]), ("Dayton", [PFDB])])}</span><span>{tba()}</span><span>{badge_cited("No longer listed by TNT", "badge-unlisted", [TNT], "listing status")}</span><span>{calc("95", "days held", f"<p class='mb-1'>From the cited dates:</p><ul class='mb-0'><li>Won {val("Aug 30, 2026", [AEW_TITLES, CAGE], "won")}</li><li>Current reign: counted to today, Dec 3, 2026</li></ul>")}</span></p>
  {coverage_note()}
  {ad("banner")}
</div>
"""
    return page("components.html", "Proposed components", body, ads=False)


# ------------------------------------------------------------------ errors


def page_404():
    body = """
<div class="text-center py-6">
  <p class="display-1 text-gold-ramp mb-0">404</p>
  <h1 class="h2">That page isn't on the card.</h1>
  <p class="text-body-secondary">The link may be wrong, or the record may not exist yet.</p>
  <form class="d-flex gap-2 justify-content-center my-4" role="search" action="search.html" method="get">
    <label class="visually-hidden" for="q404">Search</label>
    <input class="form-control" style="max-width: 22rem" type="search" id="q404" name="q" placeholder="Wrestler, title or show">
    <button class="btn btn-primary" type="submit">Search</button>
  </form>
  <p><a href="events-week.html">Calendar</a> · <a href="roster.html">Roster</a> · <a href="titles.html">Titles</a></p>
</div>"""
    body += note("<strong>404.</strong> No ads (Ad policy). Brand voice permits wrestling flavour in chrome copy; facts stay plain.")
    return page("404.html", "Not found", body, ads=False)


def page_offline():
    body = f"""
<div class="text-center py-6">
  <h1 class="h2">You're offline.</h1>
  <p class="text-body-secondary">Pages you've opened before still work. This one needs a connection.</p>
  <p><a class="btn btn-primary" href="events-agenda.html">Open the saved agenda</a></p>
</div>
{note("<strong>Offline (PWA).</strong> R7 says responses are cached and the app installs to the home screen; it doesn't define offline behaviour. "
      "Proposal: the service worker caches the agenda and recently viewed pages and shows this page otherwise (Q16). The service worker is JavaScript, so this only exists for JS-on installs.")}
"""
    return page("offline.html", "Offline", body, ads=False)


# ------------------------------------------------------------------ membership (M9)


M9 = ('<div class="alert alert-info small py-2">Membership ships at <strong>M9</strong>, after the public beta. '
      "The PRD calls ad-free membership part of the MVP; see notes Q17.</div>")


def page_join():
    body = f"""
{M9}
<div class="row justify-content-center"><div class="col-md-8 col-lg-6">
<h1 class="display-6 text-marquee mb-2">Membership</h1>
<p class="lead">$4 a month. Turns off ads. That's it for now.</p>
<div class="card frame-bracket mb-3"><div class="card-body">
  <ul class="mb-3"><li>No ads anywhere on the site</li><li>Everything else stays free for everyone: calendar, feeds, history, sources</li><li>Billed monthly, cancel any time</li></ul>
  <a class="btn btn-primary btn-lg w-100" href="#!">Join for $4 a month</a>
  <p class="small text-body-secondary mt-2 mb-0">You'll pay on [payment provider]'s page. Already a member? <a href="signin.html">Sign in</a>.</p>
</div></div>
<p class="small text-body-secondary">Comments, ratings, saved views and a shop discount are planned for members later. If you stop paying, you keep your login and see ads again.</p>
</div></div>
{note("<strong>Join (M9).</strong> No ads on sign-in, payment and account pages (Ad policy). Payment provider not chosen. No annual plan (owner's ruling).")}
"""
    return page("join.html", "Membership", body, ads=False)


def page_signin():
    body = f"""
{M9}
<div class="row justify-content-center"><div class="col-md-6 col-lg-4">
<h1 class="h2 mb-3">Sign in</h1>
<form method="post" action="account.html">
  <div class="mb-3"><label class="form-label" for="em">Email</label><input class="form-control" type="email" id="em" name="email" autocomplete="email" required></div>
  <div class="mb-3"><label class="form-label" for="pw">Password</label><input class="form-control" type="password" id="pw" name="password" autocomplete="current-password" required></div>
  <button class="btn btn-primary w-100" type="submit">Sign in</button>
</form>
<p class="small mt-2 d-flex flex-wrap column-gap-3"><a class="d-inline-block py-2" href="#!">Forgot your password?</a><a class="d-inline-block py-2" href="join.html">Become a member</a></p>
</div></div>
{note("<strong>Sign in (M9).</strong> Email and push are trashed for good, so password reset can't be an emailed link. How does a member recover an account? Big open question (Q18). "
      "Passkeys would avoid passwords but need JavaScript (WebAuthn), conflicting with the no-JS baseline. "
      "The tip jar is left out of the footer here, as on the paywall: should it show (Q20)?")}
"""
    return page("signin.html", "Sign in", body, ads=False, tip=False)


def page_account():
    body = f"""
{M9}
<h1 class="h2 mb-3">Your account</h1>
<div class="row g-4"><div class="col-md-7">
<dl class="row">
  <dt class="col-sm-4">Name</dt><dd class="col-sm-8">[display name] <span class="badge badge-verified">Verified</span></dd>
  <dt class="col-sm-4">Membership</dt><dd class="col-sm-8">Invited by the owner · no ads · no charge</dd>
  <dt class="col-sm-4">Member since</dt><dd class="col-sm-8">[date]</dd>
</dl>
<div class="alert alert-warning small"><strong>Lapsed example:</strong> "Your last payment didn't go through. You're still signed in, but you'll see ads until you <a href="#!">update your payment</a>."</div>
<form method="post"><button class="btn btn-outline-secondary" type="submit">Sign out</button></form>
</div></div>
{note("<strong>Account (M9).</strong> Shows paying vs invited (counted separately in metrics), and the lapsed state. Verified badge appears only for invite-link accounts.")}
"""
    return page("account.html", "Your account", body, member=True, ads=False)


def page_invite():
    body = f"""
{M9}
<div class="row justify-content-center"><div class="col-md-7 col-lg-5">
<p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Private invitation</p>
<h1 class="display-6 text-marquee mb-2">You're invited</h1>
<p>This link was sent to you personally by RopeBreak.net's owner. Create an account with it and you get free membership and a <span class="badge badge-verified">Verified</span> badge, so fans know it's really you.</p>
<form method="post" action="account.html" class="card frame-bracket"><div class="card-body">
  <div class="mb-3"><label class="form-label" for="dn">Display name</label><input class="form-control" id="dn" name="display_name" autocomplete="nickname" required></div>
  <div class="mb-3"><label class="form-label" for="iem">Email</label><input class="form-control" type="email" id="iem" name="email" autocomplete="email" required></div>
  <div class="mb-3"><label class="form-label" for="ipw">Password</label><input class="form-control" type="password" id="ipw" name="password" autocomplete="new-password" required></div>
  <button class="btn btn-primary w-100" type="submit">Create my account</button>
  <p class="small text-body-secondary mt-2 mb-0">This link works once and expires on [date].</p>
</div></form>
</div></div>
{note("<strong>Invite sign-up (M9).</strong> Expired, used and revoked links each need their own error page (Q19).")}
"""
    return page("invite.html", "You're invited", body, ads=False)


def page_paywall():
    body = """
<div class="row justify-content-center py-4"><div class="col-md-8 col-lg-6">
<h1 class="h2">Reading RopeBreak.net here takes a membership</h1>
<p>RopeBreak.net is paid for by ads. Where you are, the rules for showing ads need work a one-person site can't take on, so we don't show ads here at all.</p>
<p>Instead, reading the site from here takes a membership: <strong>$4 a month</strong>, billed monthly, cancel any time.</p>
<p><a class="btn btn-primary" href="join.html">Become a member</a> <a class="btn btn-link" href="signin.html">Sign in</a></p>
</div></div>"""
    body += note("<strong>Paywall (M9).</strong> Wording follows the Ad policy. The paywalled-region list starts empty, so nobody sees this until a region is added. No tip jar? Not specified (Q20).")
    return page("paywall.html", "Membership required", body, ads=False, tip=False)


PAGES = [page_search, page_search_typo, page_search_empty, page_subscribe, page_coverage, page_sources, page_components,
         page_404, page_offline, page_join, page_signin, page_account, page_invite, page_paywall]
