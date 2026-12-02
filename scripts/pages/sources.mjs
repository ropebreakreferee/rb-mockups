import { esc, midDate, clock12 } from '../lib/util.mjs';
import { events, changes } from '../../data/events.mjs';
import { promotions, sources, sourceStatusLabel } from '../../data/reference.mjs';
import { page, pageHeader } from '../lib/layout.mjs';
import { observedLabel, resetIds } from '../lib/cite.mjs';
import { conflictMatrix } from '../lib/charts.mjs';

const badge = (s) => `<span class="badge ${sourceStatusLabel[s.status].badge}">${sourceStatusLabel[s.status].text}</span>`;
const promoBadges = (s) => s.promos.map((p) => `<span class="badge text-bg-${promotions[p].color}">${promotions[p].name}</span>`).join(' ');
const hours = (n) => (n === 1 ? '1 hour ago' : `${n} hours ago`);

function indexPage() {
  const rows = sources
    .map(
      (s) => `<tr>
<th scope="row"><a href="${s.id}/">${esc(s.name)}</a><span class="d-block small text-secondary fw-normal">${esc(s.host)}</span></th>
<td>${esc(s.kind)}</td>
<td>${promoBadges(s)}</td>
<td>${esc(s.cadence)}</td>
<td>${hours(s.checkedHoursAgo)}</td>
<td>${badge(s)}</td></tr>`,
    )
    .join('');
  const body = `
${pageHeader({ eyebrow: 'Sources', title: 'Who we read', lead: 'RopeBreak.net reports what approved public sources say, and says where each fact came from. Only sources on this list can add facts.' })}
<div class="row g-4">
  <div class="col-lg-9">
    <div class="table-responsive"><table class="table align-middle">
      <caption class="visually-hidden">Approved sources, with kind, promotions, check schedule, last check and status</caption>
      <thead><tr><th scope="col">Source</th><th scope="col">Kind</th><th scope="col">Promotions</th><th scope="col">Checked</th><th scope="col">Last check</th><th scope="col">Status</th></tr></thead>
      <tbody>${rows}</tbody>
    </table></div>
  </div>
  <div class="col-lg-3">
    <div class="card"><div class="card-body">
      <h2 class="h5">How sources are used</h2>
      <ul class="small ps-3 mb-0">
        <li>We read public pages and keep facts, not copy.</li>
        <li>Every fact links back to the page it came from.</li>
        <li>We never rank sources against each other.</li>
        <li>Late or unreachable sources are flagged here and on the pages they back.</li>
      </ul>
    </div></div>
    <p class="small mt-3"><a href="../coverage/">See what is covered</a></p>
  </div>
</div>`;
  return { path: 'sources/', html: page({ path: 'sources/', title: 'Sources', description: 'Approved sources and their freshness.', nav: 'sources', body }) };
}

function detailPage(s) {
  resetIds('../../');
  const backed = events.filter((e) => Object.values(e.claims).some((cl) => cl.some((c) => c.sources.includes(s.id))));
  const upcoming = backed.filter((e) => e.date >= '2026-12-02').slice(0, 6);
  const { open } = conflictMatrix();
  const inConflict = open.filter(({ cf }) => cf.claims.some((c) => c.sources.includes(s.id)));
  const recent = changes.filter((c) => c.sources.includes(s.id)).slice(0, 4);
  const st = sourceStatusLabel[s.status];
  const stale = s.status !== 'ok' ? `<div class="alert alert-${s.status === 'late' ? 'warning' : 'danger'}" role="status"><strong>${st.text}.</strong> ${s.status === 'late' ? 'This source has not been checked on its usual schedule. Facts from it may be out of date.' : 'This source did not respond on the last attempts. Facts from it are kept and marked as last confirmed ' + hours(s.checkedHoursAgo) + '.'}</div>` : '';
  const body = `
<nav aria-label="Breadcrumb"><ol class="breadcrumb"><li class="breadcrumb-item"><a href="../../sources/">Sources</a></li><li class="breadcrumb-item active" aria-current="page">${esc(s.name)}</li></ol></nav>
${pageHeader({ eyebrow: s.kind, title: esc(s.name), lead: `${esc(s.host)}` })}
${stale}
<div class="row g-4">
  <div class="col-lg-8">
    <section class="card mb-4"><div class="card-body">
      <h2 class="h5">What we take from it</h2>
      <p class="small text-secondary">Facts only, each linked back to this source.</p>
      <p class="mb-0">${s.fields.map((f) => `<span class="badge text-bg-secondary me-1">${esc(f)}</span>`).join('')}</p>
    </div></section>
    <section class="card mb-4"><div class="card-body">
      <h2 class="h5">Upcoming events it backs</h2>
      <ul class="list-group list-group-flush">${upcoming.map((e) => `<li class="list-group-item d-flex justify-content-between gap-2"><a href="../../event/${e.slug}/">${esc(e.title)}</a><span class="small text-secondary text-nowrap">${esc(midDate(e.date))}</span></li>`).join('') || '<li class="list-group-item">None listed.</li>'}</ul>
      <p class="small text-secondary mt-2 mb-0">${backed.length} events in the sample data cite this source.</p>
    </div></section>
    <section class="card"><div class="card-body">
      <h2 class="h5">Recent changes it reported</h2>
      <ul class="list-group list-group-flush">${recent.map((c) => `<li class="list-group-item">${esc(c.text)} <span class="small text-secondary">on ${esc(midDate(c.at.slice(0, 10)))}</span></li>`).join('') || '<li class="list-group-item">None lately.</li>'}</ul>
    </div></section>
  </div>
  <div class="col-lg-4">
    <section class="card mb-4"><div class="card-body">
      <h2 class="h5">Freshness</h2>
      <table class="table table-sm fact-table mb-0"><tbody>
        <tr><th scope="row">Status</th><td>${badge(s)}</td></tr>
        <tr><th scope="row">Checked</th><td>${esc(s.cadence)}</td></tr>
        <tr><th scope="row">Last check</th><td>${hours(s.checkedHoursAgo)}<span class="d-block small text-secondary">${esc(observedLabel(s))}</span></td></tr>
        <tr><th scope="row">Promotions</th><td>${promoBadges(s)}</td></tr>
      </tbody></table>
    </div></section>
    <section class="card mb-4"><div class="card-body">
      <h2 class="h5">Conflicts</h2>
      <p class="small mb-2">${inConflict.length ? `Takes part in ${inConflict.length} open ${inConflict.length === 1 ? 'conflict' : 'conflicts'}. That does not mean it is wrong.` : 'Not part of any open conflict.'}</p>
      ${inConflict.length ? `<ul class="small ps-3 mb-2">${inConflict.map(({ e, cf }) => `<li><a href="../../event/${e.slug}/">${esc(e.title)}</a>, ${cf.field === 'start' ? 'start time' : cf.field}</li>`).join('')}</ul>` : ''}
      <a class="small" href="../../conflicts/">Conflict explorer</a>
    </div></section>
    <a class="btn btn-outline-primary w-100" href="${esc(s.url)}" rel="nofollow noopener" target="_blank">Visit ${esc(s.host)}</a>
    <p class="small text-secondary mt-2">Archived copies of pages are kept for review and are not shown publicly.</p>
  </div>
</div>`;
  return { path: `sources/${s.id}/`, html: page({ path: `sources/${s.id}/`, title: s.name, description: `About ${s.name} as a source.`, nav: 'sources', body }) };
}

export async function pages() {
  return [indexPage(), ...sources.map(detailPage)];
}
