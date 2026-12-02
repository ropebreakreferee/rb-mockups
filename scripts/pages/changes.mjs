import { esc, shortMD, clock12, longDate } from '../lib/util.mjs';
import { bySlug, changes } from '../../data/events.mjs';
import { promotions } from '../../data/reference.mjs';
import { page, pageHeader } from '../lib/layout.mjs';
import { cite, resetIds } from '../lib/cite.mjs';

const KIND_COLOR = { Card: 'info', 'Conflict opened': 'warning', Cancelled: 'danger', 'Time TBA': 'secondary', Added: 'success', Delivery: 'secondary' };

export async function pages() {
  resetIds('../');
  const kinds = [...new Set(changes.map((c) => c.kind))];
  const filters = [['all', 'All', changes.length], ...kinds.map((k) => [k.toLowerCase().replace(/\s+/g, '-'), k, changes.filter((c) => c.kind === k).length])];
  const radios = filters.map(([id, l, n], i) => `<input type="radio" class="btn-check" name="ch" id="ch-${id}" value="${id}"${i === 0 ? ' checked' : ''}><label class="btn btn-outline-primary btn-sm" for="ch-${id}">${esc(l)} <span class="badge text-bg-secondary">${n}</span></label>`).join('');
  const hide = filters.slice(1).map(([id]) => `.change-log:has(#ch-${id}:checked) [data-kind]:not([data-kind="${id}"]){display:none}`).join('\n');

  const groups = `<ul class="list-group">${changes
    .map((c) => {
      const e = bySlug[c.slug];
      const k = c.kind.toLowerCase().replace(/\s+/g, '-');
      return `<li class="list-group-item" data-kind="${k}">
  <div class="d-flex flex-wrap gap-2 align-items-center mb-1"><span class="badge text-bg-${KIND_COLOR[c.kind] || 'secondary'}">${esc(c.kind)}</span><span class="badge text-bg-${promotions[e.promo].color}">${promotions[e.promo].name}</span><span class="small text-secondary">${esc(shortMD(c.at.slice(0, 10)))}, ${clock12(c.at.slice(11))} ET</span></div>
  <p class="mb-0"><a href="../event/${e.slug}/">${esc(e.title)}</a>: ${esc(c.text)}${cite(c.sources, 'this change')}</p>
  ${c.detail ? `<p class="small text-secondary mb-0">${esc(c.detail)}</p>` : ''}
</li>`;
    })
    .join('')}</ul>`;

  const body = `
<style>${hide}</style>
${pageHeader({ eyebrow: 'What changed', title: 'Everything that changed', lead: 'New events, moved times, cancelled shows and updated cards, newest first. Each entry cites the sources that reported it.' })}
<div class="row g-4">
  <div class="col-lg-8">
    <div class="change-log">
      <fieldset class="mb-3"><legend class="visually-hidden">Filter by kind of change</legend><div class="d-flex flex-wrap gap-2">${radios}</div></fieldset>
      ${groups}
    </div>
  </div>
  <div class="col-lg-4">
    <div class="card"><div class="card-body">
      <h2 class="h5">Keep up</h2>
      <p class="small">Calendar feeds update the same entry when a time changes or a show is cancelled, so your calendar app stays current.</p>
      <a class="btn btn-primary btn-sm" href="../subscribe/">Subscribe to a feed</a>
    </div></div>
    <div class="card mt-3"><div class="card-body">
      <h2 class="h5">About this log</h2>
      <p class="small mb-0">Entries record what sources said and when we saw it. They are not rumors, ratings or opinions.</p>
    </div></div>
  </div>
</div>`;
  return [{ path: 'changes/', html: page({ path: 'changes/', title: 'What changed', description: 'Log of changes to broadcasts and cards.', nav: 'changes', body }) }];
}
