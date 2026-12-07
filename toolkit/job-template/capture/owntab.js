// Attach to the caller's own tab only (L122). Not yet tested on a live Chrome, so it is off unless job.json has
// "own_tab": true.
// Playwright's connect attaches to every open tab and waits for each one to start, so one hung tab stalls every
// agent. endpoint() starts a small DevTools proxy inside this process. When Chrome reports a tab that was already open
// and is not the caller's (its tag, or the untagged tab ADOPT names), the proxy detaches from it instead of passing it
// on, so Playwright never waits on it. Tabs opened after connect (a new tag's tab, a link that opens a tab) pass through.
// cdp.connect() uses it when the caller names its tag; capture/closeuntagged.js names none, so it still sees every tab.
const path = require('path');
const fs = require('fs');
function studio() { let d = path.resolve(__dirname, '..'); while (d !== path.dirname(d)) { if (fs.existsSync(path.join(d, '.demo-studio'))) return d; d = path.dirname(d); } throw new Error('studio root (.demo-studio) not found'); }
const bundle = () => require(path.join(studio(), 'toolkit', 'node_modules', 'playwright-core', 'lib', 'utilsBundle'));

// A proxy from a local port to the browser's DevTools socket that hides the tabs in `blocked` (target ids).
// Returns { url, close }. bundleOverride is for tests.
async function startProxy(upstreamUrl, blocked, bundleOverride) {
  const { ws: WS, wsServer } = bundleOverride || bundle();
  const server = new wsServer({ host: '127.0.0.1', port: 0 });
  await new Promise((res, rej) => { server.once('listening', res); server.once('error', rej); });
  server.on('connection', client => {
    const up = new WS(upstreamUrl, { perMessageDeflate: false, maxPayload: 512 * 1024 * 1024 });
    const queue = [], hidden = new Set(), mine = new Set(); let next = 1e9, open = false;
    up.on('open', () => { open = true; for (const m of queue.splice(0)) up.send(m); });
    client.on('message', m => { const s = String(m); if (open) up.send(s); else queue.push(s); });
    up.on('message', m => {
      const s = String(m); let msg; try { msg = JSON.parse(s); } catch (e) { client.send(s); return; }
      if (msg.id !== undefined && mine.delete(msg.id)) return;               // the answer to our own detach
      if (msg.sessionId && hidden.has(msg.sessionId)) return;                // anything from a hidden tab or its frames
      const p = msg.params || {};
      if (msg.method === 'Target.attachedToTarget' && p.targetInfo && blocked.has(p.targetInfo.targetId)) {
        hidden.add(p.sessionId); const id = next++; mine.add(id);
        up.send(JSON.stringify(Object.assign({ id, method: 'Target.detachFromTarget', params: { sessionId: p.sessionId } }, msg.sessionId ? { sessionId: msg.sessionId } : {})));
        return;
      }
      if (msg.method === 'Target.detachedFromTarget' && hidden.has(p.sessionId)) return;
      client.send(s);
    });
    const end = () => { try { up.close(); } catch (e) {} try { client.close(); } catch (e) {} };
    up.on('close', end); up.on('error', end); client.on('close', end); client.on('error', end);
  });
  return { url: `ws://127.0.0.1:${server.address().port}/devtools/browser/own-tab`, close: () => server.close() };
}

// The DevTools address cdp.connect() should use: a proxy that hides every open tab except the caller's.
async function endpoint({ port, tag, adopt }) {
  const T = require('./tabs');
  const tabs = await T.health(); if (!tabs) throw new Error('this Node has no built-in WebSocket');
  const keep = t => t.tag === tag || (adopt && !t.tag && t.url.includes(adopt));
  const blocked = new Set(tabs.filter(t => !keep(t)).map(t => t.id));
  const v = await (await fetch(`http://127.0.0.1:${port}/json/version`)).json();
  const proxy = await startProxy(v.webSocketDebuggerUrl, blocked);
  console.log(`own-tab connect: ${tabs.length - blocked.size} of ${tabs.length} open tabs attached`);
  return proxy.url;
}
module.exports = { endpoint, startProxy };
