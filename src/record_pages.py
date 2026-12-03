"""Record pages (R9, F12): person, character, team, roster, titles, title, match, promotion."""

from __future__ import annotations

from event_pages import breadcrumb, facts
from lib import (AEW_RESULTS, AEW_ROSTER, AEW_TITLES, CAGE, COMMONS, PFDB, TBS, TNT, HBO, ad, calc, cite,
                 conflict, coverage_note, esc, give, glue, img, no_img, note, page, val)


def q(label: str) -> str:
    """PROPOSED (N14): claim qualifier label: billed, storyline, real life."""
    return f'<span class="q-label">{label}</span>'


def ids_line(pairs: list[tuple[str, str]]) -> str:
    return (
        '<p class="small text-body-secondary mt-3 mb-0">Source IDs: '
        + " · ".join(f"{esc(a)} {esc(b)}" for a, b in pairs)
        + ' · <a href="sources.html">How sources work</a></p>'
    )


# ------------------------------------------------------------------ wrestler (person)


def page_wrestler():
    photo_cap = (
        'Photo: <a href="#!">[author]</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a>, '
        'via <a href="#!">Wikimedia Commons</a> (filed under "Dean Ambrose"). Resized by RopeBreak.net.'
        f'{cite([COMMONS], "image licence and author")}'
    )
    reigns = "".join(
        f'<tr><td><a href="title.html">AEW World Championship</a></td><td>{val(a, [AEW_TITLES, CAGE], "won")}</td>'
        f'<td>{val(b, [AEW_TITLES, CAGE], "lost")}</td><td class="stat">{calc(c, "reign length", f"<p class=mb-1>From the cited start and end dates:</p><ul class=mb-0><li>Won {val(a, [AEW_TITLES, CAGE], 'won')}</li><li>Lost {val(b, [AEW_TITLES, CAGE], 'lost')}</li></ul>")}</td></tr>'
        for a, b, c in [("[date]", "[date]", "[n]"), ("[date]", "[date]", "[n]")]
    )
    matches = "".join(
        f'<tr><td class="text-nowrap">{d}</td><td><a href="event-past.html">{e}</a></td><td><a href="match.html">{m}</a>{cite([AEW_RESULTS, CAGE], "result")}</td></tr>'
        for d, e, m in [
            ("Dec 2, 2026", "AEW Dynamite", "def. Calder Brooks"),
            ("Nov 21, 2026", "AEW Collision", "def. Dante Vale"),
            ("Nov 18, 2026", "AEW Dynamite", "with The Night Shift def. Ortega, Bloom &amp; Vale"),
        ]
    )
    body = f"""
{breadcrumb(("Roster", "roster.html"), ("Jon Moxley", ""))}
<div class="row g-4">
  <div class="col-sm-5 col-md-4 col-lg-3 lead-media">{img("Jon Moxley wrestling, photographed at a live event", photo_cap)}</div>
  <div class="col-sm-7 col-md-8 col-lg-9">
    <p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Wrestler · AEW</p>
    <h1 class="display-5 text-marquee mb-3">Jon Moxley{cite([AEW_ROSTER, CAGE, PFDB], "name")}</h1>
    {facts([
        ("Also known as", f'{val("Dean Ambrose", [CAGE], "other ring name")} <span class="small text-body-secondary">(<a href="character.html">character page</a>)</span>'),
        ("Born in", give("Ohio", [CAGE, PFDB], "birthplace", "city", [("Cincinnati", [CAGE]), ("Dayton", [PFDB])])),
        ("Height", f'{val("6 ft 4 in", [CAGE, PFDB], "height")} {q("Billed")}'),
        ("Weight", f'{val("234 lb", [CAGE], "weight")} {q("Billed")}'),
        ("Career start", val("2004", [CAGE], "career start")),
        ("Roles", val("Wrestler", [AEW_ROSTER, CAGE], "role")),
        ("Groups", f'<a href="team.html">The Night Shift</a>{cite([CAGE], "membership")} <span class="small text-body-secondary">since [date]</span>'),
    ])}
  </div>
</div>
{ad("banner", "After the first section")}
<section class="my-4" aria-labelledby="titles"><h2 class="h3" id="titles">Title reigns</h2>
<div class="table-responsive"><table class="table table-sm cite-quiet align-middle table-nowrap">
<thead><tr><th scope="col">Title</th><th scope="col">Won</th><th scope="col">Lost</th><th scope="col">Days</th></tr></thead>
<tbody>{reigns}</tbody></table></div></section>
<section class="my-4" aria-labelledby="matches"><h2 class="h3" id="matches">AEW matches</h2>
<div class="table-responsive"><table class="table table-sm cite-quiet align-middle">
<thead><tr><th scope="col">Date</th><th scope="col">Event</th><th scope="col">Match</th></tr></thead>
<tbody>{matches}</tbody></table></div>
<nav aria-label="More matches"><ul class="pagination pagination-sm"><li class="page-item active"><a class="page-link" href="#!" aria-current="page">1</a></li><li class="page-item"><a class="page-link" href="#!">2</a></li><li class="page-item"><a class="page-link" href="#!">3</a></li><li class="page-item"><a class="page-link" href="#!">Next</a></li></ul></nav>
</section>
{ids_line([("allelitewrestling.com", "roster #[id]"), ("Cagematch", "#[id]"), ("ProFightDB", "#[id]")])}
{ad("banner", "One per screen of content, long pages only")}
{coverage_note()}
{note("<strong>Wrestler.</strong> Leads with the licensed photo (R6). Commons files him under 'Dean Ambrose'; the caption says so, and the licence and author are themselves cited. "
      "<em>Born in</em> is the PRD's own give example: 'Ohio' cited to both, ≈ reveals Cincinnati / Dayton. "
      "Billed values carry a qualifier label (proposed N14). Days held uses the proposed calculated-value marker (f(x)) that shows its cited inputs (N7). "
      "Open: what name heads a <em>person</em> page when sources give no legal name (Q8). Career strip (D5), head-to-head (D4) and In the news (N1) come later and are not shown.")}
"""
    return page("wrestler.html", "Jon Moxley", body, active="roster")


# ------------------------------------------------------------------ character


def page_character():
    body = f"""
{breadcrumb(("Roster", "roster.html"), ("Jon Moxley", "wrestler.html"), ("Dean Ambrose (character)", ""))}
<p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Character</p>
<h1 class="display-6 mb-3">Dean Ambrose{cite([CAGE], "character name")}</h1>
<section class="mb-4" aria-labelledby="portrayed"><h2 class="h4" id="portrayed">Portrayed by</h2>
<div class="table-responsive"><table class="table align-middle table-nowrap">
<thead><tr><th scope="col">Performer</th><th scope="col">From</th><th scope="col">To</th><th scope="col">Promotions</th></tr></thead>
<tbody><tr><td>{glue('<a href="wrestler.html">Jon Moxley</a>', cite([CAGE], "portrayed by"))}</td><td>{val("2011", [CAGE], "from")}</td><td>{val("2019", [CAGE], "to")}</td>
<td>WWE <span class="small text-body-secondary">(not covered yet)</span>{cite([CAGE], "promotion")}</td></tr></tbody></table></div></section>
<p class="small text-body-secondary">No AEW matches are recorded under this name. Promotions RopeBreak.net does not cover yet have no pages of their own.</p>
{ad("banner")}
{coverage_note()}
{note("<strong>Character (F12).</strong> Person and Character are separate records linked by dated 'portrays' claims. "
      "Shown with one performer; a shared mask (Sin Cara, Diesel) lists several rows, each dated and cited. "
      "Open: should an AEW-only site publish character pages for gimmicks used only outside AEW (Q9)?")}
"""
    return page("character.html", "Dean Ambrose (character)", body, active="roster")


# ------------------------------------------------------------------ team


def page_team():
    members = "".join(
        f'<tr><td><a href="wrestler.html">{n}</a>{cite([CAGE], "member")}</td><td>{f}</td><td>{t}</td></tr>'
        for n, f, t in [
            ("Jon Moxley", val("[date]", [CAGE], "joined"), '<span class="text-body-secondary small">Current</span>'),
            ("Rex Calloway", val("[date]", [CAGE, PFDB], "joined"), '<span class="text-body-secondary small">Current</span>'),
            ("Dante Vale", '<span class="small absent">Not stated</span>', val("[date]", [CAGE], "left")),
        ]
    )
    body = f"""
{breadcrumb(("Roster", "roster.html"), ("The Night Shift", ""))}
<div class="row g-4">
  <div class="col-sm-5 col-md-4 col-lg-3 lead-media lead-media-sm">{no_img("NS", "1 / 1")}</div>
  <div class="col-sm-7 col-md-8 col-lg-9">
    <p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Faction · AEW</p>
    <h1 class="display-5 text-marquee mb-3">The Night Shift{cite([AEW_ROSTER, CAGE], "name")}</h1>
    <h2 class="h4">Members</h2>
    <div class="table-responsive"><table class="table table-sm align-middle cite-quiet">
    <thead><tr><th scope="col">Member</th><th scope="col">Joined</th><th scope="col">Left</th></tr></thead><tbody>{members}</tbody></table></div>
    <p class="small text-body-secondary mb-0">Dates appear only where a source states them.</p>
  </div>
</div>
{ad("banner")}
{coverage_note()}
{note("<strong>Team / faction.</strong> Membership is a dated relationship claim. A missing date is shown as 'Not stated', never filled in. "
      "No licensed group photo, so the no-image tile with initials shows (N5).")}
"""
    return page("team.html", "The Night Shift", body, active="roster")


# ------------------------------------------------------------------ roster


def page_roster():
    people = [
        ("Jon Moxley", "wrestler.html", True), ("Mara Quinn", "wrestler.html", True), ("Rex Calloway", "wrestler.html", False),
        ("Ivy Sterling", "wrestler.html", True), ("Dante Vale", "wrestler.html", False), ("Calder Brooks", "wrestler.html", True),
        ("Nia Ortega", "wrestler.html", False), ("Sol Bloom", "wrestler.html", True), ("The Night Shift", "team.html", False),
        ("Ash Merrick", "wrestler.html", False), ("Bea Lowell", "wrestler.html", True), ("Cass Holloway", "wrestler.html", False),
    ]
    tiles = "".join(
        f'<li class="roster-tile">{img(n, '<a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a> · <a href="#!">[author]</a>', "4 / 5") if has else no_img("".join(w[0] for w in n.split()[:2]))}'
        f'<a class="stretched" href="{h}">{n}</a></li>'
        for n, h, has in people
    )
    body = f"""
<h1 class="display-6 text-marquee mb-1">AEW roster</h1>
<p class="text-body-secondary">{val("Everyone on AEW's official roster page", [AEW_ROSTER], "roster")}, with a photo where a Creative Commons or public-domain one exists.</p>
<ul class="nav nav-tabs mb-3">
  <li class="nav-item"><a class="nav-link active" aria-current="page" href="roster.html">Current roster</a></li>
  <li class="nav-item"><a class="nav-link" href="roster.html?all=1"><span class="d-none d-sm-inline">Everyone who has wrestled in AEW</span><span class="d-sm-none">All-time</span></a></li>
</ul>
<form class="filter-bar mb-3" action="roster.html" method="get">
  <fieldset><legend>Show</legend>
  <div class="form-check form-check-inline me-0"><input class="form-check-input" type="radio" name="kind" id="k-all" value="" checked><label class="form-check-label" for="k-all">All</label></div>
  <div class="form-check form-check-inline me-0"><input class="form-check-input" type="radio" name="kind" id="k-w" value="wrestler"><label class="form-check-label" for="k-w">Wrestlers</label></div>
  <div class="form-check form-check-inline me-0"><input class="form-check-input" type="radio" name="kind" id="k-t" value="team"><label class="form-check-label" for="k-t">Teams and factions</label></div>
  <div class="form-check form-check-inline me-0"><input class="form-check-input" type="radio" name="kind" id="k-o" value="other"><label class="form-check-label" for="k-o">Broadcast team, referees, coaches</label></div>
  </fieldset><button class="btn btn-sm btn-outline-secondary" type="submit">Apply</button>
</form>
<ul class="roster-grid">{tiles}</ul>
<p class="small text-body-secondary mt-3">Showing 12 of [n]. Sorted A–Z by name. <a href="#!">Next page</a></p>
{ad("banner", "After the first screen")}
{coverage_note()}
{note("<strong>Roster.</strong> 'A roster page with pictures of the roster' (R6). Roughly half have a licensed photo at first, so the no-image tile must look deliberate, not broken (N5). "
      "Per-tile attribution is shortened to licence + author; the full credit is on each person's page. Is that acceptable for CC BY-SA attribution? (Q10). "
      "The all-time tab covers people recorded in an AEW match who are no longer on the roster page (R9).")}
"""
    return page("roster.html", "AEW roster", body, active="roster")


# ------------------------------------------------------------------ titles index and title


def page_titles():
    rows = "".join(
        f'<tr><td>{glue(f'<a href="title.html">{t}</a>', cite([AEW_TITLES, CAGE], "title"))}</td><td>{c}</td><td>{s}</td></tr>'
        for t, c, s in [
            ("AEW World Championship", glue('<a href="wrestler.html">Rex Calloway</a>', cite([AEW_TITLES, CAGE], "champion")), "Active"),
            ("AEW Women's World Championship", glue('<a href="wrestler.html">Mara Quinn</a>', cite([AEW_TITLES, CAGE], "champion")), "Active"),
            ("AEW World Tag Team Championship", glue('<a href="team.html">The Night Shift</a>', cite([AEW_TITLES], "champion")), "Active"),
            ("AEW Unified Championship", '<span class="text-body-secondary">—</span>', glue("Inactive", cite([CAGE], "status"))),
            ("FTW Championship", '<span class="text-body-secondary">—</span>', glue("Inactive", cite([CAGE], "status"))),
        ]
    )
    body = f"""
<h1 class="display-6 text-marquee mb-3">AEW titles</h1>
<div class="table-responsive"><table class="table align-middle cite-quiet table-nowrap">
<thead><tr><th scope="col">Title</th><th scope="col">Current champion</th><th scope="col">Status</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="small text-body-secondary">Showing 5 of 12 titles the sources list.</p>
{ad("banner")}
{coverage_note()}
"""
    return page("titles.html", "AEW titles", body, active="titles")


def page_title():
    def reign_row(n, champ, won, ev, lost, days_inputs, srcs, extra_cls=""):
        return (
            f'<tr class="{extra_cls}"><td class="stat d-none d-sm-table-cell">{n}</td><td>{glue(f'<a href="wrestler.html">{champ}</a>', cite(srcs, "champion"))}</td>'
            f'<td class="cell-wrap"><span class="cell-nowrap">{val(won, srcs, "won")}</span><div class="small text-body-secondary"><a href="event-past.html">{ev}</a></div></td>'
            f'<td>{lost}</td><td class="stat text-end">{days_inputs}</td></tr>'
        )

    days = lambda n, a, b: calc(n, "days held", f"<p class='mb-1'>From the cited dates:</p><ul class='mb-0'><li>Won {val(a, [AEW_TITLES, CAGE], 'won')}</li><li>{b}</li></ul>")
    rows = "".join([
        reign_row("[n]", "Rex Calloway", "Aug 30, 2026", "AEW All Out · Toronto, ON", '<span class="badge text-bg-primary">Current</span>',
                  days("95", "Aug 30, 2026", "Current reign: counted to today, Dec 3, 2026"), [AEW_TITLES, CAGE, PFDB]),
        reign_row("[n]", "Jon Moxley", "Mar 9, 2026", "AEW Revolution · Los Angeles, CA", val("Aug 30, 2026", [AEW_TITLES, CAGE], "lost"),
                  days("174", "Mar 9, 2026", f"Lost {val('Aug 30, 2026', [AEW_TITLES, CAGE], 'lost')}"), [AEW_TITLES, CAGE]),
        '<tr class="row-gap-vacant"><td class="d-none d-sm-table-cell"></td><td colspan="4"><div class="span-note">No reign recorded by any source, Feb 14 – Mar 9, 2026. '
        f'One source calls the title {glue("vacated.", cite([CAGE], "vacated"))}</div></td></tr>',
        f'<tr><td class="stat d-none d-sm-table-cell">[n]</td><td colspan="4"><div class="span-note">{conflict("reign", [(f"<a href=wrestler.html>Calder Brooks</a>, Jan 3 – Feb 14, 2026", [CAGE]), ("no such reign", [AEW_TITLES])])}'
        '<div class="small text-body-secondary mt-1">Cagematch lists an interim reign that AEW\'s championship history does not.</div></div></td></tr>',
        reign_row("[n]", "Dante Vale", "Jun 1, 2025", "AEW Double or Nothing · Las Vegas, NV",
                  conflict("lost", [("Jan 3, 2026", [CAGE]), ("Feb 14, 2026", [AEW_TITLES])]),
                  '<span class="small absent">Disputed</span>', [AEW_TITLES, CAGE, PFDB]),
    ])
    body = f"""
{breadcrumb(("Titles", "titles.html"), ("AEW World Championship", ""))}
<div class="row g-4 align-items-start">
  <div class="col-md-7 col-lg-8">
    <p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Title · AEW · Active</p>
    <h1 class="display-5 text-marquee mb-3">AEW World Championship{cite([AEW_TITLES, CAGE], "title name")}</h1>
    <p class="lead">Current champion: <a href="wrestler.html">Rex Calloway</a>{cite([AEW_TITLES, CAGE, PFDB], "champion")},
       since {val("Aug 30, 2026", [AEW_TITLES, CAGE], "won")} ({days("95 days", "Aug 30, 2026", "Current reign: counted to today, Dec 3, 2026")}).</p>
  </div>
  <div class="col-md-5 col-lg-4 lead-media">{img("Rex Calloway holding the title", ratio="16 / 9")}</div>
</div>
{ad("banner", "After the first section")}
<section class="my-4" aria-labelledby="reigns"><h2 class="h3" id="reigns">Every reign</h2>
<div class="table-responsive"><table class="table align-middle cite-quiet table-nowrap">
<thead><tr><th scope="col" class="d-none d-sm-table-cell">#</th><th scope="col">Champion</th><th scope="col">Won</th><th scope="col">Lost</th><th scope="col" class="text-end">Days</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p class="small text-body-secondary">Newest first. Gaps are left as gaps. Where sources disagree, every version is shown.
Reign numbers appear only where a source numbers them.</p></section>
{coverage_note()}
{note("<strong>Title (D3 record page).</strong> Plain table, newest first; the lineage timeline chart (F13) is D4 and not shown. "
      "Demonstrates: current reign whose days count to today (on the allowed list, shown via f(x)); a gap row that only states what sources say (one calls it vacated); "
      "a reign one source lists and another doesn't (full conflict); a disputed end date. Days are not shown when an input date is disputed (Q7). "
      "'Reign #' is a placeholder because AEW doesn't number reigns and Cagematch does; whose number wins? (Q7).")}
"""
    return page("title.html", "AEW World Championship", body, active="titles")


# ------------------------------------------------------------------ match


def page_match():
    body = f"""
{breadcrumb(("AEW Dynamite, Dec 2, 2026", "event-past.html"), ("Jon Moxley vs. Calder Brooks", ""))}
<p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Match · AEW Dynamite · Dec 2, 2026 · Laredo, TX</p>
<h1 class="display-6 mb-3">Jon Moxley vs. Calder Brooks</h1>
<div class="card frame-bracket mb-4"><div class="card-body">
<div class="row text-center align-items-center g-3">
  <div class="col-5"><div class="mx-auto" style="max-width:9rem">{img("Jon Moxley", '<a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a> · <a href="#!">[author]</a>')}</div>
    <p class="h4 mt-2 mb-0"><a href="wrestler.html">Jon Moxley</a></p><span class="badge text-bg-success">Winner</span>{cite([AEW_RESULTS, CAGE, PFDB], "winner")}</div>
  <div class="col-2"><span class="text-marquee fs-2">vs.</span></div>
  <div class="col-5"><div class="mx-auto" style="max-width:9rem">{no_img("CB")}</div>
    <p class="h4 mt-2 mb-0"><a href="wrestler.html">Calder Brooks</a></p></div>
</div></div></div>
{facts([
    ("Result", val("Jon Moxley def. Calder Brooks", [AEW_RESULTS, CAGE, PFDB], "result")),
    ("Finish", val("Submission", [AEW_RESULTS], "finish")),
    ("Duration", give("14 min", [AEW_RESULTS, CAGE], "duration", "seconds", [("14:52", [AEW_RESULTS]), ("14:25", [CAGE])])),
    ("Match type", val("Singles", [CAGE, PFDB], "match type")),
    ("Stipulation", '<span class="absent">None stated</span>'),
    ("Title at stake", '<span class="text-body-secondary">None</span>' + cite([CAGE, PFDB], "title at stake")),
    ("Position on card", val("Main event (4th of 4)", [CAGE], "card position")),
    ("Event", '<a href="event-past.html">AEW Dynamite, Dec 2, 2026</a>'),
])}
{ids_line([("Cagematch", "match on event #[id]"), ("ProFightDB", "card #[id]")])}
{ad("banner", "After the first section")}
{coverage_note()}
{note("<strong>Match (D2 record page).</strong> Head-to-head card with photos where licensed. "
      "Duration shows give at the seconds level (both agree on 14 minutes). Is 27 seconds apart a small conflict or a full one? That is the field's tolerance rule (Q5). "
      "'None stated' vs 'None': stipulation has no claim; title at stake has a cited 'none'. These must look different.")}
"""
    return page("match.html", "Jon Moxley vs. Calder Brooks", body, active="")


# ------------------------------------------------------------------ promotion


def page_promotion():
    body = f"""
<p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Promotion</p>
<h1 class="display-5 text-marquee mb-3">{glue("All Elite Wrestling (AEW)", cite([CAGE], "name"))}</h1>
<div class="row g-4">
  <div class="col-md-6">
    <h2 class="h4">Shows</h2>
    <ul class="list-group mb-3">
      <li class="list-group-item d-flex justify-content-between"><span>AEW Dynamite{cite([TBS], "show")}</span><span class="small text-body-secondary">{val("TBS", [TBS], "network")}</span></li>
      <li class="list-group-item d-flex justify-content-between"><span>AEW Collision{cite([TNT], "show")}</span><span class="small text-body-secondary">{val("TNT", [TNT], "network")} · {val("TBS", [TBS], "network")}</span></li>
      <li class="list-group-item d-flex justify-content-between"><span>Pay-per-views{cite([HBO], "show")}</span><span class="small text-body-secondary">{val("HBO Max", [HBO], "service")}</span></li>
    </ul>
    <div class="d-flex flex-wrap gap-2"><a class="btn btn-primary" href="events-week.html?promotion=aew">AEW broadcasts</a>
    <a class="btn btn-outline-primary" href="subscribe.html">AEW calendar feed</a></div>
  </div>
  <div class="col-md-6">
    <h2 class="h4">History</h2>
    <dl class="row">
      <dt class="col-6 fw-normal text-body-secondary">First event</dt><dd class="col-6">{val("May 25, 2019", [CAGE, PFDB], "first event")}</dd>
      <dt class="col-6 fw-normal text-body-secondary">Events on the site</dt><dd class="col-6 stat">[n]</dd>
      <dt class="col-6 fw-normal text-body-secondary">Matches on the site</dt><dd class="col-6 stat">[n]</dd>
    </dl>
    <p><a href="roster.html">Roster</a> · <a href="titles.html">Titles</a> · <a href="coverage.html">Coverage</a></p>
  </div>
</div>
{ad("banner", "Below the page content")}
{coverage_note()}
{note("<strong>Promotion.</strong> Search returns promotions (R13), so each needs a page, but nothing in the PRD says what it holds (Q2). "
      "Counts here are records on the site, which is a plain count of records, not a calculated value about wrestling; confirm (Q6).")}
"""
    return page("promotion.html", "AEW", body, active="")


PAGES = [page_wrestler, page_character, page_team, page_roster, page_titles, page_title, page_match, page_promotion]
