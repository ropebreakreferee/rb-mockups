"""Phase 3 (M4–M8, D6), Phase 4 (N3, N5, N6 and member tools), the Maybes, and P2.

Five promotions on the calendar (M4–M8) with head-to-head nights (F2); Tonight (F1)
with the countdown (F3) and taped label (F6); Botchamania, podcast and video index (F36,
F35); comments (F42) and member ratings (F48); venue pages (F18); faction timelines
(F19); embeddable calendar (F54) and Discord bot (F55); saved views; the Claims API (P2).
"""

from __future__ import annotations

from charts import bars, chart, columns, data_table, legend, timeline
from event_pages import breadcrumb, facts
from lib import (AEW_EVENT, AEW_EVENTS, AEW_PREVIEW, AEW_RESULTS, AEW_ROSTER, AEW_YT, BOTCH, CAGE, HBO, NETFLIX,
                 PEACOCK, PFDB, ROH_SITE, TBS, TNT, USA, WINC, WWE_SITE, ad, badge_cited, calc, cite, conflict,
                 coverage_note, esc, fresh, give, glue, no_img, note, page, val)

PROMO = {"AEW": "navy", "ROH": "info", "WWE": "gold", "TNA": "danger", "NWA": "success"}


def ag_item(promo, title, href, time_html, meta, badges="", srcs=(TBS,), flag=""):
    return (
        f'<li><article class="calendar-agenda-item calendar-event-{PROMO[promo]}" aria-label="{esc(title)}">'
        f'<span class="calendar-agenda-time">{time_html}</span>'
        f'<span class="calendar-agenda-body"><span class="calendar-agenda-title">{glue(f'<a href="{href}">{esc(title)}</a>', cite(list(srcs), "event name"))}</span>'
        f'<span class="calendar-agenda-meta"><span>{promo}</span><span aria-hidden="true"> · </span>{meta}</span>'
        + (f'<span class="d-block mt-1">{flag}</span>' if flag else "") + '</span>'
        + (f'<span class="cite-badges">{badges}</span>' if badges else "") + "</article></li>"
    )


def ag_day(day, name, sub, items, today=False):
    cls = "calendar-agenda-day" + (" is-today" if today else "")
    cur = ' aria-current="date"' if today else ""
    return (f'<section class="{cls}" aria-labelledby="d{day}-h"><h3 class="calendar-agenda-date" id="d{day}-h">'
            f'<span class="calendar-date"{cur}>{day}</span><span class="calendar-agenda-dayname">{name}<small>{sub}</small></span></h3>'
            f'<ul class="calendar-agenda-list">{"".join(items)}</ul></section>')


def t(h, srcs):
    return f'<span><time>{h}</time>{cite(list(srcs), "start time")}</span>'


OVERLAP = '<span class="overlap-flag"><span aria-hidden="true">⇄</span>Same night as {x}</span>'


# ------------------------------------------------------------------ five promotions


def page_agenda_all():
    days = [
        ag_day(5, "Saturday", "December 2026", [
            ag_item("WWE", "WWE Saturday Night's Main Event", "event.html", t("8:00 PM ET", [PEACOCK, WWE_SITE]),
                    f'{val("Peacock", [PEACOCK], "network")}', srcs=[PEACOCK, WWE_SITE], flag=OVERLAP.format(x="AEW Collision")),
            ag_item("AEW", "AEW Collision", "event.html", conflict("start time", [("8:00 PM ET", [TNT]), ("7:00 PM ET", [AEW_PREVIEW])]),
                    f'{val("TNT", [TNT], "network")}', srcs=[TNT], flag=OVERLAP.format(x="WWE Saturday Night's Main Event")),
        ]),
        ag_day(7, "Monday", "December 2026", [
            ag_item("WWE", "WWE Raw", "event.html", t("8:00 PM ET", [NETFLIX, WWE_SITE]), f'{val("Netflix", [NETFLIX], "network")}', srcs=[NETFLIX, WWE_SITE]),
        ]),
        ag_day(8, "Tuesday", "December 2026", [
            ag_item("WWE", "WWE NXT", "event.html", t("8:00 PM ET", [USA]), f'{val("USA Network", [USA], "network")}', srcs=[USA]),
        ]),
        ag_day(10, "Thursday", "December 2026", [
            ag_item("ROH", "ROH Honor Club TV", "event.html",
                    conflict("start time", [("7:00 PM ET", [ROH_SITE]), ("8:00 PM ET", [AEW_EVENTS])]),
                    '<span>Honor Club</span>' + cite([ROH_SITE], "network"), srcs=[ROH_SITE, AEW_EVENTS]),
            ag_item("TNA", "TNA iMPACT!", "event.html", t("8:00 PM ET", [WINC]), '<span>[TNA broadcaster]</span>' + cite([WINC], "network"),
                    badge_cited("Taped", "badge-taped", [CAGE], "taped"), srcs=[WINC]),
        ]),
    ]
    body = f"""
<h1 class="display-6 mb-1">Broadcast calendar</h1>
<p class="lead mb-2">AEW, ROH, WWE, TNA and NWA. Each service's listing is shown as that service gives it.</p>
<details class="filter-details mb-3" open><summary>Filter promotions</summary>
<form class="filter-bar" action="events-agenda-all.html" method="get"><fieldset><legend>Promotion</legend>
{"".join(f'<div class="form-check"><input class="form-check-input" type="checkbox" name="promotion" value="{p.lower()}" id="pf{p}" checked><label class="form-check-label" for="pf{p}"><span class="calendar-swatch calendar-event-{c}" aria-hidden="true"></span> {p}</label></div>' for p, c in PROMO.items())}
</fieldset><fieldset><legend>Show</legend><div class="form-check"><input class="form-check-input" type="checkbox" name="overlap" value="1" id="ov"><label class="form-check-label" for="ov">Only nights with two shows at once</label></div></fieldset>
<button class="btn btn-sm btn-primary" type="submit">Apply</button></form></details>
<div class="calendar" role="region" aria-label="Broadcast calendar, five promotions"><div class="calendar-main"><div class="calendar-agenda">{"".join(days)}</div></div></div>
{ad("banner", "Below the calendar")}
<p class="small text-body-secondary mt-3">No NWA broadcasts are listed this week. <a href="subscribe.html">Calendar feeds</a> are per promotion and combined.</p>
{note("<strong>Five promotions (M4–M8).</strong> Promotion colours use rb-design's calendar event colours; the filter is in the URL. "
      "Head-to-head nights (F2, Maybe) appear as a <em>Same night as</em> flag when two broadcasts overlap by their cited times; the chart version is in the week grid. "
      "Promotion vs. broadcaster conflicts (M8) and two official sources disagreeing (ROH's own site vs. AEW's, ROH Thursday) look like any other conflict. "
      "TNA carries a cited <em>Taped</em> badge (F6). The coverage note goes away once all five are covered. Promotion colours for five are Q39.")}
"""
    return page("events-agenda-all.html", "Broadcast calendar — all promotions", body, active="events")


# ------------------------------------------------------------------ tonight


def page_tonight():
    items = [
        ag_item("AEW", "AEW Dynamite", "event-live.html", t("8:00 PM ET", [TBS, HBO]),
                f'{val("TBS", [TBS], "network")}<span aria-hidden="true"> · </span>{val("HBO Max", [HBO], "network")}', srcs=[TBS]),
        ag_item("WWE", "WWE NXT", "event.html", t("8:00 PM ET", [USA]), f'{val("USA Network", [USA], "network")}',
                srcs=[USA], flag=OVERLAP.format(x="AEW Dynamite")),
        ag_item("AEW", "AEW Collision", "event.html", t("10:00 PM ET", [TBS]), f'{val("TBS", [TBS], "network")}',
                badge_cited("Taped Dec 12", "badge-taped", [CAGE], "taping date"), srcs=[TBS]),
    ]
    body = f"""
<h1 class="display-6 mb-1">Tonight</h1>
<p class="lead mb-3">Wednesday, December 16, 2026 · Times in ET</p>
<div class="card mb-4"><div class="card-body">
<p class="small text-uppercase ls-wide text-body-secondary mb-1">Next PPV</p>
<p class="h4 mb-1"><a href="event-announced.html">AEW Worlds End</a>{cite([HBO], "event name")}</p>
<div class="countdown"><span class="countdown-value">{calc("3 days", "time until AEW Worlds End", "<p class=mb-1>From the cited start:</p><ul class=mb-0><li>Sat, Dec 19, 8:00 PM ET (HBO Max)</li></ul><p class=mt-1 mb-0>Counted from when this page was built. With JavaScript it counts down live.</p>")}</span>
<span>{val("Sat, Dec 19 · 8:00 PM ET", [HBO], "start")} · HBO Max</span></div>
</div></div>
<div class="calendar" role="region" aria-label="Tonight's broadcasts"><div class="calendar-main"><div class="calendar-agenda">{ag_day(16, "Wednesday", "Tonight", items, today=True)}</div></div></div>
<p class="small text-body-secondary mt-2"><span class="badge badge-taped">Taped</span> means a source says the show was recorded earlier, so results may already be out. <a href="event-live.html">Spoiler shield</a></p>
<p class="small"><a href="share.html">Share tonight</a> · <a href="subscribe.html">Add to your calendar</a></p>
{ad("banner", "Below the calendar")}
{note("<strong>Tonight (F1), countdown (F3), taped label (F6), head-to-head nights (F2).</strong> Tonight is the calendar filtered to today. "
      "The countdown is a calculated value rendered as text on the server ('3 days'); JavaScript only makes it tick. "
      "<em>Taped Dec 12</em> is a cited claim (Cagematch states taping), never inferred from the weekly pattern. F1–F3 are Maybes the technical requirements recommend for Phase 2.")}
"""
    return page("tonight.html", "Tonight", body, active="events")


# ------------------------------------------------------------------ media index


def page_media():
    rows = [
        ("Botchamania", "Botchamania 612", BOTCH, "Dec 1, 2026", [("Jon Moxley", "wrestler-full.html"), ("AEW Dynamite · Nov 25", "event-past.html")]),
        ("Podcast", "[Podcast name] · Episode 288: Worlds End preview", WINC, "Nov 30, 2026", [("AEW Worlds End", "event-announced.html"), ("Mara Quinn", "wrestler.html")]),
        ("Video", "Moxley and Brooks contract signing (full segment)", AEW_YT, "Dec 3, 2026", [("Jon Moxley", "wrestler-full.html"), ("Calder Brooks", "wrestler.html")]),
    ]
    lis = "".join(
        f'<li><div class="news-meta"><span class="badge badge-media">{k}</span><span>{esc(s.name)}</span><time>{d}</time></div>'
        f'<p class="news-headline">{glue(f"<a href=news-item.html>{esc(h)}</a>", cite([s], "title"))}</p>'
        f'<ul class="mention-list small">{"".join(f"<li><a href={u}>{esc(n)}</a></li>" for n, u in ms)}</ul></li>'
        for k, h, s, d, ms in rows
    )
    body = f"""
<h1 class="display-6 mb-1">Video and podcasts</h1>
<p class="lead mb-3">Episodes and videos, each with a page listing who and what it mentions. We link to the original; we never host or copy the media.</p>
<ul class="nav nav-tabs small mb-3"><li class="nav-item"><a class="nav-link active" aria-current="page" href="media.html">All</a></li>
<li class="nav-item"><a class="nav-link" href="media.html?type=botchamania">Botchamania</a></li><li class="nav-item"><a class="nav-link" href="media.html?type=podcast">Podcasts</a></li>
<li class="nav-item"><a class="nav-link" href="media.html?type=video">Official videos <span class="badge text-bg-light border">Maybe</span></a></li></ul>
<ol class="news-list">{lis}</ol>
{ad("banner", "Below the list")}
{note("<strong>Botchamania and podcast index (F36, N3), official video feed (F35, Maybe).</strong> Same machinery as news: one page per episode (the news item page), with mentions. "
      "Which podcasts are approved is undecided (brainstorm), so the name is a placeholder. YouTube is deferred as a source; videos are a Maybe tab. "
      "Embedded playback, watchlists and TV mode (F64) are Maybes not drawn.")}
"""
    return page("media.html", "Video and podcasts", body, active="news")


# ------------------------------------------------------------------ comments and ratings


def page_match_community():
    dist = bars([("5 stars", 142, "142", "#!", "b"), ("4 stars", 98, "98", "#!", "b"), ("3 stars", 41, "41", "#!", "b"), ("2 stars", 12, "12", "#!", "b"), ("1 star", 9, "9", "#!", "b")],
                142, "Number of ratings at each star level", ranked=False)
    comments = [
        ("mara_fan_88", "", "2 days ago", "That finish was wild. Best Dynamite main of the year for me.", ""),
        ("[invited member]", '<span class="badge badge-verified">Verified</span>', "2 days ago", "Great to see this one again.", ""),
        ("ringside_rita", "", "1 day ago", "The duration here says 17:20 but the broadcast clock showed about 18 minutes.", "error"),
        ("", "", "1 day ago", "", "hidden"),
    ]
    lis = []
    for u, b, w, txt, kind in comments:
        if kind == "hidden":
            lis.append('<li><p class="comment-hidden mb-0">This comment was hidden for breaking the <a href="#!">comment policy</a>.</p></li>')
            continue
        tag = '<span class="badge badge-error-report">Error report</span>' if kind == "error" else ""
        reply = ('<div class="small mt-1 text-body-secondary">Checked against the cited sources: Cagematch states 17:20 and ProFightDB 17:20. '
                 'No source states another time, so nothing changes. <a href="match.html">See the sources</a></div>') if kind == "error" else ""
        lis.append(f'<li><div class="comment-head"><strong>{u}</strong>{b}{tag}<span class="text-body-secondary">{w}</span></div>'
                   f'<p class="mb-1">{esc(txt)}</p>{reply}<div class="comment-actions"><a href="#!">Report</a></div></li>')
    body = f"""
{breadcrumb(("Calendar", "events-week.html"), ("AEW Dynamite, Dec 2, 2026", "event-past.html"), ("Jon Moxley def. Calder Brooks", ""))}
<p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Match · AEW Dynamite · Dec 2, 2026</p>
<h1 class="display-6 mb-3">{glue('<a href="wrestler-full.html">Jon Moxley</a> def. <a href="wrestler.html">Calder Brooks</a>', cite([AEW_RESULTS, CAGE, PFDB], "result"))}</h1>
{facts([("Duration", val("17:20", [CAGE, PFDB], "duration")), ("Stipulation", '<span class="absent">None</span>' + cite([CAGE], "stipulation")), ("Finish", val("Pinfall", [AEW_RESULTS, CAGE], "finish"))])}
{ad("banner", "After the first section")}
<section class="member-zone" aria-labelledby="mz"><span class="member-zone-label">Member opinion</span>
<div class="row g-4">
<div class="col-md-5"><h2 class="h5" id="mz">Member rating</h2>
<p class="mb-2"><span class="stars" aria-hidden="true">★★★★☆</span> <strong>4.1</strong> average · 302 ratings</p>
<form action="#!" method="post" class="mb-3"><fieldset class="rating-input"><legend class="visually-hidden">Your rating</legend>
{"".join(f'<input type="radio" name="stars" value="{n}" id="s{n}"{" checked" if n == 4 else ""}><label for="s{n}" title="{n} star{"s" if n > 1 else ""}"><span aria-hidden="true">★</span><span class="visually-hidden">{n} star{"s" if n > 1 else ""}</span></label>' for n in range(5, 0, -1))}
</fieldset><div><button class="btn btn-sm btn-primary mt-1" type="submit">Save my rating</button> <span class="small text-body-secondary">You rated this 4. You can change it.</span></div></form>
{chart("How members rated it", dist, data_table(["Stars", "Ratings"], [["5", "142"], ["4", "98"], ["3", "41"], ["2", "12"], ["1", "9"]]), scroll=False, share=False, level="h3")}
</div>
<div class="col-md-7"><h2 class="h5">Comments <span class="text-body-secondary fw-normal">(4)</span></h2>
<form action="#!" method="post" class="mb-3"><label class="form-label small" for="cm">Add a comment (text only)</label>
<textarea class="form-control" id="cm" name="comment" rows="3" maxlength="2000"></textarea>
<div class="d-flex flex-wrap gap-2 align-items-center mt-2"><button class="btn btn-sm btn-primary" type="submit">Post</button>
<div class="form-check mb-0"><input class="form-check-input" type="checkbox" name="error_report" id="er"><label class="form-check-label small" for="er">This is an error report</label></div></div>
<p class="small text-body-secondary mt-2 mb-0">No links or images. <a href="#!">Comment policy</a></p></form>
<ul class="comment-list">{"".join(lis)}</ul></div>
</div>
<p class="small text-body-secondary mt-3 mb-0">Ratings and comments are members' opinions, not RopeBreak.net's. They never change or reorder the cited facts above.</p>
</section>
{note("<strong>Comments (F42) and member ratings (F48), N5.</strong> Shown signed in as a paying member: the member-opinion zone (N23) sits below the cited data, dashed and labeled. "
      "Rating is radio buttons styled as stars, so it works without JavaScript. Error reports are a comment type; the AI agents check them against the sources and reply in place. "
      "Hidden comments leave a stub. A visitor sees the average, distribution and comments, with 'Join to rate and comment' in place of both forms; a lapsed member the same. "
      "Open: age gate (13+) at sign-up (Q40); can members edit or delete comments (Q41)?")}
"""
    return page("match-community.html", "Jon Moxley def. Calder Brooks", body, member=True, ads=False)


# ------------------------------------------------------------------ venue


def page_venue():
    rows = "".join(f'<tr><td>{d}</td><td><a href="event-past.html">{e}</a>{cite([CAGE, AEW_EVENTS], "event")}</td><td>{p}</td></tr>'
                   for d, e, p in [("Dec 19, 2026", "AEW Worlds End", "AEW"), ("Jun 4, 2025", "AEW Dynamite", "AEW"), ("Jan 17, 2024", "AEW Dynamite", "AEW")])
    body = f"""
{breadcrumb(("Venues", "#!"), ("Target Center", ""))}
<div class="row g-4"><div class="col-sm-5 col-md-4 col-lg-3 lead-media lead-media-sm">{no_img("TC", "16 / 9")}</div>
<div class="col-sm-7 col-md-8 col-lg-9"><p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Venue</p>
<h1 class="display-6 mb-2">{give("Target Center", [CAGE, AEW_EVENTS], "venue name", "venue name used at the time", [("Target Center", [AEW_EVENTS]), ("Target Center Arena", [CAGE])])}</h1>
{facts([("City", val("Minneapolis, Minnesota", [CAGE, AEW_EVENTS], "city")), ("Shows recorded", calc("3", "shows at this venue", "<p class=mb-0>Count of event records citing this venue.</p>"))])}</div></div>
{ad("banner", "After the first section")}
<h2 class="h4 mt-4">Shows here</h2>
<div class="table-responsive"><table class="table align-middle cite-quiet table-nowrap"><thead><tr><th scope="col">Date</th><th scope="col">Event</th><th scope="col">Promotion</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="small"><a href="#!">All shows in Minneapolis</a></p>
{coverage_note()}
{note("<strong>Venue and city pages (F18, Maybe).</strong> A Venue entity, recommended for Phase 2. Building names change; the ≈ marker shows name variants as small conflicts. "
      "Whether a renamed building is one venue or two is a linking rule (Q42).")}
"""
    return page("venue.html", "Target Center", body)


# ------------------------------------------------------------------ faction timeline


def page_team_timeline():
    lanes = [
        {"label": "Jon Moxley", "href": "wrestler-full.html", "segs": [dict(a=2023.3, b=None, kind="a", label="Joined [date], current", href="team.html")]},
        {"label": "Rex Calloway", "href": "wrestler.html", "segs": [dict(a=2023.3, b=None, kind="a", label="Joined [date], current", href="team.html")]},
        {"label": "Dante Vale", "href": "wrestler.html", "segs": [dict(a=2023.0, b=2023.3, kind="gap", label="Join date not stated", href="team.html"),
                                                                 dict(a=2023.3, b=2025.4, kind="d", label="Joined: not stated; left [date]", href="team.html")]},
        {"label": "Ivy Sterling", "href": "wrestler.html", "segs": [dict(a=2026.1, b=2026.3, kind="conflict", label="Joined [date A] or [date B]", href="team.html"),
                                                                    dict(a=2026.3, b=None, kind="a", label="Current", href="team.html")]},
    ]
    tl = chart("Who was in The Night Shift, and when",
               timeline(lanes, 2023, 2027, [(y, str(y)) for y in range(2023, 2028)], "The Night Shift membership", "One row per member.", now=2026.92),
               data_table(["Member", "Joined", "Left"], [
                   ["Jon Moxley", val("[date]", [CAGE], "joined"), "Current"],
                   ["Dante Vale", '<span class="absent">Not stated</span>', val("[date]", [CAGE], "left")],
                   ["Ivy Sterling", conflict("joined", [("[date A]", [CAGE]), ("[date B]", [PFDB])]), "Current"]]),
               legend_html=legend([("a", "Member"), ("d", "Former member"), ("gap", "Date not stated"), ("conflict", "Sources differ on the date")]),
               caption="A dashed box means a source says the person was a member but gives no start date. It is drawn from the earliest dated match together, never guessed.")
    body = f"""
{breadcrumb(("Roster", "roster.html"), ("The Night Shift", "team.html"), ("Timeline", ""))}
<h1 class="display-6 mb-3">The Night Shift</h1>
{tl}
{ad("banner", "Chart pages: one, below the chart")}
{coverage_note()}
{note("<strong>Faction timeline (F19, Maybe; recommended for Phase 2 as a chart).</strong> Membership claims with dates draw bars; a missing date is shown as missing. "
      "Open: drawing an undated join from the earliest match together is itself an inference; is it allowed, or must the bar start at the first <em>stated</em> date (Q43)?")}
"""
    return page("team-timeline.html", "The Night Shift — timeline", body, active="roster")


# ------------------------------------------------------------------ embeds and bot


def page_embed():
    rows = [("Wed Dec 16", "AEW Dynamite", "8:00 PM ET · TBS"), ("Wed Dec 16", "AEW Collision", "10:00 PM ET · TBS"), ("Sat Dec 19", "AEW Worlds End", "8:00 PM ET · HBO Max")]
    w = "".join(f'<li class="list-group-item small"><div class="text-body-secondary">{d}</div><a href="event.html" target="_top">{e}</a>{cite([TBS], "event")} · {x}</li>' for d, e, x in rows)
    code = '<iframe src="https://ropebreak.net/embed/calendar?promotion=aew&days=7"\n        title="AEW broadcasts this week (RopeBreak.net)"\n        width="360" height="420" loading="lazy"></iframe>'
    body = f"""
<h1 class="display-6 mb-1">Embed the calendar</h1>
<p class="lead mb-4">Put the next week of broadcasts on your site or in your server. Every entry keeps its sources.</p>
<div class="row g-4">
<div class="col-md-6"><h2 class="h5">Calendar widget</h2>
<div class="embed-frame"><div class="embed-frame-head"><span>AEW broadcasts · next 7 days</span><a href="events-week.html" target="_top">RopeBreak.net</a></div>
<ul class="list-group list-group-flush">{w}</ul></div>
<label class="form-label small mt-3" for="emb">Embed code</label>
<pre class="code-block" id="emb" tabindex="0">{esc(code)}</pre></div>
<div class="col-md-6"><h2 class="h5">Discord bot</h2>
<div class="bot-post"><span class="bot-name">RopeBreak</span> <span class="bot-tag">BOT</span> <span class="small" style="color:#949ba4">Today at 9:00 AM</span>
<div class="bot-embed"><div class="fw-bold">On tonight · Wed Dec 16</div>
<div>AEW Dynamite · 8:00 PM ET · TBS, HBO Max</div><div>AEW Collision · 10:00 PM ET · TBS · taped Dec 12</div>
<div class="mt-1"><a href="tonight.html">Sources and details on RopeBreak.net</a></div></div></div>
<p class="small text-body-secondary mt-2">A disputed time is posted as "8:00 or 7:00 PM ET (sources differ)", never one of them.</p></div>
</div>
{note("<strong>Embeddable calendar (F54) and Discord bot (F55), Maybes for after Phase 2.</strong> The widget is a server-rendered view in an iframe, with citation markers inside it and links that open the site (target=_top). "
      "No ads in either; whether a widget counts as a public page under the Ad policy is Q44. The bot posts to webhooks with one link to the sources, as the ICS feed does.")}
"""
    return page("embed.html", "Embed the calendar", body, ads=False)


# ------------------------------------------------------------------ saved views (members)


def page_saved_views():
    views = [("AEW PPVs only", "events-month.html?promotion=aew&type=ppv", "Calendar"),
             ("Moxley vs. Brooks, all years", "match-finder.html?wrestler=jon-moxley&opponent=calder-brooks", "Match finder"),
             ("News: Worlds End, PWInsider + Fightful", "news.html?mention=worlds-end&source=pwinsider,fightful", "News")]
    trs = "".join(f'<tr><td><a href="{u}">{esc(n)}</a></td><td class="small">{k}</td><td><a class="small" href="#!">Rename</a> · <a class="small" href="#!">Delete</a></td></tr>' for n, u, k in views)
    body = f"""
{breadcrumb(("Account", "account.html"), ("Saved views", ""))}
<h1 class="display-6 mb-3">Saved views</h1>
<div class="table-responsive"><table class="table align-middle"><thead><tr><th scope="col">View</th><th scope="col">On</th><th scope="col"><span class="visually-hidden">Actions</span></th></tr></thead><tbody>{trs}</tbody></table></div>
<p class="small">Save any calendar, news or match-finder view with the <em>Save this view</em> button above its filters.</p>
<h2 class="h4 mt-4">Change alerts</h2>
<p>RopeBreak.net doesn't send email or push alerts. When a time or network changes, your <a href="subscribe.html">calendar feed</a> updates the entry in place, and your calendar app tells you.</p>
{note("<strong>Saved views and advanced filters (members).</strong> The membership table lists them as member features after launch. A saved view is just a stored URL. "
      "Change alerts (F9) are closed as calendar feeds, per the technical requirements, so this page says so rather than offering a toggle. Which filters count as 'advanced' (members only) is Q45.")}
"""
    return page("saved-views.html", "Saved views", body, member=True, ads=False)


# ------------------------------------------------------------------ Claims API (P2)


def page_api():
    claim = """POST /api/claims
{
  "entity": {"kind": "broadcast", "source_id": "TBS:AEWD-20261216-2000"},
  "field": "start_time",
  "value": "2026-12-16T20:00:00-05:00",
  "source": "tbs-program-guide",
  "snapshot": "sha256:9f2c…",
  "fetched_at": "2026-12-03T15:10:04Z"
}"""
    read = """GET /api/v1/events/aew-worlds-end-2026
{
  "name": [{"value": "AEW Worlds End", "sources": ["hbo-max", "aew-ppv"]}],
  "start_time": {
    "conflict": false,
    "values": [{"value": "2026-12-19T20:00:00-05:00", "sources": ["hbo-max", "aew-preview"]}]
  }
}"""
    body = f"""
<h1 class="display-6 mb-1">Claims API</h1>
<p class="lead mb-4">For promotions, broadcasters and news sites that want to send their schedules instead of being crawled, and for partners licensing the data.</p>
<div class="row g-4">
<div class="col-lg-6"><h2 class="h4">Send claims (approved sources)</h2>
<p>The same contract our own crawlers use. A claim names the record, the field, the value, your source, the archived copy and when it was fetched. It is checked against the approved-source list.</p>
<pre class="code-block" tabindex="0">{esc(claim)}</pre></div>
<div class="col-lg-6"><h2 class="h4">Read cited data (licensing)</h2>
<p>Every value comes with its sources. Conflicts come as conflicts: all values, never one picked.</p>
<pre class="code-block" tabindex="0">{esc(read)}</pre></div>
</div>
<h2 class="h4 mt-4">Getting access</h2>
<p class="mb-1">Access is by agreement. Terms depend on what each source allows us to pass on.</p>
<p><a class="btn btn-outline-primary" href="#!">Contact us about the API</a></p>
{note("<strong>Claims API opened to sources and data licensing (P2, F57).</strong> A public description page for a future feature. "
      "Claims are written only through the REST API (R4), so this is that endpoint opened to outside approved sources. "
      "Archived snapshots stay internal: the snapshot field is a hash, not a link. Pricing, keys and rate limits are undecided (Q46).")}
"""
    return page("api.html", "Claims API", body, ads=False)


PAGES = [page_agenda_all, page_tonight, page_media, page_match_community, page_venue, page_team_timeline, page_embed, page_saved_views, page_api]
