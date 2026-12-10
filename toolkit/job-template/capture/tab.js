// Explore in your own tagged tab over the shared signed-in Chrome.
// usage: node capture/tab.js <tag> '<async JS body using page, C, shot(name), text(n), dtext(n), sleep(ms), safeClick(role, name)>'
// Example: node capture/tab.js explore1 'await page.goto(C.CFG.app_url); await sleep(4000); await shot("home"); return await dtext(3000)'
//        node capture/tab.js <tag> --close   close your tab when you finish (untag it with sso) and free your slot
// Rules: each agent has its own tag; no exploring while a take records. At most job.json max_explorers tags (default
// 4) drive at once: a new tag is refused while that many have used tab.js in the last 10 minutes without --close.
// dtext({ visibleOnly: true }) keeps only text the viewer can see. safeClick clicks one element by role and exact name.
// With "guard" in job.json, writes are blocked for the run (capture/guard.js); GUARD=off skips it for one run.
// Every address printed here has its tokens removed (C.safeUrl), and so does what the script returns (L115).
// page.click and page.mouse.click in the script are checked against job.json deny_click, as a take's clicks are: a
// click on a listed control is refused with UNSAFE CLICK unless that call passes { allowDanger: true } (L114). Use
// safeClick for everything else; locator clicks are not checked (capture/checks.js).
const C = require('./cdp'); const { guardWrites } = require('./guard'); const T = require('./tabs'); const K = require('./checks');
(async () => {
  const tag = process.argv[2];
  if (!tag) { console.log("usage: node capture/tab.js <tag> '<js>'   or   node capture/tab.js <tag> --close"); process.exit(1); }
  if (process.argv[3] === '--close') { console.log(await T.closeTagged(tag)); process.exit(0); }
  const busy = await T.claim(tag);
  if (busy) { console.log(`REFUSED: ${busy.length} explorers already drive the browser (${busy.join(', ')}), the limit in job.json max_explorers is ${T.maxExplorers()}. Wait until one finishes (node capture/tab.js <tag> --close frees a slot), then try again.`); process.exit(3); }
  const { ctx } = await C.connect({ tag });
  const page = await C.tagged(ctx, tag); await C.setup(page);
  if (C.CFG.guard && process.env.GUARD !== 'off') { try { await guardWrites(page); } catch (e) { console.log('ERR', e.message); process.exit(2); } }
  const shot = async (n, dir) => C.shot(page, tag + '_' + n, dir);
  const text = async (n = 4000) => page.evaluate(n => document.body.innerText.slice(0, n), n);
  const dtext = async (n, o) => C.dtext(page, n, o);
  const safeClick = (role, name, opts) => C.safeClick(page, role, name, opts);
  const fn = new Function('page', 'C', 'shot', 'text', 'sleep', 'dtext', 'safeClick', `return (async()=>{ ${process.argv[3]} })()`);
  try { const r = await fn(K.guardClicks(page, (x, y) => C.dangerAt(page, x, y)), C, shot, text, C.sleep, dtext, safeClick); if (r !== undefined) console.log(K.printable(r, C.scrub)); }
  catch (e) { console.log('ERR', C.scrub(e.message)); }
  try { await page.evaluate(t => { window.name = t; }, tag); } catch (e) {}
  console.log('URL', C.safeUrl(page.url())); process.exit(0);
})();
