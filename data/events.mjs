// Mockup sample data. Nothing here is a real schedule, claim or source observation.
import { RANGE_START, RANGE_END, eachDay, dow, addMinutes, slugify } from '../scripts/lib/util.mjs';

const WEEKLY = [
  { key: 'dynamite', title: 'AEW Dynamite', promo: 'aew', dow: 2, time: '20:00', dur: 120, network: 'TBS', guide: 'tbs-guide' },
  { key: 'collision', title: 'AEW Collision', promo: 'aew', dow: 5, time: '20:00', dur: 120, network: 'TNT', guide: 'tnt-guide' },
  { key: 'raw', title: 'WWE Monday Night Raw', promo: 'wwe', dow: 0, time: '20:00', dur: 180, network: 'Netflix', guide: 'netflix' },
  { key: 'smackdown', title: 'WWE Friday Night SmackDown', promo: 'wwe', dow: 4, time: '20:00', dur: 120, network: 'USA Network', guide: 'usa-guide' },
  { key: 'roh', title: 'ROH on HonorClub', promo: 'roh', dow: 3, time: '19:00', dur: null, network: 'HonorClub', guide: null },
  { key: 'impact', title: 'TNA iMPACT!', promo: 'tna', dow: 3, time: '20:00', dur: 120, network: 'AMC', guide: 'amc-guide' },
  { key: 'powerrr', title: 'NWA Powerrr', promo: 'nwa', dow: 1, time: '19:00', dur: null, network: 'YouTube', guide: null },
];

const PROMO_SITE = { aew: 'aew-site', wwe: 'wwe-site', roh: 'roh-site', tna: 'tna-site', nwa: 'nwa-site' };
const TICKETED = new Set(['aew', 'wwe', 'roh', 'tna']);

const PLACES = [
  ['Columbus', 'OH'], ['Pittsburgh', 'PA'], ['Atlanta', 'GA'], ['Charlotte', 'NC'], ['Nashville', 'TN'],
  ['Louisville', 'KY'], ['Cleveland', 'OH'], ['Indianapolis', 'IN'], ['Milwaukee', 'WI'], ['Baltimore', 'MD'],
  ['Raleigh', 'NC'], ['Albany', 'NY'], ['Detroit', 'MI'], ['St. Louis', 'MO'],
];

const NAMES = [
  ['Ace Calloway', 'Dex Marlowe'], ['Juno Park', 'Vera Lindqvist'], ['The Harbor Twins', 'Gravel & Smoke'],
  ['Mika Torres', 'Rhett Alderman'], ['Odalys Reyes', 'Brandt Kessler'], ['Priya Nandakumar', 'Cole Whitfield'],
];

function claim(value, sources) {
  return { value, sources };
}

function buildClaims(e) {
  const site = PROMO_SITE[e.promo];
  const startSources = [site, e.guide].filter(Boolean);
  const netSources = [site, e.guide].filter(Boolean);
  const venueSources = [site, TICKETED.has(e.promo) ? 'ticketmaster' : null].filter(Boolean);
  return {
    title: [claim(e.title, [site])],
    start: [claim(e.time, startSources)],
    network: [claim(e.network, netSources)],
    venue: e.venue ? [claim(e.venue, venueSources)] : [],
    location: e.city ? [claim(`${e.city}, ${e.state}`, venueSources)] : [],
    delivery: [claim(e.delivery === 'taped' ? 'Taped' : 'Live', [site])],
    length: e.dur ? [claim(e.dur, [e.guide || site])] : [],
    ...e.claims,
  };
}

const events = [];
let place = 0;
let weekIndex = 0;

for (const date of eachDay(RANGE_START, RANGE_END)) {
  if (dow(date) === 0) weekIndex += 1;
  for (const w of WEEKLY) {
    if (dow(date) !== w.dow) continue;
    place = (weekIndex * 2 + (w.promo === 'aew' ? 0 : w.promo === 'wwe' ? 3 : w.promo === 'tna' ? 5 : w.promo === 'roh' ? 7 : 9)) % PLACES.length;
    const [city, state] = PLACES[place];
    events.push({
      slug: `${w.key}-${date}`,
      key: w.key,
      title: w.title,
      promo: w.promo,
      type: 'weekly',
      delivery: 'live',
      date,
      time: w.time,
      dur: w.dur,
      network: w.network,
      guide: w.guide,
      venue: `${city} Arena`,
      city,
      state,
      status: 'scheduled',
      claims: {},
      card: [],
    });
  }
}

const bySlug = Object.fromEntries(events.map((e) => [e.slug, e]));
const patch = (slug, extra) => Object.assign(bySlug[slug], extra);

function special(spec) {
  const e = {
    type: 'special',
    delivery: 'live',
    status: 'scheduled',
    claims: {},
    card: [],
    dur: null,
    ...spec,
  };
  e.slug = e.slug || `${slugify(e.title)}-${e.date.slice(0, 4)}`;
  events.push(e);
  bySlug[e.slug] = e;
  return e;
}

function match(slot, [a, b], sources, addedOn, extra = {}) {
  return { slot, text: `${a} vs. ${b}`, sources, addedOn, ...extra };
}

// ---- Specials ------------------------------------------------------------

special({
  title: 'AEW Full Gear',
  promo: 'aew',
  date: '2026-11-21',
  time: '19:00',
  dur: 240,
  network: 'HBO Max',
  guide: 'hbomax',
  venue: 'Atlanta Arena',
  city: 'Atlanta',
  state: 'GA',
});

special({
  title: 'WWE Survivor Series',
  promo: 'wwe',
  date: '2026-11-28',
  time: '19:00',
  dur: 240,
  network: 'Netflix',
  guide: 'netflix',
  venue: 'Pittsburgh Arena',
  city: 'Pittsburgh',
  state: 'PA',
});

const worldsEnd = special({
  title: 'AEW Worlds End',
  slug: 'aew-worlds-end-2026',
  promo: 'aew',
  date: '2026-12-27',
  time: '20:00',
  dur: 240,
  network: 'HBO Max',
  guide: 'hbomax',
  venue: 'Nashville Arena',
  city: 'Nashville',
  state: 'TN',
  ticketUrl: 'https://www.ticketmaster.com',
  claims: {
    start: [claim('20:00', ['aew-site', 'hbomax']), claim('19:00', ['tnt-guide'])],
  },
  card: [
    match('Main event', NAMES[0], ['aew-site'], '2026-11-30'),
    match('Championship', NAMES[1], ['aew-site', 'hbomax'], '2026-11-24'),
    match('Tag team', NAMES[2], ['aew-site'], '2026-12-01'),
    match('Match', NAMES[3], ['aew-site'], '2026-12-02', { changed: 'Opponent changed Dec 2' }),
    match('Match', NAMES[4], ['aew-site'], '2026-11-24', { removed: '2026-12-01' }),
  ],
});
worldsEnd.card[4].text = `${NAMES[4][0]} vs. ${NAMES[4][1]}`;

special({
  title: 'AEW Worlds End: Zero Hour',
  slug: 'aew-worlds-end-zero-hour-2026',
  promo: 'aew',
  type: 'preshow',
  date: '2026-12-27',
  time: '19:00',
  dur: 60,
  network: 'YouTube',
  guide: null,
  venue: 'Nashville Arena',
  city: 'Nashville',
  state: 'TN',
  parent: 'aew-worlds-end-2026',
  card: [match('Match', NAMES[5], ['aew-site'], '2026-12-01')],
});

special({
  title: 'WWE Saturday Night\u2019s Main Event',
  slug: 'wwe-saturday-nights-main-event-2026-12',
  promo: 'wwe',
  date: '2026-12-12',
  time: '20:00',
  dur: 120,
  network: 'Peacock',
  guide: null,
  venue: 'Louisville Arena',
  city: 'Louisville',
  state: 'KY',
  card: [match('Main event', NAMES[2], ['wwe-site'], '2026-12-02'), match('Match', NAMES[1], ['wwe-site'], '2026-12-02')],
});

special({
  title: 'TNA Final Resolution',
  promo: 'tna',
  date: '2026-12-13',
  time: '20:00',
  dur: 180,
  network: 'AMC',
  guide: 'amc-guide',
  venue: 'Cleveland Arena',
  city: 'Cleveland',
  state: 'OH',
  ticketUrl: 'https://www.ticketmaster.com',
  card: [match('Main event', NAMES[3], ['tna-site'], '2026-11-27'), match('Match', NAMES[0], ['tna-site'], '2026-11-29')],
});

special({
  title: 'ROH Final Battle',
  promo: 'roh',
  date: '2026-12-18',
  time: null,
  dur: null,
  network: 'HonorClub',
  guide: null,
  venue: 'Baltimore Arena',
  city: 'Baltimore',
  state: 'MD',
  card: [match('Main event', NAMES[4], ['roh-site'], '2026-11-20')],
});

special({
  title: 'NWA Hard Times',
  promo: 'nwa',
  date: '2026-12-05',
  time: '19:00',
  dur: null,
  network: 'YouTube',
  guide: null,
  venue: 'Raleigh Arena',
  city: 'Raleigh',
  state: 'NC',
  status: 'cancelled',
});

special({
  title: 'NWA Holiday Hangover',
  promo: 'nwa',
  date: '2026-12-19',
  time: '18:00',
  network: 'YouTube',
  guide: null,
  venue: 'Albany Arena',
  city: 'Albany',
  state: 'NY',
});
special({
  title: 'ROH Christmas Chaos',
  promo: 'roh',
  date: '2026-12-19',
  time: '19:00',
  network: 'HonorClub',
  guide: null,
  venue: 'Detroit Arena',
  city: 'Detroit',
  state: 'MI',
});
special({
  title: 'TNA Xmas Throwdown',
  promo: 'tna',
  date: '2026-12-19',
  time: '21:00',
  dur: 120,
  network: 'AMC',
  guide: 'amc-guide',
  venue: 'St. Louis Arena',
  city: 'St. Louis',
  state: 'MO',
});

// ---- Patches to weekly shows --------------------------------------------

patch('dynamite-2026-12-02', {
  card: [
    match('Main event', NAMES[0], ['aew-site'], '2026-12-01'),
    match('Match', NAMES[3], ['aew-site', 'tbs-guide'], '2026-11-30'),
    match('Tag team', NAMES[2], ['aew-site'], '2026-12-02'),
  ],
});

patch('dynamite-2026-12-09', {
  venue: 'Columbus Arena',
  city: 'Columbus',
  state: 'OH',
  ticketUrl: 'https://www.ticketmaster.com',
  claims: {
    venue: [claim('Columbus Arena', ['aew-site', 'ticketmaster']), claim('Columbus Coliseum', ['tbs-guide'])],
  },
});

patch('impact-2026-12-17', {
  claims: {
    network: [claim('AMC', ['tna-site']), claim('AMC+', ['amc-guide'])],
  },
});

patch('dynamite-2026-12-23', { title: 'AEW Dynamite: Holiday Bash', delivery: 'taped' });
patch('dynamite-2026-12-30', { title: 'AEW Dynamite: New Year\u2019s Eve Eve', delivery: 'taped' });
patch('collision-2026-12-19', { delivery: 'taped' });

for (const slug of ['raw-2026-12-28']) patch(slug, { status: 'cancelled' });

patch('smackdown-2026-12-25', { time: null, claims: {} });

// ---- Derived fields ------------------------------------------------------

for (const e of events) {
  e.claims = buildClaims(e);
  e.endTime = e.time && e.dur ? addMinutes(e.time, e.dur) : null;
  e.titleKey = e.title;
}

events.sort((a, b) => (a.date + (a.time || '00:00')).localeCompare(b.date + (b.time || '00:00')) || a.title.localeCompare(b.title));

export { events, bySlug };

export function conflictsOf(e) {
  const out = [];
  for (const [field, claims] of Object.entries(e.claims)) {
    if (claims.length > 1) out.push({ field, claims, severity: field === 'start' || field === 'network' ? 'full' : 'small' });
  }
  return out;
}

export function hasStartConflict(e) {
  return e.claims.start.length > 1;
}

export function earliestStart(e) {
  if (!e.time) return null;
  return e.claims.start.map((c) => c.value).sort()[0];
}

export const changes = [
  { at: '2026-12-02 09:40', slug: 'aew-worlds-end-2026', kind: 'Card', text: 'Match added to the announced card', detail: 'Opponent changed: Mika Torres vs. Rhett Alderman', sources: ['aew-site'] },
  { at: '2026-12-02 09:40', slug: 'wwe-saturday-nights-main-event-2026-12', kind: 'Card', text: 'Two matches announced', detail: 'Card was empty before', sources: ['wwe-site'] },
  { at: '2026-12-02 06:15', slug: 'dynamite-2026-12-02', kind: 'Card', text: 'Tag team match added', detail: '', sources: ['aew-site'] },
  { at: '2026-12-01 21:10', slug: 'aew-worlds-end-2026', kind: 'Conflict opened', text: 'Sources disagree on the start time', detail: '8:00 PM (2 sources) against 7:00 PM (1 source)', sources: ['aew-site', 'hbomax', 'tnt-guide'] },
  { at: '2026-12-01 15:30', slug: 'aew-worlds-end-2026', kind: 'Card', text: 'Match removed from the announced card', detail: 'Odalys Reyes vs. Brandt Kessler no longer listed', sources: ['aew-site'] },
  { at: '2026-12-01 12:05', slug: 'nwa-hard-times-2026', kind: 'Cancelled', text: 'Marked cancelled', detail: 'The official page now says the event is cancelled. It stays on the calendar, struck through.', sources: ['nwa-site'] },
  { at: '2026-11-30 18:45', slug: 'impact-2026-12-17', kind: 'Conflict opened', text: 'Sources disagree on the network', detail: 'AMC (1 source) against AMC+ (1 source)', sources: ['tna-site', 'amc-guide'] },
  { at: '2026-11-30 11:20', slug: 'dynamite-2026-12-09', kind: 'Conflict opened', text: 'Sources disagree on the venue', detail: 'Columbus Arena (2 sources) against Columbus Coliseum (1 source). City and state agree.', sources: ['aew-site', 'ticketmaster', 'tbs-guide'] },
  { at: '2026-11-29 08:00', slug: 'roh-final-battle-2026', kind: 'Time TBA', text: 'Start time no longer listed', detail: 'The official page removed the time. The event now shows as Time TBA on its date.', sources: ['roh-site'] },
  { at: '2026-11-28 14:30', slug: 'smackdown-2026-12-25', kind: 'Time TBA', text: 'Start time removed by the broadcaster', detail: 'Holiday schedule not yet published', sources: ['usa-guide'] },
  { at: '2026-11-27 16:00', slug: 'tna-final-resolution-2026', kind: 'Card', text: 'Main event announced', detail: '', sources: ['tna-site'] },
  { at: '2026-11-26 10:10', slug: 'dynamite-2026-12-23', kind: 'Delivery', text: 'Now marked as taped', detail: 'Previously marked live', sources: ['aew-site'] },
  { at: '2026-11-25 19:55', slug: 'raw-2026-12-28', kind: 'Cancelled', text: 'Marked cancelled', detail: 'Removed from the Netflix schedule and marked off the official page', sources: ['wwe-site', 'netflix'] },
  { at: '2026-11-24 13:20', slug: 'aew-worlds-end-2026', kind: 'Added', text: 'Event added to the calendar', detail: 'First listed by the official page', sources: ['aew-site'] },
  { at: '2026-11-24 13:20', slug: 'aew-worlds-end-zero-hour-2026', kind: 'Added', text: 'Pre-show added to the calendar', detail: '', sources: ['aew-site'] },
  { at: '2026-11-23 09:00', slug: 'collision-2026-12-19', kind: 'Delivery', text: 'Now marked as taped', detail: '', sources: ['aew-site'] },
];

export const resolvedConflicts = [
  { slug: 'dynamite-2026-12-16', field: 'Start time', resolved: '2026-11-29', note: 'The broadcaster corrected its listing to 8:00 PM, matching the official page' },
  { slug: 'collision-2026-12-12', field: 'Network', resolved: '2026-11-27', note: 'The official page was updated to TNT' },
];
