import { esc, MOCK_TODAY, MOCK_NOW_HOUR, addDays, shortMD, parseDate, clock12 } from './util.mjs';
import { sourceById } from '../../data/reference.mjs';

let counter = 0;
let rootPath = './';
export function resetIds(root = './') {
  counter = 0;
  rootPath = root;
}
export const nextId = (prefix) => `${prefix}-${++counter}`;

export function observedLabel(src) {
  const total = MOCK_NOW_HOUR * 60 - src.checkedHoursAgo * 60;
  const dayShift = Math.floor(total / (24 * 60));
  const mins = ((total % (24 * 60)) + 24 * 60) % (24 * 60);
  const date = addDays(MOCK_TODAY, dayShift);
  const t = `${String(Math.floor(mins / 60)).padStart(2, '0')}:${String(mins % 60).padStart(2, '0')}`;
  return `${shortMD(date)}, ${parseDate(date).getUTCFullYear()}, ${clock12(t)} ET`;
}

export function cite(sourceIds, field = 'this fact') {
  const ids = [...new Set(sourceIds)].filter((id) => sourceById[id]);
  if (!ids.length) return '';
  const id = nextId('cite');
  const n = ids.length;
  const count = n === 1 ? '1 source' : `${n} sources`;
  const items = ids
    .map((sid) => {
      const s = sourceById[sid];
      return `<span class="cite-item" role="listitem"><a class="cite-source" href="${esc(s.url)}" rel="nofollow noopener" target="_blank">${esc(s.name)}</a><span class="cite-meta"><span>Observed ${esc(observedLabel(s))}</span><a href="${rootPath}sources/${esc(s.id)}/">About this source</a></span></span>`;
    })
    .join('');
  return `<span class="cite"><button type="button" class="cite-marker" popovertarget="${id}" aria-label="Sources for ${esc(field)}: ${count}"><span class="cite-count" aria-hidden="true">${n === 1 ? '' : n}</span></button><span class="cite-popover" popover id="${id}" role="dialog" aria-labelledby="${id}-title"><span class="cite-header"><span class="cite-title" id="${id}-title">${count}</span><button type="button" class="btn-close" popovertarget="${id}" popovertargetaction="hide" aria-label="Close"></button></span><span class="cite-list" role="list">${items}</span></span></span>`;
}

export const citeValue = (html, sourceIds, field) => `<span class="cite-value">${html}${cite(sourceIds, field)}</span>`;

export function citeConflict(values, field) {
  const parts = values.map((v) => `<span class="cite-conflict-value">${v.html}${cite(v.sources, field)}</span>`);
  return `<span class="cite-conflict"><span class="badge text-bg-warning">Conflict</span><span class="visually-hidden">Sources disagree on the ${esc(field)}:</span>${parts.join('<span class="cite-conflict-sep" aria-hidden="true">/</span>')}</span>`;
}
