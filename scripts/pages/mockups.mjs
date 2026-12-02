import { esc } from '../lib/util.mjs';
import { page, pageHeader } from '../lib/layout.mjs';
import { calPath } from '../lib/calendar.mjs';

const groups = [
  {
    title: 'Broadcast calendar',
    note: 'R1. Month, week, day and agenda views with filters, the viewer time zone and a mini calendar.',
    items: [
      ['Agenda from today', 'events/', 'Default view'],
      ['Month, December 2026', calPath('month', '2026-12'), 'Overflow popover on Dec 19, cancelled and Time TBA chips'],
      ['Week of Dec 21', calPath('week', '2026-12-21'), 'Timed chips and lanes'],
      ['Day, Dec 27', calPath('day', '2026-12-27'), 'Disputed start time'],
      ['Agenda, week of Dec 28', calPath('agenda', '2026-12-28'), 'Works at 390 px'],
    ],
  },
  {
    title: 'Event detail',
    note: 'R2. Every field cited. Variants for each state a page can be in.',
    items: [
      ['Start time conflict, card changes', 'event/aew-worlds-end-2026/', 'Worlds End'],
      ['Venue conflict', 'event/dynamite-2026-12-09/', 'Dynamite, Dec 9'],
      ['Network conflict', 'event/impact-2026-12-17/', 'iMPACT!, Dec 17'],
      ['Time TBA', 'event/roh-final-battle-2026/', 'Final Battle'],
      ['Cancelled', 'event/nwa-hard-times-2026/', 'Hard Times'],
      ['Taped', 'event/dynamite-2026-12-23/', 'Dynamite, Dec 23'],
      ['Regular weekly show', 'event/dynamite-2026-12-02/', 'Dynamite, today'],
    ],
  },
  {
    title: 'Subscriptions',
    note: 'R3. One ICS feed per promotion and one combined.',
    items: [['Subscribe', 'subscribe/', 'Feed list, rules for Time TBA and disputed times, sample feed']],
  },
  {
    title: 'Trust and sources',
    note: 'Conflicts, changes, sources and coverage.',
    items: [
      ['Conflict explorer', 'conflicts/', 'Open and resolved, chart by source and field'],
      ['What changed', 'changes/', 'Filterable log'],
      ['Sources', 'sources/', 'Freshness table'],
      ['A source', 'sources/tnt-guide/', 'Source detail'],
      ['A late source', 'sources/tbs-guide/', 'Stale warning'],
      ['Coverage', 'coverage/', 'Grid by promotion and quarter'],
    ],
  },
  {
    title: 'Membership, ads and shop',
    note: 'R8. Ad placeholders, the shop link, membership, sign-in and invite links.',
    items: [
      ['Membership', 'membership/', 'Toggle the member preview to hide the ad'],
      ['Home', '', 'Ad placeholder in the footer, shop card'],
    ],
  },
];

export async function pages() {
  const body = `
${pageHeader({ eyebrow: 'Mockups', title: 'All mockup screens', lead: 'Every page here is built from rb-design with sample data. Each group maps to a Phase 1 requirement.' })}
<div class="row g-4">${groups
    .map(
      (g) => `<section class="col-md-6" aria-labelledby="g-${g.title.replace(/\W+/g, '-')}"><div class="card h-100"><div class="card-body">
  <h2 class="h5" id="g-${g.title.replace(/\W+/g, '-')}">${esc(g.title)}</h2>
  <p class="small text-secondary">${esc(g.note)}</p>
  <ul class="list-unstyled mb-0">${g.items.map(([l, h, n]) => `<li class="mb-2"><a href="../${h}">${esc(l)}</a><span class="d-block small text-secondary">${esc(n)}</span></li>`).join('')}</ul>
</div></div></section>`,
    )
    .join('')}</div>`;
  return [{ path: 'mockups/', html: page({ path: 'mockups/', title: 'All mockup screens', description: 'Index of every mockup screen.', nav: '', body }) }];
}
