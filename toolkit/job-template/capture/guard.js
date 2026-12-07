// Block the product's write requests while you look, so exploring cannot change a shared tenant (L113).
// tab.js and rec.js arm it on every run when job.json has "guard"; GUARD=off skips it for one run (a change the brief
// or the owner allows). In code: const { guardWrites } = require('./guard'); const g = await guardWrites(page, { allow });
// job.json "guard": { "scope": "<regex: addresses that are the product's own>", "allow": ["<regex>", ...] }
//   scope defaults to addresses containing app_match. Every request in scope whose method is not GET, HEAD, or OPTIONS
//   is aborted and printed as "BLOCKED <method> <address>", unless it matches allow (a list query the page needs that
//   happens to be a POST). Sign-in and token requests always pass, and so does every page load.
// It arms only on a loaded page that is not a sign-in page (a block armed before the page loaded once sent the tab to
// an access-request page), pauses while the tab loads a new document (a return from another product's tab reloads
// the app), and arms again once that page has loaded and is not a sign-in page.
// A block is not a neutral observer: the app may treat a blocked update as a failure and leave a record half done. Do
// not open an item whose first open starts server work (an analysis, a run), even with the guard armed.
const C = require('./cdp');
const READ = /^(GET|HEAD|OPTIONS)$/i;
const AUTH = /\/(oauth2?|token|refresh|login|logout|auth|saml2?|sso)(?=[/?#.]|$)/i;
const re = s => s instanceof RegExp ? s : new RegExp(s, 'i');
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
function rules(opts = {}) {
  const g = C.CFG.guard || {};
  return { scope: re(opts.scope || g.scope || esc(C.CFG.app_match || '')), allow: [...(g.allow || []), ...(opts.allow || [])].map(re) };
}
// 'block' or 'pass' for one request { method, url, navigation }, given whether the guard is armed
function decide(q, armed, r) {
  if (!armed || q.navigation || READ.test(q.method) || !r.scope.test(q.url)) return 'pass';
  if (C.SIGNIN_URL.test(q.url) || AUTH.test(q.url) || r.allow.some(a => a.test(q.url))) return 'pass';
  return 'block';
}
async function guardWrites(page, opts = {}) {
  const r = rules(opts), g = { armed: false, blocked: [] };
  const where = () => C.safeUrl(page.url()).split('?')[0];
  const ready = async () => { await page.waitForLoadState('load', { timeout: opts.timeout ?? 30000 }).catch(() => {});
    await C.sleep(opts.settle ?? 3000); return C.signInReason(page); };
  const why = await ready();
  if (why) throw new Error(`guard not armed: the page looks like a sign-in page (${why}). Sign in off camera, then rerun.`);
  await page.route(u => r.scope.test(String(u)), async route => {
    const q = route.request(), m = q.method(), u = q.url();
    if (decide({ method: m, url: u, navigation: q.isNavigationRequest() }, g.armed, r) === 'pass') return route.continue().catch(() => {});
    const line = `${m} ${C.safeUrl(u).split('?')[0]}`; g.blocked.push(line); console.log('BLOCKED ' + line);
    return route.abort('blockedbyclient').catch(() => {});
  });
  page.on('request', q => { if (g.armed && q.isNavigationRequest() && q.frame() === page.mainFrame()) { g.armed = false; console.log(`guard paused while a new page loads (${C.safeUrl(q.url()).split('?')[0]})`); } });
  page.on('load', async () => { const why = await ready(); if (why) { console.log(`guard paused: ${why}`); return; }
    if (!g.armed) { g.armed = true; console.log(`guard armed again on ${where()}`); } });
  g.armed = true;
  console.log(`guard armed on ${where()}: writes matching ${r.scope} are blocked${r.allow.length ? ' except ' + r.allow.join(', ') : ''}`);
  return g;
}
module.exports = { guardWrites, decide, rules };
