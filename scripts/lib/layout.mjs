import { esc, longDate, MOCK_TODAY } from './util.mjs';

export const NAV = [
  { key: 'events', href: 'events/', label: 'Calendar' },
  { key: 'subscribe', href: 'subscribe/', label: 'Subscribe' },
  { key: 'conflicts', href: 'conflicts/', label: 'Conflicts' },
  { key: 'changes', href: 'changes/', label: 'What changed' },
  { key: 'sources', href: 'sources/', label: 'Sources' },
  { key: 'coverage', href: 'coverage/', label: 'Coverage' },
];

export const SHOP_URL = 'https://shop.ropebreak.net/';

export const rootFor = (path) => {
  const depth = path.split('/').filter(Boolean).length;
  return depth === 0 ? './' : '../'.repeat(depth);
};

export function adSlot(label = 'Advertisement') {
  return `<aside class="ad-slot" aria-label="${esc(label)}"><span class="ad-slot-label">Ad placeholder</span><span class="ad-slot-note small">Ads load only with JavaScript. Members never see them.</span></aside>`;
}

const SCROLL = [
  ['<div class="table-responsive">', '<div class="table-responsive" tabindex="0" role="region" aria-label="Table, scrolls sideways on small screens">'],
  ['<div class="chart-scroll">', '<div class="chart-scroll" tabindex="0" role="region" aria-label="Chart, scrolls sideways on small screens">'],
];
function enhance(html) {
  for (const [from, to] of SCROLL) html = html.split(from).join(to);
  return html.replace(/<pre class="([^"]*overflow-auto[^"]*)">/g, '<pre class="$1" tabindex="0" role="region" aria-label="Code sample, scrolls sideways on small screens">');
}

export function page({ path, title, description, nav, body, headExtra = '', scripts = [], mainClass = 'container-xxl py-4', wide = false }) {
  const root = rootFor(path);
  const desc = description || 'Broadcast schedules for pro wrestling, with the sources behind every fact.';
  const links = NAV.map((n) => {
    const active = n.key === nav;
    return `<li class="nav-item"><a class="nav-link${active ? ' active' : ''}"${active ? ' aria-current="page"' : ''} href="${root}${n.href}">${n.label}</a></li>`;
  }).join('');
  const scriptTags = scripts.map((s) => `<script src="${root}assets/${s}" defer></script>`).join('\n');
  const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>${esc(title)} | RopeBreak.net (mockup)</title>
<meta name="description" content="${esc(desc)}">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(desc)}">
<meta property="og:type" content="website">
<meta name="robots" content="noindex">
<link rel="icon" href="${root}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="${root}assets/rb-bootstrap.min.css">
<link rel="stylesheet" href="${root}assets/site.css">
${headExtra}
</head>
<body class="d-flex flex-column min-vh-100">
<a class="visually-hidden-focusable btn btn-primary m-2" href="#main">Skip to content</a>
<div class="mock-banner text-bg-warning small" role="region" aria-label="Mockup notice">
  <div class="container-xxl py-1 d-flex flex-wrap column-gap-3 justify-content-between">
    <span><strong>Mockup.</strong> Sample data, not real schedules. Pretend today is ${esc(longDate(MOCK_TODAY))}.</span>
    <a class="link-dark" href="${root}mockups/">All mockup screens</a>
  </div>
</div>
<header>
<nav class="navbar navbar-expand-xl bg-body-tertiary border-bottom" aria-label="Main">
  <div class="container-xxl">
    <a class="navbar-brand" href="${root}"><img src="${root}assets/rb-banner.svg" alt="RopeBreak.net" height="36" width="105"></a>
    <input type="checkbox" class="navbar-toggler-check" id="nav-main">
    <label class="navbar-toggler" for="nav-main">
      <span class="navbar-toggler-icon"></span>
      <span class="visually-hidden">Toggle navigation</span>
    </label>
    <div class="navbar-collapse" id="nav-main-menu">
      <ul class="navbar-nav me-auto mb-2 mb-xl-0">${links}</ul>
      <div class="d-flex flex-wrap gap-2 align-items-center">
        <a class="btn btn-outline-secondary" href="${SHOP_URL}" rel="noopener">Shop</a>
        <a class="btn btn-outline-primary${nav === 'membership' ? ' active' : ''}" href="${root}membership/#sign-in">Sign in</a>
        <a class="btn btn-primary" href="${root}membership/">Join</a>
      </div>
    </div>
  </div>
</nav>
</header>
<main id="main" class="${mainClass} flex-grow-1">
${body}
</main>
<footer class="border-top bg-body-tertiary mt-auto">
  <div class="container-xxl py-4">
    <div class="mb-4">${adSlot('Advertisement above the footer')}</div>
    <div class="row g-4">
      <div class="col-md-5">
        <p class="h5 mb-2">RopeBreak.net</p>
        <p class="text-secondary small mb-0">A calendar of wrestling broadcasts. Every fact shows the sources behind it, and when sources disagree, we show both. We never pick a winner.</p>
      </div>
      <div class="col-6 col-md-3">
        <p class="fw-semibold mb-2">Calendar</p>
        <ul class="list-unstyled small mb-0">
          <li><a href="${root}events/">Broadcast calendar</a></li>
          <li><a href="${root}subscribe/">Subscribe to a feed</a></li>
          <li><a href="${root}changes/">What changed</a></li>
          <li><a href="${root}conflicts/">Conflict explorer</a></li>
        </ul>
      </div>
      <div class="col-6 col-md-4">
        <p class="fw-semibold mb-2">Trust and support</p>
        <ul class="list-unstyled small mb-0">
          <li><a href="${root}sources/">Our sources</a></li>
          <li><a href="${root}coverage/">Coverage</a></li>
          <li><a href="${root}membership/">Membership and invites</a></li>
          <li><a href="${SHOP_URL}" rel="noopener">Shop</a></li>
        </ul>
      </div>
    </div>
    <p class="small text-secondary mt-4 mb-0">Mockup built on <a href="https://github.com/ropebreakreferee/rb-design">rb-design</a>. Sample data only.</p>
  </div>
</footer>
${scriptTags}
</body>
</html>
`;
  return enhance(html);
}

export const pageHeader = ({ eyebrow, title, lead }) => `
<header class="mb-4">
  ${eyebrow ? `<p class="text-secondary text-uppercase small fw-semibold mb-1">${esc(eyebrow)}</p>` : ''}
  <h1 class="display-5 text-marquee">${title}</h1>
  ${lead ? `<p class="lead text-body-secondary mb-0 mw-prose">${lead}</p>` : ''}
</header>`;
