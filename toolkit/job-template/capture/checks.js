// Decisions capture/rec.js and capture/tab.js make about the browser, kept apart from them so scripts/test-gates.sh
// can run them without Chrome. No requires: the browser calls come in as arguments.

// A tab that opened during a take (L17). The screencast records only the take's own tab, so a tab the take's page
// opened ends the take. opener: 'this' (the take's page opened it), 'none' (no opener: a rel=noopener link, or a tab
// another agent opened in the shared Chrome), or 'other' (another tab opened it). Only 'this' is known to be the
// take's own; the rest are noted, not stopped. ok: job.json new_tab_ok, address parts of tabs meant to open off camera.
// Returns 'stop', 'allowed' (named in new_tab_ok), or 'other' (note it and carry on).
function newTabVerdict({ url, opener, ok }) {
  if (opener !== 'this') return 'other';
  return (ok || []).some(s => s && String(url).includes(s)) ? 'allowed' : 'stop';
}

// The explorer's two plain click calls, page.click(selector) and page.mouse.click(x, y), checked against job.json
// deny_click by position, as rec.js checks a take's clicks (L114). They are replaced on this page object itself, so
// the script still gets the real page. A click on a listed control throws UNSAFE CLICK; { allowDanger: true } in that
// call's options lets it through and prints that it was used. Not checked: locator and element clicks (use safeClick),
// page.evaluate, keyboard presses, and drags. dangerAt(x, y) returns why the control at that point is on the deny
// list, or ''.
function guardClicks(page, dangerAt, log = console.log) {
  const check = async (x, y, what, o) => {
    if (o && o.allowDanger) { const { allowDanger, ...rest } = o; log(`allowDanger: ${what}`); return rest; }
    const bad = await dangerAt(x, y);
    if (bad) throw new Error(`UNSAFE CLICK ${what}: ${bad}; pass { allowDanger: true } only for a change the brief allows (L114)`);
    return o; };
  const click = page.click.bind(page);
  page.click = async (sel, o) => { const what = `page.click ${sel}`;
    if (o && o.allowDanger) return click(sel, await check(0, 0, what, o));
    const l = page.locator(sel).first(); await l.scrollIntoViewIfNeeded().catch(() => {});
    const b = await l.boundingBox().catch(() => null);
    return click(sel, b ? await check(b.x + b.width / 2, b.y + b.height / 2, what, o) : o); };
  const m = page.mouse, mclick = m.click.bind(m);
  m.click = async (x, y, o) => mclick(x, y, await check(x, y, `page.mouse.click at ${x},${y}`, o));
  return page;
}

// What an explorer's script returned, as tab.js prints it: tokens removed from every address in it (L115).
const printable = (r, scrub) => scrub(typeof r === 'string' ? r : JSON.stringify(r, null, 1));

module.exports = { newTabVerdict, guardClicks, printable };
