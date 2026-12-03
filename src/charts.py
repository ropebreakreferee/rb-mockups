"""PROPOSED (N17): the chart module. Server-rendered, no JavaScript.

TR6: charts are rendered on the server as SVG inside the page, every mark links to the
claims behind it, conflicting values are drawn as conflicts (a range, hatched), never
silently picked, and the same SVG renders to a PNG share card.

Two kinds here:
- timelines and columns: inline SVG in a sideways-scrolling box on phones;
- rankings: HTML bars, so labels stay readable at 320px (Q24 asks whether that is allowed).
Every chart carries a closed "Data and sources" table: the citations live there, not on the marks.
"""

from __future__ import annotations

from lib import esc, uid

W = 960  # viewBox width


def _x(v: float, x0: float, x1: float, left: int, width: int = W, right: int = 12) -> float:
    return left + (v - x0) / (x1 - x0) * (width - left - right)


def _defs(pid: str) -> str:
    return (
        f'<defs><pattern id="{pid}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        f'<rect width="6" height="6" class="mk-hatch-bg"/><line x1="0" y1="0" x2="0" y2="6" class="mk-hatch-line"/></pattern></defs>'
    )


def timeline(
    lanes: list[dict],
    x0: float,
    x1: float,
    ticks: list[tuple[float, str]],
    title: str,
    desc: str,
    label_w: int = 170,
    lane_h: int = 30,
    now: float | None = None,
) -> str:
    """Lanes of dated segments. seg = dict(a, b|None, kind, label, href, row=0, rows=1, text='')."""
    pid = uid("hatch")
    tid = uid("t")
    top = 26
    h = top + lane_h * len(lanes) + 8
    out = [
        f'<svg viewBox="0 0 {W} {h}" role="img" aria-labelledby="{tid} {tid}d" class="chart-svg">'
        f'<title id="{tid}">{esc(title)}</title><desc id="{tid}d">{esc(desc)}</desc>{_defs(pid)}'
    ]
    for k, (v, lab) in enumerate(ticks):
        x = _x(v, x0, x1, label_w)
        anchor = "end" if x > W - 40 else "middle"
        out.append(f'<line class="chart-grid" x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{h - 6}"/>'
                   f'<text class="chart-tick" x="{x:.1f}" y="{top - 10}" text-anchor="{anchor}">{esc(lab)}</text>')
    for i, lane in enumerate(lanes):
        y = top + i * lane_h
        if i % 2 == 0:
            out.append(f'<rect class="chart-band" x="0" y="{y}" width="{W}" height="{lane_h}"/>')
        name = esc(lane["label"])
        lx = 8
        if lane.get("href"):
            out.append(f'<a href="{lane["href"]}"><text class="chart-lane" x="{lx}" y="{y + lane_h / 2 + 5}">{name}</text></a>')
        else:
            out.append(f'<text class="chart-lane" x="{lx}" y="{y + lane_h / 2 + 5}">{name}</text>')
        for s in lane.get("segs", []):
            rows = s.get("rows", 1)
            sub = (lane_h - 8) / rows
            sy = y + 4 + s.get("row", 0) * sub
            a = _x(s["a"], x0, x1, label_w)
            b = _x(s["b"] if s.get("b") is not None else x1, x0, x1, label_w)
            wdt = max(b - a, 4)
            kind = s.get("kind", "a")
            fill = f' fill="url(#{pid})"' if kind == "conflict" else ""
            cls = f"mk mk-{kind}" + (" is-ongoing" if s.get("b") is None else "")
            text = ""
            if s.get("text") and wdt > 9.5 * len(s["text"]) + 6 and sub >= 16:
                text = f'<text class="mk-text" x="{a + 5:.1f}" y="{sy + sub / 2 + 4:.1f}">{esc(s["text"])}</text>'
            shape = f'<rect class="{cls}"{fill} x="{a:.1f}" y="{sy:.1f}" width="{wdt:.1f}" height="{sub - 2:.1f}" rx="2"><title>{esc(s["label"])}</title></rect>{text}'
            out.append(f'<a href="{s["href"]}">{shape}</a>' if s.get("href") else shape)
        for p in lane.get("points", []):
            cx = _x(p["a"], x0, x1, label_w)
            out.append(
                f'<a href="{p["href"]}"><circle class="mk mk-{p.get("kind", "a")}" cx="{cx:.1f}" cy="{y + lane_h / 2:.1f}" r="7">'
                f'<title>{esc(p["label"])}</title></circle></a>'
            )
    if now is not None:
        x = _x(now, x0, x1, label_w)
        out.append(f'<line class="chart-now" x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" y2="{h - 6}"/>'
                   f'<text class="chart-tick chart-now-label" x="{x - 4:.1f}" y="{h - 10}" text-anchor="end">Today</text>')
    out.append("</svg>")
    return "".join(out)


def columns(
    cols: list[tuple[str, list[dict]]],
    ymax: float,
    title: str,
    desc: str,
    every: int = 1,
    height: int = 240,
    yticks: list[float] | None = None,
) -> str:
    """Stacked columns. part = dict(v, kind, href, label)."""
    tid = uid("t")
    pid = uid("hatch")
    left, bottom, top = 44, 28, 12
    plot_h = height - top - bottom
    n = len(cols)
    step = (W - left - 8) / n
    bw = step * 0.68
    out = [f'<svg viewBox="0 0 {W} {height}" role="img" aria-labelledby="{tid} {tid}d" class="chart-svg">'
           f'<title id="{tid}">{esc(title)}</title><desc id="{tid}d">{esc(desc)}</desc>{_defs(pid)}']
    for t in yticks or [ymax / 2, ymax]:
        y = top + plot_h - t / ymax * plot_h
        out.append(f'<line class="chart-grid" x1="{left}" y1="{y:.1f}" x2="{W - 8}" y2="{y:.1f}"/>'
                   f'<text class="chart-tick" x="{left - 6}" y="{y + 4:.1f}" text-anchor="end">{t:g}</text>')
    out.append(f'<line class="chart-axis" x1="{left}" y1="{top + plot_h}" x2="{W - 8}" y2="{top + plot_h}"/>')
    for i, (lab, parts) in enumerate(cols):
        x = left + i * step + (step - bw) / 2
        base = top + plot_h
        for p in parts:
            hgt = p["v"] / ymax * plot_h
            if hgt <= 0:
                continue
            base -= hgt
            fill = f' fill="url(#{pid})"' if p.get("kind") == "conflict" else ""
            out.append(f'<a href="{p["href"]}"><rect class="mk mk-{p.get("kind", "a")}"{fill} x="{x:.1f}" y="{base:.1f}" width="{bw:.1f}" height="{hgt:.1f}">'
                       f'<title>{esc(p["label"])}</title></rect></a>')
        if i % every == 0:
            out.append(f'<text class="chart-tick" x="{x + bw / 2:.1f}" y="{height - 8}" text-anchor="middle">{esc(lab)}</text>')
    out.append("</svg>")
    return "".join(out)


def bars(rows: list[tuple[str, float, str, str, str]], vmax: float, label: str, ranked: bool = True) -> str:
    """Ranked HTML bars. row = (label_html, value, value_html, href, kind)."""
    lis = "".join(
        f'<li class="chart-bars-row"><span class="chart-bars-label">{lab}</span>'
        f'<a class="chart-bars-bar mk-{kind}" href="{href}" style="--v: {v / vmax * 100:.1f}%">'
        f'<span class="visually-hidden">{esc(label)}: {v:g}</span></a>'
        f'<span class="chart-bars-value">{vh}</span></li>'
        for lab, v, vh, href, kind in rows
    )
    tag, cls = ("ol", "chart-bars") if ranked else ("ul", "chart-bars is-plain")
    return f'<{tag} class="{cls}" aria-label="{esc(label)}">{lis}</{tag}>'


def legend(items: list[tuple[str, str]]) -> str:
    return '<ul class="chart-legend">' + "".join(
        f'<li><span class="chart-key mk-{k}" aria-hidden="true"></span>{t}</li>' for k, t in items
    ) + "</ul>"


def chart(title: str, body: str, data_table: str, *, legend_html: str = "", caption: str = "",
          scroll: bool = True, share: bool = True, level: str = "h3") -> str:
    """A chart figure: title, the chart, legend, a note, and its data with sources."""
    hid = uid("ch")
    wrap = f'<div class="chart-scroll" tabindex="0" role="group" aria-labelledby="{hid}">{body}</div>' if scroll else body
    sh = ('<a class="chart-share" href="share.html">Share this chart</a>' if share else "")
    cap = f'<p class="chart-caption">{caption}</p>' if caption else ""
    return (
        f'<figure class="chart"><figcaption class="chart-head"><{level} class="chart-title" id="{hid}">{esc(title)}</{level}>{sh}</figcaption>'
        f'{wrap}{legend_html}{cap}'
        f'<details class="chart-data"><summary>Data and sources</summary>{data_table}</details></figure>'
    )


def data_table(head: list[str], rows: list[list[str]]) -> str:
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return (f'<div class="table-responsive"><table class="table table-sm cite-quiet align-middle table-nowrap mb-0">'
            f"<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>")


def lines(xlabels: list[str], series: list[dict], ymax: float, title: str, desc: str,
          yticks: list[float], height: int = 260) -> str:
    """Line chart over evenly spaced periods. series = dict(label, kind, values, href).
    Each point is a link; each line is labeled at its end, so no legend lookup is needed."""
    tid = uid("t")
    left, right, top, bottom = 44, 150, 14, 30
    plot_h = height - top - bottom
    n = len(xlabels)
    step = (W - left - right) / (n - 1)

    def xy(i, v):
        return left + i * step, top + plot_h - v / ymax * plot_h

    out = [f'<svg viewBox="0 0 {W} {height}" role="img" aria-labelledby="{tid} {tid}d" class="chart-svg">'
           f'<title id="{tid}">{esc(title)}</title><desc id="{tid}d">{esc(desc)}</desc>']
    for t in yticks:
        _, y = xy(0, t)
        out.append(f'<line class="chart-grid" x1="{left}" y1="{y:.1f}" x2="{W - right}" y2="{y:.1f}"/>'
                   f'<text class="chart-tick" x="{left - 6}" y="{y + 4:.1f}" text-anchor="end">{t:g}</text>')
    out.append(f'<line class="chart-axis" x1="{left}" y1="{top + plot_h}" x2="{W - right}" y2="{top + plot_h}"/>')
    for i, lab in enumerate(xlabels):
        x, _ = xy(i, 0)
        out.append(f'<text class="chart-tick" x="{x:.1f}" y="{height - 8}" text-anchor="middle">{esc(lab)}</text>')
    for s in series:
        pts = [xy(i, v) for i, v in enumerate(s["values"])]
        out.append(f'<polyline class="mk-line mk-line-{s["kind"]}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}"/>')
        for (x, y), v, lab in zip(pts, s["values"], xlabels):
            out.append(f'<a href="{s["href"]}"><circle class="mk mk-{s["kind"]}" cx="{x:.1f}" cy="{y:.1f}" r="5">'
                       f'<title>{esc(s["label"])}, week of {esc(lab)}: {v:g}</title></circle></a>')
        x, y = pts[-1]
        out.append(f'<text class="chart-lane" x="{x + 12:.1f}" y="{y + 5:.1f}">{esc(s["label"])} {s["values"][-1]:g}</text>')
    out.append("</svg>")
    return "".join(out)
