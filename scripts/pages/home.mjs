import { esc, MOCK_TODAY, longDate, clock12, midDate, shortMD, mondayOf } from '../lib/util.mjs';
import { events, changes, conflictsOf } from '../../data/events.mjs';
import { promotions, sources } from '../../data/reference.mjs';
import { page, adSlot, SHOP_URL } from '../lib/layout.mjs';
import { cite, citeConflict, resetIds } from '../lib/cite.mjs';
import { weekGridChart, conflictMatrix } from '../lib/charts.mjs';
import { calPath } from '../lib/calendar.mjs';

export async function pages() {
  resetIds('./');
  const today = events.filter((e) => e.date === MOCK_TODAY);
  const nextThirty = events.filter((e) => e.date >= MOCK_TODAY && e.date <= '2027-01-01').length;
  const { open } = conflictMatrix();
  const recent = changes.slice(0, 5);
  const we = events.find((e) => e.slug === 'aew-worlds-end-2026');
  const vals = we.claims.start.map((c) => ({ html: `<time>${clock12(c.value)} ET</time>`, sources: c.sources }));

  const todayList = today
    .map((e) => {
      const t = e.time ? clock12(e.claims.start[0].value) + ' ET' : 'Time TBA';
      return `<li class="list-group-item d-flex justify-content-between align-items-center gap-2"><span><span class="badge text-bg-${promotions[e.promo].color} me-2">${promotions[e.promo].name}</span><a href="event/${e.slug}/">${esc(e.title)}</a></span><span class="text-secondary small text-nowrap">${t}</span></li>`;
    })
    .join('');

  const body = `
<section class="py-3 py-lg-4 mb-4">
  <div class="row align-items-center g-4">
    <div class="col-lg-7">
      <p class="text-secondary text-uppercase small fw-semibold mb-1">Broadcast calendar</p>
      <h1 class="display-3 text-marquee">When wrestling is on. And how we know.</h1>
      <p class="lead text-body-secondary mw-prose">Every show, special event and pre-show, with the sources behind each fact. When sources disagree, we show both and never pick a winner.</p>
      <p class="d-flex flex-wrap gap-2 mb-0">
        <a class="btn btn-primary btn-lg" href="events/">Open the calendar</a>
        <a class="btn btn-outline-primary btn-lg" href="subscribe/">Subscribe to a feed</a>
      </p>
    </div>
    <div class="col-lg-5">
      <div class="card"><div class="card-body">
        <h2 class="h5">On today, ${esc(shortMD(MOCK_TODAY))}</h2>
        <ul class="list-group list-group-flush mb-3">${todayList || '<li class="list-group-item">Nothing listed today.</li>'}</ul>
        <a href="${calPath('day', MOCK_TODAY)}">Today in the day view</a>
      </div></div>
    </div>
  </div>
</section>

<section class="mb-5" aria-labelledby="stats-h">
  <h2 class="visually-hidden" id="stats-h">At a glance</h2>
  <div class="row g-3 text-center">
    <div class="col-6 col-md-3"><div class="card h-100"><div class="card-body stat"><p class="stat-value text-primary-emphasis mb-1">${nextThirty}</p><p class="mb-0 small text-secondary">broadcasts in the next 30 days</p></div></div></div>
    <div class="col-6 col-md-3"><div class="card h-100"><div class="card-body stat"><p class="stat-value mb-1">${Object.keys(promotions).length}</p><p class="mb-0 small text-secondary">promotions on the calendar</p></div></div></div>
    <div class="col-6 col-md-3"><div class="card h-100"><div class="card-body stat"><p class="stat-value mb-1">${sources.length}</p><p class="mb-0 small text-secondary">approved sources</p></div></div></div>
    <div class="col-6 col-md-3"><div class="card h-100"><div class="card-body stat"><p class="stat-value mb-1">${open.length}</p><p class="mb-0 small text-secondary"><a href="conflicts/">open conflicts</a> between sources</p></div></div></div>
  </div>
</section>

<section class="mb-5" aria-labelledby="week-h">
  <div class="d-flex flex-wrap justify-content-between align-items-end gap-2 mb-3">
    <h2 class="h3 mb-0" id="week-h">This week at a glance</h2>
    <a href="${calPath('week', mondayOf(MOCK_TODAY))}">Open this week</a>
  </div>
  <div class="card"><div class="card-body">${weekGridChart(mondayOf(MOCK_TODAY), './')}</div></div>
</section>

<section class="mb-5" aria-labelledby="disagree-h">
  <div class="row g-4 align-items-center">
    <div class="col-lg-6">
      <h2 class="h3" id="disagree-h">When sources disagree, you see both</h2>
      <p>Take AEW Worlds End. The official page and a streaming listing say 8:00 PM. A broadcaster guide says 7:00 PM. We show each value with its own sources, so you can decide how much to trust it.</p>
      <p class="mb-0"><a href="event/aew-worlds-end-2026/">See the event page</a> or <a href="conflicts/">browse every open conflict</a>.</p>
    </div>
    <div class="col-lg-6">
      <div class="card"><div class="card-body">
        <p class="small text-secondary mb-1">Start time, AEW Worlds End, ${esc(shortMD(we.date))}</p>
        <p class="h4 mb-0">${citeConflict(vals, 'start time')}</p>
      </div></div>
    </div>
  </div>
</section>

<section class="mb-5" aria-labelledby="changes-h">
  <div class="d-flex flex-wrap justify-content-between align-items-end gap-2 mb-3">
    <h2 class="h3 mb-0" id="changes-h">Latest changes</h2>
    <a href="changes/">Everything that changed</a>
  </div>
  <ul class="list-group">${recent
    .map((c) => {
      const ev = events.find((e) => e.slug === c.slug);
      return `<li class="list-group-item"><span class="badge text-bg-secondary me-2">${esc(c.kind)}</span><a href="event/${c.slug}/">${esc(ev.title)}</a>: ${esc(c.text)}<span class="d-block small text-secondary">${esc(shortMD(c.at.slice(0, 10)))}, ${clock12(c.at.slice(11))} ET${cite(c.sources, 'this change')}</span></li>`;
    })
    .join('')}</ul>
</section>

<section class="mb-5" aria-labelledby="more-h">
  <h2 class="visually-hidden" id="more-h">More from RopeBreak.net</h2>
  <div class="row g-3">
    <div class="col-md-4"><div class="card h-100"><div class="card-body"><h3 class="h5">Sources and coverage</h3><p class="small">See who we read, how often, and what is not covered yet.</p><a href="sources/">Our sources</a> &middot; <a href="coverage/">Coverage</a></div></div></div>
    <div class="col-md-4"><div class="card h-100"><div class="card-body"><h3 class="h5">Membership</h3><p class="small">$4 a month removes ads. Invite links give a free membership with a verified badge.</p><a href="membership/">How membership works</a></div></div></div>
    <div class="col-md-4"><div class="card h-100"><div class="card-body"><h3 class="h5">The shop</h3><p class="small">Referee shirts, posters and more at shop.ropebreak.net.</p><a href="${SHOP_URL}" rel="noopener">Visit the shop</a></div></div></div>
  </div>
</section>
`;
  return [
    {
      path: '',
      html: page({
        path: '',
        title: 'When wrestling is on',
        description: 'Broadcast calendar for pro wrestling. Every fact shows its sources.',
        nav: 'home',
        body,
      }),
    },
  ];
}
