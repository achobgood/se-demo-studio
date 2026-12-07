// Attach to this job's dedicated, signed-in Chrome over the DevTools protocol (never launch a second browser
// on the same profile). Settings come from job.json: chrome_port, app_url (landing page), app_match (a URL
// fragment that identifies the product tab), theme ("light" | "dark" | null), sso (true: never open a new tab;
// adopt the signed-in one with ADOPT=<part of its address>), guard (write blocking, capture/guard.js), deny_click
// (regexes for control names a click refuses unless the call passes { allowDanger: true }), own_tab (see connect).
const path = require('path');
const fs = require('fs');
const crypto = require('crypto');
const JOB = path.resolve(__dirname, '..');
function studio() { let d = JOB; while (d !== path.dirname(d)) { if (fs.existsSync(path.join(d, '.demo-studio'))) return d; d = path.dirname(d); } throw new Error('studio root (.demo-studio) not found'); }
const NM = path.join(studio(), 'toolkit', 'node_modules');
const { chromium } = require(path.join(NM, 'playwright-core'));
const ffmpeg = require(path.join(NM, 'ffmpeg-static'));
const CFG = JSON.parse(fs.readFileSync(path.join(JOB, 'job.json'), 'utf8'));
const PORT = CFG.chrome_port || 9333;
const HIDE_CSS = `*::-webkit-scrollbar{display:none!important;width:0!important;height:0!important} html,body,*{scrollbar-width:none!important}`;
const sleep = ms => new Promise(r => setTimeout(r, ms));
// An address safe to print: blanks query values and drops a #fragment whose keys look like a token, code, or session,
// since a cross-launch address can carry a sign-in token (#cl_token=...) (L115). scrub() does it to every address in a text.
const SECRET_KEY = /token|code|session|secret|password|passwd|auth|assertion|saml|ticket|sig|key|jwt|credential/i;
function safeUrl(u) {
  let x; try { x = new URL(u); } catch (e) { return String(u); }
  for (const k of [...new Set(x.searchParams.keys())]) if (SECRET_KEY.test(k)) x.searchParams.set(k, 'REMOVED');
  if (x.hash && /=/.test(x.hash) && x.hash.slice(1).split(/[&?]/).some(p => SECRET_KEY.test(p.split('=')[0]))) x.hash = 'REMOVED';
  return x.toString();
}
const scrub = t => String(t).replace(/https?:\/\/[^\s"'<>]+/g, safeUrl);
// Before attaching, check every tab on its own socket (capture/tabs.js): Playwright attaches to all tabs, so one dead
// tab would stall this call and every other agent's. A failing tab is first brought to the front (Chrome freezes
// long-hidden tabs, which then fail the check while healthy); one that still fails, and again 20 s later, is closed
// and named in STATUS.md (its owner reopens or re-adopts its tab); DEAD_TAB=keep refuses instead of closing (L122).
// opts.tag (or TAG) names the caller's tab, which gets the focus back after a wake. With "own_tab": true in job.json
// and a tag, Playwright attaches to that tab only (capture/owntab.js), so another agent's hung tab cannot stall it.
async function connect(opts = {}) {
  const T = require('./tabs');
  try {
    const dead = await T.clearDead({ keep: process.env.DEAD_TAB === 'keep', focusTag: opts.tag || process.env.TAG || '' });
    for (const t of dead) status(`${process.env.DEAD_TAB === 'keep' ? 'DEAD TAB' : 'DEAD TAB CLOSED'}: ${t.id.slice(0, 8)} ${t.tag || 'untagged'} ${t.host} stopped answering and blocked every browser call`);
    if (dead.length && process.env.DEAD_TAB === 'keep') throw new Error('dead tab left open (DEAD_TAB=keep); close it with node capture/tabs.js --close-dead');
  } catch (e) { if (/DEAD_TAB=keep/.test(e.message)) throw e; console.log('tab check skipped:', e.message); }
  let browser, err, url = 'http://127.0.0.1:' + PORT; const tag = opts.tag || process.env.TAG;
  if (CFG.own_tab && tag) { try { url = await require('./owntab').endpoint({ port: PORT, tag, adopt: process.env.ADOPT }); } catch (e) { console.log('own-tab connect skipped:', e.message); } }
  for (let i = 0; i < 6; i++) { try { browser = await chromium.connectOverCDP(url); break; } catch (e) { err = e; await sleep(2500); } }
  if (!browser) throw new Error(`No Chrome on port ${PORT}. Start it with scripts/chrome.sh <job> and sign in. (${err && err.message})`);
  const ctx = browser.contexts()[0];
  const page = ctx.pages().find(p => CFG.app_match && p.url().includes(CFG.app_match)) || ctx.pages().find(p => /^https:/.test(p.url()));
  return { browser, ctx, page };
}
// Capture at 1920x1080 CSS pixels and device scale 2, so push-ins stay sharp; hide scrollbars; pin the theme.
async function setup(page) {
  const cdp = await page.context().newCDPSession(page);
  await cdp.send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 2, mobile: false });
  if (CFG.theme) await cdp.send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: CFG.theme }] }).catch(() => {});
  try { await page.addStyleTag({ content: HIDE_CSS }); } catch (e) {}
  return cdp;
}
// Sign-in screens are never captured. Returns why the page looks like a sign-in, SSO, password, or one-time-code
// page, or '' if it does not. SIGNIN_GUARD=off only for an owner-approved page with a masked secret field that is
// not a sign-in.
// It errs toward stopping: a false alarm costs a rerun, a miss records someone's sign-in.
const SIGNIN_URL = /^https?:\/\/((login|signin|sso|auth|accounts|idp|id|cloudsso)[.-]|[^/?#]*\.(okta|oktapreview|duosecurity|auth0)\.com(?=[/:?#]|$))|\/(login|log-in|signin|sign-in|logon|authorize|saml2?|sso|adfs|as\/authorization)(?=[/?#.]|$)/i;
async function signInReason(page) {
  if (process.env.SIGNIN_GUARD === 'off') return '';
  let u = ''; try { u = page.url(); } catch (e) {}
  if (SIGNIN_URL.test(u)) return 'sign-in URL ' + safeUrl(u).split('?')[0];
  // A password or code field, an email-first step (the page's only input asks for a username or email), or a
  // sign-in or verification page title (push and multi-factor pages often have no input at all).
  const why = await page.evaluate(() => {
    const vis = e => e.getClientRects().length > 0;
    if ([...document.querySelectorAll('input[type=password], input[autocomplete="one-time-code"]')].some(vis)) return 'password or one-time-code field';
    const ins = [...document.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=submit]):not([type=button]), textarea')].filter(vis);
    const e = ins[0];
    if (ins.length === 1 && (e.type === 'email' || /username|email/i.test(e.autocomplete || '') || /^(user(name)?|e?mail|login|identifier|loginfmt|j_username)$/i.test(e.name || e.id || ''))) return 'username or email sign-in field';
    if (/\b(sign[ -]?in|log[ -]?in|single sign-on|verify (it's|its|your identity)|two-factor|multi-factor)\b/i.test(document.title)) return 'sign-in page title';
    return '';
  }).catch(() => '');
  return why ? why + ' on ' + safeUrl(u).split('?')[0] : '';
}
// Print a marker line and append it with a timestamp to STATUS.md, which the supervisor watches (L75).
function status(line) {
  console.log(line);
  const d = new Date(), p = n => String(n).padStart(2, '0');
  const ts = `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())}`;
  try { fs.appendFileSync(path.join(JOB, 'STATUS.md'), `${ts} ${line}\n`); } catch (e) {}
}
// Screenshot with a raw-CDP fallback (Playwright screenshots can hang on "waiting for fonts"). Warns when the file is
// byte-identical to the previous screenshot in the same tab: the page did not change (a wheel over a part that does not
// scroll, a click that missed), so it is no evidence of a change (L116).
async function shot(page, name, dir) {
  const why = await signInReason(page);
  if (why) { status(`LOGIN NEEDED: screenshot "${name}" not taken, the page looks like a sign-in page (${why})`); return null; }
  const f = path.join(dir || path.join(JOB, 'capture', 'explore'), name + '.png');
  fs.mkdirSync(path.dirname(f), { recursive: true });
  try { await page.screenshot({ path: f, timeout: 15000 }); }
  catch (e) { const s = await page.context().newCDPSession(page); const r = await s.send('Page.captureScreenshot', { format: 'png' }); fs.writeFileSync(f, Buffer.from(r.data, 'base64')); }
  try {
    const h = crypto.createHash('md5').update(fs.readFileSync(f)).digest('hex'), tag = await page.evaluate(() => window.name).catch(() => '?');
    const sf = path.join(JOB, 'capture', '.last_shots.json'); let last = {}; try { last = JSON.parse(fs.readFileSync(sf, 'utf8')); } catch (e) {}
    if (last[tag] && last[tag].h === h) console.log(`WARNING ${path.basename(f)} is identical to the previous screenshot in this tab (${last[tag].f}): the page did not change`);
    last[tag] = { h, f: path.basename(f) }; fs.writeFileSync(sf, JSON.stringify(last));
  } catch (e) {}
  return f;
}
// Visible text including open shadow roots (chat and assistant panels often live in shadow DOM, which
// document.body.innerText misses). The argument is n, or { n, visibleOnly: true } to keep only what the viewer can see:
// it skips elements with no box, hidden, transparent, aria-hidden, or inert, and boxes wholly outside the window, such
// as a collapsed side panel whose text page text would otherwise include (L116). C.dtext(page, n, opts) wraps it.
const DTEXT = a => { const n = typeof a === 'number' ? a : (a && a.n) || 20000, vo = !!(a && a.visibleOnly);
  const gone = (c, st) => { if (st.display === 'contents') return false; if (st.opacity === '0' || c.getAttribute('aria-hidden') === 'true' || c.hasAttribute('inert') || !c.getClientRects().length) return true;
    const b = c.getBoundingClientRect(); return ((b.width === 0 || b.height === 0) && /hidden|clip/.test(st.overflow)) || b.right <= 0 || b.bottom <= 0 || b.left >= innerWidth || b.top >= innerHeight; };
  const out = []; const walk = (r, show) => { for (const c of r.childNodes) { if (c.nodeType === 3) { if (show) out.push(c.textContent); } else if (c.nodeType === 1) { const st = getComputedStyle(c); if (st.display === 'none') continue; if (vo && gone(c, st)) continue; const v = !vo || st.visibility === 'visible'; if (c.shadowRoot) walk(c.shadowRoot, v); walk(c, v); if (/^(DIV|P|LI|TR|H\d|BR|SECTION)$/.test(c.tagName)) out.push('\n'); } } }; walk(document.body, true); return out.join('').replace(/\n\s*\n+/g, '\n').slice(-n); };
const dtext = (page, n = 20000, opts = {}) => page.evaluate(DTEXT, typeof n === 'object' ? { n: 20000, ...n } : { n, ...opts });
// Find (or create) the tab tagged with window.name === tag, so parallel agents never share a tab.
// With no such tab: ADOPT=<address fragment> (or opts.adoptUrl) tags the open untagged tab whose address contains
// it, in place with no page load. With sso: true in job.json a new tab is refused (it would land on the sign-in page).
async function tagged(ctx, tag, opts = {}) {
  const page = await findOrMakeTagged(ctx, tag, opts);
  // Record which tab this tag owns, so capture/tabs.js can name the owner if the tab later stops answering (L122).
  try { const s = await ctx.newCDPSession(page); const { targetInfo } = await s.send('Target.getTargetInfo'); require('./tabs').remember(targetInfo.targetId, tag); await s.detach(); } catch (e) {}
  return page;
}
async function findOrMakeTagged(ctx, tag, opts) {
  const tabs = [];
  for (const p of ctx.pages()) { let n = '?'; try { n = await p.evaluate(() => window.name); } catch (e) {} if (n === tag) return p; tabs.push({ p, n }); }
  const open = () => tabs.map(t => `  ${safeUrl(t.p.url()).slice(0, 80)}  tag ${JSON.stringify(t.n)}`).join('\n') || '  (none)';
  const frag = opts.adoptUrl || process.env.ADOPT;
  if (frag) {
    const t = tabs.find(t => t.n === '' && t.p.url().includes(frag));
    if (!t) throw new Error(`no untagged tab whose address contains "${frag}" to adopt as "${tag}". Open tabs:\n${open()}`);
    await t.p.evaluate(x => { window.name = x; }, tag);
    console.log(`adopted ${safeUrl(t.p.url()).slice(0, 100)} as "${tag}"`); return t.p;
  }
  if (CFG.sso) throw new Error(`no tab tagged "${tag}" and job.json has sso: true, so no new tab is opened: a new tab would land on the sign-in page. Adopt the signed-in tab instead: ADOPT=<part of the signed-in tab's address> node capture/tab.js ${tag} '...'\nOpen tabs:\n${open()}`);
  const page = await ctx.newPage();
  await page.goto(CFG.app_url, { waitUntil: 'domcontentloaded' });
  await page.evaluate(t => { window.name = t; }, tag); await sleep(6000);
  return page;
}
// Clicks that cannot hit the wrong control (L114). exactlyOne finds the element by role and exact accessible name, prints
// it with its ancestors, and refuses when none or more than one matches (a loose selector once matched a product tag
// and a chip that sent a question). safeClick clicks it, refusing a name on job.json deny_click unless opts.allowDanger.
// dangerAt(page, x, y) is the deny check for a click by position: the names of the element under the point, up to its
// nearest clickable ancestor. Write deny_click entries as anchored regexes, e.g. "^Try again$".
const denyList = () => (CFG.deny_click || []).map(s => new RegExp(s, 'i'));
const NAMES_AT = ([x, y]) => {
  let e = document.elementFromPoint(x, y);
  while (e && e.shadowRoot) { const i = e.shadowRoot.elementFromPoint(x, y); if (!i || i === e) break; e = i; }
  const CLICKABLE = 'a,button,input,select,textarea,summary,[role=button],[role=link],[role=menuitem],[role=tab],[role=option],[role=checkbox],[role=radio],[role=switch],[onclick]';
  const levels = [];
  for (let n = e, d = 0; n && d < 8; d++, n = n.parentElement || (n.getRootNode().host || null)) {
    levels.push([n.getAttribute('aria-label'), n.getAttribute('title'), n.value, n.innerText].filter(v => typeof v === 'string' && v.trim()).map(v => v.trim().slice(0, 200)));
    if (n.matches(CLICKABLE)) return levels.flat();
  }
  return levels.length ? levels[0] : [];
};
async function dangerAt(page, x, y) {
  const pats = denyList(); if (!pats.length) return '';
  const names = await page.evaluate(NAMES_AT, [x, y]).catch(() => []);
  for (const nm of names) for (const p of pats) if (p.test(nm)) return `"${nm.split('\n')[0].slice(0, 60)}" is on the deny list (job.json deny_click ${p})`;
  return '';
}
const DESCRIBE = e => { const out = [];
  for (let n = e, d = 0; n && d < 4; d++, n = n.parentElement || (n.getRootNode().host || null))
    out.push(n.tagName.toLowerCase() + (n.getAttribute('role') ? `[role=${n.getAttribute('role')}]` : '') + ` "${(n.getAttribute('aria-label') || n.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 50)}"`);
  return out.join(' < '); };
async function exactlyOne(page, role, name) {
  const loc = page.getByRole(role, { name, exact: true }); const n = await loc.count();
  const desc = i => loc.nth(i).evaluate(DESCRIBE).catch(() => '?');
  if (n !== 1) { const seen = []; for (let i = 0; i < Math.min(n, 5); i++) seen.push('  ' + await desc(i));
    throw new Error(`safeClick refused: ${n} elements with role ${role} and exact name "${name}"${seen.length ? ':\n' + seen.join('\n') : ''}`); }
  console.log(`safeClick ${role} "${name}": ${await desc(0)}`); return loc;
}
async function safeClick(page, role, name, opts = {}) {
  const loc = await exactlyOne(page, role, name);
  const bad = opts.allowDanger ? null : denyList().find(p => p.test(name));
  if (bad) throw new Error(`safeClick refused: "${name}" is on the deny list (job.json deny_click ${bad}); pass { allowDanger: true } only for a change the brief allows`);
  await loc.click(); return loc;
}
module.exports = { connect, setup, shot, status, tagged, signInReason, SIGNIN_URL, DTEXT, dtext, safeUrl, scrub, dangerAt, exactlyOne, safeClick, ffmpeg, HIDE_CSS, CFG, JOB, PORT, sleep };
