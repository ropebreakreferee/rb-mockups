import { esc, longDate, clock12, toUtcIso, shortMD, MOCK_TODAY, plural, midDate } from '../lib/util.mjs';
import { events, changes, bySlug, conflictsOf } from '../../data/events.mjs';
import { promotions, sourceById, eventTypes } from '../../data/reference.mjs';
import { cite, citeValue, citeConflict, resetIds } from '../lib/cite.mjs';
import { page, adSlot, SHOP_URL, rootFor } from '../lib/layout.mjs';
import { cardBuiltChart } from '../lib/charts.mjs';
import { calPath } from '../lib/calendar.mjs';

const timeHtml = (e, t) => `<time datetime="${toUtcIso(e.date, t)}" data-t="${toUtcIso(e.date, t)}" data-fmt="zoned">${clock12(t)} ET</time>`;

function field(e, key, label, fmt = (v) => esc(v)) {
  const claims = e.claims[key] || [];
  if (!claims.length) return null;
  if (claims.length === 1) return citeValue(fmt(claims[0].value), claims[0].sources, label);
  return citeConflict(claims.map((c) => ({ html: fmt(c.value), sources: c.sources })), label);
}

const lengthText = (mins) => (mins % 60 === 0 ? `${mins / 60} hours` : `${Math.floor(mins / 60)} h ${mins % 60} min`);

function agreement(e) {
  const keys = [
    ['start', 'Start time', (v) => (v ? `${clock12(v)} ET` : 'Time TBA')],
    ['network', 'Where to watch', (v) => v],
    ['venue', 'Venue', (v) => v],
    ['delivery', 'Live or taped', (v) => v],
  ];
  const sourceIds = new Set();
  for (const [k] of keys) for (const c of e.claims[k] || []) c.sources.forEach((s) => sourceIds.add(s));
  const rows = [...sourceIds].map((sid) => {
    const s = sourceById[sid];
    const cells = keys
      .map(([k, , f]) => {
        const claims = e.claims[k] || [];
        const mine = claims.find((c) => c.sources.includes(sid));
        if (!mine) return '<td class="text-secondary">Not stated</td>';
        const differs = claims.length > 1;
        return `<td>${esc(f(mine.value))}${differs ? ' <span class="badge text-bg-warning">Differs</span>' : ''}</td>`;
      })
      .join('');
    return `<tr><th scope="row"><a href="../../sources/${esc(sid)}/">${esc(s.name)}</a></th>${cells}</tr>`;
  });
  return `<div class="table-responsive"><table class="table table-sm align-middle mb-0">
<caption class="visually-hidden">What each source says about this event</caption>
<thead><tr><th scope="col">Source</th>${keys.map(([, l]) => `<th scope="col">${l}</th>`).join('')}</tr></thead>
<tbody>${rows.join('')}</tbody></table></div>`;
}

function citationText(e) {
  const when = e.time ? `${longDate(e.date)}, ${clock12(e.claims.start.map((c) => c.value).sort()[0])} ET` : `${longDate(e.date)} (time TBA)`;
  return `${e.title}, ${when}. RopeBreak.net broadcast calendar, https://ropebreakreferee.github.io/rb-mockups/event/${e.slug}/ (mockup sample data, retrieved ${shortMD(MOCK_TODAY)}, 2026).`;
}

function jsonLd(e) {
  const t = e.time ? e.claims.start.map((c) => c.value).sort()[0] : null;
  const data = {
    '@context': 'https://schema.org',
    '@type': 'BroadcastEvent',
    name: e.title,
    startDate: t ? `${e.date}T${t}:00-05:00` : e.date,
    isLiveBroadcast: e.delivery === 'live',
    eventStatus: e.status === 'cancelled' ? 'https://schema.org/EventCancelled' : 'https://schema.org/EventScheduled',
    publishedOn: { '@type': 'BroadcastService', name: e.network },
    location: { '@type': 'Place', name: e.venue, address: `${e.city}, ${e.state}` },
  };
  return `<script type="application/ld+json">${JSON.stringify(data)}</script>`;
}

function eventPage(e) {
  const path = `event/${e.slug}/`;
  const root = rootFor(path);
  resetIds(root);
  const promo = promotions[e.promo];
  const conflicts = conflictsOf(e);
  const sourceIds = [...new Set(Object.values(e.claims).flat().flatMap((c) => c.sources))];
  const freshest = Math.min(...sourceIds.map((s) => sourceById[s].checkedHoursAgo));
  const stale = sourceIds.every((s) => sourceById[s].status === 'down' || sourceById[s].checkedHoursAgo > 24);
  const agreeing = sourceIds.length;

  const badges = [
    `<span class="badge text-bg-${promo.color}">${promo.name}</span>`,
    `<span class="badge text-bg-secondary">${eventTypes[e.type].label}</span>`,
    e.delivery === 'taped' ? '<span class="badge text-bg-secondary">Taped</span>' : e.status !== 'cancelled' ? '<span class="badge text-bg-success">Live</span>' : '',
    !e.time && e.status !== 'cancelled' ? '<span class="badge text-bg-secondary">Time TBA</span>' : '',
    e.status === 'cancelled' ? '<span class="badge text-bg-danger">Cancelled</span>' : '',
    conflicts.length ? '<span class="badge text-bg-warning">Sources disagree</span>' : '',
  ].join(' ');

  const start = e.claims.start || [];
  let when;
  if (!e.time) when = '<span class="badge text-bg-secondary">Time TBA</span> <span class="text-secondary">No source lists a start time right now.</span>';
  else if (start.length > 1) when = citeConflict(start.map((c) => ({ html: timeHtml(e, c.value), sources: c.sources })), 'start time');
  else when = citeValue(timeHtml(e, start[0].value), start[0].sources, 'start time');

  const length = e.claims.length?.length ? citeValue(esc(lengthText(e.claims.length[0].value)), e.claims.length[0].sources, 'length') : '<span class="text-secondary">No source states a length.</span>';
  const network = field(e, 'network', 'where to watch') || '<span class="text-secondary">Not listed</span>';
  const delivery = field(e, 'delivery', 'live or taped');
  const venueHtml = field(e, 'venue', 'venue');
  const loc = field(e, 'location', 'city and state');
  const small = conflicts.find((c) => c.field === 'venue');

  const facts = `<dl class="row mb-0">
    <dt class="col-sm-3">Date</dt><dd class="col-sm-9">${esc(longDate(e.date))}</dd>
    <dt class="col-sm-3">Start time</dt><dd class="col-sm-9">${when}${e.time ? ' <span class="small text-secondary">(<span data-tz-label>Eastern time (ET)</span>)</span>' : ''}</dd>
    <dt class="col-sm-3">Length</dt><dd class="col-sm-9">${length}</dd>
    <dt class="col-sm-3">Where to watch</dt><dd class="col-sm-9">${network}</dd>
    <dt class="col-sm-3">Live or taped</dt><dd class="col-sm-9">${delivery}</dd>
    <dt class="col-sm-3">Location</dt><dd class="col-sm-9">${loc}</dd>
    <dt class="col-sm-3">Venue</dt><dd class="col-sm-9">${venueHtml}${small ? '<span class="d-block small text-secondary">City and state agree. Only the venue name differs.</span>' : ''}</dd>
    ${e.ticketUrl ? `<dt class="col-sm-3">Tickets</dt><dd class="col-sm-9"><a href="${esc(e.ticketUrl)}" rel="nofollow noopener" target="_blank">Tickets from the venue's ticketing source</a></dd>` : ''}
  </dl>`;

  const live = e.card.filter((m) => !m.removed);
  const gone = e.card.filter((m) => m.removed);
  const card = e.card.length
    ? `<section class="card mb-4" aria-labelledby="card-h"><div class="card-body">
  <h2 class="h4" id="card-h">Announced card</h2>
  <p class="small text-secondary">Matches announced so far. Cards change, so this list shows what sources say today and what changed.</p>
  <ol class="list-group list-group-flush mb-3">${live
    .map((m) => `<li class="list-group-item px-0"><span class="small text-secondary d-block">${esc(m.slot)}</span>${citeValue(esc(m.text), m.sources, 'announced match')}${m.changed ? ` <span class="badge text-bg-warning">${esc(m.changed)}</span>` : ''}</li>`)
    .join('')}</ol>
  ${gone.length ? `<h3 class="h6">No longer listed</h3><ul class="small">${gone.map((m) => `<li><s>${esc(m.text)}</s> <span class="text-secondary">removed ${shortMD(m.removed)}</span></li>`).join('')}</ul>` : ''}
</div></section>
<section class="card mb-4" aria-labelledby="built-h"><div class="card-body">
  <h2 class="h4" id="built-h">How the card was built</h2>
  ${cardBuiltChart(e)}
</div></section>`
    : '';

  const hist = changes.filter((c) => c.slug === e.slug);
  const history = hist.length
    ? `<section class="card mb-4" aria-labelledby="hist-h"><div class="card-body">
  <h2 class="h4" id="hist-h">Change history</h2>
  <ol class="timeline mt-3">${hist
    .map((c) => `<li><p class="mb-1"><span class="badge text-bg-secondary">${esc(c.kind)}</span> <strong>${esc(c.text)}</strong></p>${c.detail ? `<p class="mb-1 small">${esc(c.detail)}</p>` : ''}<p class="small text-secondary mb-0"><time datetime="${c.at.replace(' ', 'T')}">${shortMD(c.at.slice(0, 10))}, ${clock12(c.at.slice(11))} ET</time>${cite(c.sources, 'this change')}</p></li>`)
    .join('')}</ol>
</div></section>`
    : `<section class="card mb-4" aria-labelledby="hist-h"><div class="card-body"><h2 class="h4" id="hist-h">Change history</h2><p class="mb-0 text-secondary">No changes since this event was added.</p></div></section>`;

  const sameDay = events.filter((o) => o.date === e.date && o.slug !== e.slug);
  const related = [e.parent ? bySlug[e.parent] : null, ...events.filter((o) => o.parent === e.slug), ...sameDay].filter(Boolean);
  const uniq = [...new Map(related.map((r) => [r.slug, r])).values()];
  const cancelledAlert =
    e.status === 'cancelled'
      ? `<div class="alert alert-danger" role="status"><strong>Cancelled.</strong> Sources mark this event cancelled. It stays on the calendar so nobody goes looking for it.</div>`
      : '';
  const staleAlert = stale
    ? `<div class="alert alert-warning" role="status"><strong>Not confirmed recently.</strong> Every source for this event is overdue. Check ${esc(sourceById[sourceIds[0]].name)} before relying on it.</div>`
    : '';
  const tbaAlert = !e.time && e.status !== 'cancelled'
    ? `<div class="alert alert-info" role="status"><strong>Time TBA.</strong> The date is listed but no source gives a start time yet. The calendar shows it in the Time TBA row, and calendar feeds list it as an all-day entry.</div>`
    : '';
  const conflictAlert = conflicts.length
    ? `<div class="alert alert-warning" role="status"><strong>Sources disagree</strong> on the ${conflicts.map((c) => ({ start: 'start time', network: 'network', venue: 'venue' })[c.field] || c.field).join(' and ')}. We show every value with its sources and do not pick one. <a href="${root}conflicts/">See all open conflicts</a>.</div>`
    : '';

  const body = `
<nav aria-label="Breadcrumb" class="mb-3">
  <ol class="breadcrumb mb-0">
    <li class="breadcrumb-item"><a href="${root}events/" data-carry>Calendar</a></li>
    <li class="breadcrumb-item"><a href="${root}${calPath('day', e.date)}" data-carry>${esc(midDate(e.date))}</a></li>
    <li class="breadcrumb-item active" aria-current="page">${esc(e.title)}</li>
  </ol>
</nav>
<article>
<header class="mb-4">
  <p class="mb-2 d-flex flex-wrap gap-1">${badges}</p>
  <h1 class="display-5 text-marquee${e.status === 'cancelled' ? ' text-decoration-line-through' : ''}">${esc(e.title)}${cite(e.claims.title[0].sources, 'title')}</h1>
  <p class="lead mb-0">${esc(longDate(e.date))}</p>
</header>
${cancelledAlert}${tbaAlert}${conflictAlert}${staleAlert}
<div class="row g-4">
  <div class="col-lg-8">
    <section class="card mb-4" aria-labelledby="facts-h"><div class="card-body">
      <h2 class="h4" id="facts-h">When and where</h2>
      ${facts}
    </div></section>
    ${card}
    ${history}
    <section class="card mb-4" aria-labelledby="agree-h"><div class="card-body">
      <h2 class="h4" id="agree-h">What each source says</h2>
      <p class="small text-secondary">${plural(agreeing, 'source')} back facts on this page. Where values differ, the table marks them.</p>
      ${agreement(e)}
    </div></section>
  </div>
  <div class="col-lg-4">
    <section class="card mb-4" aria-labelledby="fresh-h"><div class="card-body">
      <h2 class="h5" id="fresh-h">How fresh is this?</h2>
      <p class="mb-1">Last confirmed <strong>${freshest} ${freshest === 1 ? 'hour' : 'hours'} ago</strong>.</p>
      <p class="small text-secondary mb-0">Sources are checked on a schedule. <a href="${root}sources/">See how we check</a>.</p>
    </div></section>
    <section class="card mb-4" aria-labelledby="cite-h"><div class="card-body">
      <h2 class="h5" id="cite-h">Cite this page</h2>
      <label class="form-label small" for="cite-text">Citation text</label>
      <textarea class="form-control form-control-sm mb-2" id="cite-text" rows="5" readonly>${esc(citationText(e))}</textarea>
      <button type="button" class="btn btn-outline-primary btn-sm" data-copy-citation="cite-text" hidden>Copy citation</button>
    </div></section>
    <section class="card mb-4" aria-labelledby="follow-h"><div class="card-body">
      <h2 class="h5" id="follow-h">Add to your calendar</h2>
      <p class="small text-secondary">Subscribe to a feed and every change reaches your calendar app on its own.</p>
      <a class="btn btn-primary btn-sm" href="${root}subscribe/">Subscribe to a feed</a>
    </div></section>
    ${uniq.length ? `<section class="card mb-4" aria-labelledby="rel-h"><div class="card-body"><h2 class="h5" id="rel-h">Also on ${esc(midDate(e.date))}</h2><ul class="list-unstyled mb-0">${uniq.map((r) => `<li class="py-1"><a href="${root}event/${r.slug}/">${esc(r.title)}</a> <span class="small text-secondary">${r.time ? clock12(r.claims.start.map((c) => c.value).sort()[0]) + ' ET' : 'Time TBA'}</span></li>`).join('')}</ul></div></section>` : ''}
    <section class="card mb-4" aria-labelledby="shop-h"><div class="card-body">
      <h2 class="h5" id="shop-h">From the shop</h2>
      <p class="small text-secondary">Referee shirts, event posters and more.</p>
      <a class="btn btn-outline-secondary btn-sm" href="${SHOP_URL}" rel="noopener">Visit the shop</a>
    </div></section>
    ${adSlot('Advertisement beside the event')}
  </div>
</div>
</article>`;

  return {
    path,
    html: page({
      path,
      title: `${e.title}, ${shortMD(e.date)}`,
      description: `${e.title} on ${longDate(e.date)}${e.network ? ` on ${e.network}` : ''}, with sources for every fact.`,
      nav: 'events',
      body,
      headExtra: jsonLd(e),
      scripts: ['state.js'],
    }),
  };
}

export async function pages() {
  return events.map(eventPage);
}
