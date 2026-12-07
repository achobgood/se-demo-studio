// Does each page render in the theme the takes need? Judged from the median brightness of a whole downscaled
// screenshot, never one element's background (one sampled pixel once hit a light chart bar on a dark page) (L116).
// usage (from the job folder): node capture/themecheck.js <tag> ['<control name>' ...]
//   reports the tab's current page, then clicks each named control in turn (a link, button, tab, menu item, or tree
//   item with exactly that name, through C.safeClick, as a presenter would) and reports the page it opens.
//   node capture/themecheck.js --file <image> [...]   reports images already taken (no browser).
// Prints "<page>: dark|light (median brightness 0.00 to 1.00)" and "WRONG THEME" when it differs from job.json theme.
// Set the app's own account Theme before takes when a page comes up in the wrong one (L14). Screenshots go to
// capture/explore/<tag>_theme_<n>.png. With "guard" in job.json, writes are blocked as in tab.js.
const C = require('./cdp'); const { spawnSync } = require('child_process'); const path = require('path');
const ROLES = ['link', 'button', 'tab', 'menuitem', 'treeitem'];
function themeOf(file) {
  const r = spawnSync(C.ffmpeg, ['-nostdin', '-loglevel', 'error', '-i', file, '-vf', 'scale=96:54,format=gray', '-frames:v', '1', '-f', 'rawvideo', '-'], { maxBuffer: 1 << 20 });
  if (r.status !== 0 || !r.stdout.length) throw new Error(`cannot read ${file}: ${String(r.stderr).trim()}`);
  const v = [...r.stdout].sort((a, b) => a - b), median = v[v.length >> 1] / 255;
  return { median, theme: median < 0.5 ? 'dark' : 'light' };
}
function report(label, file) {
  const t = themeOf(file), want = C.CFG.theme;
  console.log(`${label}: ${t.theme} (median brightness ${t.median.toFixed(2)})${want && want !== t.theme ? `  WRONG THEME: job.json theme is ${want}` : ''}`);
  return t;
}
module.exports = { themeOf };
if (require.main === module) (async () => {
  const args = process.argv.slice(2);
  if (args[0] === '--file') { if (args.length < 2) { console.log('usage: node capture/themecheck.js --file <image> [...]'); process.exit(1); }
    for (const f of args.slice(1)) report(path.basename(f), f); process.exit(0); }
  const tag = args[0]; if (!tag) { console.log("usage: node capture/themecheck.js <tag> ['<control name>' ...] | --file <image> [...]"); process.exit(1); }
  const { ctx } = await C.connect({ tag }); const page = await C.tagged(ctx, tag); await C.setup(page);
  if (C.CFG.guard && process.env.GUARD !== 'off') { try { await require('./guard').guardWrites(page); } catch (e) { console.log('ERR', e.message); process.exit(2); } }
  const look = async (label, n) => { const f = await C.shot(page, `${tag}_theme_${n}`); if (!f) process.exit(2); report(label, f); };
  try {
    await look('current page ' + C.safeUrl(page.url()).split('?')[0], 0);
    for (let i = 0; i < args.length - 1; i++) {
      const name = args[i + 1]; let role = null;
      for (const r of ROLES) if (await page.getByRole(r, { name, exact: true }).count() === 1) { role = r; break; }
      if (!role) { console.log(`${name}: skipped, no single link, button, tab, menu item, or tree item has exactly that name`); continue; }
      await C.safeClick(page, role, name); await C.sleep(5000); await look(name, i + 1);
    }
  } catch (e) { console.log('ERR', C.scrub(e.message)); }
  try { await page.evaluate(t => { window.name = t; }, tag); } catch (e) {}
  process.exit(0);
})();
