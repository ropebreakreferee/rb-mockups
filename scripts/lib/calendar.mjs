import {
  esc, MOCK_TODAY, MOCK_NOW_HOUR, RANGE_START, RANGE_END, addDays, mondayOf, monthOf, addMonths, dow, dayName, dayNum, monthName,
  longDate, midDate, shortMD, clock12, clockShort, decimalHour, toUtcIso, eachDay, parseDate, plural,
} from './util.mjs';
import { events, conflictsOf, earliestStart } from '../../data/events.mjs';
import { promotions, eventTypes } from '../../data/reference.mjs';
import { cite, citeConflict, resetIds, nextId } from './cite.mjs';
import { page, pageHeader } from './layout.mjs';

export const CAL_ROOT = 'events/';
const MAX_CHIPS = 3;
const GRID_START = 17;
const GRID_END = 24;

export const eventsByDate = new Map();
for (const e of events) {
  if (!eventsByDate.has(e.date)) eventsByDate.set(e.date, []);
  eventsByDate.get(e.date).push(e);
}
const eventsOn = (d) => (eventsByDate.get(d) || []).slice().sort((a, b) => (a.time ? earliestStart(a) : '00:00').localeCompare(b.time ? earliestStart(b) : '00:00') || a.title.localeCompare(b.title));

const color = (e) => promotions[e.promo].color;
const evHref = (root, e) => `${root}event/${e.slug}/`;
const startOf = (e) => earliestStart(e);
const hasStartConflict = (e) => e.claims.start.length > 1;
const isPast = (e) => {
  if (e.date < MOCK_TODAY) return true;
  if (e.date > MOCK_TODAY) return false;
  return e.time ? decimalHour(startOf(e)) + (e.dur || 60) / 60 <= MOCK_NOW_HOUR : false;
};
const tAttr = (e, time) => `datetime="${toUtcIso(e.date, time)}" data-t="${toUtcIso(e.date, time)}"`;

export const MONTHS_RANGE = ['2026-11', '2026-12', '2027-01'];
export const WEEKS_RANGE = [];
for (let m = '2026-10-26'; m <= '2027-01-25'; m = addDays(m, 7)) WEEKS_RANGE.push(m);
export const DAYS_RANGE = [...eachDay(RANGE_START, RANGE_END)];

export const calPath = (view, anchor) => (view === 'agenda' && anchor === 'today' ? CAL_ROOT : `${CAL_ROOT}${view}/${anchor}/`);

function rel(fromPath, toPath) {
  const depth = fromPath.split('/').filter(Boolean).length;
  const up = depth === 0 ? './' : '../'.repeat(depth);
  return up + toPath;
}

function stateFor(view, anchor) {
  if (view === 'month') return { prev: addMonths(anchor, -1), next: addMonths(anchor, 1), today: monthOf(MOCK_TODAY) };
  if (view === 'week') return { prev: addDays(anchor, -7), next: addDays(anchor, 7), today: mondayOf(MOCK_TODAY) };
  if (view === 'day') return { prev: addDays(anchor, -1), next: addDays(anchor, 1), today: MOCK_TODAY };
  const base = anchor === 'today' ? mondayOf(MOCK_TODAY) : anchor;
  return { prev: addDays(base, -7), next: addDays(base, 7), today: 'today' };
}
const inRange = (view, a) => {
  if (view === 'month') return MONTHS_RANGE.includes(a);
  if (view === 'week' || view === 'agenda') return a === 'today' || WEEKS_RANGE.includes(a);
  return a >= RANGE_START && a <= RANGE_END;
};

function title(view, anchor) {
  if (view === 'month') return `${monthName(anchor)} ${anchor.slice(0, 4)}`;
  if (view === 'week') {
    const end = addDays(anchor, 6);
    return `${shortMD(anchor)} \u2013 ${shortMD(end)}, ${end.slice(0, 4)}`;
  }
  if (view === 'day') return longDate(anchor);
  const start = anchor === 'today' ? MOCK_TODAY : anchor;
  const end = addDays(start, 13);
  return `${shortMD(start)} \u2013 ${shortMD(end)}, ${end.slice(0, 4)}`;
}

const arrow = (d) =>
  d === 'prev'
    ? '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M10 3 5 8l5 5"/></svg>'
    : '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg>';

function periodLabel(view, which) {
  const nouns = { month: 'month', week: 'week', day: 'day', agenda: 'week' };
  return `${which === 'prev' ? 'Previous' : 'Next'} ${nouns[view]}`;
}

function toolbar(path, view, anchor) {
  const st = stateFor(view, anchor);
  const link = (which) => {
    const target = st[which];
    const label = periodLabel(view, which);
    if (!inRange(view, target)) {
      return `<span class="btn btn-outline-secondary disabled" aria-disabled="true" aria-label="${label} (no data)">${arrow(which)}</span>`;
    }
    return `<a class="btn btn-outline-secondary" href="${rel(path, calPath(view, target))}" aria-label="${label}" rel="${which === 'prev' ? 'prev' : 'next'}">${arrow(which)}</a>`;
  };
  const views = ['month', 'week', 'day', 'agenda'];
  const clampDay = (d) => (d < RANGE_START ? RANGE_START : d > RANGE_END ? RANGE_END : d);
  const clampWeek = (m) => (m < WEEKS_RANGE[0] ? WEEKS_RANGE[0] : m > WEEKS_RANGE.at(-1) ? WEEKS_RANGE.at(-1) : m);
  const ref = clampDay(view === 'month' ? (anchor === monthOf(MOCK_TODAY) ? MOCK_TODAY : `${anchor}-01`) : view === 'agenda' && anchor === 'today' ? MOCK_TODAY : anchor);
  const viewAnchor = (v) => {
    if (v === 'month') return monthOf(ref);
    if (v === 'week') return clampWeek(mondayOf(ref));
    if (v === 'day') return ref;
    return ref === MOCK_TODAY ? 'today' : clampWeek(mondayOf(ref));
  };
  const switcher = views
    .map((v) => {
      const active = v === view;
      return `<a class="btn btn-outline-primary${active ? ' active' : ''}"${active ? ' aria-current="page"' : ''} href="${rel(path, calPath(v, viewAnchor(v)))}">${v[0].toUpperCase()}${v.slice(1)}</a>`;
    })
    .join('');
  const todayTarget = st.today;
  return `<div class="calendar-toolbar">
  <div class="calendar-toolbar-group">
    <div class="btn-group" role="group" aria-label="Change period">
      ${link('prev')}
      <a class="btn btn-outline-secondary" href="${rel(path, calPath(view, todayTarget))}">Today</a>
      ${link('next')}
    </div>
  </div>
  <h2 class="calendar-title" aria-live="polite">${esc(title(view, anchor))}</h2>
  <div class="calendar-toolbar-group">
    <nav class="btn-group" aria-label="Calendar view">${switcher}</nav>
  </div>
</div>`;
}

function mini(path, view, anchor) {
  const refDay = view === 'month' ? `${anchor}-01` : view === 'agenda' && anchor === 'today' ? MOCK_TODAY : view === 'day' ? anchor : addDays(anchor, 3);
  const ym = monthOf(refDay);
  const first = `${ym}-01`;
  const gridStart = mondayOf(first);
  const prev = addMonths(ym, -1);
  const next = addMonths(ym, 1);
  const nav = (ymTarget, label, glyph) =>
    MONTHS_RANGE.includes(ymTarget)
      ? `<a class="calendar-mini-nav" href="${rel(path, calPath('month', ymTarget))}" aria-label="${label}">${glyph}</a>`
      : `<span class="calendar-mini-nav" aria-hidden="true" style="opacity:.35">${glyph}</span>`;
  const selected = view === 'day' ? anchor : view === 'agenda' && anchor === 'today' ? MOCK_TODAY : null;
  const days = [];
  for (let d = gridStart, i = 0; i < 42; i++, d = addDays(d, 1)) {
    if (i >= 35 && monthOf(d) !== ym) break;
    const outside = monthOf(d) !== ym;
    const has = (eventsByDate.get(d) || []).length > 0;
    const cls = ['calendar-mini-day', d === MOCK_TODAY ? 'is-today' : '', d === selected ? 'is-selected' : '', outside ? 'is-outside' : '', has ? 'has-events' : ''].filter(Boolean).join(' ');
    const label = `${dayName(d)} ${dayNum(d)} ${monthName(d)}`;
    const inside = d >= RANGE_START && d <= RANGE_END;
    days.push(
      inside
        ? `<a class="${cls}" href="${rel(path, calPath('day', d))}" aria-label="${label}"${d === MOCK_TODAY ? ' aria-current="date"' : ''}>${dayNum(d)}</a>`
        : `<span class="${cls} is-disabled" aria-hidden="true">${dayNum(d)}</span>`,
    );
  }
  return `<div class="calendar-mini">
  <div class="calendar-mini-header">
    ${nav(prev, 'Previous month', '\u2039')}
    <h3 class="calendar-mini-title">${monthName(ym)} ${ym.slice(0, 4)}</h3>
    ${nav(next, 'Next month', '\u203a')}
  </div>
  <div class="calendar-mini-grid">
    ${['M', 'T', 'W', 'T', 'F', 'S', 'S'].map((d) => `<span class="calendar-mini-weekday" aria-hidden="true">${d}</span>`).join('')}
    ${days.join('\n    ')}
  </div>
</div>`;
}

const TZS = [
  ['America/New_York', 'Eastern (ET)'],
  ['America/Chicago', 'Central (CT)'],
  ['America/Denver', 'Mountain (MT)'],
  ['America/Los_Angeles', 'Pacific (PT)'],
  ['UTC', 'UTC'],
  ['Europe/London', 'London'],
  ['Asia/Tokyo', 'Tokyo'],
  ['Australia/Sydney', 'Sydney'],
];
export const tzPicker = (id = 'tz-select') => `<div class="mb-3" data-tz-control hidden>
  <label class="form-label small fw-semibold" for="${id}">Show times in</label>
  <select class="form-select form-select-sm" id="${id}" data-tz-select>
    ${TZS.map(([v, l]) => `<option value="${v}"${v === 'America/New_York' ? ' selected' : ''}>${l}</option>`).join('')}
  </select>
</div>`;

function sidebar(path, view, anchor) {
  const promoBoxes = Object.values(promotions)
    .map(
      (p) => `<div class="form-check">
        <input class="form-check-input calendar-filter-check" type="checkbox" value="${p.color}" data-promo="${p.id}" id="f-promo-${p.id}" checked>
        <label class="form-check-label" for="f-promo-${p.id}">${p.name}</label>
      </div>`,
    )
    .join('');
  const typeBoxes = Object.values(eventTypes)
    .map(
      (t) => `<div class="form-check">
        <input class="form-check-input calendar-type-check" type="checkbox" value="${t.id}" id="f-type-${t.id}" checked>
        <label class="form-check-label" for="f-type-${t.id}">${t.label}</label>
      </div>`,
    )
    .join('');
  return `<aside class="calendar-sidebar" aria-label="Calendar options">
  ${mini(path, view, anchor)}
  <form class="calendar-filters" id="calendar-filters" action="#" onsubmit="return false">
    ${tzPicker()}
    <fieldset class="calendar-legend">
      <legend>Promotions</legend>
      ${promoBoxes}
    </fieldset>
    <fieldset class="calendar-legend">
      <legend>Event type</legend>
      ${typeBoxes}
    </fieldset>
  </form>
  <p class="small text-secondary mb-2">Times are Eastern (ET) unless you pick another zone.</p>
  <a class="btn btn-outline-secondary btn-sm" href="${rel(path, 'subscribe/')}">Subscribe to this calendar</a>
</aside>`;
}

function chipClasses(e, mode) {
  const cls = ['calendar-event', `calendar-event-${color(e)}`];
  if (mode === 'month') cls.push(e.type === 'special' ? 'calendar-event-solid' : e.time ? 'calendar-event-dot' : '');
  if (mode === 'grid' && e.type === 'special') cls.push('calendar-event-solid');
  if (e.status === 'cancelled') cls.push('is-cancelled');
  if (hasStartConflict(e)) cls.push('is-tentative');
  if (isPast(e)) cls.push('is-past');
  return cls.filter(Boolean).join(' ');
}

const srState = (e) =>
  `${e.status === 'cancelled' ? ' (cancelled)' : ''}${hasStartConflict(e) ? ' (sources disagree on the start time)' : ''}${e.delivery === 'taped' ? ' (taped)' : ''}`;

function monthView(path, ym) {
  const root = rel(path, '');
  const first = `${ym}-01`;
  const gridStart = mondayOf(first);
  const weeks = [];
  const popovers = [];
  const lastDay = addDays(`${addMonths(ym, 1)}-01`, -1);
  for (let w = gridStart; w <= lastDay; w = addDays(w, 7)) {
    const dayCells = [];
    const chips = [];
    for (let i = 0; i < 7; i++) {
      const d = addDays(w, i);
      const outside = monthOf(d) !== ym;
      const cls = ['calendar-day', d === MOCK_TODAY ? 'is-today' : '', outside ? 'is-outside' : '', i >= 5 ? 'is-weekend' : ''].filter(Boolean).join(' ');
      const inside = d >= RANGE_START && d <= RANGE_END;
      const lbl = `${dayName(d)} ${dayNum(d)} ${monthName(d)}`;
      dayCells.push(`<div class="${cls}"><a class="calendar-date" href="${inside ? rel(path, calPath('day', d)) : '#'}" aria-label="${lbl}"${d === MOCK_TODAY ? ' aria-current="date"' : ''}>${dayNum(d)}</a></div>`);
      const list = eventsOn(d);
      const shown = list.length > MAX_CHIPS ? list.slice(0, MAX_CHIPS - 1) : list;
      for (const e of shown) {
        const timeHtml = e.time ? `<span class="calendar-event-time"><time ${tAttr(e, startOf(e))} data-fmt="short">${clockShort(startOf(e))}</time></span>` : '';
        chips.push(`<a class="${chipClasses(e, 'month')}" href="${evHref(root, e)}" data-type="${e.type}" data-promo="${e.promo}" style="--bs-calendar-col: ${i + 1}"><span class="visually-hidden">${midDate(d)}, ${e.time ? '' : 'time TBA, '}</span>${timeHtml}<span class="calendar-event-title">${esc(e.title)}</span><span class="visually-hidden">${srState(e)}</span></a>`);
      }
      if (list.length > MAX_CHIPS) {
        const rest = list.slice(MAX_CHIPS - 1);
        const id = `more-${d}`;
        chips.push(`<button type="button" class="calendar-more" style="--bs-calendar-col: ${i + 1};" popovertarget="${id}">+${rest.length}<span class="calendar-more-label"> more</span><span class="visually-hidden"> on ${lbl}</span></button>`);
        popovers.push(`<div class="popover calendar-popover fade" popover id="${id}" data-bs-placement="bottom">
  <div class="popover-arrow"></div>
  <h3 class="popover-header h6">${esc(longDate(d))}</h3>
  <div class="popover-body d-grid gap-1">${list
    .map((e) => `<a class="${chipClasses(e, 'month')}" href="${evHref(root, e)}" data-type="${e.type}" data-promo="${e.promo}"><span class="calendar-event-time">${e.time ? `<time ${tAttr(e, startOf(e))} data-fmt="short">${clockShort(startOf(e))}</time>` : 'TBA'}</span><span class="calendar-event-title">${esc(e.title)}</span></a>`)
    .join('')}</div>
</div>`);
      }
    }
    weeks.push(`<div class="calendar-week">
  <div class="calendar-days">${dayCells.join('')}</div>
  <div class="calendar-events">${chips.join('\n')}</div>
</div>`);
  }
  const heads = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'].map((d) => `<div class="calendar-weekday">${d}</div>`).join('');
  return `<div class="calendar-view">
  <div class="calendar-month">
    <div class="calendar-weekdays" aria-hidden="true">${heads}</div>
    ${weeks.join('\n')}
  </div>
  ${popovers.join('\n')}
</div>`;
}

function assignLanes(list) {
  const items = list.map((e) => {
    const s = decimalHour(startOf(e));
    const en = Math.min(GRID_END, s + (e.dur ? e.dur / 60 : 1));
    return { e, s, en, lane: 0, lanes: 1, cluster: 0 };
  });
  let cluster = 0;
  let clusterEnd = -1;
  let laneEnds = [];
  let members = [];
  const flush = () => {
    for (const m of members) m.lanes = laneEnds.length;
    members = [];
    laneEnds = [];
  };
  for (const it of items) {
    if (it.s >= clusterEnd && members.length) flush();
    if (!members.length) clusterEnd = -1;
    let lane = laneEnds.findIndex((end) => end <= it.s);
    if (lane === -1) {
      lane = laneEnds.length;
      laneEnds.push(it.en);
    } else laneEnds[lane] = it.en;
    it.lane = lane;
    clusterEnd = Math.max(clusterEnd, it.en);
    members.push(it);
  }
  flush();
  return items;
}

function gridChip(root, it, d) {
  const { e } = it;
  const lanes = it.lanes > 1 ? ` --bs-calendar-lane: ${it.lane}; --bs-calendar-lanes: ${it.lanes};` : '';
  const s = startOf(e);
  let when;
  if (hasStartConflict(e)) {
    const vals = e.claims.start.map((c) => c.value).sort();
    when = `<time datetime="${e.date}T${vals[0]}">${clock12(vals[0])}</time> or <time datetime="${e.date}T${vals[1]}">${clock12(vals[1])}</time>`;
  } else {
    when = `<time datetime="${e.date}T${s}">${clock12(s)}</time>${e.endTime ? ` \u2013 <time datetime="${e.date}T${e.endTime}">${clock12(e.endTime)}</time>` : ''}`;
  }
  const meta = [e.network, `${e.city}, ${e.state}`].filter(Boolean).join(' \u00b7 ');
  const flags = [hasStartConflict(e) ? 'Conflict' : '', e.status === 'cancelled' ? 'Cancelled' : '', e.delivery === 'taped' ? 'Taped' : ''].filter(Boolean);
  return `<a class="${chipClasses(e, 'grid')}" href="${evHref(root, e)}" data-type="${e.type}" data-promo="${e.promo}" style="--bs-calendar-start: ${it.s}; --bs-calendar-end: ${it.en};${lanes}"><span class="calendar-event-title">${esc(e.title)}</span><span class="calendar-event-time">${when}</span><span class="calendar-event-meta">${esc(meta)}${flags.length ? ` \u00b7 ${flags.join(', ')}` : ''}</span></a>`;
}

function timegrid(path, days, label) {
  const root = rel(path, '');
  const n = days.length;
  const heads = days
    .map((d, i) => {
      const inside = d >= RANGE_START && d <= RANGE_END;
      return `<div class="calendar-column-header${d === MOCK_TODAY ? ' is-today' : ''}"><span class="calendar-column-weekday">${dayName(d).slice(0, 3)}</span><a class="calendar-date" href="${inside ? rel(path, calPath('day', d)) : '#'}" aria-label="${dayName(d)} ${dayNum(d)} ${monthName(d)}"${d === MOCK_TODAY ? ' aria-current="date"' : ''}>${dayNum(d)}</a></div>`;
    })
    .join('');
  const allday = days
    .flatMap((d, i) =>
      eventsOn(d)
        .filter((e) => !e.time)
        .map((e) => `<a class="${chipClasses(e, 'month')}" href="${evHref(root, e)}" data-type="${e.type}" data-promo="${e.promo}" style="--bs-calendar-col: ${i + 1}"><span class="visually-hidden">${midDate(d)}, time TBA: </span><span class="calendar-event-title">${esc(e.title)}</span><span class="calendar-event-meta">Time TBA</span></a>`),
    )
    .join('');
  const hours = [];
  for (let h = GRID_START; h < GRID_END; h++) hours.push(`<div class="calendar-time">${h % 12 === 0 ? 12 : h % 12} ${h >= 12 ? 'PM' : 'AM'}</div>`);
  const cols = days
    .map((d) => {
      const timed = eventsOn(d).filter((e) => e.time);
      const items = assignLanes(timed);
      const now = d === MOCK_TODAY ? `<div class="calendar-now" style="--bs-calendar-start: ${MOCK_NOW_HOUR};" role="presentation" title="Now, ${clock12(`${MOCK_NOW_HOUR}:00`)}"></div>` : '';
      const wk = dow(d) >= 5;
      return `<div class="calendar-column${d === MOCK_TODAY ? ' is-today' : ''}${wk ? ' is-weekend' : ''}" role="group" aria-label="${esc(longDate(d))}">${items.map((it) => gridChip(root, it, d)).join('')}${now}</div>`;
    })
    .join('\n');
  const hourVar = n === 1 ? ' --bs-calendar-hour-height: 3.5rem;' : '';
  return `<div class="calendar-view">
  <div class="calendar-timegrid" style="--bs-calendar-days: ${n}; --bs-calendar-day-start: ${GRID_START}; --bs-calendar-day-end: ${GRID_END};${hourVar}" tabindex="0" role="region" aria-label="${esc(label)}">
    <div class="calendar-timegrid-head">
      <div class="calendar-timegrid-row">
        <div class="calendar-timegrid-corner">ET</div>
        ${heads}
      </div>
      <div class="calendar-allday">
        <div class="calendar-allday-label">Time TBA</div>
        <div class="calendar-allday-events">${allday}</div>
      </div>
    </div>
    <div class="calendar-timegrid-body">
      <div class="calendar-times" aria-hidden="true">${hours.join('')}</div>
      ${cols}
    </div>
  </div>
  <p class="small text-secondary mt-2 mb-0">The grid is in Eastern time. A block's height is cosmetic unless a source states a length; an event with no stated length shows a start time only. Events with no listed time sit in the Time TBA row.</p>
</div>`;
}

function agendaView(path, anchor) {
  const root = rel(path, '');
  const start = anchor === 'today' ? MOCK_TODAY : anchor;
  const sections = [];
  for (let i = 0; i < 14; i++) {
    const d = addDays(start, i);
    if (d < RANGE_START || d > RANGE_END) continue;
    const list = eventsOn(d);
    const items = list.map((e) => agendaItem(root, e)).join('');
    const empty = '<p class="calendar-agenda-empty">No broadcasts listed.</p>';
    sections.push(`<section class="calendar-agenda-day${d === MOCK_TODAY ? ' is-today' : ''}" aria-labelledby="day-${d}">
  <h3 class="calendar-agenda-date" id="day-${d}"><span class="calendar-date"${d === MOCK_TODAY ? ' aria-current="date"' : ''}>${dayNum(d)}</span><span class="calendar-agenda-dayname">${dayName(d)}<small>${monthName(d)} ${d.slice(0, 4)}${d === MOCK_TODAY ? ' \u00b7 Today' : ''}</small></span></h3>
  ${list.length ? `<ul class="calendar-agenda-list">${items}</ul>` : empty}
</section>`);
  }
  return `<div class="calendar-view"><div class="calendar-agenda">${sections.join('\n')}</div></div>`;
}

function agendaItem(root, e) {
  const conflicts = conflictsOf(e);
  const c = color(e);
  const cancelled = e.status === 'cancelled';
  const badges = [];
  if (cancelled) badges.push('<span class="badge text-bg-danger">Cancelled</span>');
  if (e.delivery === 'taped') badges.push('<span class="badge text-bg-secondary">Taped</span>');
  if (!e.time && !cancelled) badges.push('<span class="badge text-bg-secondary">Time TBA</span>');
  if (e.type === 'special') badges.push(`<span class="badge text-bg-${c}">Special</span>`);
  const place = `${e.city}, ${e.state}`;
  const timeCol = e.time
    ? hasStartConflict(e)
      ? '<span>Start time</span><span>in conflict</span>'
      : `<time ${tAttr(e, startOf(e))}>${clock12(startOf(e))}</time>${e.endTime ? `<span>\u2013 <time ${tAttr(e, e.endTime)}>${clock12(e.endTime)}</time></span>` : ''}`
    : '<span>Time TBA</span>';
  const cls = `calendar-agenda-item calendar-event-${c}${cancelled ? ' is-cancelled' : ''}${isPast(e) ? ' is-past' : ''}`;
  if (!conflicts.length) {
    return `<li><a class="${cls}" href="${evHref(root, e)}" data-type="${e.type}" data-promo="${e.promo}"><span class="calendar-agenda-time">${timeCol}</span><span class="calendar-agenda-body"><span class="calendar-agenda-title">${esc(e.title)}</span><span class="calendar-agenda-meta">${esc([e.network, place].join(' \u00b7 '))}</span></span>${badges.join('')}</a></li>`;
  }
  const metaParts = [];
  for (const cf of conflicts) {
    const vals = cf.claims.map((cl) => ({
      html: cf.field === 'start' ? clock12(cl.value) : esc(cl.value),
      sources: cl.sources,
    }));
    const field = { start: 'start time', network: 'network', venue: 'venue' }[cf.field] || cf.field;
    metaParts.push(citeConflict(vals, field));
  }
  const rest = conflicts.some((cf) => cf.field !== 'network') ? esc([e.network, place].join(' \u00b7 ')) : esc(place);
  const extra = conflicts.find((cf) => cf.field === 'network') ? '' : '';
  return `<li><div class="${cls}" data-type="${e.type}" data-promo="${e.promo}"><span class="calendar-agenda-time">${timeCol}</span><span class="calendar-agenda-body"><a class="calendar-agenda-title text-reset" href="${evHref(root, e)}">${esc(e.title)}</a><span class="calendar-agenda-meta">${metaParts.join(' ')}<span class="d-block">${rest}${extra}</span></span></span>${badges.join('')}</div></li>`;
}

export function calendarPage(view, anchor) {
  const path = calPath(view, anchor);
  resetIds(rel(path, ''));
  const body =
    view === 'month'
      ? monthView(path, anchor)
      : view === 'week'
        ? timegrid(path, [...Array(7)].map((_, i) => addDays(anchor, i)), `Week of ${longDate(anchor)}`)
        : view === 'day'
          ? timegrid(path, [anchor], longDate(anchor))
          : agendaView(path, anchor);
  const html = `${pageHeader({ eyebrow: 'Broadcast calendar', title: 'When wrestling is on', lead: 'Every show, special event and pre-show, with the sources behind each fact. Where sources disagree, you see both.' })}
<div class="calendar" role="region" aria-label="Broadcast calendar">
  ${toolbar(path, view, anchor)}
  <div class="calendar-layout">
    ${sidebar(path, view, anchor)}
    <div class="calendar-main">
      <p class="calendar-legend-inline small d-flex flex-wrap gap-3 mb-2" aria-label="Legend">${Object.values(promotions).map((p) => `<span><span class="calendar-swatch calendar-event-${p.color}"></span> ${p.name}</span>`).join('')}<span><span class="badge text-bg-warning">Conflict</span> sources disagree</span></p>
      <p class="d-md-none small mb-2"><a href="#calendar-filters">Filters, time zone and mini calendar</a></p>
      ${body}
    </div>
  </div>
</div>`;
  const label = { month: 'Month', week: 'Week', day: 'Day', agenda: 'Agenda' }[view];
  return {
    path,
    html: page({
      path,
      title: `${label}: ${title(view, anchor)} | Broadcast calendar`,
      description: 'Broadcast calendar for pro wrestling in month, week, day and agenda views.',
      nav: 'events',
      body: html,
      scripts: ['state.js'],
    }),
  };
}
