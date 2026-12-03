"""D4 and D5: researcher tools and careers.

Match finder (F15), head-to-head (F14), records and streaks (F17), title lineage and
longest reigns (F13), roster moves (F21), and the full wrestler page with the career strip
(gimmick genealogy, F20), win/loss by year, In the news (R11) and the mention trend (F34).
"""

from __future__ import annotations

from charts import bars, chart, columns, data_table, legend, timeline
from event_pages import breadcrumb, facts
from lib import (AEW_NEWS, AEW_PRESS, AEW_RESULTS, AEW_ROSTER, AEW_TITLES, CAGE, COMMONS, FIGHTFUL, PFDB, PWI, ad,
                 calc, cite, conflict, copy_cite, coverage_note, esc, fresh, give, glue, img, note, page, val)


def mrow(d, e, m, s=(AEW_RESULTS, CAGE), dur="—", stip=""):
    return (f'<tr><td>{d}</td><td><a href="event-past.html">{e}</a></td>'
            f'<td class="cell-wrap">{glue(f"<a href=match.html>{m}</a>", cite(list(s), "result"))}</td>'
            f'<td>{stip or "<span class=absent>None</span>"}</td><td class="stat">{dur}</td></tr>')


# ------------------------------------------------------------------ match finder


def page_match_finder():
    rows = "".join([
        mrow("Dec 2, 2026", "AEW Dynamite", "Jon Moxley def. Calder Brooks", dur=val("17:20", [CAGE], "duration")),
        mrow("Aug 24, 2025", "AEW All In", "Jon Moxley def. Calder Brooks", dur=val("22:05", [CAGE, PFDB], "duration"), stip=val("Texas Death", [AEW_RESULTS, CAGE], "stipulation")),
        mrow("Mar 9, 2025", "AEW Revolution", "Calder Brooks def. Jon Moxley", dur=conflict("duration", [("19:40", [CAGE]), ("19:44", [PFDB])])),
        mrow("Nov 13, 2024", "AEW Dynamite", "Jon Moxley vs. Calder Brooks — draw", dur=val("20:00", [CAGE], "duration"), stip=val("Time limit", [CAGE], "stipulation")),
    ])
    body = f"""
<h1 class="display-6 mb-1">Match finder</h1>
<p class="lead mb-3">Every recorded AEW match, filtered your way. The filters are in the link, so you can share the result.</p>
<form class="card card-body mb-3" action="match-finder.html" method="get" role="search" aria-label="Find matches">
<div class="row g-3">
<div class="col-sm-6 col-lg-3"><label class="form-label small" for="w">Wrestler or team</label><input class="form-control" id="w" name="wrestler" value="Jon Moxley" autocomplete="off"></div>
<div class="col-sm-6 col-lg-3"><label class="form-label small" for="o">Opponent</label><input class="form-control" id="o" name="opponent" value="Calder Brooks" autocomplete="off"></div>
<div class="col-sm-6 col-lg-2"><label class="form-label small" for="y1">From</label><input class="form-control" id="y1" name="from" type="number" inputmode="numeric" value="2019"></div>
<div class="col-sm-6 col-lg-2"><label class="form-label small" for="y2">To</label><input class="form-control" id="y2" name="to" type="number" inputmode="numeric" value="2026"></div>
<div class="col-sm-6 col-lg-2"><label class="form-label small" for="r">Result</label><select class="form-select" id="r" name="result"><option>Any</option><option>Won</option><option>Lost</option><option>Draw</option><option>No contest</option></select></div>
</div>
<details class="mt-3"><summary class="small">More filters</summary><div class="row g-3 mt-1">
<div class="col-sm-6 col-lg-3"><label class="form-label small" for="st">Stipulation</label><select class="form-select" id="st" name="stipulation"><option>Any</option><option>None stated</option><option>Texas Death</option><option>Street Fight</option><option>Time limit</option></select></div>
<div class="col-sm-6 col-lg-3"><label class="form-label small" for="t">Title at stake</label><select class="form-select" id="t" name="title"><option>Any</option><option>No title</option><option>AEW World Championship</option></select></div>
<div class="col-sm-6 col-lg-3"><label class="form-label small" for="sh">Show</label><select class="form-select" id="sh" name="show"><option>Any</option><option>Dynamite</option><option>Collision</option><option>PPVs</option></select></div>
<div class="col-sm-6 col-lg-3"><label class="form-label small" for="pr">Promotion</label><select class="form-select" id="pr" name="promotion"><option>AEW</option></select></div>
</div></details>
<div class="d-flex flex-wrap gap-2 mt-3"><button class="btn btn-primary" type="submit">Find matches</button><a class="btn btn-outline-secondary" href="match-finder.html">Clear</a></div>
</form>
<p class="mb-2"><strong>{calc("4 matches", "matches found", "<p class=mb-0>Count of recorded matches where both are on opposite sides, 2019–2026.</p>")}</strong> · Jon Moxley vs. Calder Brooks, 2019–2026 · <a href="head-to-head.html">See the head-to-head</a></p>
<div class="table-responsive"><table class="table align-middle cite-quiet table-nowrap">
<thead><tr><th scope="col">Date</th><th scope="col">Event</th><th scope="col">Match</th><th scope="col">Stipulation</th><th scope="col">Length</th></tr></thead>
<tbody>{rows}</tbody></table></div>
{ad("banner", "Search results: one, below the results")}
{note("<strong>Match finder (F15, D4).</strong> A plain GET form, so every search is a shareable URL and works without JavaScript; the first advanced query (P1 — later). "
      "'None' (no stipulation stated as none) differs from 'Not stated'. A disputed duration is shown as a conflict in the results. "
      "Saved searches are a member feature (see saved views). Open: whether name fields need a server-side suggestions list without JavaScript (Q33).")}
"""
    return page("match-finder.html", "Match finder", body)


# ------------------------------------------------------------------ head-to-head


def page_h2h():
    pts = [
        dict(a=2024.87, kind="d", label="Nov 13, 2024: draw (time limit)", href="match.html"),
        dict(a=2025.19, kind="c", label="Mar 9, 2025: Brooks won", href="match.html"),
        dict(a=2025.65, kind="a", label="Aug 24, 2025: Moxley won", href="match.html"),
        dict(a=2026.92, kind="a", label="Dec 2, 2026: Moxley won", href="match.html"),
    ]
    tl = chart("Head-to-head over time",
               timeline([{"label": "Meetings", "segs": [], "points": pts}], 2024.5, 2027.1, [(y, str(y)) for y in (2025, 2026, 2027)],
                        "Jon Moxley vs. Calder Brooks over time", "Each point is one meeting, coloured by who won.", label_w=110, lane_h=50),
               data_table(["Date", "Winner", "Sources"], [
                   ["Dec 2, 2026", "Jon Moxley", f"2{cite([AEW_RESULTS, CAGE], 'result')}"],
                   ["Aug 24, 2025", "Jon Moxley", f"2{cite([AEW_RESULTS, CAGE], 'result')}"],
                   ["Mar 9, 2025", "Calder Brooks", f"2{cite([AEW_RESULTS, CAGE], 'result')}"],
                   ["Nov 13, 2024", "Draw", f"1{cite([CAGE], 'result')}"]]),
               legend_html=legend([("a", "Moxley won"), ("c", "Brooks won"), ("d", "Draw")]))
    inputs = "<p class=mb-1>From 4 recorded singles matches between them:</p><ul class=mb-0><li>Moxley won Aug 24, 2025 and Dec 2, 2026</li><li>Brooks won Mar 9, 2025</li><li>Draw Nov 13, 2024</li></ul>"
    body = f"""
{breadcrumb(("Match finder", "match-finder.html"), ("Moxley vs. Brooks", ""))}
<h1 class="display-6 mb-3">Head-to-head</h1>
<div class="card card-body mb-4"><div class="h2h-score">
<div><div class="h2h-n">{calc("2", "Moxley wins", inputs)}</div><div class="h2h-name"><a href="wrestler-full.html">Jon Moxley</a></div></div>
<div class="text-body-secondary"><div class="h2h-n fs-3">{calc("1", "draws", inputs)}</div><div class="small">draw</div></div>
<div><div class="h2h-n">{calc("1", "Brooks wins", inputs)}</div><div class="h2h-name"><a href="wrestler.html">Calder Brooks</a></div></div>
</div><p class="small text-body-secondary text-center mt-3 mb-0">Singles matches in AEW, 2019–2026 · {copy_cite("Jon Moxley and Calder Brooks have met 4 times in AEW singles matches: Moxley 2 wins, Brooks 1, 1 draw.", [AEW_RESULTS, CAGE], "https://ropebreak.net/h2h/jon-moxley/calder-brooks")}</p></div>
<ul class="nav nav-pills small mb-3"><li class="nav-item"><a class="nav-link active" aria-current="page" href="head-to-head.html">Singles</a></li>
<li class="nav-item"><a class="nav-link" href="head-to-head.html?include=tag">Including tag and multi-person</a></li></ul>
{tl}
{ad("banner", "After the first section")}
<p><a href="match-finder.html?wrestler=jon-moxley&amp;opponent=calder-brooks">All 4 matches in the match finder</a></p>
{coverage_note()}
{note("<strong>Head-to-head (F14) and head-to-head over time (D4).</strong> Wins, losses and draws are counts (f(x)) whose inputs are the cited matches. "
      "A no contest or disputed result is shown as such and never counted as a win (Q34: how a disputed winner counts). Tag matches are a separate tab, so counts never mix.")}
"""
    return page("head-to-head.html", "Jon Moxley vs. Calder Brooks", body)


# ------------------------------------------------------------------ records and streaks


def page_records():
    longest = bars([
        ('<a href="wrestler.html">Mara Quinn</a> · Women\'s World', 412, calc("412 days", "reign length", "<p class=mb-1>From the cited start and end:</p><ul class=mb-0><li>Won [date]</li><li>Lost [date]</li></ul>"), "title.html", "a"),
        ('<a href="wrestler-full.html">Jon Moxley</a> · World', 277, calc("277 days", "reign length", "<p class=mb-0>From the cited start and end.</p>"), "title.html", "a"),
        ('<a href="wrestler.html">Calder Brooks</a> · World', 230, '<span class="d-inline-flex gap-1 align-items-center">' + calc("230–244 days", "reign length range", "<p class=mb-1>Sources give two start dates:</p><ul class=mb-0><li>[date A] (AEW)</li><li>[date B] (Cagematch)</li></ul>") + '<span class="badge text-bg-warning">Conflict</span></span>', "title.html", "conflict"),
    ], 412, "Longest reigns, any AEW title")
    streaks = data_table(["Wrestler", "Streak", "From", "To"], [
        ['<a href="wrestler.html">Rex Calloway</a>', calc("14 wins", "streak", "<p class=mb-0>Consecutive recorded singles wins with no loss, draw or no contest between.</p>"), val("Jan 4, 2026", [CAGE], "match date"), val("Jun 20, 2026", [CAGE], "match date")],
        ['<a href="wrestler-full.html">Jon Moxley</a>', calc("11 wins", "streak", "<p class=mb-0>Consecutive recorded singles wins.</p>"), val("Feb 2, 2022", [CAGE], "match date"), val("Jul 1, 2022", [CAGE], "match date")],
    ])
    body = f"""
<h1 class="display-6 mb-1">Records and streaks</h1>
<p class="lead mb-3">Factual rankings from the recorded AEW history. Each number links to the matches or reigns behind it.</p>
<ul class="nav nav-tabs small mb-3"><li class="nav-item"><a class="nav-link active" aria-current="page" href="records.html">Reigns</a></li>
<li class="nav-item"><a class="nav-link" href="records.html?kind=defenses">Most defenses</a></li><li class="nav-item"><a class="nav-link" href="records.html?kind=streaks">Win streaks</a></li>
<li class="nav-item"><a class="nav-link" href="records.html?kind=matches">Most matches</a></li></ul>
{chart("Longest reigns, any AEW title", longest, data_table(["Reign", "Days", "Note"], [["Mara Quinn", "412", ""], ["Jon Moxley", "277", ""], ["Calder Brooks", "230–244", "Start date disputed: drawn as a range"]]), scroll=False, level="h2",
       caption="A disputed reign is ranked by its shortest length and drawn hatched with its range. Current reigns are counted to today and marked.")}
{ad("banner", "Chart pages: one, below the chart")}
<h2 class="h4">Longest singles win streaks</h2>
{streaks}
<p class="small text-body-secondary mt-2">A streak counts only matches the sources record. A gap in the record (an event with no results yet) ends no streak and is noted (Q35).</p>
{coverage_note()}
{note("<strong>Records and streaks (F17, D4).</strong> Factual rankings only; no 'greatest'. A disputed reign is a range, never a picked value; how it ranks is Q36 (here: by its shortest length). "
      "Every figure is a calculated value with cited inputs.")}
"""
    return page("records.html", "Records and streaks", body, active="titles")


# ------------------------------------------------------------------ title lineage


def page_lineage():
    segs = [
        dict(a=2019.66, b=2020.15, kind="a", label="Champion A: [date] – [date]", href="title.html", text="A"),
        dict(a=2020.15, b=2020.92, kind="b", label="Champion B: [date] – [date]", href="title.html", text="B"),
        dict(a=2020.92, b=2021.05, kind="gap", label="Vacant: no source names a champion", href="title.html"),
        dict(a=2021.05, b=2021.80, kind="a", label="Jon Moxley: [date] – [date]", href="wrestler-full.html", text="Moxley"),
        dict(a=2021.80, b=2021.84, kind="conflict", label="Start disputed: [date A] (AEW) or [date B] (Cagematch)", href="title.html"),
        dict(a=2021.84, b=2022.50, kind="b", label="Calder Brooks: from [date A or B] – [date]", href="wrestler.html", text="Brooks"),
        dict(a=2022.50, b=2024.10, kind="a", label="Champion C", href="title.html", text="C"),
        dict(a=2024.10, b=2025.60, kind="b", label="Champion D", href="title.html", text="D"),
        dict(a=2025.60, b=None, kind="a", label="Jon Moxley: from [date], current", href="wrestler-full.html", text="Moxley"),
    ]
    interim = [dict(a=2022.20, b=2022.40, kind="d", label="Interim champion: [date] – [date]", href="title.html", text="Interim")]
    lin = chart("AEW World Championship lineage",
                timeline([{"label": "Champion", "segs": segs}, {"label": "Interim", "segs": interim}], 2019.5, 2027.0,
                         [(y, str(y)) for y in range(2020, 2027)], "AEW World Championship lineage",
                         "Every reign as a bar; a vacancy is a dashed gap; a disputed start is hatched.", label_w=90, lane_h=44, now=2026.92),
                data_table(["Champion", "Won", "Lost", "Sources"], [
                    ["Jon Moxley", val("[date]", [AEW_TITLES, CAGE], "won"), "Current", "2"],
                    ["Calder Brooks", conflict("won", [("[date A]", [AEW_TITLES]), ("[date B]", [CAGE])]), val("[date]", [AEW_TITLES, CAGE], "lost"), "2"],
                    ["Vacant", '<span class="absent">No champion named</span>', "", "—"]]),
                legend_html=legend([("a", "Reign"), ("b", "Next reign"), ("d", "Interim reign"), ("gap", "Vacant (no source names a champion)"), ("conflict", "Disputed dates")]),
                caption="Interim reigns overlap on AEW's own page without explanation, so they get their own lane rather than being merged.")
    longest = bars([
        ('<a href="title.html">Champion C</a>', 584, calc("584 days", "reign length", "<p class=mb-0>From the cited start and end.</p>"), "title.html", "a"),
        ('<a href="wrestler.html">Champion D</a>', 548, calc("548 days", "reign length", "<p class=mb-0>From the cited start and end.</p>"), "title.html", "a"),
        ('<a href="wrestler-full.html">Jon Moxley</a> <span class="badge text-bg-secondary">Current</span>', 482, calc("482 days", "reign length so far", "<p class=mb-1>From the cited start to today (Dec 3, 2026).</p>"), "title.html", "a"),
    ], 584, "Longest reigns")
    body = f"""
{breadcrumb(("Titles", "titles.html"), ("AEW World Championship", "title.html"), ("Lineage", ""))}
<h1 class="display-6 mb-1">AEW World Championship</h1>
<p class="lead mb-3">Every reign on one timeline. Vacancies stay gaps; disputed reigns are shown both ways.</p>
{lin}
{ad("banner", "Chart pages: one, below the chart")}
{chart("Longest reigns", longest, data_table(["Champion", "Days"], [["Champion C", "584"], ["Champion D", "548"], ["Jon Moxley (current)", "482 so far"]]), scroll=False)}
<p><a href="title.html">Every reign as a table</a> · <a href="records.html">Records across all titles</a></p>
{coverage_note()}
{note("<strong>Title lineage (F13, D4).</strong> The flagship history chart: reigns as bars, a vacancy as a dashed gap (never filled), a disputed start hatched across the range the sources give. "
      "Scenario: 'A title's lineage chart draws a disputed reign as a conflict.' Bars link to the reign's record. "
      "A current reign is ranked by its length so far and marked Current, so it moves as days pass; whether current reigns belong in the ranking is Q37.")}
"""
    return page("title-lineage.html", "AEW World Championship lineage", body, active="titles")


# ------------------------------------------------------------------ roster moves


def page_roster_moves():
    moves = [
        ("Dec 1, 2026", "Signed", "Ivy Sterling", AEW_PRESS, "badge text-bg-success"),
        ("Nov 22, 2026", "Debut", "Ivy Sterling", AEW_RESULTS, "badge text-bg-primary"),
        ("Nov 14, 2026", "Returned", "Dante Vale", AEW_RESULTS, "badge text-bg-info"),
        ("Oct 30, 2026", "Released", "Ortega", AEW_NEWS, "badge text-bg-secondary"),
    ]
    trs = "".join(f'<tr><td>{d}</td><td><span class="{c}">{k}</span>{cite([s], "kind of move")}</td><td>{glue(f"<a href=wrestler.html>{n}</a>", cite([s], "who"))}</td><td class="small">{esc(s.name)}</td></tr>'
                  for d, k, n, s, c in moves)
    months = ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    vals = [(2, 1, 0), (1, 0, 1), (3, 1, 1), (0, 2, 0), (2, 0, 2), (1, 0, 0)]
    cols = [(m, [dict(v=s, kind="a", href="roster-moves.html", label=f"{m}: {s} signed"), dict(v=r, kind="c", href="roster-moves.html", label=f"{m}: {r} released"),
                 dict(v=d, kind="b", href="roster-moves.html", label=f"{m}: {d} debuts and returns")]) for m, (s, r, d) in zip(months, vals)]
    ch = chart("Roster moves per month · 2026", columns(cols, 5, "Roster moves per month", "Stacked columns of signings, releases, and debuts and returns.", yticks=[1, 2, 3, 4, 5]),
               data_table(["Month", "Signed", "Released", "Debuts and returns"], [[m, str(s), str(r), str(d)] for m, (s, r, d) in zip(months, vals)]),
               legend_html=legend([("a", "Signed"), ("c", "Released"), ("b", "Debuts and returns")]))
    body = f"""
<h1 class="display-6 mb-1">Roster moves</h1>
<p class="lead mb-3">Signings, releases, debuts and returns, from official announcements and results.</p>
<div class="table-responsive"><table class="table align-middle cite-quiet table-nowrap">
<thead><tr><th scope="col">Date</th><th scope="col">Move</th><th scope="col">Who</th><th scope="col">From</th></tr></thead><tbody>{trs}</tbody></table></div>
{ad("banner", "After the first section")}
{ch}
{coverage_note()}
{note("<strong>Roster moves (F21, D5).</strong> Official sources only (press releases, AEW news, results articles for debuts and returns), per the brainstorm. "
      "Whether a release reported only by a news site is listed as single-source or left out until AEW states it is Q38. The per-month chart is from the chart catalog.")}
"""
    return page("roster-moves.html", "Roster moves", body, active="roster")


# ------------------------------------------------------------------ full wrestler page (later milestones)


def page_wrestler_full():
    strip = timeline([
        {"label": "Characters", "segs": [dict(a=2011, b=2019.3, kind="d", label="Dean Ambrose, 2011–2019 (Cagematch)", href="character.html", text="Dean Ambrose"),
                                          dict(a=2019.4, b=None, kind="a", label="Jon Moxley, 2019– (Cagematch)", href="wrestler-full.html", text="Jon Moxley")]},
        {"label": "Promotions", "segs": [dict(a=2011, b=2019.3, kind="muted", label="WWE (not covered yet)", href="character.html", text="WWE"),
                                          dict(a=2019.4, b=None, kind="a", label="AEW, 2019–", href="promotion.html", text="AEW")]},
        {"label": "AEW titles", "segs": [dict(a=2021.05, b=2021.80, kind="b", label="AEW World Championship", href="title-lineage.html"),
                                          dict(a=2025.60, b=None, kind="b", label="AEW World Championship, current", href="title-lineage.html")]},
    ], 2010, 2027, [(y, str(y)) for y in range(2011, 2028, 2)], "Jon Moxley's career", "Characters, promotions and AEW titles by year.", now=2026.92)
    career = chart("Career strip", strip, data_table(["Row", "What", "From", "To"], [
        ["Character", "Dean Ambrose", val("2011", [CAGE], "from"), val("2019", [CAGE], "to")],
        ["Character", "Jon Moxley", val("2019", [CAGE], "from"), "—"],
        ["Title", "AEW World Championship", val("[date]", [AEW_TITLES, CAGE], "won"), val("[date]", [AEW_TITLES, CAGE], "lost")]]),
        legend_html=legend([("a", "AEW"), ("d", "Earlier character"), ("muted", "Promotion not covered yet"), ("b", "Title reign")]),
        caption="The character row is the gimmick genealogy (F20): every name the sources say he wrestled under, with dates.")
    yrs = ["2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026"]
    wl = [(4, 1, 0), (9, 3, 1), (14, 4, 0), (12, 5, 1), (10, 6, 0), (11, 4, 1), (13, 3, 0), (15, 2, 0)]
    wlc = chart("Win/loss by year (AEW)", columns([(y, [dict(v=w, kind="a", href="match-finder.html", label=f"{y}: {w} wins"), dict(v=l, kind="c", href="match-finder.html", label=f"{y}: {l} losses"),
                                                         dict(v=d, kind="d", href="match-finder.html", label=f"{y}: {d} draws")]) for y, (w, l, d) in zip(yrs, wl)], 20, "Win/loss by year", "Stacked wins, losses and draws per year.", yticks=[5, 10, 15, 20]),
                data_table(["Year", "Won", "Lost", "Draw"], [[y, str(w), str(l), str(d)] for y, (w, l, d) in zip(yrs, wl)]),
                legend_html=legend([("a", "Won"), ("c", "Lost"), ("d", "Draw or no contest")]), caption="Singles and tag matches with a recorded result. Matches with a disputed result are counted under neither (Q34).")
    wk = [3, 5, 4, 9, 7, 12, 8, 6, 10, 14, 11, 18]
    trend = chart("In the news: mentions per week", columns([(f"W{i + 1}", [dict(v=v, kind="d", href="news.html?mention=jon-moxley", label=f"{v} items")]) for i, v in enumerate(wk)], 20,
                                                            "Mentions per week", "News items mentioning Jon Moxley per week, last 12 weeks.", height=180, yticks=[10, 20]),
                  data_table(["Week", "Items"], [[f"Week of [date]", str(v)] for v in wk[-3:]]), caption="Each column links to that week's items. Last 12 weeks.")
    news = "".join(f'<li><div class="news-meta"><span class="badge badge-media">{m}</span><span>{esc(s.name)}</span><time>{d}</time></div>'
                   f'<p class="news-headline mb-0">{glue(f"<a href=news-item.html>{esc(h)}</a>", cite([s], "headline"))}</p></li>'
                   for h, s, d, m in [("Jon Moxley and Calder Brooks sign Worlds End contract on Dynamite", FIGHTFUL, "Dec 3", "Video"),
                                      ("AEW Dynamite results: December 2, 2026", AEW_RESULTS, "Dec 3", "Article"),
                                      ("Moxley comments on Worlds End main event", PWI, "Dec 1", "Article")])
    photo = ('Photo: <a href="#!">[author]</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a>, via <a href="#!">Wikimedia Commons</a>. Resized by RopeBreak.net.')
    body = f"""
{breadcrumb(("Roster", "roster.html"), ("Jon Moxley", ""))}
<div class="row g-4">
  <div class="col-sm-5 col-md-4 col-lg-3 lead-media">{img("Jon Moxley wrestling, photographed at a live event", photo)}</div>
  <div class="col-sm-7 col-md-8 col-lg-9">
    <p class="stat small text-uppercase ls-wide text-body-secondary mb-1">Wrestler · AEW</p>
    <h1 class="display-5 text-marquee mb-2">Jon Moxley{cite([AEW_ROSTER, CAGE, PFDB], "name")}</h1>
    <p class="small mb-3">{fresh()} · <a href="changes.html">What changed</a> · <a href="head-to-head.html">Head-to-head</a> · <a href="match-finder.html?wrestler=jon-moxley">All matches</a></p>
    {facts([("Also known as", f'{val("Dean Ambrose", [CAGE], "other ring name")} <span class="small text-body-secondary">(<a href="character.html">character page</a>)</span>'),
            ("Born in", give("Ohio", [CAGE, PFDB], "birthplace", "city", [("Cincinnati", [CAGE]), ("Dayton", [PFDB])])),
            ("Champion", f'{glue("<a href=title-lineage.html>AEW World Championship</a>", cite([AEW_TITLES, CAGE], "current title"))} <span class="small text-body-secondary">since [date]</span>'),
            ("AEW record", calc("88–28–3", "AEW win–loss–draw", "<p class=mb-0>Counted from 119 recorded AEW matches with a result. Disputed results are left out (2).</p>"))])}
  </div>
</div>
{ad("banner", "After the first section")}
<section class="my-4" aria-labelledby="career"><h2 class="h3" id="career">Career</h2>{career}{wlc}</section>
<section class="my-4" aria-labelledby="news"><h2 class="h3" id="news">In the news</h2>
<ol class="news-list">{news}</ol><p class="small mt-2"><a href="news.html?mention=jon-moxley">All 214 items that mention him</a></p>
{trend}</section>
{ad("banner", "One per screen of content, long pages only")}
<section class="my-4" aria-labelledby="posts"><h2 class="h4" id="posts">Posts <span class="badge text-bg-light border">Maybe (F63)</span></h2>
<div class="card card-body small"><p class="mb-1"><strong>[Bluesky post embed]</strong> rendered by Bluesky itself; RopeBreak.net copies nothing.</p>
<p class="mb-0 text-body-secondary">Found via a link in an archived AEW article. Posts are media, never claims.</p></div></section>
<section class="member-zone" aria-labelledby="mz"><span class="member-zone-label">Member opinion</span>
<h2 class="h5" id="mz">Member rating</h2>
<p class="mb-1"><span class="stars" aria-hidden="true">★★★★☆</span> <strong>4.2</strong> average from 318 members' ratings</p>
<p class="small mb-0">Ratings are members' opinions, not RopeBreak.net's, and never change the facts above. <a href="join.html">Members can rate and comment</a> · <a href="match-community.html">See comments</a></p>
</section>
{coverage_note()}
{note("<strong>Wrestler page with later features (D4, D5, N1, N2, N5).</strong> Same lead as the MVP page, then: the career strip with the gimmick genealogy (F20) inside it, win/loss by year, "
      "In the news (R11) with the mention trend (F34), a Maybe slot for official posts (F63), and the member-opinion zone (N23) at the very end, visually apart from cited data (TR9). "
      "'AEW record' is a calculated value. Charts sit below the first section, never at the top (TR6). Three ads max on a phone: two here.")}
"""
    return page("wrestler-full.html", "Jon Moxley", body, active="roster")


PAGES = [page_match_finder, page_h2h, page_records, page_lineage, page_roster_moves, page_wrestler_full]
