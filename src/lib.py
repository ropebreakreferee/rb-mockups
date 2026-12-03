"""Helpers and the page layout for the RopeBreak.net mockups.

Every page is plain, server-renderable HTML using rb-design (rb-bootstrap) classes,
plus the proposed components in site/assets/proposed.css. No JavaScript.
"""

from __future__ import annotations

import html
import itertools
import re
from dataclasses import dataclass

esc = html.escape

# --------------------------------------------------------------------------
# Sources (sample observations; mockups only)
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class Src:
    name: str
    url: str
    observed: str = "Dec 3, 2026"


TBS = Src("TBS program guide", "https://www.tbs.com/tv-schedule")
TNT = Src("TNT program guide", "https://www.tntdrama.com/tv-schedule")
HBO = Src("HBO Max — AEW", "https://www.hbomax.com/aew")
AEW_EVENTS = Src("allelitewrestling.com — events", "https://www.allelitewrestling.com/events")
AEW_EVENT = Src("allelitewrestling.com — event page", "https://www.allelitewrestling.com/events/31")
AEW_PREVIEW = Src("allelitewrestling.com — preview", "https://www.allelitewrestling.com/news/")
AEW_RESULTS = Src("allelitewrestling.com — results", "https://www.allelitewrestling.com/news/")
AEW_ROSTER = Src("allelitewrestling.com — roster", "https://www.allelitewrestling.com/roster")
AEW_TITLES = Src("allelitewrestling.com — championship history", "https://www.allelitewrestling.com/aew-championship-histories")
AEW_PPV = Src("allelitewrestling.com — AEW on PPV", "https://www.allelitewrestling.com/aew-on-ppv")
CAGE = Src("Cagematch", "http://www.cagematch.net/")
PFDB = Src("ProFightDB", "http://www.profightdb.com/")
COMMONS = Src("Wikimedia Commons", "https://commons.wikimedia.org/")
AEW_NEWS = Src("allelitewrestling.com — news", "https://www.allelitewrestling.com/news")
AEW_PRESS = Src("allelitewrestling.com — press releases", "https://www.allelitewrestling.com/press-releases")
PWI = Src("PWInsider", "https://www.pwinsider.com/")
FIGHTFUL = Src("Fightful Wrestling", "https://www.fightful.com/wrestling/")
WINC = Src("Wrestling Inc.", "https://www.wrestlinginc.com/")
RSN = Src("Ringside News", "https://www.ringsidenews.com/")
BOTCH = Src("Botchamania", "#!")
AEW_YT = Src("AEW on YouTube", "#!")
ROH_SITE = Src("ringofhonor.com", "https://www.ringofhonor.com/")
WWE_SITE = Src("wwe.com", "https://www.wwe.com/")
NETFLIX = Src("Netflix", "https://www.netflix.com/")
USA = Src("USA Network", "https://www.usanetwork.com/")
PEACOCK = Src("Peacock", "https://www.peacocktv.com/")

_ids = itertools.count(1)


def uid(prefix: str = "c") -> str:
    return f"{prefix}{next(_ids)}"


def reset_ids() -> None:
    global _ids
    _ids = itertools.count(1)


# --------------------------------------------------------------------------
# Citations (rb-design .cite, unchanged markup)
# --------------------------------------------------------------------------


def cite(srcs: list[Src] | tuple[Src, ...], field: str = "") -> str:
    """One rb-design citation marker. No archived-copy link: archives are never public."""
    i = uid()
    n = len(srcs)
    label = f"{n} source" + ("" if n == 1 else "s")
    aria = f"Sources for {field}: {label}" if field else label
    count = "" if n == 1 else str(n)
    items = "".join(
        f'<span class="cite-item" role="listitem"><a class="cite-source" href="{esc(s.url)}" '
        f'rel="nofollow noopener" target="_blank">{esc(s.name)}</a>'
        f'<span class="cite-meta"><span>Observed {esc(s.observed)}</span></span></span>'
        for s in srcs
    )
    return (
        f'<span class="cite"><button type="button" class="cite-marker" popovertarget="{i}" '
        f'aria-label="{esc(aria)}"><span class="cite-count" aria-hidden="true">{count}</span></button>'
        f'<span class="cite-popover" popover id="{i}" role="dialog" aria-labelledby="{i}-t">'
        f'<span class="cite-header"><span class="cite-title" id="{i}-t">{label}</span>'
        f'<button type="button" class="btn-close" popovertarget="{i}" popovertargetaction="hide" '
        f'aria-label="Close"></button></span><span class="cite-list" role="list">{items}</span>'
        f'<span class="cite-footer"><a href="sources.html">How sources work</a></span></span></span>'
    )


def glue(text: str, marker: str) -> str:
    """Keep a value's last word on the same line as its citation marker (N16).

    Plain text: the last word and the marker share a no-wrap span. Text ending in a
    link: the link reserves room for the marker at its end and the marker pulls back
    into it (`.cite-glue` / `.cite-pull`), because Chrome breaks before the marker even
    inside a no-wrap span when the link itself may wrap.
    """
    if text.endswith("</a>"):
        i = text.rfind("<a ")
        text = text[:i] + '<a class="cite-glue" ' + text[i + 3:] if 'class="' not in text[i:text.index(">", i)] else text
        return f'{text}<span class="cite-pull">{marker}</span>'
    if "<" in text:
        plain = re.sub(r"<[^>]+>", "", text)
        return f'<span class="text-nowrap">{text}{marker}</span>' if len(plain) <= 24 else text + marker
    if " " not in text:
        return f'<span class="text-nowrap">{text}{marker}</span>'
    head, last = text.rsplit(" ", 1)
    return f'{head} <span class="text-nowrap">{last}{marker}</span>'


def val(text: str, srcs, field: str = "") -> str:
    """A cited value: text then its marker. `text` is raw HTML."""
    return f'<span class="cite-value">{glue(text, cite(srcs, field))}</span>'


def conflict(field: str, values: list[tuple[str, list[Src]]]) -> str:
    """rb-design .cite-conflict: every value visible, each with its sources."""
    parts = []
    for k, (text, srcs) in enumerate(values):
        if k:
            parts.append('<span class="cite-conflict-sep" aria-hidden="true">/</span>')
        parts.append(f'<span class="cite-conflict-value"><span>{glue(text, cite(srcs, field))}</span></span>')
    return (
        '<span class="cite-conflict"><span class="badge text-bg-warning">Conflict</span>'
        f'<span class="visually-hidden">Sources disagree on the {esc(field)}:</span>{"".join(parts)}</span>'
    )


def give(agreed: str, agreed_srcs, field: str, finer: str, values: list[tuple[str, list[Src]]]) -> str:
    """PROPOSED (N1): agreed part shown, small marker reveals the finer disagreement."""
    i = uid("g")
    prev = "".join(f'<span class="d-block">{t} — {esc(", ".join(s.name for s in ss))}</span>' for t, ss in values)
    rows = "".join(
        f'<span class="d-block mb-1" role="listitem"><strong>{t}</strong>{cite(ss, finer)}</span>' for t, ss in values
    )
    return (
        f'<span class="cite-value">{glue(agreed, cite(agreed_srcs, field))}</span>'
        f'<span class="cite cite-give"><button type="button" class="cite-give-marker" popovertarget="{i}" '
        f'aria-label="Sources differ on the {esc(finer)}: show values"></button>'
        f'<span class="cite-give-preview" aria-hidden="true"><span class="d-block fw-bold">Sources differ on the {esc(finer)}</span>{prev}</span>'
        f'<span class="cite-popover" popover id="{i}" role="dialog" aria-labelledby="{i}-t">'
        f'<span class="cite-header"><span class="cite-title" id="{i}-t">Sources differ on the {esc(finer)}</span>'
        f'<button type="button" class="btn-close" popovertarget="{i}" popovertargetaction="hide" aria-label="Close"></button></span>'
        f'<span class="d-block px-3 py-2 small">All sources agree on <strong>{agreed}</strong>. On the {esc(finer)} they say:</span>'
        f'<span class="d-block px-3 pb-2 small" role="list">{rows}</span></span></span>'
    )


def calc(text: str, title: str, inputs_html: str) -> str:
    """PROPOSED (N7): a calculated value that shows its cited inputs."""
    i = uid("k")
    # phrasing content only: block tags inside a <p> would break the parse
    def block(m):
        cls = re.search(r"""class=(['"]?)([^'" >]+)\1""", m.group(2) or "")
        return f'<span class="d-block{" " + cls.group(2) if cls else ""}">'

    inputs_html = re.sub(r"<(p|ul)\b([^>]*)>", block, inputs_html)
    inputs_html = re.sub(r"<li\b[^>]*>", '<span class="d-block">· ', inputs_html)
    inputs_html = re.sub(r"</(p|ul|li)>", "</span>", inputs_html)
    return (
        f'<span class="cite calc-value">{text}<button type="button" class="calc-marker" popovertarget="{i}" '
        f'aria-label="How {esc(title)} is calculated"></button>'
        f'<span class="cite-popover calc-popover" popover id="{i}" role="dialog" aria-labelledby="{i}-t">'
        f'<span class="cite-header"><span class="cite-title" id="{i}-t">Calculated: {esc(title)}</span>'
        f'<button type="button" class="btn-close" popovertarget="{i}" popovertargetaction="hide" aria-label="Close"></button></span>'
        f'<span class="calc-body d-block">{inputs_html}</span></span></span>'
    )


def badge_cited(label: str, cls: str, srcs, field: str) -> str:
    return f'<span><span class="badge {cls}">{label}</span>{cite(srcs, field)}</span>'


def tba(srcs=None) -> str:
    """Time TBA is on the allowed list of calculated values, so it shows its cited inputs (N7)."""
    srcs = srcs or [HBO]
    inputs = (
        f'<span class="d-block mb-1">A broadcaster lists the date{cite(srcs, "date")}.</span>'
        '<span class="d-block">No source states a start time yet.</span>'
    )
    return calc('<span class="badge badge-tba">Time TBA</span>', "Time TBA", inputs)


def ad(kind: str = "banner", note: str = "") -> str:
    cls = "ad-slot ad-slot-rect" if kind == "rect" else "ad-slot"
    size = "300×250 phone · 728×90 desktop" if kind == "rect" else "320×100 phone · 728×90 desktop"
    n = f'<span class="small">{esc(note)}</span>' if note else ""
    return (
        f'<aside class="ad-wrap" aria-label="Advertisement"><div class="{cls}">'
        f'<span class="ad-slot-label">Advertisement</span><span class="ad-slot-size">{size}</span>{n}</div></aside>'
    )


def img(label: str, caption: str = "", ratio: str = "4 / 5") -> str:
    """PROPOSED (N5): licensed image slot with attribution beside it."""
    cap = caption or (
        'Photo: <a href="#!">[author]</a>, '
        '<a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a>, '
        'via <a href="#!">Wikimedia Commons</a>. Resized by RopeBreak.net.'
    )
    if "cite-marker" not in cap:
        cap = glue(cap, cite([COMMONS], "image licence and author"))
    return (
        f'<figure class="figure-licensed" style="--img-ratio: {ratio}">'
        f'<div class="img-slot" role="img" aria-label="{esc(label)}"><span>CC image</span></div>'
        f"<figcaption>{cap}</figcaption></figure>"
    )


def no_img(initials: str, ratio: str = "4 / 5") -> str:
    return (
        f'<div class="img-none" style="--img-ratio: {ratio}"><span><span class="initials" aria-hidden="true">'
        f'{esc(initials)}</span>No licensed image</span></div>'
    )


def note(text: str) -> str:
    """Mockup annotation (yellow). Not product UI."""
    return f'<div class="mk-note" role="note">{text}</div>'


def coverage_note() -> str:
    return (
        '<p class="coverage-note mb-0"><span><strong>Covers AEW only</strong> during the public beta. '
        "ROH, WWE, TNA and NWA come later.</span>"
        '<a href="coverage.html">What we cover and from which sources</a></p>'
    )


# --------------------------------------------------------------------------
# Layout
# --------------------------------------------------------------------------

NAV = [
    ("events", "Calendar", "events-week.html"),
    ("roster", "Roster", "roster.html"),
    ("titles", "Titles", "titles.html"),
    ("subscribe", "Subscribe", "subscribe.html"),
]

SEARCH_ICON = (
    '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" '
    'stroke-width="2" aria-hidden="true"><circle cx="7" cy="7" r="5"/><path d="m11 11 3.5 3.5"/></svg>'
)


def navbar(active: str, q: str = "", member: bool = False) -> str:
    items = "".join(
        f'<li class="nav-item"><a class="nav-link{" active" if key == active else ""}" '
        f'{"aria-current=\"page\" " if key == active else ""}href="{href}">{label}</a></li>'
        for key, label, href in NAV
    )
    account = (
        '<a class="nav-link" href="account.html">Account</a>'
        if member
        else '<a class="nav-link" href="signin.html">Sign in</a>'
    )
    return f"""
<nav class="navbar navbar-expand-lg bg-navy site-nav sticky-top" data-bs-theme="dark" aria-label="Main">
  <div class="container-xl">
    <a class="navbar-brand" href="index.html"><img src="assets/img/ropebreak-banner-compact.svg" alt="RopeBreak.net" height="32"></a>
    <input type="checkbox" class="navbar-toggler-check" id="nav-main">
    <label class="navbar-toggler" for="nav-main"><span class="navbar-toggler-icon"></span><span class="visually-hidden">Menu</span></label>
    <div class="navbar-collapse">
      <ul class="navbar-nav me-auto">{items}</ul>
      <form class="site-search my-2 my-lg-0 me-lg-3" role="search" action="search.html" method="get">
        <label class="visually-hidden" for="q-nav">Search wrestlers, teams, titles, shows</label>
        <input class="form-control" type="search" id="q-nav" name="q" value="{esc(q)}" placeholder="Wrestler, title or show" autocomplete="off">
        <button class="btn btn-primary" type="submit" aria-label="Search">{SEARCH_ICON}</button>
      </form>
      <ul class="navbar-nav"><li class="nav-item">{account}</li></ul>
    </div>
  </div>
</nav>"""


def footer(tip: bool = True) -> str:
    tipjar = (
        '<p class="mt-3 mb-0"><a class="tip-jar" href="#!" rel="noopener">Tip jar</a></p>'
        '<p class="small text-body-secondary mt-1 mb-0">Chip in once. No account, nothing changes on the site.</p>'
        if tip else ""
    )
    return f"""
<footer class="site-footer bg-navy text-cream mt-5 pt-5 pb-6" data-bs-theme="dark">
  <div class="container-xl">
    <div class="row g-4">
      <div class="col-md-4">
        <img src="assets/img/ropebreak-banner-compact.svg" alt="RopeBreak.net" height="28" class="mb-3">
        <p class="small text-body-secondary mb-2">An unofficial fan site. Facts come from the sources we cite; we never act as a source ourselves.</p>
        <p class="small text-body-secondary mb-0">Promotion names and show titles are used only to identify them.</p>
      </div>
      <div class="col-6 col-md-2">
        <h2 class="h6 text-uppercase ls-wide">Browse</h2>
        <ul class="list-unstyled small">
          <li><a href="events-week.html">Calendar</a></li>
          <li><a href="roster.html">Roster</a></li>
          <li><a href="titles.html">Titles</a></li>
          <li><a href="promotion.html">AEW</a></li>
        </ul>
      </div>
      <div class="col-6 col-md-2">
        <h2 class="h6 text-uppercase ls-wide">Data</h2>
        <ul class="list-unstyled small">
          <li><a href="coverage.html">Coverage</a></li>
          <li><a href="sources.html">How sources work</a></li>
          <li><a href="subscribe.html">Calendar feeds</a></li>
        </ul>
      </div>
      <div class="col-6 col-md-2">
        <h2 class="h6 text-uppercase ls-wide">Support</h2>
        <ul class="list-unstyled small">
          <li><a href="https://shop.ropebreak.net/">Shop</a></li>
          <li><a href="join.html">Membership</a></li>
        </ul>
        {tipjar}
      </div>
      <div class="col-6 col-md-2">
        <h2 class="h6 text-uppercase ls-wide">Site</h2>
        <ul class="list-unstyled small">
          <li><a href="#!">Privacy policy</a></li>
          <li><a href="#!">Terms</a></li>
          <li><a href="#!">Ad disclosures</a></li>
        </ul>
      </div>
    </div>
  </div>
</footer>"""


def _span_end(doc: str, start: int) -> int:
    """Index just past the </span> that closes the <span> opening at `start`."""
    depth, i = 0, start
    while True:
        o, c = doc.find("<span", i), doc.find("</span>", i)
        if o != -1 and o < c:
            depth, i = depth + 1, o + 5
        else:
            depth, i = depth - 1, c + 7
            if depth == 0:
                return i


def glue_markers(doc: str) -> str:
    """Site-wide N16 rule: a citation marker never starts a line on its own.

    After a link the link reserves room and the marker pulls back into it; after a
    word the word and the marker share a no-wrap span.
    """
    out, i = [], 0
    tag = '<span class="cite">'
    while True:
        j = doc.find(tag, i)
        if j == -1:
            out.append(doc[i:])
            return "".join(out)
        end = _span_end(doc, j)
        before = doc[i:j]
        if before.endswith("</a>"):
            k = before.rfind("<a ")
            head = before[k:before.index(">", k)]
            if 'class="' in head:
                before = before[:k] + head.replace('class="', 'class="cite-glue ', 1) + before[before.index(">", k):]
            else:
                before = before[:k] + '<a class="cite-glue" ' + before[k + 3:]
            out.append(before + '<span class="cite-pull">' + doc[j:end] + "</span>")
        else:
            m = re.search(r"([^\s<>]+)$", before)
            if m and not before.endswith('nowrap">' + m.group(1)):
                out.append(before[:m.start()] + '<span class="text-nowrap">' + m.group(1) + doc[j:end] + "</span>")
            else:
                out.append(before + doc[j:end])
        i = end


def page(
    filename: str,
    title: str,
    body: str,
    active: str = "",
    q: str = "",
    member: bool = False,
    ads: bool = True,
    tip: bool = True,
    anchor_ad: bool = False,
    container: bool = True,
    desc: str = "",
) -> tuple[str, str]:
    inner = f'<div class="container-xl py-4">{body}</div>' if container else body
    anchor = (
        '<div class="ad-anchor" aria-label="Advertisement"><div class="ad-slot"><span class="ad-slot-label">Advertisement</span>'
        '<span class="ad-slot-size">320×50 anchor (experiment)</span></div></div>'
        if anchor_ad
        else ""
    )
    body_cls = ' class="has-ad-anchor"' if anchor_ad else ""
    doc = f"""<!DOCTYPE html>
<html lang="en" data-bs-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)} · RopeBreak.net</title>
<meta name="description" content="{esc(desc or title)}">
<meta name="theme-color" content="#0a1b3d">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="manifest" href="assets/img/site.webmanifest">
<link rel="stylesheet" href="assets/rb-design/rb-bootstrap.css">
<link rel="stylesheet" href="assets/proposed.css">
<link rel="stylesheet" href="assets/mockup.css">
</head>
<body{body_cls}>
<a class="visually-hidden-focusable" href="#main">Skip to content</a>
<div class="mk-banner">MOCKUP · sample data for layout only, not cited facts · <a href="index.html">all screens</a></div>
{navbar(active, q, member)}
<main id="main">
{inner}
</main>
{footer(tip)}
{anchor}
</body>
</html>
"""
    doc = glue_markers(doc)
    doc = doc.replace(
        "</table></div>",
        '</table><p class="table-scroll-hint">Scroll the table sideways for more columns.</p></div>',
    )
    return filename, doc


# --------------------------------------------------------------------------
# Later features (M3b+): freshness, copy citation
# --------------------------------------------------------------------------


def fresh(text: str = "Checked 2 hours ago", stale: bool = False, iso: str = "2026-12-03T15:10Z") -> str:
    """PROPOSED (N18, F27): when the sources behind this page were last fetched."""
    cls = "fresh is-stale" if stale else "fresh"
    return f'<span class="{cls}"><span>{esc(text.split(" ", 1)[0])} <time datetime="{iso}">{esc(text.split(" ", 1)[1])}</time></span></span>'


def copy_cite(fact: str, srcs, url: str = "https://ropebreak.net/events/aew-worlds-end-2026", label: str = "Cite") -> str:
    """PROPOSED (N19, F29): a formatted citation to select (no JS) or copy (with JS)."""
    i = uid("cc")
    names = "; ".join(f"{s.name} (observed {s.observed})" for s in srcs)
    text = f"{fact} Sources: {names}. Via RopeBreak.net, {url}, retrieved Dec 3, 2026."
    return (
        f'<span class="cite copy-cite"><button type="button" class="copy-cite-btn" popovertarget="{i}">{esc(label)}</button>'
        f'<span class="cite-popover" popover id="{i}" role="dialog" aria-labelledby="{i}-t">'
        f'<span class="cite-header"><span class="cite-title" id="{i}-t">Cite this fact</span>'
        f'<button type="button" class="btn-close" popovertarget="{i}" popovertargetaction="hide" aria-label="Close"></button></span>'
        f'<span class="d-block px-3 pt-2 pb-1 small text-body-secondary">Select the text to copy it. With JavaScript, a Copy button appears here.</span>'
        f'<span class="copy-cite-text">{esc(text)}</span></span></span>'
    )
