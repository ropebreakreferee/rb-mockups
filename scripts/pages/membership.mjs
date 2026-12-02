import { page, pageHeader } from '../lib/layout.mjs';

const check = '<span aria-label="Yes">Yes</span>';
const rows = [
  ['Broadcast Calendar, conflicts and citations', 'Yes', 'Yes', true],
  ['Per-promotion and combined calendar feeds', 'Yes', 'Yes', true],
  ['Ads', 'Shown', 'None', true],
  ['Comments', 'Read', 'Read and post', false],
  ['Personal calendar feed', 'No', 'Yes', false],
  ['Saved views and advanced filters', 'No', 'Yes', false],
  ['Shop discount at shop.ropebreak.net', 'No', 'Yes', false],
];

export async function pages() {
  const table = rows
    .map(([f, v, m, now]) => `<tr><th scope="row">${f}</th><td>${v}</td><td>${m}</td><td>${now ? '<span class="badge text-bg-success">At launch</span>' : '<span class="badge text-bg-secondary">After launch</span>'}</td></tr>`)
    .join('');

  const body = `
${pageHeader({ eyebrow: 'Membership', title: 'Ad-free for $4 a month', lead: 'The calendar, feeds and citations stay free for everyone. Membership turns the ads off. More member features follow after launch.' })}
<div class="form-check form-switch mb-4 p-3 border rounded">
  <input class="form-check-input ms-0 me-2 float-none" type="checkbox" role="switch" id="preview-member">
  <label class="form-check-label" for="preview-member"><strong>Preview this page as a member.</strong> Hides the ad placeholder below and shows the member badge.</label>
</div>
<div class="row g-4">
  <div class="col-lg-8">
    <section class="mb-4" aria-labelledby="compare-h">
      <h2 class="h4" id="compare-h">Visitors and members</h2>
      <div class="table-responsive"><table class="table align-middle">
        <caption class="visually-hidden">Features for visitors and members, with when each is available</caption>
        <thead><tr><th scope="col">Feature</th><th scope="col">Visitor (free)</th><th scope="col">Member</th><th scope="col">Available</th></tr></thead>
        <tbody>${table}</tbody>
      </table></div>
      <p class="small text-secondary">A member whose payment lapses keeps their login but sees ads and cannot post or rate.</p>
    </section>
    <section class="card mb-4" aria-labelledby="invite-h"><div class="card-body">
      <h2 class="h4" id="invite-h">Joined through an invite link</h2>
      <ol>
        <li>The owner creates a private link for one person and sends it by message, DM or email.</li>
        <li>Opening the link lets that person sign up as a member without paying, with a verified badge.</li>
        <li>Each link works once, can expire and can be revoked. Revoking removes the membership and the badge.</li>
      </ol>
      <form class="row g-2 align-items-end" action="#invite-h" onsubmit="return false">
        <div class="col-sm-8"><label class="form-label" for="invite-code">Invite code</label><input class="form-control" id="invite-code" name="code" autocomplete="off" placeholder="Paste your invite code" inputmode="text"></div>
        <div class="col-sm-4"><button class="btn btn-primary w-100" type="submit">Redeem</button></div>
        <p class="small text-secondary mb-0">Mockup form. Nothing is sent.</p>
      </form>
    </div></section>
  </div>
  <div class="col-lg-4">
    <section class="card mb-4" id="sign-in" aria-labelledby="sign-h"><div class="card-body">
      <h2 class="h4" id="sign-h">Sign in <span class="badge text-bg-success member-only">Member</span></h2>
      <form onsubmit="return false" action="#sign-in">
        <div class="mb-3"><label class="form-label" for="email">Email</label><input class="form-control" id="email" type="email" autocomplete="email"></div>
        <div class="mb-3"><label class="form-label" for="pw">Password</label><input class="form-control" id="pw" type="password" autocomplete="current-password"></div>
        <button class="btn btn-primary w-100" type="submit">Sign in</button>
      </form>
      <p class="small text-secondary mt-2 mb-0">Mockup form. Nothing is sent.</p>
    </div></section>
    <section class="card" aria-labelledby="join-h"><div class="card-body">
      <h2 class="h5" id="join-h">Become a member</h2>
      <p class="small">$4 a month. Cancel any time.</p>
      <button class="btn btn-primary w-100" type="button" disabled>Join (mockup)</button>
    </div></section>
  </div>
</div>`;
  return [{ path: 'membership/', html: page({ path: 'membership/', title: 'Membership', description: 'Ad-free membership and invite links.', nav: 'membership', body }) }];
}
