// Stand-in for Playwright in scripts/test-gates.sh: one tab, no network, no Chrome. It is enough for capture/tab.js and
// capture/rec.js to run their own decisions; it says nothing about how real Chrome raises its events.
// FAKE_PAGE (JSON) sets the tab: name (its window.name), url, names [{ box: [x0, y0, x1, y1], names: [...] }] (the
// control names under the pointer there), boxes { selector: [x, y, w, h] }. Every click it receives prints a FAKE
// CLICK line, so a test can tell a refused click from one that went through. page._openTab(url, withOpener) opens a
// new tab the way a link would.
const { EventEmitter } = require('events');
const CFG = JSON.parse(process.env.FAKE_PAGE || '{}');
const say = s => console.log('FAKE ' + s);
const namesAt = ([x, y]) => ((CFG.names || []).find(n => x >= n.box[0] && x <= n.box[2] && y >= n.box[1] && y <= n.box[3]) || {}).names || [];
class Session extends EventEmitter {
  async send(m) {
    if (m === 'Browser.getWindowForTarget') return { windowId: 1, bounds: { width: 1920, height: 1200, windowState: 'normal' } };
    if (m === 'Target.getTargetInfo') return { targetInfo: { targetId: 'FAKE' } };
    if (m === 'Page.startScreencast') setTimeout(() => this.emit('Page.screencastFrame', { data: '', sessionId: 1, metadata: { timestamp: Date.now() / 1000 } }), 10);
    return {};
  }
  async detach() {}
}
class Locator {
  constructor(page, sel) { this.page = page; this.sel = sel; }
  first() { return this; } last() { return this; } nth() { return this; } locator(s) { return new Locator(this.page, this.sel + ' ' + s); }
  async count() { return 1; } async waitFor() {} async scrollIntoViewIfNeeded() {}
  async boundingBox() { const b = (CFG.boxes || {})[this.sel]; return b ? { x: b[0], y: b[1], width: b[2], height: b[3] } : null; }
  async evaluate() { return 'fake element'; }
  async click() { say('CLICK ' + this.sel); } async dblclick() { say('DBLCLICK ' + this.sel); }
}
class Page extends EventEmitter {
  constructor(ctx, url, opener) { super(); this.ctx = ctx; this._url = url; this._opener = opener || null; this._name = ''; this.at = [0, 0];
    this.mouse = { move: async (x, y) => { this.at = [x, y]; }, down: async () => say(`MOUSE DOWN at ${this.at.map(Math.round)}`), up: async () => {},
      click: async (x, y) => say(`CLICK at ${x},${y}`), dblclick: async (x, y) => say(`DBLCLICK at ${x},${y}`), wheel: async () => {} };
    this.keyboard = { type: async () => {}, press: async () => {} }; }
  url() { return this._url; } context() { return this.ctx; } mainFrame() { return this; } isClosed() { return false; }
  async opener() { return this._opener; } async bringToFront() {} async addStyleTag() {} async waitForLoadState() {}
  async goto(u) { this._url = u; } async screenshot() {}
  locator(s) { return new Locator(this, s); } getByRole(r, o = {}) { return new Locator(this, `role=${r}[name="${o.name}"]`); }
  getByText(t) { return new Locator(this, 'text=' + t); }
  async click(s) { say('CLICK ' + s); } async dblclick(s) { say('DBLCLICK ' + s); }
  async evaluate(fn, arg) { const s = String(fn);
    if (/window\.name\s*=/.test(s)) { this._name = arg; return; }
    if (s.includes('window.name')) return this._name;
    if (s.includes('elementFromPoint')) return namesAt(arg);
    return ''; }
  _openTab(url, withOpener) { const p = new Page(this.ctx, url, withOpener ? this : null); this.ctx._pages.push(p);
    setTimeout(() => { this.ctx.emit('page', p); if (withOpener) this.emit('popup', p); }, 50); return p; }
}
class Context extends EventEmitter {
  constructor() { super(); const p = new Page(this, CFG.url || 'https://app.example.com/home'); p._name = CFG.name || ''; this._pages = [p]; }
  pages() { return this._pages; } async newCDPSession() { return new Session(); }
  async newPage() { const p = new Page(this, 'about:blank'); this._pages.push(p); return p; }
}
const ctx = new Context();
module.exports = { chromium: { connectOverCDP: async () => ({ contexts: () => [ctx] }) } };
