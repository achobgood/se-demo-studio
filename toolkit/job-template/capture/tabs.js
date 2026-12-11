// Tab health for the job's shared Chrome, over raw DevTools sockets, one tab at a time (L122).
// Playwright's connect attaches to every open tab, so one tab that stops answering (a hung renderer) stalls every
// browser call from every agent. This checks each page tab on its own with a short timeout, so a dead tab is named
// instead of freezing everyone. cdp.js connect() runs it first and closes a tab that stays dead (see there).
// A tab Chrome froze in the background fails the same check while healthy: on 2026-12-07, six of seven tabs timed out
// until each was brought to the front, then kept answering. So a failing tab is first activated and rechecked, and
// only one that still fails is treated as dead; focus then goes back to the caller's tab (L122).
// It also keeps the explorer limit: claim() gives a tag one of job.json max_explorers slots (default 4), and
// closeTagged() closes a tag's tab and frees its slot (tab.js runs both).
// usage (from the job folder): node capture/tabs.js            list tabs: id, ok or DEAD, tag, host
//                              node capture/tabs.js --close-dead   also close tabs dead on two checks 20 s apart
// Addresses are printed as host only (cross-launch addresses can carry a sign-in token).
const path = require('path');
const fs = require('fs');
const JOB = path.resolve(__dirname, '..');
const CFG = JSON.parse(fs.readFileSync(path.join(JOB, 'job.json'), 'utf8'));
const PORT = CFG.chrome_port || 9333;
const REG = path.join(JOB, 'capture', '.tabs.json');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const host = u => { try { return new URL(u).host || u.split(':')[0]; } catch (e) { return String(u).split(/[?#]/)[0].slice(0, 40); } };
const registry = () => { try { return JSON.parse(fs.readFileSync(REG, 'utf8')); } catch (e) { return {}; } };
const ADOPTED = path.join(JOB, 'capture', '.adopted.json');
const adoptedIds = () => { try { return JSON.parse(fs.readFileSync(ADOPTED, 'utf8')); } catch (e) { return []; } };
// Remember which tag owns which tab, so a dead tab (whose window.name can no longer be read) can still be named, and
// which tabs were adopted (open before a tag took them, such as the owner's signed-in tab), which closeTagged keeps.
function remember(targetId, tag, adopted) {
  if (!targetId || !tag) return; const r = registry(); r[targetId] = tag;
  try { fs.writeFileSync(REG, JSON.stringify(r)); } catch (e) {}
  const a = adoptedIds(); if (adopted && !a.includes(targetId)) try { fs.writeFileSync(ADOPTED, JSON.stringify([...a, targetId])); } catch (e) {}
}
// One tab: evaluate an expression (window.name unless given) over its own socket. 'ok' with the value, or 'DEAD' on
// timeout or socket error.
function probe(t, ms, expression = 'window.name') {
  return new Promise(res => {
    let ws; const done = (state, tag) => { clearTimeout(to); try { ws.close(); } catch (e) {} res({ state, tag }); };
    const to = setTimeout(() => done('DEAD', null), ms);
    try { ws = new WebSocket(t.webSocketDebuggerUrl); } catch (e) { return done('DEAD', null); }
    ws.onopen = () => ws.send(JSON.stringify({ id: 1, method: 'Runtime.evaluate', params: { expression, returnByValue: true } }));
    ws.onmessage = m => { let v = null; try { const d = JSON.parse(m.data); if (d.id !== 1) return; v = d.result && d.result.result ? d.result.result.value : null; } catch (e) {} done('ok', v); };
    ws.onerror = () => done('DEAD', null);
  });
}
// Every page tab with its state, tag, and whether it is the visible tab of its window. Returns null when this Node has
// no built-in WebSocket (Node 22 or later has one).
async function health(ms = 5000) {
  if (typeof WebSocket === 'undefined') return null;
  const list = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
  const reg = registry(), out = [];
  for (const t of list.filter(t => t.type === 'page' && t.webSocketDebuggerUrl)) {
    const r = await probe(t, ms, '[window.name, document.visibilityState]'), v = Array.isArray(r.tag) ? r.tag : [];
    out.push({ id: t.id, state: r.state, tag: v[0] || reg[t.id] || '', visible: v[1] === 'visible', host: host(t.url), url: t.url, ws: t.webSocketDebuggerUrl });
  }
  return out;
}
const activate = id => fetch(`http://127.0.0.1:${PORT}/json/activate/${id}`).catch(() => {});
async function closeTab(id) { await fetch(`http://127.0.0.1:${PORT}/json/close/${id}`).catch(() => {}); }
// Tabs that fail the check, still fail after being brought to the front, and fail again `wait` later; closes them
// unless keep. focusTag names the caller's tab, brought back to the front after any wake (else the tab that was
// visible before). Returns the tabs it found dead the last time.
async function clearDead({ wait = 20000, keep = false, focusTag = '', log = console.log } = {}) {
  const first = await health(); if (!first) return [];
  const failed = first.filter(t => t.state === 'DEAD'); if (!failed.length) return [];
  for (const t of failed) { await activate(t.id); await sleep(1500); }
  const woke = await health() || [];
  const back = woke.find(t => focusTag && t.tag === focusTag && t.state === 'ok') || first.find(t => t.visible && t.state === 'ok');
  if (back) await activate(back.id);
  const dead1 = woke.filter(t => t.state === 'DEAD' && failed.some(f => f.id === t.id));
  if (failed.length > dead1.length) log(`tab check: ${failed.length - dead1.length} background tab(s) were not answering and woke when brought to the front`);
  if (!dead1.length) return [];
  log(`tab check: ${dead1.length} tab(s) not answering (${dead1.map(t => `${t.id.slice(0, 8)} ${t.tag || 'untagged'} ${t.host}`).join(', ')}); checking again in ${wait / 1000} s`);
  await sleep(wait);
  const again = await health(); const ids = new Set(dead1.map(t => t.id));
  const dead = (again || []).filter(t => t.state === 'DEAD' && ids.has(t.id));
  if (keep || !dead.length) return dead;
  for (const t of dead) await closeTab(t.id);
  // A hung tab takes a few seconds to go away after close; wait for it, or connect would still meet it.
  for (let i = 0; i < 10; i++) {
    const list = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json().catch(() => []);
    if (!list.some(x => dead.some(t => t.id === x.id))) break; await sleep(1000);
  }
  return dead;
}
// The explorer limit (L12). A tag holds a slot from its first tab.js call until it closes its tab or makes no call for
// 10 minutes. claim() returns null when the tag may drive, or the tags that hold every slot. A lock folder keeps two
// explorers that start at the same moment from both taking the last slot.
const DRIVERS = path.join(JOB, 'capture', '.drivers.json'), LOCK = DRIVERS + '.lock';
async function withDrivers(fn) {
  for (let i = 0; i < 50; i++) { try { fs.mkdirSync(LOCK); break; } catch (e) {
    try { if (Date.now() - fs.statSync(LOCK).mtimeMs > 10000) fs.rmdirSync(LOCK); } catch (e2) {} await sleep(100); } }
  try { let d = {}; try { d = JSON.parse(fs.readFileSync(DRIVERS, 'utf8')); } catch (e) {}
    for (const k of Object.keys(d)) if (Date.now() - d[k] > 600000) delete d[k];
    const out = fn(d); fs.writeFileSync(DRIVERS, JSON.stringify(d)); return out; }
  finally { try { fs.rmdirSync(LOCK); } catch (e) {} }
}
const maxExplorers = () => (Number.isInteger(CFG.max_explorers) && CFG.max_explorers > 0 ? CFG.max_explorers : 4);
const claim = tag => withDrivers(d => { const others = Object.keys(d).filter(k => k !== tag);
  if (!(tag in d) && others.length >= maxExplorers()) return others; d[tag] = Date.now(); return null; });
const release = tag => withDrivers(d => { delete d[tag]; });
// Close the tab a tag owns and free its slot. An adopted tab (the owner's, or one another tag let go) is untagged
// instead, left open for the next tag to adopt; so is, with sso: true, a tab on the product's address, which may be
// the only signed-in one.
async function closeTagged(tag) {
  const tabs = await health(); let said = 'no open tab is tagged ' + JSON.stringify(tag); const adopted = adoptedIds();
  for (const t of (tabs || []).filter(t => t.tag === tag)) {
    if (adopted.includes(t.id) || (CFG.sso && CFG.app_match && t.url.includes(CFG.app_match))) {
      await probe({ webSocketDebuggerUrl: t.ws }, 5000, "window.name = ''"); said = `untagged ${t.host} (${adopted.includes(t.id) ? 'adopted: it was open before your tag took it' : 'sso: it may be the signed-in tab'}, so it stays open)`;
    } else { await closeTab(t.id); said = `closed ${t.host}`; }
  }
  await release(tag); return said + '; explorer slot freed';
}
module.exports = { health, clearDead, closeTab, remember, claim, release, closeTagged, maxExplorers, PORT };
if (require.main === module) (async () => {
  const tabs = await health();
  if (!tabs) { console.log('This Node has no built-in WebSocket; use Node 22 or later for tab checks.'); process.exit(1); }
  for (const t of tabs) console.log(t.id.slice(0, 8), t.state.padEnd(4), (t.tag || '(untagged)').padEnd(16), t.host);
  if (tabs.some(t => t.state === 'DEAD')) console.log('DEAD can be a background tab Chrome froze; --close-dead wakes those first and closes only what stays dead');
  if (process.argv.includes('--close-dead')) {
    const dead = await clearDead();
    console.log(dead.length ? 'closed: ' + dead.map(t => `${t.id.slice(0, 8)} ${t.tag || 'untagged'} ${t.host}`).join(', ') : 'no tab stayed dead');
  }
  process.exit(0);
})();
