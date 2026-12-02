import { esc, shortMD, clock12, toUtcIso, midDate } from '../lib/util.mjs';
import { events, bySlug, changes, resolvedConflicts } from '../../data/events.mjs';
import { promotions, sourceById } from '../../data/reference.mjs';
import { page, pageHeader } from '../lib/layout.mjs';
import { citeConflict, resetIds } from '../lib/cite.mjs';
import { conflictsChart, conflictMatrix } from '../lib/charts.mjs';

const FIELD_LABEL = { start: 'Start time', network: 'Network', venue: 'Venue', location: 'Location', delivery: 'Live or taped', length: 'Length', title: 'Title' };

function valueHtml(e, field, v) {
  if (field === 'start') return `<time datetime="${toUtcIso(e.date, v)}" data-t="${toUtcIso(e.date, v)}" data-fmt="short">${clock12(v)} ET</time>`;
  return esc(v);
}

export async function pages() {
  resetIds('../');
  const { open } = conflictMatrix();
  const opened = Object.fromEntries(changes.filter((c) => c.kind === 'Conflict opened').map((c) => [`${c.slug}|${c.text}`, c.at]));
  const items = open.map(({ e, cf }) => {
    const firstSeen = changes.find((c) => c.slug === e.slug && c.kind === 'Conflict opened' && c.text.toLowerCase().includes(FIELD_LABEL[cf.field].toLowerCase().replace('start time', 'start time')));
    return { e, cf, firstSeen };
  });
  items.sort((a, b) => (a.cf.severity === b.cf.severity ? a.e.date.localeCompare(b.e.date) : a.cf.severity === 'full' ? -1 : 1));

  const cards = items
    .map(({ e, cf, firstSeen }) => {
      const vals = cf.claims.map((c) => ({ html: valueHtml(e, cf.field, c.value), sources: c.sources }));
      const sev = cf.severity === 'full' ? '<span class="badge text-bg-danger">Full conflict</span>' : '<span class="badge text-bg-secondary">Small conflict</span>';
      const note = cf.severity === 'full' ? 'Changes whether a fan can find or catch the show.' : 'Does not change when or how to watch.';
      return `<article class="card mb-3" data-field="${cf.field}">
  <div class="card-body">
    <div class="d-flex flex-wrap gap-2 align-items-center mb-2">${sev}<span class="badge text-bg-${promotions[e.promo].color}">${promotions[e.promo].name}</span><span class="small text-secondary">${esc(FIELD_LABEL[cf.field])}</span></div>
    <h3 class="h5"><a href="../event/${e.slug}/">${esc(e.title)}</a></h3>
    <p class="small text-secondary mb-2">${esc(midDate(e.date))}. ${note}</p>
    <p class="h5 mb-2">${citeConflict(vals, FIELD_LABEL[cf.field].toLowerCase())}</p>
    <p class="small mb-0 text-secondary">${firstSeen ? `Opened ${esc(shortMD(firstSeen.at.slice(0, 10)))}. ` : ''}${cf.claims.map((c) => `${valueHtml(e, cf.field, c.value).replace(/ data-t="[^"]*"/, '').replace(/ data-fmt="[^"]*"/, '')}: ${c.sources.map((s) => esc(sourceById[s].name)).join(', ')}`).join('. ')}.</p>
  </div>
</article>`;
    })
    .join('');

  const resolved = resolvedConflicts
    .map((r) => {
      const e = bySlug[r.slug];
      return `<tr><th scope="row"><a href="../event/${e.slug}/">${esc(e.title)}</a><span class="d-block small text-secondary fw-normal">${esc(midDate(e.date))}</span></th><td>${esc(r.field)}</td><td>${esc(shortMD(r.resolved))}</td><td>${esc(r.note)}</td></tr>`;
    })
    .join('');

  const fields = [...new Set(open.map((o) => o.cf.field))];
  const filters = [['all', 'All', open.length], ...fields.map((f) => [f, FIELD_LABEL[f], open.filter((o) => o.cf.field === f).length])];
  const radios = filters.map(([f, l, n], i) => `<input type="radio" class="btn-check" name="cf" id="cf-${f}" value="${f}"${i === 0 ? ' checked' : ''}><label class="btn btn-outline-primary btn-sm" for="cf-${f}">${esc(l)} <span class="badge text-bg-secondary">${n}</span></label>`).join('');
  const hide = fields.map((f) => `.conflict-list:has(#cf-${f}:checked) [data-field]:not([data-field="${f}"]){display:none}`).join('\n');

  const body = `
<style>${hide}</style>
${pageHeader({ eyebrow: 'Conflict explorer', title: 'Where sources disagree', lead: 'Each row is a fact two or more approved sources state differently. We keep every value and its sources and never pick a winner.' })}
<div class="alert alert-info" role="note">A conflict is not an error. Sources often differ for a day before one of them catches up. The calendar shows all values until the sources agree.</div>
<div class="row g-4">
  <div class="col-lg-8">
    <section class="conflict-list" aria-labelledby="open-h">
      <h2 class="h4" id="open-h">Open conflicts</h2>
      <fieldset class="mb-3"><legend class="visually-hidden">Filter by field</legend><div class="d-flex flex-wrap gap-2">${radios}</div></fieldset>
      ${cards}
    </section>
    <section class="mt-5" aria-labelledby="resolved-h">
      <h2 class="h4" id="resolved-h">Recently resolved</h2>
      <div class="table-responsive"><table class="table align-middle">
        <thead><tr><th scope="col">Event</th><th scope="col">Field</th><th scope="col">Resolved</th><th scope="col">What happened</th></tr></thead>
        <tbody>${resolved}</tbody>
      </table></div>
    </section>
  </div>
  <div class="col-lg-4">
    <section class="card"><div class="card-body">
      <h2 class="h5">Full and small conflicts</h2>
      <p class="small mb-2"><strong>Full:</strong> start time or network. These decide whether you can find the show.</p>
      <p class="small mb-0"><strong>Small:</strong> venue, length and similar details.</p>
    </div></section>
  </div>
</div>
<section class="card mt-4" aria-labelledby="matrix-h"><div class="card-body">
  <h2 class="h5" id="matrix-h">By source and field</h2>
  ${conflictsChart()}
</div></section>`;
  return [{ path: 'conflicts/', html: page({ path: 'conflicts/', title: 'Conflicts', description: 'Open disagreements between sources.', nav: 'conflicts', body }) }];
}
