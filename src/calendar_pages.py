"""Broadcast Calendar mockups (R1): month, week, day and agenda views, plus home."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta

from lib import (AEW_EVENTS, AEW_PPV, AEW_PREVIEW, HBO, TBS, TNT, ad, badge_cited, cite, conflict,
                 coverage_note, esc, note, page, tba, val)

TODAY = date(2026, 12, 3)

TYPE_COLOR = {"weekly": "navy", "special": "info", "ppv": "primary", "preshow": "secondary"}
TYPE_LABEL = {"weekly": "Weekly show", "special": "Special event", "ppv": "PPV / PLE", "preshow": "Pre-show"}


@dataclass
class B:
    """One broadcast: one service's own listing of one airing."""

    event: str
    d: date
    network: str
    srcs: list
    start: float | None = None  # ET decimal hours; None = Time TBA
    end: float | None = None  # None = no source states a length
    kind: str = "weekly"
    href: str = "event.html"
    conflict_start: list = field(default_factory=list)  # [(start, srcs), ...] for a start-time conflict
    unlisted_by: str = ""
    city: str = ""


def hm(h: float, short: bool = False) -> str:
    hh = int(h) % 24
    mm = int(round((h - int(h)) * 60))
    ap = "AM" if hh < 12 else "PM"
    h12 = hh % 12 or 12
    if short:
        return f"{h12}{'' if mm == 0 else ':%02d' % mm}{ap[0].lower()}"
    return f"{h12}:{mm:02d} {ap}"


def iso(d: date, h: float) -> str:
    # ET (EST, UTC-5 in December) to UTC
    from datetime import datetime, timezone

    dt = datetime(d.year, d.month, d.day, int(h) % 24, int(round((h - int(h)) * 60))) + timedelta(hours=5)
    if h >= 24:
        dt += timedelta(days=1)
    return dt.replace(tzinfo=timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


BROADCASTS = [
    B("AEW Dynamite", date(2026, 12, 2), "TBS", [TBS], 20, 22, href="event-past.html"),
    B("AEW Dynamite", date(2026, 12, 2), "HBO Max", [HBO], 20, 22.25, href="event-past.html"),
    B("AEW Collision", date(2026, 12, 2), "TBS", [TBS], 22, 23, href="event-past.html"),
    B("AEW Collision", date(2026, 12, 2), "HBO Max", [HBO], 22, 23.25, href="event-past.html"),
    B("AEW Collision", date(2026, 12, 5), "TNT", [TNT], 20, 22, href="event.html"),
    B("AEW Dynamite: Winter Is Coming", date(2026, 12, 9), "TBS", [TBS], 20, 22, href="event.html"),
    B("AEW Dynamite: Winter Is Coming", date(2026, 12, 9), "HBO Max", [HBO], 20, None, href="event.html"),
    B("AEW Collision", date(2026, 12, 12), "TNT", [TNT, AEW_PREVIEW], 20, 22, href="event.html",
      conflict_start=[(20, [TNT]), (19, [AEW_PREVIEW])]),
    B("AEW Dynamite", date(2026, 12, 16), "TBS", [TBS], 20, 22, href="event.html"),
    B("AEW Collision", date(2026, 12, 16), "TBS", [TBS], 22, 23, href="event.html"),
    B("AEW Collision", date(2026, 12, 16), "TBS", [TBS], 23, 23.5, href="event.html"),
    B("AEW Worlds End", date(2026, 12, 19), "HBO Max", [HBO, AEW_PPV], None, None, kind="ppv",
      href="event-ppv.html", city="Minneapolis, MN"),
    B("AEW Collision", date(2026, 12, 19), "TNT", [TNT], 20, 22, href="event.html", unlisted_by="TNT program guide"),
    B("AEW Dynasty", date(2027, 2, 7), "HBO Max", [HBO], None, None, kind="ppv", href="event-ppv.html",
      city="Liverpool"),
]


def grouped(day: date):
    """Group one day's broadcasts by (event, start) so agenda/month show one row per airing time."""
    out: dict[tuple, list[B]] = {}
    for b in BROADCASTS:
        if b.d == day:
            out.setdefault((b.event, b.start, b.unlisted_by), []).append(b)
    return sorted(out.values(), key=lambda bs: (bs[0].start is not None, bs[0].start or 0))


def past(b: B) -> bool:
    return b.d < TODAY


# ---------------------------------------------------------------- toolbar / filters


def toolbar(view: str, title: str, prev: str, nxt: str) -> str:
    views = [("month", "Month"), ("week", "Week"), ("day", "Day"), ("agenda", "Agenda")]
    links = "".join(
        f'<a class="btn btn-outline-primary{" active" if v == view else ""}" '
        f'{"aria-current=\"page\" " if v == view else ""}href="events-{v}.html">{label}</a>'
        for v, label in views
    )
    arrow_l = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M10 3 5 8l5 5"/></svg>'
    arrow_r = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg>'
    return f"""
<p class="text-end small mb-1"><a href="subscribe.html">Add to your calendar app</a></p>
<div class="calendar-toolbar">
  <div class="calendar-toolbar-group">
    <div class="btn-group" role="group" aria-label="Change period">
      <a class="btn btn-outline-secondary" href="{prev}" aria-label="Previous">{arrow_l}</a>
      <a class="btn btn-outline-secondary" href="events-{view}.html">Today</a>
      <a class="btn btn-outline-secondary" href="{nxt}" aria-label="Next">{arrow_r}</a>
    </div>
  </div>
  <h2 class="calendar-title">{title}</h2>
  <nav class="btn-group" aria-label="Calendar view">{links}</nav>
</div>"""


def filters(view: str) -> str:
    promos = ["AEW", "ROH", "WWE", "TNA", "NWA"]
    p = "".join(
        f'<div class="form-check form-check-inline me-0"><input class="form-check-input" type="checkbox" name="promotion" '
        f'value="{x.lower()}" id="f-{x}"{" checked" if x == "AEW" else " disabled"}>'
        f'<label class="form-check-label" for="f-{x}">{x}{"" if x == "AEW" else " <span class=\"text-body-secondary small\">(later)</span>"}</label></div>'
        for x in promos
    )
    t = "".join(
        f'<div class="form-check form-check-inline me-0"><input class="form-check-input calendar-filter-check" type="checkbox" '
        f'name="type" value="{TYPE_COLOR[k]}" id="t-{k}" checked><label class="form-check-label" for="t-{k}">'
        f'<span class="calendar-swatch calendar-event-{TYPE_COLOR[k]}"></span> {lbl}</label></div>'
        for k, lbl in TYPE_LABEL.items()
    )
    return f"""
<details class="filter-details mb-3 border-bottom pb-2"><summary class="small fw-semibold">Filters: AEW · all types</summary>
<form class="filter-bar mt-2" action="events-{view}.html" method="get" aria-label="Filter broadcasts">
  <input type="hidden" name="view" value="{view}">
  <fieldset><legend>Promotion</legend>{p}</fieldset>
  <fieldset><legend>Type</legend>{t}</fieldset>
  <button class="btn btn-sm btn-outline-secondary" type="submit">Apply</button>
</form></details>"""


TZ_LINE = (
    '<p class="small text-body-secondary mb-2">Times in <strong>Eastern (ET)</strong>. '
    "With JavaScript on, they switch to your own time zone. Each service's listing is shown as that service gives it.</p>"
)


def cal_shell(view: str, title: str, prev: str, nxt: str, inner: str, label: str) -> str:
    return f"""
<h1 class="visually-hidden">Broadcast calendar</h1>
{filters(view)}
<div class="calendar" role="region" aria-label="{esc(label)}">
  {toolbar(view, title, prev, nxt)}
  {TZ_LINE}
  <div class="calendar-main">{inner}</div>
</div>"""


# ---------------------------------------------------------------- month


def month_view() -> str:
    start = date(2026, 11, 30)
    weeks = []
    for w in range(5):
        days, chips = [], []
        for i in range(7):
            d = start + timedelta(days=w * 7 + i)
            cls = ["calendar-day"]
            if d.month != 12:
                cls.append("is-outside")
            if i >= 5:
                cls.append("is-weekend")
            if d == TODAY:
                cls.append("is-today")
            if grouped(d):
                cls.append("has-events")
            cur = ' aria-current="date"' if d == TODAY else ""
            days.append(
                f'<div class="{" ".join(cls)}"><a class="calendar-date" href="events-day.html?date={d}"{cur} '
                f'aria-label="{d:%A %-d %B}">{d.day}</a></div>'
            )
            for grp in grouped(d):
                b = grp[0]
                c = ["calendar-event", f"calendar-event-{TYPE_COLOR[b.kind]}"]
                if b.kind == "ppv":
                    c.append("calendar-event-solid")
                if past(b):
                    c.append("is-past")
                if b.unlisted_by:
                    c.append("is-unlisted")
                if b.start is None:
                    t = '<span class="calendar-event-time">TBA</span>'
                    sr = f"{d:%a %-d %b}, time TBA: "
                elif b.conflict_start:
                    t = f'<span class="calendar-event-time">{hm(min(x for x, _ in b.conflict_start), True)}*</span>'
                    sr = f"{d:%a %-d %b}, start time disputed: "
                else:
                    t = f'<span class="calendar-event-time">{hm(b.start, True)}</span>'
                    sr = f"{d:%a %-d %b}, {hm(b.start)} ET: "
                nets = " · ".join(x.network for x in grp)
                extra = " (no longer listed)" if b.unlisted_by else ""
                chips.append(
                    f'<a href="{b.href}" class="{" ".join(c)}" style="--bs-calendar-col: {i + 1};" title="{esc(b.event)} · {nets}{extra}">'
                    f'<span class="visually-hidden">{sr}</span>{t}<span class="calendar-event-title">{esc(b.event.replace("AEW ", ""))}</span>'
                    f'<span class="visually-hidden"> on {nets}{extra}</span></a>'
                )
        weeks.append(
            f'<div class="calendar-week"><div class="calendar-days">{"".join(days)}</div>'
            f'<div class="calendar-events">{"".join(chips)}</div></div>'
        )
    wd = "".join(f'<div class="calendar-weekday">{x}</div>' for x in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    month = f'<div class="calendar-month"><div class="calendar-weekdays" aria-hidden="true">{wd}</div>{"".join(weeks)}</div>'
    legend = (
        '<p class="small text-body-secondary mt-2 mb-0">* Sources disagree on the start time; the event page shows every time. '
        "TBA: a broadcaster confirmed the date but no source gives a time yet. "
        "Broadcasts appear once a broadcaster lists them, usually about three weeks ahead.</p>"
    )
    return f'<div class="calendar-month-wrap">{month}{legend}{month_list()}</div>'


def month_list() -> str:
    """Phones only: the month's broadcasts as a list, since the chips can't show times or states."""
    items = []
    d = date(2026, 12, 1)
    while d.month == 12:
        for grp in grouped(d):
            b = grp[0]
            if b.start is None:
                t = '<span class="badge badge-tba">TBA</span>'
            elif b.conflict_start:
                t = " / ".join(hm(x, True) for x, _ in b.conflict_start) + ' <span class="badge text-bg-warning">Disputed</span>'
            else:
                t = hm(b.start, True)
            nets = " · ".join(x.network for x in grp)
            st = ' <span class="badge badge-unlisted">No longer listed</span>' if b.unlisted_by else ""
            items.append(
                f'<li class="list-group-item d-flex gap-3{" is-unlisted" if b.unlisted_by else ""}">'
                f'<span class="stat text-body-secondary" style="min-width: 4.5rem">{d:%a %-d}</span>'
                f'<span><a href="{b.href}">{esc(b.event)}</a><span class="d-block small text-body-secondary">{t} · {nets}{st}</span></span></li>'
            )
        d += timedelta(days=1)
    return (
        '<section class="calendar-month-list mt-3" aria-label="Broadcasts this month">'
        f'<h3 class="h6 text-uppercase ls-wide text-body-secondary">This month</h3><ul class="list-group">{"".join(items)}</ul></section>'
    )


def page_month():
    body = cal_shell("month", "December 2026", "events-month.html?date=2026-11", "events-month.html?date=2027-01",
                     month_view(), "Broadcast calendar, December 2026")
    body += ad("banner")
    body += coverage_note()
    body += note(
        "<strong>Month.</strong> One chip per event and start time; networks are in the chip's title and screen-reader text. "
        "Nothing appears after Dec 20 because the program guides look ~3 weeks ahead and nothing is projected from the weekly pattern. "
        "Asterisk = disputed start time (proposed; see notes Q4). Hatched chip on Dec 19 = <em>no longer listed</em> (N2). "
        "Filters are a GET form so they live in the URL (rb-design's checkbox filters hide client-side only; see notes N11)."
    )
    return page("events-month.html", "Broadcast calendar — December 2026", body, active="events")


# ---------------------------------------------------------------- week & day (time grid)


def lanes_for(day_bs: list[B]) -> dict[int, tuple[int, int]]:
    """Greedy lane assignment by start time; returns id(b) -> (lane, lanes)."""
    timed = sorted([b for b in day_bs if b.start is not None], key=lambda b: (b.start, b.network))
    lane_end: list[float] = []
    lane_of = {}
    for b in timed:
        e = getattr(b, "lane_end", None) or (b.end if b.end is not None else b.start + 0.75)
        for k, le in enumerate(lane_end):
            if le <= b.start:
                lane_end[k] = e
                lane_of[id(b)] = k
                break
        else:
            lane_end.append(e)
            lane_of[id(b)] = len(lane_end) - 1
    n = max(1, len(lane_end))
    return {k: (v, n) for k, v in lane_of.items()}


def timed_chip(b: B, lane: tuple[int, int], tall: bool = False) -> str:
    c = ["calendar-event", f"calendar-event-{TYPE_COLOR[b.kind]}"]
    if b.kind == "ppv":
        c.append("calendar-event-solid")
    if past(b):
        c.append("is-past")
    if b.end is None:
        c.append("is-start-only")
    if b.unlisted_by:
        c.append("is-unlisted")
    end = b.end if b.end is not None else b.start + 0.75
    lane_css = f" --bs-calendar-lane: {lane[0]}; --bs-calendar-lanes: {lane[1]};" if lane[1] > 1 else ""
    if b.conflict_start:
        start = min(x for x, _ in b.conflict_start)
        time_txt = " or ".join(f"{hm(x)}" for x, _ in b.conflict_start) + " (disputed)"
    else:
        start = b.start
        time_txt = f'<time datetime="{iso(b.d, b.start)}">{hm(b.start)}</time>' + (
            f' – <time datetime="{iso(b.d, b.end)}">{hm(b.end)}</time>' if b.end is not None else " · length not stated"
        )
    meta = b.network + (f" · no longer listed" if b.unlisted_by else "")
    plain = f"{b.event} · " + __import__("re").sub(r"<[^>]+>", "", time_txt) + f" · {meta}"
    if b.end is not None and b.end - b.start < 0.75:
        c.append("is-short")
        inner = (f'<span class="calendar-event-title"><time datetime="{iso(b.d, b.start)}">{hm(b.start, True)}</time> · '
                 f'{esc(b.event.replace("AEW ", ""))} · {esc(meta)}</span>'
                 f'<span class="visually-hidden"> to {hm(b.end)}</span>')
    else:
        inner = (f'<span class="calendar-event-title">{esc(b.event)}</span><span class="calendar-event-time">{time_txt}</span>'
                 f'<span class="calendar-event-meta">{esc(meta)}</span>')
    return (
        f'<a href="{b.href}" class="{" ".join(c)}" title="{esc(plain)}" style="--bs-calendar-start: {start}; --bs-calendar-end: {end};{lane_css}">'
        f'{inner}</a>'
    )


def timegrid(days: list[date], h0: int, h1: int, label: str, hour_h: str = "") -> str:
    heads, allday, cols = [], [], []
    for i, d in enumerate(days):
        cls = "calendar-column-header" + (" is-today" if d == TODAY else "")
        cur = ' aria-current="date"' if d == TODAY else ""
        heads.append(
            f'<div class="{cls}"><span class="calendar-column-weekday">{d:%a}</span>'
            f'<a class="calendar-date" href="events-day.html?date={d}"{cur} aria-label="{d:%A %-d %B}">{d.day}</a></div>'
        )
        bs = [b for b in BROADCASTS if b.d == d]
        for b in bs:
            if b.start is None:
                c = f"calendar-event calendar-event-{TYPE_COLOR[b.kind]}" + (" calendar-event-solid" if b.kind == "ppv" else "")
                allday.append(
                    f'<a href="{b.href}" class="{c}" style="--bs-calendar-col: {i + 1};">'
                    f'<span class="visually-hidden">{d:%a %-d %b}, time TBA: </span>'
                    f'<span class="calendar-event-title">{esc(b.event)} · {b.network} · TBA</span></a>'
                )
        groups = [g for g in grouped(d) if g[0].start is not None]
        reps = []
        for g in groups:
            ends = [x.end for x in g if x.end is not None]
            rep = B(g[0].event, d, " · ".join(
                x.network + (f" to {hm(x.end)}" if x.end is not None and len(g) > 1 else "") for x in g),
                g[0].srcs, g[0].start, max(ends) if ends else None, g[0].kind, g[0].href,
                g[0].conflict_start, g[0].unlisted_by)
            rep.lane_end = min(ends) if ends else None
            reps.append(rep)
        lanes = lanes_for(reps)
        chips = "".join(timed_chip(b, lanes[id(b)]) for b in reps)
        if d == TODAY:
            chips += f'<div class="calendar-now" style="--bs-calendar-start: {min(max(h0, 18.5), h1)};" role="presentation" title="Page rendered at 6:30 PM ET"></div>'
        ccls = "calendar-column" + (" is-today" if d == TODAY else "") + (" is-weekend" if d.weekday() >= 5 else "")
        cols.append(f'<div class="{ccls}" role="group" aria-label="{d:%A %-d %B}">{chips}</div>')
    times = "".join(f'<div class="calendar-time">{hm(h).replace(":00", "")}</div>' for h in range(h0, h1))
    style = f"--bs-calendar-days: {len(days)}; --bs-calendar-day-start: {h0}; --bs-calendar-day-end: {h1};" + (
        f" --bs-calendar-hour-height: {hour_h};" if hour_h else ""
    )
    head_row = "".join(heads) if len(days) > 1 else ""
    return f"""
<div class="calendar-timegrid" style="{style}" tabindex="0" role="region" aria-label="{esc(label)}">
  <div class="calendar-timegrid-head">
    <div class="calendar-timegrid-row"><div class="calendar-timegrid-corner">ET</div>{head_row}</div>
    <div class="calendar-allday"><div class="calendar-allday-label">Time TBA</div><div class="calendar-allday-events">{"".join(allday)}</div></div>
  </div>
  <div class="calendar-timegrid-body">
    <div class="calendar-times" aria-hidden="true">{times}</div>
    {"".join(cols)}
  </div>
</div>"""


def page_week():
    days = [date(2026, 11, 30) + timedelta(days=i) for i in range(7)]
    grid = timegrid(days, 17, 24, "Week of November 30")
    hint = ('<p class="small text-body-secondary d-md-none mb-2">The week scrolls sideways; today is Thursday. '
            'On a phone, <a href="events-day.html">Day</a> or <a href="events-agenda.html">Agenda</a> reads better.</p>')
    body = cal_shell("week", "Nov 30 – Dec 6, 2026", "events-week.html?date=2026-11-23", "events-week.html?date=2026-12-07",
                     hint + grid, "Broadcast calendar, week of November 30")
    body += ad("banner")
    body += coverage_note()
    body += note(
        "<strong>Week.</strong> Each service's listing is its own broadcast. Drawn one chip per service, Wednesday needed three lanes and was unreadable, "
        "so services with the same event and start share one chip, drawn to the latest stated end, each service's own end in the meta line "
        "(TBS to 10:00 · HBO Max to 10:15). Proposal; see notes Q3. "
        "The all-day row is relabelled <em>Time TBA</em>. Hours shown are 5 PM–midnight ET; the server should widen the range when a listing "
        "falls outside it (e.g. a UK PPV in the afternoon ET). The red line is when the page was rendered, not a live clock."
    )
    return page("events-week.html", "Broadcast calendar — week of Nov 30", body, active="events")


def page_day():
    d = date(2026, 12, 16)
    grid = timegrid([d], 17, 24, "Wednesday 16 December", hour_h="4rem")
    title = f"{d:%A, %B %-d, %Y}"
    body = cal_shell("day", title, "events-day.html?date=2026-12-15", "events-day.html?date=2026-12-17",
                     grid, "Broadcast calendar, Wednesday 16 December")
    body += ad("banner")
    body += coverage_note()
    body += note(
        "<strong>Day.</strong> URL <code>/events?view=day&amp;date=2026-12-16</code>. TBS lists Collision twice that night "
        "(10 PM for 60 min, 11 PM for 30 min); both are first-run airings in the guide, so both are shown. "
        "Today (Dec 3) has no broadcasts; the empty day state is on the agenda page."
    )
    return page("events-day.html", "Broadcast calendar — Dec 16", body, active="events")


# ---------------------------------------------------------------- agenda


def agenda_item(grp: list[B]) -> str:
    b = grp[0]
    cls = f"calendar-agenda-item calendar-event-{TYPE_COLOR[b.kind]}" + (" is-unlisted" if b.unlisted_by else "")
    if b.start is None:
        t = tba(b.srcs)
    elif b.conflict_start:
        t = conflict("start time", [(f'<time datetime="{iso(b.d, x)}">{hm(x)} ET</time>', s) for x, s in b.conflict_start])
    else:
        srcs = []
        for x in grp:
            srcs += [s for s in x.srcs if s not in srcs]
        t = f'<span><time datetime="{iso(b.d, b.start)}">{hm(b.start)} ET</time>{cite(srcs, "start time")}</span>'
    nets = []
    for x in grp:
        length = ""
        if x.end is not None and x.start is not None:
            if x.network == "HBO Max":  # HBO Max states an end time, not a length (Q6)
                length = f' <span class="text-body-secondary">{val(f"to {hm(x.end)}", x.srcs[:1], "end time")}</span>'
            else:
                length = f' <span class="text-body-secondary">{val(f"({int(round((x.end - x.start) * 60))} min)", x.srcs[:1], "length")}</span>'
        nets.append(f'<span><span class="visually-hidden">Network: </span>{val(esc(x.network), x.srcs[:1], "network")}{length}</span>')
    meta = '<span aria-hidden="true"> · </span>'.join(nets)
    if b.city:
        meta += f'<span aria-hidden="true"> · </span><span>{val(esc(b.city), [HBO, AEW_EVENTS], "city")}</span>'
    badges = []
    if b.kind == "ppv":
        badges.append(badge_cited("PPV", "text-bg-primary", [AEW_PPV], "event type"))
    if b.unlisted_by:
        badges.append(badge_cited(f"No longer listed by {b.unlisted_by.replace(' program guide', '')}", "badge-unlisted", [TNT], "listing status"))
    badge_html = f'<span class="cite-badges">{"".join(badges)}</span>' if badges else ""
    title = f'<a href="{b.href}">{esc(b.event)}</a>'
    return (
        f'<li><article class="{cls}" aria-label="{esc(b.event)}"><span class="calendar-agenda-time">{t}</span>'
        f'<span class="calendar-agenda-body"><span class="calendar-agenda-title">{title}{cite(b.srcs[:1], "event name")}</span>'
        f'<span class="calendar-agenda-meta">{meta}</span></span>{badge_html}</article></li>'
    )


def agenda(start: date, end: date, empty_days: bool = True) -> str:
    out = []
    d = start
    while d <= end:
        grps = grouped(d)
        if grps or (d == TODAY and empty_days):
            cls = "calendar-agenda-day" + (" is-today" if d == TODAY else "")
            cur = ' aria-current="date"' if d == TODAY else ""
            sub = f"{d:%B %Y}" + (" · Today" if d == TODAY else "")
            items = "".join(agenda_item(g) for g in grps) or (
                '<li class="calendar-agenda-empty">No broadcasts listed today. Next: <a href="#d-2026-12-05">Sat Dec 5</a>.</li>'
            )
            out.append(
                f'<section class="{cls}" aria-labelledby="d-{d}-h" id="d-{d}"><h3 class="calendar-agenda-date" id="d-{d}-h">'
                f'<span class="calendar-date"{cur}>{d.day}</span><span class="calendar-agenda-dayname">{d:%A}<small>{sub}</small></span></h3>'
                f'<ul class="calendar-agenda-list">{items}</ul></section>'
            )
        d += timedelta(days=1)
    return f'<div class="calendar-agenda">{"".join(out)}</div>'


def page_agenda():
    ag = agenda(TODAY, date(2026, 12, 20))
    gap = (
        '<p class="text-body-secondary small border-top border-bottom py-2 my-3 text-center">'
        "No broadcaster has listed anything for Dec 21 – Feb 6 yet. Program guides look about three weeks ahead.</p>"
    )
    later = agenda(date(2027, 2, 7), date(2027, 2, 7), empty_days=False)
    body = cal_shell("agenda", "Dec 3, 2026 onward", "events-agenda.html?date=2026-11-12", "events-agenda.html?date=2026-12-24",
                     ag + gap + later, "Broadcast calendar, agenda from December 3")
    body += ad("rect")
    body += coverage_note()
    body += note(
        "<strong>Agenda</strong> (suggested default on phones). Every field carries its quote-mark citation; the title is the link "
        "to the event page (rb-design says a cited row must be an <code>&lt;article&gt;</code>, not a link, so the link moves onto the title; see N2). "
        "Shown states: grouped services at one time (TBS · HBO Max), conflict on Dec 12 (TNT 8:00 vs AEW preview 7:00), "
        "<em>Time TBA</em> PPV, <em>No longer listed by TNT</em> on Dec 19, empty today, and an honest gap before February."
    )
    return page("events-agenda.html", "Broadcast calendar — agenda", body, active="events")


# ---------------------------------------------------------------- home


def page_home():
    tonight = agenda(TODAY, date(2026, 12, 9))
    body = f"""
<section class="bg-navy fx-scanlines px-3 px-lg-5 py-5" data-bs-theme="dark">
  <div class="container-xl">
    <p class="stat small text-uppercase ls-wide text-body-secondary mb-2">Thursday, December 3, 2026 · Times in ET</p>
    <h1 class="display-4 text-gold-ramp rule-hard d-inline-block mb-3">What's on</h1>
    <p class="lead text-cream mb-4" style="max-width: 40rem">Every first-run AEW broadcast a broadcaster has listed, on TV and streaming.</p>
    <div class="d-flex flex-wrap gap-2">
      <a class="btn btn-primary" href="events-week.html">Open the calendar</a>
      <a class="btn btn-outline-light" href="subscribe.html">Add to your calendar app</a>
    </div>
  </div>
</section>
<div class="container-xl py-4">
  <div class="row g-4">
    <div class="col-lg-8">
      <h2 class="h3 mb-3">Next seven days</h2>
      {tonight}
      <p class="mt-3"><a href="events-agenda.html">Full agenda</a> · <a href="events-month.html">Month</a></p>
    </div>
    <div class="col-lg-4">
      <div class="card frame-bracket mb-4">
        <div class="card-header text-marquee fs-5">Next PPV</div>
        <div class="card-body">
          <p class="h4 mb-1"><a href="event-ppv.html">AEW Worlds End</a>{cite([HBO], "event name")}</p>
          <p class="mb-1 d-flex flex-wrap column-gap-2 align-items-baseline">{val("Saturday, Dec 19, 2026", [HBO, AEW_PPV], "date")}{tba([HBO, AEW_PPV])}</p>
          <p class="mb-0 small text-body-secondary">{val("Minneapolis, MN", [HBO, AEW_EVENTS], "city")} · HBO Max</p>
        </div>
      </div>
      <div class="card frame-bracket mb-4">
        <div class="card-header text-marquee fs-5">Explore</div>
        <div class="list-group list-group-flush">
          <a class="list-group-item list-group-item-action" href="roster.html">AEW roster</a>
          <a class="list-group-item list-group-item-action" href="titles.html">AEW titles and reigns</a>
          <a class="list-group-item list-group-item-action" href="promotion.html">AEW shows and history</a>
          <a class="list-group-item list-group-item-action" href="search.html">Search by name</a>
        </div>
      </div>
      <div class="card frame-bracket">
        <div class="card-body">
          <h2 class="h5">Get it on your phone</h2>
          <p class="small mb-2">On iPhone: tap Share, then <strong>Add to Home Screen</strong>. RopeBreak.net opens like an app.</p>
          <a class="small" href="subscribe.html">Or subscribe to a calendar feed</a>
        </div>
      </div>
    </div>
  </div>
  {ad("banner")}
  <div class="mt-2">{coverage_note()}</div>
  {note("<strong>Home.</strong> The PRD fixes only the ad rule for home (one, below the calendar) and says Tonight (F1) and the countdown (F3) are Maybes, so neither is here. "
        "The 'Next PPV' card is just the next PPV row from the calendar, no countdown. What home must contain is not specified; see notes Q1. "
        "The hero uses the page's one gold ramp and scanlines (rb-design's 'one loudest moment').")}
</div>"""
    return page("home.html", "What's on", body, active="", container=False,
                desc="Every first-run AEW broadcast on TV and streaming.")


PAGES = [page_home, page_month, page_week, page_day, page_agenda]
