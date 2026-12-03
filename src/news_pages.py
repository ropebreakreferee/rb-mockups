"""N1, N2, N4: news item pages (R10), mentions (R11), most mentioned (R12, F33),
mention trend (F34), live results (F8) with the spoiler shield (F7)."""

from __future__ import annotations

from charts import bars, chart, columns, data_table, legend, timeline
from event_pages import breadcrumb
from lib import (AEW_NEWS, AEW_PRESS, AEW_PREVIEW, AEW_RESULTS, CAGE, FIGHTFUL, HBO, PWI, RSN, TBS, WINC, ad, calc,
                 cite, coverage_note, esc, fresh, glue, note, page, val)

NEWS = [
    # (headline, source, when, media, mentions)
    ("AEW Worlds End card adds a tag team street fight", AEW_NEWS, "Dec 3, 2026 · 11:02 AM ET", "Article",
     [("The Night Shift", "team.html"), ("AEW Worlds End", "event-announced.html")]),
    ("Jon Moxley and Calder Brooks sign Worlds End contract on Dynamite", FIGHTFUL, "Dec 3, 2026 · 1:14 AM ET", "Video",
     [("Jon Moxley", "wrestler-full.html"), ("Calder Brooks", "wrestler.html"), ("AEW Dynamite", "event-past.html")]),
    ("AEW Dynamite results: December 2, 2026", AEW_RESULTS, "Dec 3, 2026 · 12:40 AM ET", "Article",
     [("Jon Moxley", "wrestler-full.html"), ("Mara Quinn", "wrestler.html"), ("Rex Calloway", "wrestler.html"), ("+3 more", "news-item.html")]),
    ("AEW announces new streaming partner in Japan", AEW_PRESS, "Dec 2, 2026 · 3:00 PM ET", "Press release", [("AEW", "promotion.html")]),
    ("Ivy Sterling discusses Worlds End title match", WINC, "Dec 2, 2026 · 10:30 AM ET", "Podcast", [("Ivy Sterling", "wrestler.html"), ("Mara Quinn", "wrestler.html")]),
]


def news_row(h, s, w, m, ments, href="news-item.html"):
    ml = "".join(f'<li><a href="{u}">{esc(n)}</a></li>' for n, u in ments)
    return (
        f'<li><div class="news-meta"><span class="badge badge-media">{m}</span><span>{esc(s.name)}</span><time>{w}</time></div>'
        f'<p class="news-headline">{glue(f"<a href={href}>{esc(h)}</a>", cite([s], "headline"))}</p>'
        f'<ul class="mention-list small" aria-label="Mentions">{ml}</ul></li>'
    )


def filters_news() -> str:
    return """
<details class="filter-details mb-3"><summary>Filter news</summary>
<form class="filter-bar" action="news.html" method="get">
<fieldset><legend>Promotion</legend><div class="form-check"><input class="form-check-input" type="checkbox" name="promotion" value="aew" id="p1" checked><label class="form-check-label" for="p1">AEW</label></div></fieldset>
<fieldset><legend>Source</legend><select class="form-select form-select-sm" name="source" aria-label="Source"><option>All sources</option><option>allelitewrestling.com</option><option>Fightful Wrestling</option><option>PWInsider</option><option>Ringside News</option><option>Wrestling Inc.</option></select></fieldset>
<fieldset><legend>Media type</legend>
<div class="form-check"><input class="form-check-input" type="checkbox" name="media" value="article" id="m1" checked><label class="form-check-label" for="m1">Articles</label></div>
<div class="form-check"><input class="form-check-input" type="checkbox" name="media" value="video" id="m2" checked><label class="form-check-label" for="m2">Videos</label></div>
<div class="form-check"><input class="form-check-input" type="checkbox" name="media" value="podcast" id="m3" checked><label class="form-check-label" for="m3">Podcasts</label></div>
<div class="form-check"><input class="form-check-input" type="checkbox" name="media" value="press" id="m4" checked><label class="form-check-label" for="m4">Press releases</label></div>
</fieldset><button class="btn btn-sm btn-primary" type="submit">Apply</button></form></details>"""


def page_news():
    rows = "".join(news_row(*n) for n in NEWS)
    body = f"""
<h1 class="display-6 mb-1">News</h1>
<p class="lead mb-2">Every article, video and podcast from approved sources, newest first. We link to the original; we don't copy it.</p>
<p class="small mb-3">{fresh("Checked 6 minutes ago")} · <a href="most-mentioned.html">Most mentioned</a></p>
{filters_news()}
<ol class="news-list">{rows}</ol>
<nav aria-label="Older news" class="mt-3"><ul class="pagination pagination-sm"><li class="page-item"><a class="page-link" href="news.html?before=2026-12-02T10:30Z">Older</a></li></ul></nav>
{ad("banner", "Below the list")}
{coverage_note()}
{note("<strong>News feed (R10, N1).</strong> Newest first; promotion, source and media type filters in the URL. Each row: media type, source, time, the headline "
      "(headlines are allowed: short titles are not protected, per the PRD's research), and the entities it mentions. The headline links to our item page, which links out. "
      "PWInsider Elite stories are skipped. The news feed is not in the Ad policy's page table; one below the list is assumed (Q31).")}
"""
    return page("news.html", "News", body, active="news")


def page_news_item():
    ments = [("Jon Moxley", "wrestler-full.html", "Wrestler"), ("Mara Quinn", "wrestler.html", "Wrestler"),
             ("Rex Calloway", "wrestler.html", "Wrestler"), ("Dante Vale", "wrestler.html", "Wrestler"),
             ("The Night Shift", "team.html", "Team"), ("AEW Dynamite · Dec 2, 2026", "event-past.html", "Event"), ("AEW", "promotion.html", "Promotion")]
    ml = "".join(f'<li><a href="{u}">{esc(n)}<span class="mention-kind">{k}</span></a>{cite([AEW_RESULTS], "mention")}</li>' for n, u, k in ments)
    body = f"""
{breadcrumb(("News", "news.html"), ("AEW Dynamite results: December 2, 2026", ""))}
<p class="news-meta mb-1"><span class="badge badge-media">Article</span><span>{val("allelitewrestling.com", [AEW_RESULTS], "source")}</span></p>
<h1 class="h2 mb-2">{val("AEW Dynamite results: December 2, 2026", [AEW_RESULTS], "headline")}</h1>
<dl class="row mb-3">
<dt class="col-sm-3 col-lg-2 text-body-secondary fw-normal">Published</dt><dd class="col-sm-9 col-lg-10">{val('<time datetime="2026-12-03T05:40Z">Dec 3, 2026 · 12:40 AM ET</time>', [AEW_RESULTS], "publish time")}</dd>
<dt class="col-sm-3 col-lg-2 text-body-secondary fw-normal">Byline</dt><dd class="col-sm-9 col-lg-10"><span class="absent small">Not stated</span></dd>
<dt class="col-sm-3 col-lg-2 text-body-secondary fw-normal">Media</dt><dd class="col-sm-9 col-lg-10">{val("Article", [AEW_RESULTS], "media type")}</dd>
</dl>
<p><a class="btn btn-primary" href="https://www.allelitewrestling.com/news/" rel="nofollow noopener">Read it on allelitewrestling.com</a></p>
<p class="small text-body-secondary">RopeBreak.net doesn't copy article text, transcripts or media. The headline and these facts link to the original.</p>
<section class="my-4" aria-labelledby="ment"><h2 class="h4" id="ment">Mentioned</h2>
<ul class="mention-list">{ml}</ul>
<p class="small text-body-secondary mt-2">Found by matching every known name and alias in the headline and text. {calc("1 name", "unresolved names", "<p class=mb-1>Names in this item that match more than one record, or none:</p><ul class=mb-0><li>'Sting' could be the wrestler or an ordinary word; left out until a parser can tell them apart.</li></ul>")} was left out because it could mean more than one thing. We never guess.</p>
</section>
<section class="my-4" aria-labelledby="also"><h2 class="h4" id="also">Matches in this article</h2>
<p class="small mb-0">This article is also a source for <a href="event-past.html">4 recorded matches</a> on the Dec 2 Dynamite page.</p></section>
{ad("banner", "News item pages: one, below the item")}
{coverage_note()}
{note("<strong>News item page (R10, R11).</strong> Headline, source, publish date, media type, a link to the original; every field cited to the item. "
      "Mentions are cited claims, each linking to its record (R11); one item counts once per entity. "
      "The unresolved count is honest about what was left out (ambiguous names are never guessed or queued). "
      "Members' comments (N5, Phase 4) go below this in the member-opinion zone; see the match community page.")}
"""
    return page("news-item.html", "AEW Dynamite results: December 2, 2026", body, active="news")


def page_most_mentioned():
    rk = bars([
        (f'<a href="wrestler-full.html">Jon Moxley</a>', 38, calc("38", "items mentioning Jon Moxley, 7 days", "<p class=mb-0>Count of news items from Nov 26 to Dec 3 with a cited mention of Jon Moxley. Each item counts once.</p>"), "news.html?mention=jon-moxley&window=7d", "a"),
        (f'<a href="event-announced.html">AEW Worlds End</a>', 31, calc("31", "items mentioning Worlds End, 7 days", "<p class=mb-0>Count of items, 7 days.</p>"), "news.html?mention=worlds-end&window=7d", "b"),
        (f'<a href="wrestler.html">Mara Quinn</a>', 24, calc("24", "items mentioning Mara Quinn, 7 days", "<p class=mb-0>Count of items, 7 days.</p>"), "news.html?mention=mara-quinn&window=7d", "a"),
        (f'<a href="wrestler.html">Calder Brooks</a>', 19, calc("19", "items mentioning Calder Brooks, 7 days", "<p class=mb-0>Count of items, 7 days.</p>"), "news.html?mention=calder-brooks&window=7d", "a"),
        (f'<a href="team.html">The Night Shift</a>', 11, calc("11", "items mentioning The Night Shift, 7 days", "<p class=mb-0>Count of items, 7 days.</p>"), "news.html?mention=night-shift&window=7d", "a"),
    ], 38, "Items mentioning each, last 7 days")
    lanes = [
        {"label": "Jon Moxley", "href": "wrestler-full.html", "segs": [dict(a=w, b=w + 1, kind="a", label=f"Week {w + 1}: rank {r}", href="news.html", text=f"#{r}") for w, r in enumerate([3, 2, 2, 1, 1, 1])]},
        {"label": "Mara Quinn", "href": "wrestler.html", "segs": [dict(a=w, b=w + 1, kind="d", label=f"Week {w + 1}: rank {r}", href="news.html", text=f"#{r}") for w, r in enumerate([1, 1, 3, 4, 3, 3])]},
        {"label": "Calder Brooks", "href": "wrestler.html", "segs": [dict(a=w, b=w + 1, kind="muted", label=f"Week {w + 1}: rank {r}", href="news.html", text=f"#{r}") for w, r in enumerate([9, 7, 5, 3, 4, 4])]},
    ]
    over = chart("Most mentioned over time · weekly rank",
                 timeline(lanes, 0, 6, [(i + .5, d) for i, d in enumerate(["Oct 26", "Nov 2", "Nov 9", "Nov 16", "Nov 23", "Nov 30"])],
                          "Weekly rank by mentions", "Each cell is one week; the number is that week's rank."),
                 data_table(["Week of", "Jon Moxley", "Mara Quinn", "Calder Brooks"], [
                     ["Nov 30", calc("#1", "rank", "<p class=mb-0>Ranked by count of items, week of Nov 30.</p>"), "#3", "#4"],
                     ["Nov 23", "#1", "#3", "#4"]]),
                 caption="Rank is by the number of items that mention each, per week. No editorial picks.")
    body = f"""
<h1 class="display-6 mb-1">Most mentioned</h1>
<p class="lead mb-2">Who and what the news is about, counted from cited mentions.</p>
<ul class="nav nav-pills small mb-3" aria-label="Window">
<li class="nav-item"><a class="nav-link" href="most-mentioned.html?window=24h">24 hours</a></li>
<li class="nav-item"><a class="nav-link active" aria-current="page" href="most-mentioned.html?window=7d">7 days</a></li>
<li class="nav-item"><a class="nav-link" href="most-mentioned.html?window=30d">30 days</a></li></ul>
<ul class="nav nav-tabs small mb-3"><li class="nav-item"><a class="nav-link active" aria-current="page" href="most-mentioned.html">All</a></li>
<li class="nav-item"><a class="nav-link" href="most-mentioned.html?kind=wrestler">Wrestlers</a></li><li class="nav-item"><a class="nav-link" href="most-mentioned.html?kind=event">Events</a></li>
<li class="nav-item"><a class="nav-link" href="most-mentioned.html?kind=promotion">Promotions</a></li></ul>
{chart("Nov 26 – Dec 3, 2026", rk, data_table(["Entity", "Items", "Window"], [["Jon Moxley", "38", "Nov 26 08:00 ET – Dec 3 08:00 ET"]]), scroll=False, level="h2",
       caption="Each count links to the items behind it. Updated hourly.")}
{over}
{ad("banner", "Chart pages: one, below the chart")}
{coverage_note()}
{note("<strong>Most mentioned (R12, F33) and ranking over time (N2).</strong> Window tabs (24 h, 7 days, 30 days) and kind tabs are links, so each view has its own URL. "
      "Counts are calculated values with cited inputs; each bar opens the items behind it. The window's exact start and end are stated. No editorial picks.")}
"""
    return page("most-mentioned.html", "Most mentioned", body, active="news")


def page_event_live():
    feed = [
        ("9:41 PM", f'{glue("<a href=match.html>Mara Quinn (c) def. Ivy Sterling</a>", cite([FIGHTFUL], "result"))} <span class="badge badge-single">One source</span>', "Women's title match"),
        ("9:12 PM", f'{glue("<a href=match.html>The Night Shift def. Ortega &amp; Bloom</a>", cite([FIGHTFUL, PWI], "result"))}', "Corroborated by a second source at 9:20 PM"),
        ("8:34 PM", f'{glue("<a href=match.html>Rex Calloway def. Dante Vale</a>", cite([FIGHTFUL, PWI, AEW_RESULTS], "result"))}', ""),
    ]
    lis = "".join(f'<li><span class="live-time">{t}</span><div><div class="fw-semibold">{r}</div>'
                  + (f'<div class="small text-body-secondary">{x}</div>' if x else "") + "</div></li>" for t, r, x in feed)
    body = f"""
{breadcrumb(("Calendar", "events-week.html"), ("AEW Dynamite, Dec 16, 2026", ""))}
<p class="stat small text-uppercase ls-wide text-body-secondary mb-1">AEW · Weekly show · <span class="badge badge-live">On now</span></p>
<h1 class="display-6 mb-1">AEW Dynamite{cite([TBS, HBO], "event name")}</h1>
<p class="lead mb-1">{val("Wednesday, December 16, 2026 · 8:00 PM ET", [TBS, HBO], "start")} · {val("TBS", [TBS], "network")}</p>
<p class="small mb-3">{fresh("Updated 40 seconds ago", iso="2026-12-17T02:41Z")} · This page refreshes from our cache about once a minute. Reload for the latest.</p>
<form class="mb-3 small d-flex flex-wrap gap-2 align-items-center" action="settings/spoilers" method="post">
<span>Spoiler shield is <strong>on</strong> for this show.</span><button class="btn btn-sm btn-outline-primary" type="submit" name="shield" value="off">Turn it off</button></form>
<details class="spoiler-shield mb-4">
<summary><span><strong>Results are hidden.</strong> 3 results so far. Nothing is shown until you open this.</span><span class="btn btn-sm btn-gold">Show results</span></summary>
<div class="spoiler-body"><h2 class="h4 mt-2">Live results</h2><ol class="live-feed">{lis}</ol>
<p class="small text-body-secondary mt-2">Results appear as sources publish them during the show. A result with one source is marked until a second source agrees or disagrees.</p></div>
</details>
{ad("banner", "After the first section")}
<section class="my-4"><h2 class="h4">Broadcasts</h2><ul class="list-unstyled mb-0"><li>{val("TBS", [TBS], "network")} · 8:00 PM ET · {val("120 min", [TBS], "length")}</li><li>{val("HBO Max", [HBO], "network")} · 8:00 PM ET</li></ul></section>
{coverage_note()}
{note("<strong>Live results (F8, N4) with the spoiler shield (F7).</strong> No JavaScript: the page is cached for under a minute (TR12), and the freshness label says when it was built. "
      "Single-source results carry the <em>One source</em> badge (N18) until corroborated or conflicted. "
      "The shield is a cookie setting, no account needed; with it on, results sit in a closed disclosure. "
      "Open: does the shield also hide title changes on title and wrestler pages, and for how long (Q32)?")}
"""
    return page("event-live.html", "AEW Dynamite — live", body, active="events")


PAGES = [page_news, page_news_item, page_most_mentioned, page_event_live]
