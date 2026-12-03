"""Event detail pages (R2), linking to people on the card and recorded matches (M3)."""

from __future__ import annotations

from lib import (AEW_EVENT, AEW_EVENTS, AEW_PPV, AEW_PREVIEW, AEW_RESULTS, CAGE, HBO, PFDB, TBS, TNT, ad,
                 badge_cited, cite, conflict, coverage_note, esc, give, img, no_img, note, page, tba, val)


def breadcrumb(*crumbs: tuple[str, str]) -> str:
    items = "".join(
        f'<li class="breadcrumb-item"><a href="{h}">{esc(t)}</a></li>' if h else
        f'<li class="breadcrumb-item active" aria-current="page">{esc(t)}</li>'
        for t, h in crumbs
    )
    return f'<nav aria-label="Breadcrumb"><ol class="breadcrumb small">{items}</ol></nav>'


def facts(rows: list[tuple[str, str]]) -> str:
    return '<dl class="row mb-0">' + "".join(
        f'<dt class="col-sm-4 col-lg-3 text-body-secondary fw-normal">{k}</dt><dd class="col-sm-8 col-lg-9">{v}</dd>'
        for k, v in rows
    ) + "</dl>"


def people_list(names: list[tuple[str, str]], srcs) -> str:
    lis = "".join(f'<li class="list-inline-item mb-1"><a href="{h}">{esc(n)}</a></li>' for n, h in names)
    return f'<ul class="list-inline mb-1">{lis}</ul><p class="small text-body-secondary mb-0">As listed under "Scheduled to Appear"{cite(srcs, "people scheduled")}</p>'


def watch_block(rows: list[str], heading: str = "Where to watch") -> str:
    return f'<section class="mb-4" aria-labelledby="watch"><h2 class="h3" id="watch">{heading}</h2><ul class="watch-list">{"".join(rows)}</ul></section>'


def watch_row(service: str, detail: str, srcs, link: str, affiliate: bool = False) -> str:
    aff = '<span class="badge badge-affiliate">Affiliate link</span>' if affiliate else ""
    btn = "btn-primary" if affiliate else "btn-outline-primary"
    return (
        f'<li><div><strong>{val(esc(service), srcs, "where to watch")}</strong>'
        f'<div class="small text-body-secondary">{detail}</div></div>'
        f'<div class="d-flex gap-2 align-items-center">{aff}<a class="btn btn-sm {btn}" href="{link}" rel="nofollow noopener sponsored">Go to {esc(service)}</a></div></li>'
    )


# ------------------------------------------------------------------ past weekly show


def page_event_past():
    head = f"""
{breadcrumb(("Calendar", "events-week.html"), ("AEW", "promotion.html"), ("AEW Dynamite, Dec 2, 2026", ""))}
<div class="row g-4 align-items-start">
  <div class="col-md-4 col-lg-3 order-2 lead-media">{no_img("AEW", "16 / 9")}</div>
  <div class="col-md-8 col-lg-9 order-1">
    <p class="stat small text-uppercase ls-wide text-body-secondary mb-1">AEW · Weekly show · Past</p>
    <h1 class="display-6 mb-2">AEW Dynamite{cite([AEW_EVENT, TBS, CAGE], "event name")}</h1>
    <p class="lead mb-1">{val("Wednesday, December 2, 2026", [AEW_EVENT, TBS, CAGE], "date")}</p>
    <p class="mb-0">{give("Laredo, Texas", [AEW_EVENT, CAGE], "city and state", "venue name",
        [("Sames Auto Arena", [AEW_EVENT]), ("Laredo Energy Arena", [CAGE])])}</p>
  </div>
</div>"""

    bc = f"""
<section class="my-4" aria-labelledby="bc"><h2 class="h3" id="bc">Broadcasts</h2>
<div class="table-responsive"><table class="table align-middle cite-quiet table-nowrap">
<thead><tr><th scope="col">Service</th><th scope="col">Show</th><th scope="col">Start</th><th scope="col">Length</th><th scope="col">First run</th></tr></thead>
<tbody>
<tr><th scope="row" class="cell-nowrap">{val("TBS", [TBS], "network")}</th><td>{val("AEW Dynamite", [TBS], "show")}</td>
  <td class="cell-nowrap">{val('<time datetime="2026-12-03T01:00Z">8:00 PM ET</time>', [TBS, HBO], "start time")}</td>
  <td>{conflict("length", [("120 min", [TBS]), ("3 hours", [AEW_EVENT])])}</td>
  <td>{val("Yes", [TBS], "first run")}</td></tr>
<tr><th scope="row" class="cell-nowrap">{val("TBS", [TBS], "network")}</th><td>{val("AEW Collision", [TBS], "show")}</td>
  <td class="cell-nowrap">{val('<time datetime="2026-12-03T03:00Z">10:00 PM ET</time>', [TBS], "start time")}</td>
  <td>{val("60 min", [TBS], "length")}</td><td>{val("Yes", [TBS], "first run")}</td></tr>
<tr><th scope="row" class="cell-nowrap">{val("HBO Max", [HBO], "network")}</th><td>{val("AEW Dynamite", [HBO], "show")}</td>
  <td class="cell-nowrap">{val('<time datetime="2026-12-03T01:00Z">8:00 PM ET</time>', [HBO], "start time")}</td>
  <td>{val("Ends 10:15 PM ET", [HBO], "end time")}</td><td class="small absent">Not stated</td></tr>
<tr><th scope="row" class="cell-nowrap">{val("HBO Max", [HBO], "network")}</th><td>{val("AEW Collision", [HBO], "show")}</td>
  <td class="cell-nowrap">{val('<time datetime="2026-12-03T03:00Z">10:00 PM ET</time>', [HBO], "start time")}</td>
  <td>{val("Ends 11:15 PM ET", [HBO], "end time")}</td><td class="small absent">Not stated</td></tr>
</tbody></table></div>
<p class="table-scroll-hint">Scroll the table sideways for more columns.</p>
<p class="small text-body-secondary">Each service's listing is shown as that service gives it. AEW's event page calls this a three-hour Dynamite; TBS lists two hours of Dynamite and one of Collision. Both are shown.</p>
</section>"""

    watch = watch_block([
        watch_row("HBO Max", f'On-demand replay{cite([HBO], "replay link")} · HBO Max says an account is needed', [HBO], "#!", affiliate=True),
    ], "Watch it now")

    matches = [
        ("Rex Calloway def. Dante Vale", "match.html", [AEW_RESULTS, CAGE], "14:52"),
        ("The Night Shift def. Ortega &amp; Bloom", "match.html", [AEW_RESULTS, CAGE, PFDB], "11:08"),
        ("Mara Quinn (c) def. Ivy Sterling — title match", "match.html", [AEW_RESULTS, CAGE], "9:31"),
        ("Jon Moxley def. Calder Brooks", "match.html", [AEW_RESULTS, CAGE, PFDB], "17:20"),
    ]
    mrows = "".join(
        f'<li class="list-group-item d-flex justify-content-between align-items-start gap-3">'
        f'<div class="me-auto"><a href="{h}">{t}</a>{cite(s, "result")}</div>'
        f'<span class="stat small text-body-secondary">{val(d, s[1:2], "duration")}</span></li>'
        for t, h, s, d in matches
    )
    card = f"""
<section class="my-4" aria-labelledby="card"><div class="card frame-bracket">
  <div class="card-header d-flex justify-content-between align-items-baseline">
    <h2 class="text-marquee fs-3 mb-0" id="card">Results</h2><span class="stat small text-body-secondary">4 matches recorded</span></div>
  <ol class="list-group list-group-flush list-group-numbered">{mrows}</ol>
</div>
<p class="small text-body-secondary mt-2">Matches appear as sources publish them. Order is the order sources list them.</p></section>"""

    people = f"""
<section class="my-4" aria-labelledby="ppl"><h2 class="h3" id="ppl">On the card</h2>
{people_list([("Jon Moxley", "wrestler.html"), ("Mara Quinn", "wrestler.html"), ("Rex Calloway", "wrestler.html"), ("The Night Shift", "team.html"), ("Ivy Sterling", "wrestler.html")], [AEW_EVENT])}
</section>"""

    body = (head + bc + card + watch + ad("banner", "After where-to-watch") + people
            + f'<section class="my-4"><h2 class="h5">Also on this record</h2><p class="small mb-0">Event IDs kept per source: allelitewrestling.com #31 · Cagematch #[id] · ProFightDB #[id]. <a href="sources.html">How sources work</a>.</p></section>'
            + ad("banner", "Foot of page") + coverage_note()
            + note("<strong>Event, past.</strong> Leads with what the fan came for (name, date, place), then broadcasts, results, watch options. "
                   "<em>Venue</em> uses the proposed small-conflict marker (≈): city and state are agreed, the venue name differs (a renamed building), so it is revealed on hover/focus/tap. "
                   "<em>Length</em> is a full conflict. HBO Max gives end times, not lengths: turning start/end into minutes is a calculated value not on the PRD's allowed list, so end times are shown as stated (notes Q6). "
                   "Two ad slots per the Ad policy: after where-to-watch, and at the foot. No event image is licensed, so the no-image state shows (N5)."))
    return page("event-past.html", "AEW Dynamite — Dec 2, 2026", body, active="events")


# ------------------------------------------------------------------ upcoming weekly show with a conflict


def page_event_upcoming():
    body = f"""
{breadcrumb(("Calendar", "events-week.html"), ("AEW", "promotion.html"), ("AEW Collision, Dec 12, 2026", ""))}
<div class="row g-4 align-items-start">
  <div class="col-md-4 col-lg-3 order-2 lead-media">{img("Arena photo for this event", ratio="16 / 9")}</div>
  <div class="col-md-8 col-lg-9 order-1">
    <p class="stat small text-uppercase ls-wide text-body-secondary mb-1">AEW · Weekly show · Upcoming</p>
    <h1 class="display-6 mb-2">AEW Collision{cite([TNT, AEW_EVENTS], "event name")}</h1>
    <p class="lead mb-2">{val("Saturday, December 12, 2026", [TNT, AEW_EVENTS], "date")}</p>
    <div class="alert alert-warning py-2 px-3 mb-2" role="note">
      <strong>Start time on TNT:</strong> {conflict("start time on TNT", [('<time datetime="2026-12-13T01:00Z">8:00 PM ET</time>', [TNT]), ('<time datetime="2026-12-13T00:00Z">7:00 PM ET</time>', [AEW_PREVIEW])])}
      <div class="small mt-1">Sources disagree. Calendar feeds use the earliest stated time and mark it disputed.</div>
    </div>
    <p class="mb-0">{val("Omaha, Nebraska", [AEW_EVENTS], "city and state")}</p>
  </div>
</div>
<section class="my-4" aria-labelledby="bc"><h2 class="h3" id="bc">Broadcasts</h2>
<div class="table-responsive"><table class="table align-middle table-nowrap">
<thead><tr><th scope="col">Service</th><th scope="col">Start</th><th scope="col">Length</th><th scope="col">First run</th></tr></thead>
<tbody><tr><th scope="row" class="cell-nowrap">{val("TNT", [TNT, AEW_PREVIEW], "network")}</th>
<td class="cell-nowrap">{conflict("start time", [("8:00 PM ET", [TNT]), ("7:00 PM ET", [AEW_PREVIEW])])}</td>
<td>{val("120 min", [TNT], "length")}</td><td>{val("Yes", [TNT], "first run")}</td></tr></tbody></table></div>
</section>
{watch_block([watch_row("HBO Max", "Streams TNT live, as AEW's preview states", [AEW_PREVIEW], "#!", affiliate=True),
              watch_row("TNT", "Cable and satellite, as TNT lists it", [TNT, AEW_PREVIEW], "#!")])}
{ad("banner", "After where-to-watch")}
<section class="my-4" aria-labelledby="ppl"><h2 class="h3" id="ppl">Scheduled to appear</h2>
{people_list([("Jon Moxley", "wrestler.html"), ("Mara Quinn", "wrestler.html"), ("The Night Shift", "team.html")], [AEW_EVENTS])}
<p class="small text-body-secondary mt-2 mb-0">Results will be listed here after the show, as sources publish them.</p></section>
{ad("banner", "Foot of page")}
{coverage_note()}
{note("<strong>Event, upcoming, with a full conflict.</strong> A start time of 7:00 vs 8:00 'differs on the part that matters most', so every value is visible without hovering, high on the page. "
      "Affiliate placement: HBO Max listed first <em>only if it pays</em>, labelled 'Affiliate link' (N8); it pays here, so it comes before TNT, which the sources list first. "
      "Is a broadcast row needed per service when only one service is listed? Kept for consistency.")}
"""
    return page("event.html", "AEW Collision — Dec 12, 2026", body, active="events")


# ------------------------------------------------------------------ PPV, Time TBA


def page_event_ppv():
    body = f"""
<section class="bg-navy fx-scanlines px-3 px-lg-5 py-5" data-bs-theme="dark">
  <div class="container-xl">
    {breadcrumb(("Calendar", "events-month.html"), ("AEW", "promotion.html"), ("AEW Worlds End", ""))}
    <p class="stat small text-uppercase ls-wide text-body-secondary mb-2">AEW · PPV · {val("Saturday, December 19, 2026", [HBO, AEW_PPV], "date")}</p>
    <h1 class="display-3 text-gold-ramp rule-hard d-inline-block mb-3">AEW Worlds End{cite([HBO, AEW_PPV], "event name")}</h1>
    <p class="lead text-cream mb-1">{val("Minneapolis, Minnesota", [HBO, AEW_PPV], "city and state")}</p>
    <p class="mb-0 text-cream"><span class="cite-badges">{badge_cited("PPV", "text-bg-primary", [AEW_PPV], "event type")}<span>{tba()}</span></span></p>
  </div>
</section>
<div class="container-xl py-4">
  <section class="mb-4" aria-labelledby="bc"><h2 class="h3" id="bc">Broadcasts</h2>
  <div class="table-responsive"><table class="table align-middle">
  <thead><tr><th scope="col">Service</th><th scope="col">Date</th><th scope="col">Start</th><th scope="col">Pre-show</th></tr></thead>
  <tbody><tr><th scope="row" class="cell-nowrap">{val("HBO Max", [HBO, AEW_PPV], "service")}</th><td>{val("Sat, Dec 19", [HBO], "date")}</td>
  <td>{tba()}<div class="small text-body-secondary">No source states a time yet</div></td><td class="small absent">None listed yet</td></tr></tbody></table></div>
  <p class="small text-body-secondary">HBO Max lists this PPV by date. It shows as Time TBA here and as an all-day entry in calendar feeds until a source gives the time.</p>
  </section>
  {watch_block([watch_row("HBO Max", "Pay-per-view purchase, as AEW's PPV page lists it", [AEW_PPV, HBO], "#!", affiliate=True),
                watch_row("PPV platform [B]", "Pay-per-view purchase", [AEW_PPV], "#!")])}
  {ad("banner", "After where-to-watch")}
  <section class="my-4" aria-labelledby="ppl"><h2 class="h3" id="ppl">Scheduled to appear</h2>
  {people_list([("Jon Moxley", "wrestler.html"), ("Mara Quinn", "wrestler.html"), ("Rex Calloway", "wrestler.html")], [AEW_EVENTS])}</section>
  {ad("banner", "Foot of page")}
  {coverage_note()}
  {note("<strong>PPV, Time TBA.</strong> PPV gets the page's loud moment (display type, gold ramp, scanlines), per rb-design's one-loudest-moment rule. "
        "Name comes from HBO Max image alt text (the only accessible name, per source rules). "
        "Ticket links (F53) are M3b and not shown. The announced card (F5) is M3b, so only 'Scheduled to appear' names are listed.")}
</div>"""
    return page("event-ppv.html", "AEW Worlds End — Dec 19, 2026", body, active="events", container=False)


PAGES = [page_event_past, page_event_upcoming, page_event_ppv]
