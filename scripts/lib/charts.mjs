import { esc, daysBetween, addDays, shortMD, dow, dayName, mondayOf, MOCK_TODAY, clock12, decimalHour, RANGE_START } from './util.mjs';
import { events, conflictsOf, resolvedConflicts, bySlug } from '../../data/events.mjs';
import { promotions, sources, sourceById } from '../../data/reference.mjs';

let chartId = 0;
const uid = (p) => `${p}-${++chartId}`;

export function cardBuiltChart(e) {
  if (!e.card.length) return '';
  const rows = e.card;
  const start = rows.map((r) => r.addedOn).sort()[0];
  const end = e.date;
  const span = Math.max(1, daysBetween(start, end));
  const W = 720;
  const left = 230;
  const right = 24;
  const rowH = 34;
  const top = 34;
  const H = top + rows.length * rowH + 30;
  const x = (d) => left + (daysBetween(start, d) / span) * (W - left - right);
  const id = uid('card-chart');
  const ticks = [start, addDays(start, Math.round(span / 2)), end];
  const label = (r) => r.text;
  const bars = rows
    .map((r, i) => {
      const y = top + i * rowH;
      const stop = r.removed || end;
      const x1 = x(r.addedOn);
      const x2 = Math.max(x1 + 6, x(stop));
      const fill = r.removed ? 'chart-removed' : 'chart-added';
      const note = r.removed ? `Added ${shortMD(r.addedOn)}, removed ${shortMD(r.removed)}` : `Added ${shortMD(r.addedOn)}${r.changed ? `. ${r.changed}` : ''}`;
      return `<g><title>${esc(r.text)}: ${esc(note)}</title>
  <text x="${left - 10}" y="${y + 18}" text-anchor="end" font-size="12">${esc(label(r))}</text>
  <rect x="${x1}" y="${y + 6}" width="${x2 - x1}" height="16" rx="3" class="${fill}"/>
  ${r.removed ? `<path d="M${x2 - 4} ${y + 9} l8 10 m0 -10 l-8 10" class="chart-x" stroke-width="2" fill="none"/>` : `<circle cx="${x1}" cy="${y + 14}" r="4.5" class="chart-dot"/>`}
  ${r.changed ? `<path d="M${x(e.date) - 10} ${y + 6} l6 8 l-6 8 z" class="chart-change"/>` : ''}
</g>`;
    })
    .join('');
  const axis = ticks
    .map((d) => `<g><line x1="${x(d)}" x2="${x(d)}" y1="${top - 6}" y2="${H - 26}" class="grid-line"/><text x="${x(d)}" y="${H - 8}" text-anchor="middle" font-size="11" class="muted">${shortMD(d)}</text></g>`)
    .join('');
  return `<figure class="mb-0">
<div class="chart-scroll"><svg class="chart" role="img" aria-labelledby="${id}-t ${id}-d" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}">
<title id="${id}-t">How the card was built</title>
<desc id="${id}-d">One row per match. A bar runs from the day a source first announced it to the show date. A cross marks a match a source removed.</desc>
${axis}${bars}
</svg></div>
<figcaption class="small text-secondary mt-2">Bars start the day a source first listed the match. A cross means it was later removed. Hover or focus a bar for the date.</figcaption>
</figure>`;
}

const HOURS = [17, 18, 19, 20, 21, 22, 23];

export function weekGridChart(weekStart = mondayOf(MOCK_TODAY), root = './') {
  const days = [...Array(7)].map((_, i) => addDays(weekStart, i));
  const W = 720;
  const left = 54;
  const top = 30;
  const cellW = (W - left - 8) / HOURS.length;
  const cellH = 44;
  const H = top + days.length * cellH + 8;
  const id = uid('week-grid');
  const cols = HOURS.map((h, i) => `<text x="${left + i * cellW + cellW / 2}" y="18" text-anchor="middle" font-size="11" class="muted">${h % 12 === 0 ? 12 : h % 12} ${h >= 12 ? 'PM' : 'AM'}</text>`).join('');
  const rows = days
    .map((d, r) => {
      const y = top + r * cellH;
      const cells = HOURS.map((h, i) => `<rect x="${left + i * cellW}" y="${y}" width="${cellW}" height="${cellH}" class="chart-cell${d === MOCK_TODAY ? ' chart-today' : ''}"/>`).join('');
      const evs = events.filter((e) => e.date === d && e.time && e.status !== 'cancelled');
      const dots = evs
        .map((e) => {
          const t = decimalHour(e.claims.start.map((c) => c.value).sort()[0]);
          const idx = Math.floor(t) - HOURS[0];
          if (idx < 0 || idx >= HOURS.length) return '';
          const same = evs.filter((o) => Math.floor(decimalHour(o.claims.start.map((c) => c.value).sort()[0])) === Math.floor(t));
          const n = same.indexOf(e);
          const cx = left + idx * cellW + 14 + n * 22;
          return `<a href="${root}event/${e.slug}/"><title>${esc(e.title)}, ${clock12(e.claims.start.map((c) => c.value).sort()[0])} ET</title><circle cx="${cx}" cy="${y + cellH / 2}" r="12" class="fill-${promotions[e.promo].color}"/></a>`;
        })
        .join('');
      return `<text x="${left - 8}" y="${y + cellH / 2 + 4}" text-anchor="end" font-size="12">${dayName(d).slice(0, 3)} ${d.slice(8)}</text>${cells}${dots}`;
    })
    .join('');
  const legend = Object.values(promotions)
    .map((p, i) => `<g transform="translate(${left + i * 84} ${H + 14})"><circle r="6" cx="6" cy="0" class="fill-${p.color}"/><text x="18" y="4" font-size="12">${p.name}</text></g>`)
    .join('');
  return `<figure class="mb-0">
<div class="chart-scroll"><svg class="chart" role="group" aria-labelledby="${id}-t" viewBox="0 0 ${W} ${H + 30}" width="${W}" height="${H + 30}">
<title id="${id}-t">Broadcast week grid, ${shortMD(days[0])} to ${shortMD(days[6])}, Eastern time</title>
${cols}${rows}${legend}
</svg></div>
<figcaption class="small text-secondary mt-2">Each dot is one broadcast, placed by its start hour (Eastern). Each dot links to its event page.</figcaption>
</figure>`;
}

const QUARTERS = ['2026 Q1', '2026 Q2', '2026 Q3', '2026 Q4', '2027 Q1'];
const COVER = {
  aew: ['none', 'none', 'none', 'full', 'full'],
  wwe: ['none', 'none', 'none', 'partial', 'full'],
  roh: ['none', 'none', 'none', 'partial', 'full'],
  tna: ['none', 'none', 'none', 'partial', 'full'],
  nwa: ['none', 'none', 'none', 'partial', 'partial'],
};
export const coverageStates = {
  full: 'Covered',
  partial: 'Partly covered',
  none: 'Not covered',
};

export function coverageGridChart() {
  const W = 720;
  const left = 80;
  const top = 34;
  const cellW = (W - left - 8) / QUARTERS.length;
  const cellH = 44;
  const promos = Object.values(promotions);
  const H = top + promos.length * cellH + 8;
  const id = uid('cov');
  const cols = QUARTERS.map((q, i) => `<text x="${left + i * cellW + cellW / 2}" y="20" text-anchor="middle" font-size="12">${q}</text>`).join('');
  const rows = promos
    .map((p, r) => {
      const y = top + r * cellH;
      const cells = COVER[p.id]
        .map((s, i) => `<g><title>${p.name}, ${QUARTERS[i]}: ${coverageStates[s]}</title><rect x="${left + i * cellW + 2}" y="${y + 2}" width="${cellW - 4}" height="${cellH - 4}" rx="4" class="cov-${s}"/><text x="${left + i * cellW + cellW / 2}" y="${y + cellH / 2 + 4}" text-anchor="middle" font-size="12" class="cov-label-${s}">${coverageStates[s]}</text></g>`)
        .join('');
      return `<text x="${left - 10}" y="${y + cellH / 2 + 4}" text-anchor="end" font-size="13" font-weight="600">${p.name}</text>${cells}`;
    })
    .join('');
  return `<figure class="mb-0">
<div class="chart-scroll"><svg class="chart" role="img" aria-labelledby="${id}-t" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}">
<title id="${id}-t">Coverage by promotion and quarter</title>
${cols}${rows}
</svg></div>
<figcaption class="small text-secondary mt-2">The calendar covers broadcasts from launch onward. Earlier quarters are not covered, and we do not backfill in Phase 1.</figcaption>
</figure>`;
}

export function conflictMatrix() {
  const fields = [
    ['start', 'Start time'],
    ['network', 'Network'],
    ['venue', 'Venue'],
  ];
  const counts = {};
  const open = [];
  for (const e of events) {
    for (const cf of conflictsOf(e)) {
      open.push({ e, cf });
      for (const cl of cf.claims) for (const s of cl.sources) {
        counts[s] ??= {};
        counts[s][cf.field] = (counts[s][cf.field] || 0) + 1;
      }
    }
  }
  const involved = sources.filter((s) => counts[s.id]);
  return { fields, counts, open, involved };
}

export function conflictsChart() {
  const { fields, counts, involved } = conflictMatrix();
  const W = 720;
  const left = 190;
  const top = 34;
  const cellW = (W - left - 8) / fields.length;
  const cellH = 38;
  const H = top + involved.length * cellH + 8;
  const id = uid('cf');
  const max = Math.max(1, ...involved.flatMap((s) => fields.map(([f]) => counts[s.id]?.[f] || 0)));
  const cols = fields.map(([, l], i) => `<text x="${left + i * cellW + cellW / 2}" y="20" text-anchor="middle" font-size="12">${l}</text>`).join('');
  const rows = involved
    .map((s, r) => {
      const y = top + r * cellH;
      const cells = fields
        .map(([f, l], i) => {
          const n = counts[s.id]?.[f] || 0;
          const op = n ? 0.25 + 0.75 * (n / max) : 0;
          return `<g><title>${esc(s.name)}, ${l}: ${n} open ${n === 1 ? 'conflict' : 'conflicts'}</title><rect x="${left + i * cellW + 2}" y="${y + 2}" width="${cellW - 4}" height="${cellH - 4}" rx="4" class="chart-cell"/>${n ? `<rect x="${left + i * cellW + 2}" y="${y + 2}" width="${cellW - 4}" height="${cellH - 4}" rx="4" class="chart-heat" opacity="${op}"/>` : ''}<text x="${left + i * cellW + cellW / 2}" y="${y + cellH / 2 + 4}" text-anchor="middle" font-size="13" font-weight="${n ? 700 : 400}" class="${n ? '' : 'muted'}">${n}</text></g>`;
        })
        .join('');
      return `<text x="${left - 10}" y="${y + cellH / 2 + 4}" text-anchor="end" font-size="12">${esc(s.name)}</text>${cells}`;
    })
    .join('');
  return `<figure class="mb-0">
<div class="chart-scroll"><svg class="chart" role="img" aria-labelledby="${id}-t" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}">
<title id="${id}-t">Open conflicts by source and field</title>
${cols}${rows}
</svg></div>
<figcaption class="small text-secondary mt-2">A source counts once for each open conflict it takes part in. Being in a conflict does not mean a source is wrong.</figcaption>
</figure>`;
}
