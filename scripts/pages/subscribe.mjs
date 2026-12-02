import { esc, MOCK_TODAY, clock12, addDays } from '../lib/util.mjs';
import { events, conflictsOf } from '../../data/events.mjs';
import { promotions } from '../../data/reference.mjs';
import { page, pageHeader } from '../lib/layout.mjs';

const FEED_BASE = 'https://feeds.ropebreak.net/';

function icsEscape(s) {
  return String(s).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\n/g, '\\n');
}
const fold = (line) => (line.length <= 74 ? line : line.match(/.{1,73}/g).join('\r\n '));

function ics(list, name) {
  const lines = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//RopeBreak.net mockup//Broadcast calendar//EN', 'CALSCALE:GREGORIAN', `X-WR-CALNAME:${icsEscape(name)}`, 'X-WR-CALDESC:Mockup sample data. Not real schedules.'];
  for (const e of list) {
    const link = `https://ropebreakreferee.github.io/rb-mockups/event/${e.slug}/`;
    const conflict = e.claims.start.length > 1;
    const earliest = e.time ? e.claims.start.map((c) => c.value).sort()[0] : null;
    lines.push('BEGIN:VEVENT', `UID:${e.slug}@ropebreak.net`, 'DTSTAMP:20261202T200000Z');
    if (earliest) {
      const [h, m] = earliest.split(':');
      const d = new Date(Date.UTC(...e.date.split('-').map((v, i) => (i === 1 ? +v - 1 : +v)), +h + 5, +m));
      lines.push(`DTSTART:${d.toISOString().replace(/[-:]/g, '').replace('.000', '')}`);
      if (e.dur && e.claims.length?.length) {
        const end = new Date(d.getTime() + e.dur * 60000);
        lines.push(`DTEND:${end.toISOString().replace(/[-:]/g, '').replace('.000', '')}`);
      }
    } else {
      lines.push(`DTSTART;VALUE=DATE:${e.date.replace(/-/g, '')}`);
    }
    const flags = [conflict ? 'disputed time' : '', e.status === 'cancelled' ? 'cancelled' : ''].filter(Boolean);
    lines.push(`SUMMARY:${icsEscape(`${e.title}${flags.length ? ` (${flags.join(', ')})` : ''}`)}`);
    let desc = `${promotions[e.promo].name}. ${link}`;
    if (conflict) desc = `Sources disagree on the start time. ${e.claims.start.map((c) => `${clock12(c.value)} ET (${c.sources.length} ${c.sources.length === 1 ? 'source' : 'sources'})`).join(' or ')}. The entry uses the earliest time. ${link}`;
    if (!earliest && e.status !== 'cancelled') desc = `Time TBA. ${desc}`;
    lines.push(`DESCRIPTION:${icsEscape(desc)}`, `URL:${link}`, `STATUS:${e.status === 'cancelled' ? 'CANCELLED' : 'CONFIRMED'}`, 'END:VEVENT');
  }
  lines.push('END:VCALENDAR');
  return lines.map(fold).join('\r\n') + '\r\n';
}

export async function pages() {
  const out = [];
  out.push({ path: 'feeds/all.ics', html: ics(events, 'RopeBreak.net: all promotions (mockup)') });
  for (const p of Object.values(promotions)) {
    out.push({ path: `feeds/${p.id}.ics`, html: ics(events.filter((e) => e.promo === p.id), `RopeBreak.net: ${p.name} (mockup)`) });
  }

  const rows = [
    { id: 'all', name: 'All promotions', note: 'Every broadcast on the calendar' },
    ...Object.values(promotions).map((p) => ({ id: p.id, name: p.name, note: p.status === 'Live' ? 'Live now' : 'Rolling in' })),
  ];
  const feedCards = rows
    .map(
      (r) => `<div class="list-group-item">
    <div class="d-flex flex-wrap justify-content-between align-items-start gap-2">
      <div><h3 class="h6 mb-0">${esc(r.name)}</h3><p class="small text-secondary mb-1">${esc(r.note)}</p></div>
      <div class="d-flex flex-wrap gap-2">
        <a class="btn btn-primary btn-sm" href="webcal://feeds.ropebreak.net/${r.id}.ics">Subscribe</a>
        <a class="btn btn-outline-secondary btn-sm" href="../feeds/${r.id}.ics" download>Download sample .ics</a>
      </div>
    </div>
    <label class="visually-hidden" for="feed-${r.id}">Feed address for ${esc(r.name)}</label>
    <input class="form-control form-control-sm feed-url" id="feed-${r.id}" readonly value="${FEED_BASE}${r.id}.ics">
  </div>`,
    )
    .join('');

  const we = events.find((e) => e.slug === 'aew-worlds-end-2026');
  const sample = ics([we, events.find((e) => e.slug === 'roh-final-battle-2026')], 'Sample').split('\r\n').slice(0, 40).join('\n');

  const body = `
${pageHeader({ eyebrow: 'Subscriptions', title: 'Put the calendar in your calendar', lead: 'One feed per promotion and one for everything. Add it once and changes reach your calendar app by themselves.' })}
<div class="row g-4">
  <div class="col-lg-7">
    <section aria-labelledby="feeds-h" class="mb-4">
      <h2 class="h4" id="feeds-h">Pick a feed</h2>
      <div class="list-group">${feedCards}</div>
      <p class="small text-secondary mt-2">Mockup addresses. The downloadable files are real, built from the same sample data as the rest of this site.</p>
    </section>
    <section aria-labelledby="how-h" class="mb-4">
      <h2 class="h4" id="how-h">Add a feed to your app</h2>
      <div class="accordion" id="how">
        <details class="accordion-item"><summary class="accordion-button">Apple Calendar</summary><div class="accordion-body">Choose Subscribe, or open the link on your Mac or iPhone. Confirm the address and pick how often it refreshes.</div></details>
        <details class="accordion-item"><summary class="accordion-button">Google Calendar</summary><div class="accordion-body">Open Other calendars, choose From URL, paste the feed address and select Add calendar. Google refreshes feeds on its own schedule.</div></details>
        <details class="accordion-item"><summary class="accordion-button">Outlook and CalDAV clients</summary><div class="accordion-body">Add a calendar from the internet, paste the address and save. Any client that reads iCalendar feeds works.</div></details>
      </div>
    </section>
  </div>
  <div class="col-lg-5">
    <section class="card mb-4" aria-labelledby="rules-h"><div class="card-body">
      <h2 class="h5" id="rules-h">What a feed entry holds</h2>
      <ul class="small mb-0">
        <li>Name, promotion, time and a link to the event page. Watch details stay on the site.</li>
        <li><strong>Time TBA:</strong> a date with no cited time is an all-day entry. It becomes a timed entry with the same ID when a time is cited.</li>
        <li><strong>Disputed times:</strong> one entry at the earliest stated time, marked disputed. The description lists every stated time and how many sources back it.</li>
        <li><strong>Length:</strong> only when a source states one. Otherwise the entry has a start and no end.</li>
        <li><strong>Changes and cancellations</strong> update the same entry. A cancelled event stays, marked cancelled.</li>
      </ul>
    </div></section>
    <section class="card mb-4" aria-labelledby="sample-h"><div class="card-body">
      <h2 class="h5" id="sample-h">What the feed looks like</h2>
      <p class="small text-secondary">Two entries from the sample feed: a disputed time, then a Time TBA all-day entry.</p>
      <pre class="small mb-0 overflow-auto"><code>${esc(sample)}</code></pre>
    </div></section>
  </div>
</div>`;
  out.push({ path: 'subscribe/', html: page({ path: 'subscribe/', title: 'Subscribe', description: 'ICS calendar feeds per promotion and combined.', nav: 'subscribe', body }) });
  return out;
}
