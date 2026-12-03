"""Build the static mockups into ../site.  Usage:  python3 src/build.py"""

from __future__ import annotations

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import calendar_pages  # noqa: E402
import event_pages  # noqa: E402
import other_pages  # noqa: E402
import record_pages  # noqa: E402
from lib import esc, page, reset_ids  # noqa: E402

SITE = pathlib.Path(__file__).resolve().parent.parent / "site"

# (file, title, requirement, milestone, what it shows)
INDEX = [
    ("Calendar and events (the tip)", [
        ("home.html", "Home", "R1, R8", "M3", "Next seven days, next PPV, explore links, install hint"),
        ("events-month.html", "Calendar · month", "R1", "M3", "December 2026; TBA, disputed, no-longer-listed chips"),
        ("events-week.html", "Calendar · week", "R1", "M3", "Per-service lanes, Time TBA row, now line"),
        ("events-day.html", "Calendar · day", "R1", "M3", "Dec 16: Dynamite + two Collision airings"),
        ("events-agenda.html", "Calendar · agenda", "R1", "M3", "Cited rows, conflict, empty today, honest gap"),
        ("events-agenda-anchor.html", "Agenda + anchor ad (experiment)", "R8, Ad policy", "M3", "Phone anchor bar fixed to the bottom"),
        ("event-past.html", "Event · past weekly show", "R2", "M3", "Broadcasts per service, length conflict, venue give, results, replay"),
        ("event.html", "Event · upcoming, start-time conflict", "R2", "M3", "Full conflict up top, affiliate label"),
        ("event-ppv.html", "Event · PPV, Time TBA", "R2", "M3", "Loud PPV header, HBO Max by date"),
        ("subscribe.html", "Calendar feeds", "R3", "M3", "AEW + combined feeds, ICS entry text"),
    ]),
    ("Search", [
        ("search.html", "Search · alias match", "R13", "M3", "'Dean Ambrose' finds Jon Moxley"),
        ("search-typo.html", "Search · misspelling", "R13", "M3", "'Jon Moxly' finds Jon Moxley"),
        ("search-empty.html", "Search · no match", "R13", "M3", "Says nothing matched; suggests nothing"),
    ]),
    ("Records (the AEW database)", [
        ("wrestler.html", "Wrestler (person)", "R9, F12, R6", "D1", "Licensed photo, give on birthplace, billed labels, reigns, matches"),
        ("character.html", "Character", "F12", "D1", "Dated 'portrays' claims"),
        ("team.html", "Team / faction", "R9", "D1", "Dated membership, no-image tile"),
        ("roster.html", "Roster", "R6, R9", "D1", "Photo grid with no-image tiles"),
        ("titles.html", "Titles", "R9", "D3", "Every AEW title, current champion"),
        ("title.html", "Title", "R9", "D3", "Every reign; gap, disputed reign, calculated days"),
        ("match.html", "Match", "R9", "D2", "Result, give on duration, none vs not stated"),
        ("promotion.html", "Promotion", "R13", "M3", "Shows, feeds, history counts"),
    ]),
    ("Integrity and site", [
        ("coverage.html", "Coverage", "R9, F28", "D1", "Listed / on site / unresolved per source"),
        ("sources.html", "How sources work", "R6", "M3", "Key to quote mark, Conflict, ≈, TBA, f(x)"),
        ("components.html", "Proposed components", "—", "—", "Everything new for rb-design, incl. dark mode"),
        ("404.html", "Not found", "—", "M0", "Error page, no ads"),
        ("offline.html", "Offline", "R7", "M3", "PWA offline fallback"),
    ]),
    ("Membership (M9: after the beta)", [
        ("join.html", "Join", "F40", "M9", "$4/month, ad-free only"),
        ("signin.html", "Sign in", "TR8", "M9", "Raises the password-reset question"),
        ("account.html", "Account", "F40, F41", "M9", "Invited member with Verified badge; lapsed state"),
        ("invite.html", "Invite sign-up", "F41", "M9", "Private one-time link"),
        ("paywall.html", "Paywalled region", "Ad policy", "M9", "Explains why"),
    ]),
]


def index_page():
    groups = []
    for g, items in INDEX:
        rows = "".join(
            f'<tr><td><a href="{f}">{esc(t)}</a></td><td class="small" data-label="Req.">{r}</td><td class="small stat" data-label="Milestone">{m}</td><td class="small">{esc(d)}</td></tr>'
            for f, t, r, m, d in items
        )
        groups.append(
            f'<h2 class="h4 mt-4">{esc(g)}</h2><div class="table-responsive"><table class="table table-sm align-middle mk-index">'
            f'<thead><tr><th scope="col">Screen</th><th scope="col">Req.</th><th scope="col">Milestone</th><th scope="col">Shows</th></tr></thead>'
            f"<tbody>{rows}</tbody></table></div>"
        )
    body = f"""
<h1 class="display-6 text-marquee mb-2">RopeBreak.net MVP mockups</h1>
<p class="lead" style="max-width: 48rem">Every screen the public beta (M3) needs, the AEW record pages it stands on (D1–D3), and the M9 membership screens the PRD calls MVP.
Built with rb-design (rb-bootstrap, commit <code>baa2e59</code>) and no JavaScript. Yellow notes are annotations, not product UI.</p>
<p class="small">Today in the mockups is Thursday, December 3, 2026. Names other than Jon Moxley's are invented; all data is sample data.
Open questions and new rb-design requirements are in <code>RB-DESIGN-NOTES.md</code> in the repo.</p>
{''.join(groups)}
"""
    return page("index.html", "MVP mockups", body, ads=False)


def anchor_variant():
    _, html = calendar_pages.page_agenda()
    html = html.replace("<body>", '<body class="has-ad-anchor">', 1)
    html = html.replace("<!--ANCHOR-->", "")
    html = html.replace(
        "</body>",
        '<div class="ad-anchor" aria-label="Advertisement"><div class="ad-slot"><span class="ad-slot-label">Advertisement</span>'
        '<span class="ad-slot-size">320×50 anchor (experiment)</span></div></div>\n</body>',
        1,
    )
    return "events-agenda-anchor.html", html


def main():
    builders = (
        calendar_pages.PAGES + event_pages.PAGES + record_pages.PAGES + other_pages.PAGES + [index_page, anchor_variant]
    )
    for b in builders:
        reset_ids()
        name, html = b()
        (SITE / name).write_text(html, encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    main()
