// Decisions capture/rec.js and capture/tab.js make about the browser, kept apart from them so scripts/test-gates.sh
// can run them without Chrome. No requires: the browser calls come in as arguments.

// A tab that opened during a take (L17). The screencast records only the take's own tab, so a tab the take's page
// opened ends the take. opener: 'this' (the take's page opened it), 'none' (no opener: a rel=noopener link, or a tab
// another agent opened), or 'other' (another tab opened it). With no opener, it counts as the take's own when it came
// within 3 s of the take's last click or key. ok: job.json new_tab_ok, address parts of tabs meant to open off camera.
// Returns 'stop', 'allowed' (named in new_tab_ok), or 'other' (not this take's: note it and carry on).
function newTabVerdict({ url, opener, sinceInput, ok }) {
  const ours = opener === 'this' || (opener === 'none' && sinceInput <= 3);
  if (!ours) return 'other';
  return (ok || []).some(s => s && String(url).includes(s)) ? 'allowed' : 'stop';
}

// The explorer's page, with its clicks checked against job.json deny_click by position, as rec.js checks a take's
// clicks (L114). Covered: click, dblclick, tap, check, uncheck and setChecked on the page, on its frames, and on any
// locator or element handle they return, and page.mouse click, dblclick and down. A click on a listed control throws
// UNSAFE CLICK; { allowDanger: true } in that call's options lets it through and prints that it was used. Not covered:
// clicks the page's own JavaScript makes (page.evaluate), keyboard presses, drags, and pages reached through
// page.context(). dangerAt(x, y) returns why the control at that point is on the deny list, or ''.
const CLICKS = new Set(['click', 'dblclick', 'tap', 'check', 'uncheck', 'setChecked']);
function guardClicks(page, dangerAt, log = console.log) {
  const raw = new WeakMap();   // proxy -> the object it wraps, so a wrapped object passed back in arrives unwrapped
  const unwrap = v => (v && typeof v === 'object' && raw.has(v) ? raw.get(v) : v);
  const refuse = async (x, y, what) => { const bad = await dangerAt(x, y);
    if (bad) throw new Error(`UNSAFE CLICK ${what}: ${bad}; pass { allowDanger: true } only for a change the brief allows (L114)`); };
  // a locator or element handle: scroll it into view, then check the control at its centre
  const checkTarget = async (t, what) => { await (t.scrollIntoViewIfNeeded ? t.scrollIntoViewIfNeeded().catch(() => {}) : null);
    const b = await t.boundingBox().catch(() => null); if (b) await refuse(b.x + b.width / 2, b.y + b.height / 2, what); };
  const options = a => { const o = a[a.length - 1]; return o && typeof o === 'object' && !Array.isArray(o) ? o : null; };
  const wrap = v => {
    if (Array.isArray(v)) return v.map(wrap);
    if (v && typeof v.then === 'function') return v.then(wrap);
    if (!v || typeof v !== 'object' || raw.has(v) || !['locator', 'click', 'boundingBox'].some(k => typeof v[k] === 'function')) return v;
    const p = new Proxy(v, { get(t, k) {
      if (k === 'mouse' && t.mouse) return mouse(t.mouse);
      const f = t[k]; if (typeof f !== 'function') return f;
      return (...a) => {
        a = a.map(unwrap);
        if (!CLICKS.has(k)) return wrap(f.apply(t, a));
        const handle = typeof t.boundingBox === 'function';   // a locator or element handle, not a page or frame
        const what = handle ? `${k} on a locator` : `page.${k} ${a[0]}`;
        const o = options(a);
        if (o && o.allowDanger) { const { allowDanger, ...rest } = o; a[a.length - 1] = rest; log(`allowDanger: ${what}`); return f.apply(t, a); }
        return (async () => { await checkTarget(handle ? t : t.locator(a[0]).first(), what); return f.apply(t, a); })();
      };
    } });
    raw.set(p, v); return p;
  };
  const mice = new WeakMap();   // one pointer position per page.mouse, across every access to it
  const mouse = m => { if (mice.has(m)) return mice.get(m); let at = [0, 0];
    const p = new Proxy(m, { get(t, k) { const f = t[k]; if (typeof f !== 'function') return f;
      if (k === 'move') return (x, y, o) => { at = [x, y]; return f.call(t, x, y, o); };
      if (k === 'click' || k === 'dblclick') return async (x, y, o = {}) => { at = [x, y];
        if (o.allowDanger) { const { allowDanger, ...rest } = o; log(`allowDanger: page.mouse.${k} at ${x},${y}`); return f.call(t, x, y, rest); }
        await refuse(x, y, `page.mouse.${k} at ${x},${y}`); return f.call(t, x, y, o); };
      if (k === 'down') return async (o = {}) => { if (o.allowDanger) { const { allowDanger, ...rest } = o; log(`allowDanger: page.mouse.down at ${at}`); return f.call(t, rest); }
        await refuse(at[0], at[1], `page.mouse.down at ${at}`); return f.call(t, o); };
      return f.bind(t); } }); mice.set(m, p); return p; };
  return wrap(page);
}

// What an explorer's script returned, as tab.js prints it: tokens removed from every address in it (L115).
const printable = (r, scrub) => scrub(typeof r === 'string' ? r : JSON.stringify(r, null, 1));

module.exports = { newTabVerdict, guardClicks, printable };
