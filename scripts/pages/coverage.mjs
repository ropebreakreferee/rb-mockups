import { esc } from '../lib/util.mjs';
import { events } from '../../data/events.mjs';
import { promotions, sources, sourceStatusLabel } from '../../data/reference.mjs';
import { page, pageHeader } from '../lib/layout.mjs';
import { coverageGridChart } from '../lib/charts.mjs';

export async function pages() {
  const rows = Object.values(promotions)
    .map((p) => {
      const list = sources.filter((s) => s.promos.includes(p.id));
      const n = events.filter((e) => e.promo === p.id).length;
      const worst = list.some((s) => s.status === 'down') ? 'down' : list.some((s) => s.status === 'late') ? 'late' : 'ok';
      return `<tr>
<th scope="row"><span class="badge text-bg-${p.color}">${p.name}</span></th>
<td>${esc(p.status)}${p.status === 'Live' ? '' : `<span class="d-block small text-secondary">${esc(p.since)}</span>`}</td>
<td>${n}</td>
<td>${list.map((s) => `<a href="../sources/${s.id}/">${esc(s.name)}</a>`).join(', ')}</td>
<td><span class="badge ${sourceStatusLabel[worst].badge}">${worst === 'ok' ? 'All sources on schedule' : worst === 'late' ? 'A source is late' : 'A source is not responding'}</span></td></tr>`;
    })
    .join('');
  const body = `
${pageHeader({ eyebrow: 'Coverage', title: 'What the calendar covers', lead: 'AEW launches first. The other promotions follow. This page shows what is in and what is still missing.' })}
<section class="card mb-4" aria-labelledby="grid-h"><div class="card-body">
  <h2 class="h5" id="grid-h">Coverage by promotion and quarter</h2>
  ${coverageGridChart()}
</div></section>
<section class="mb-4" aria-labelledby="promo-h">
  <h2 class="h4" id="promo-h">By promotion</h2>
  <div class="table-responsive"><table class="table align-middle">
    <caption class="visually-hidden">Coverage status, sample event count, sources and freshness for each promotion</caption>
    <thead><tr><th scope="col">Promotion</th><th scope="col">Status</th><th scope="col">Events in the sample</th><th scope="col">Sources</th><th scope="col">Freshness</th></tr></thead>
    <tbody>${rows}</tbody>
  </table></div>
</section>
<section class="row g-3" aria-labelledby="gaps-h">
  <h2 class="h4" id="gaps-h">What we do not cover</h2>
  <div class="col-md-6"><div class="card h-100"><div class="card-body"><h3 class="h6">Not yet</h3><p class="small mb-0">Other promotions, wrestler pages, results and news. These come after the calendar.</p></div></div></div>
  <div class="col-md-6"><div class="card h-100"><div class="card-body"><h3 class="h6">Never</h3><p class="small mb-0">Rumors, ratings from us, predictions and opinion. We report what sources say and cite them.</p></div></div></div>
</section>`;
  return [{ path: 'coverage/', html: page({ path: 'coverage/', title: 'Coverage', description: 'What the calendar covers and what is missing.', nav: 'coverage', body }) }];
}
