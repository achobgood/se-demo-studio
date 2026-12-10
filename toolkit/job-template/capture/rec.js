// Record one long take with the DevTools screencast while a take script drives the page like a person.
// usage: TAG=rec node capture/rec.js <take_name> capture/takes/<script>.js
// Rehearse with DRY=1 (or capture/dry.js): same pointer, typing and sign-in check, but no screencast, no frames, and
// capture/rec/<take_name>/ is left alone; marks and clicks go to capture/dry/<take_name>.json (seconds from the run start).
// The take script exports: async ({ page, C, mv, click, clickLoc, safeClick, type, typed, wheel, mark, sleep, cdp, dtext }) => {}
// Output: capture/rec/<take_name>/00000.jpg ... and log.json (frame times, pointer track, clicks, keys).
// A retake never deletes the earlier take of that name: it is kept as capture/rec/<take_name>.1 (then .2, ...), so
// pick the best and delete the rest with lib/clean.py (L125).
// The screencast follows the real window's width, so a window narrower than 1920 crops the right of every frame: the
// window is set to 1920x1200 before the take, and a take whose frames change width (the window was resized or snapped
// mid-take) ends with WINDOW RESIZED and exit 1.
// click(x, y, ms, { mark: 'name' }) and clickLoc(loc, ms, { mark: 'name' }) add a named mark at the moment of the press.
// safeClick(role, name, ms, opts) clicks the one element with that role and exact name, and refuses when none or several
// match. A click whose target is on job.json deny_click throws unless opts has allowDanger: true (L114).
// With "guard" in job.json, writes are blocked during the take (capture/guard.js); a take that makes an allowed change
// runs with GUARD=off.
// At the end every named mark is printed as a MARK line, in recording seconds (mark t minus the first frame t, the clock
// lib/frameat.py uses) for a real take, or in seconds from the run start for a dry run.
// Screencast frames arrive only when the page changes; lib/build_clips.py resamples to a steady 30 fps.
// There is no real cursor in the capture: the pointer path is logged here and drawn in the render.
// Sign-in pages are never recorded: it refuses to start on one (exit 2) and deletes a take that reaches one (exit 3).
// A new tab the take's page opens ends the take (L17): the screencast records only this tab, so the viewer would see
// nothing happen. It prints NEW TAB OPENED, adds a 'new tab' mark, keeps the frames so far, refuses the script's next
// pointer or key action, and exits 1 (a dry run too). Set target=_self on the link and record again; an address part
// listed in job.json "new_tab_ok" is a tab meant to open off camera and is let through with a line saying so. A tab
// with no opener (a rel=noopener link, or another agent's tab in the shared Chrome) is only noted: check the footage.
const C = require('./cdp'); const fs = require('fs'); const path = require('path'); const { guardWrites } = require('./guard');
const K = require('./checks');
(async () => {
  const name = process.argv[2]; const body = require(path.resolve(process.argv[3]));
  const dir = path.join(C.JOB, 'capture', 'rec', name); const DRY = process.env.DRY === '1';
  const { ctx } = await C.connect({ tag: process.env.TAG || 'rec' }); const page = await C.tagged(ctx, process.env.TAG || 'rec');
  await page.bringToFront().catch(() => {});
  // set the window before the page is set up, so the 1920x1080 capture size applies to the final window
  const ws = await page.context().newCDPSession(page);
  const win = await ws.send('Browser.getWindowForTarget').catch(() => null);
  if (win && (win.bounds.windowState === 'minimized' || win.bounds.width < 1920 || win.bounds.height < 1200)) {
    if (win.bounds.windowState !== 'normal') await ws.send('Browser.setWindowBounds', { windowId: win.windowId, bounds: { windowState: 'normal' } }).catch(() => {});
    await ws.send('Browser.setWindowBounds', { windowId: win.windowId, bounds: { width: 1920, height: 1200 } }).catch(() => {});
    await C.sleep(800); const now = (await ws.send('Browser.getWindowForTarget').catch(() => win)).bounds;
    if (now.width < 1920) { console.log(`take ${name} not started: the Chrome window is ${now.width} wide and could not be set to 1920 (a screen too narrow?); every frame would be cropped.`); process.exit(1); }
    console.log(`window was ${win.bounds.width}x${win.bounds.height}, set to ${now.width}x${now.height}`);
  }
  await ws.detach().catch(() => {});
  const cdp = await C.setup(page);
  // never start a take on a sign-in page (checked before an earlier take of the same name is moved aside)
  const notSignedIn = await C.signInReason(page);
  if (notSignedIn) { C.status(`LOGIN NEEDED: take ${name} not started, the page looks like a sign-in page (${notSignedIn}). Sign in off camera, then rerun.`); process.exit(2); }
  if (C.CFG.guard && process.env.GUARD !== 'off') await guardWrites(page, { settle: 0 });
  if (!DRY) {
    if (fs.existsSync(dir) && fs.readdirSync(dir).length) {
      let n = 1; while (fs.existsSync(`${dir}.${n}`)) n++; fs.renameSync(dir, `${dir}.${n}`);
      console.log(`kept the earlier take as capture/rec/${name}.${n}; when you have picked, delete the unused one: python3 lib/clean.py rec ${name}.${n}`);
    } else fs.rmSync(dir, { recursive: true, force: true });
    fs.mkdirSync(dir, { recursive: true });
  }
  // if a sign-in page appears mid-take: stop, delete this take's raw frames, log the deletion, and exit (a dry run deletes nothing)
  let aborted = false;
  const guard = async () => { if (aborted) return; const why = await C.signInReason(page); if (!why || aborted) return; aborted = true;
    if (DRY) { C.status(`LOGIN NEEDED: dry run of take ${name} stopped, a sign-in page appeared (${why}); nothing was deleted. Sign in off camera, then rerun.`); process.exit(3); }
    await cdp.send('Page.stopScreencast').catch(() => {}); fs.rmSync(dir, { recursive: true, force: true });
    try { fs.appendFileSync(path.join(C.JOB, 'logs', 'state_changes.md'), `| ${new Date().toISOString()} | Deleted raw take ${name} | capture/rec/${name} | A sign-in page appeared (${why}); sign-in screens are never kept |\n`); } catch (e) {}
    C.status(`LOGIN NEEDED: take ${name} stopped and its raw frames deleted, a sign-in page appeared (${why}). Sign in off camera, then rerun.`); process.exit(3); };
  const dtext = async (n, o) => C.dtext(page, n, o);
  let cur = { x: 1700, y: 900 }; const log = { frames: [], cursor: [], marks: [] }; let t0 = null; let n = 0;
  const widths = {}; // frame width in pixels -> count, read from the JPEG header
  const jpegWidth = b => { for (let i = 2; i + 9 < b.length;) { if (b[i] !== 0xff) return 0; const m = b[i + 1];
      if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return b.readUInt16BE(i + 7); i += 2 + b.readUInt16BE(i + 2); } return 0; };
  if (!DRY) cdp.on('Page.screencastFrame', async f => {
    if (aborted) return;
    const fn = String(n++).padStart(5, '0') + '.jpg';
    const buf = Buffer.from(f.data, 'base64'); fs.writeFileSync(path.join(dir, fn), buf);
    const w = jpegWidth(buf); widths[w] = (widths[w] || 0) + 1;
    log.frames.push({ f: fn, t: f.metadata.timestamp });
    try { await cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }); } catch (e) {}
  });
  const sleep = C.sleep;
  let ended = '', endTake; const endP = new Promise(r => { endTake = r; });
  const halt = () => { if (ended) throw new Error('take ended: a new tab opened'); };
  page.context().on('page', async p => { const t = Date.now() / 1000;
    const op = await p.opener().catch(() => null); await p.waitForLoadState('domcontentloaded', { timeout: 3000 }).catch(() => {});
    const url = C.safeUrl(p.url()), v = K.newTabVerdict({ url: p.url(), opener: op === page ? 'this' : op ? 'other' : 'none', ok: C.CFG.new_tab_ok });
    if (v === 'other') return console.log(`a new tab opened that this take's page did not open (another agent's, or a link with no opener), the take goes on: ${url}. If this take's click opened it, check the footage after that click.`);
    if (v === 'allowed') return console.log(`a new tab opened, allowed by job.json new_tab_ok: ${url}`);
    if (ended) return; log.marks.push({ t, k: 'new tab' });
    ended = `NEW TAB OPENED during take ${name}: ${url}. The screencast records only this tab, so the viewer would see nothing happen. Set target=_self on the link (PIPELINE.md, Links that open a new tab) and record the take again; a tab meant to open off camera goes in job.json new_tab_ok (L17).`;
    console.log(ended); endTake(); });
  const ease = k => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
  // natural pointer move: eased quadratic curve with a small bow, then a short settle
  const mv = async (x, y, ms = 700) => { halt(); const a = { ...cur }; const dx = x - a.x, dy = y - a.y, d = Math.hypot(dx, dy);
    if (d < 2) return; const bow = (Math.random() < .5 ? -1 : 1) * Math.min(90, d * .12);
    const mx = a.x + dx / 2 - dy / d * bow, my = a.y + dy / 2 + dx / d * bow; const steps = Math.max(10, Math.round(ms / 16));
    for (let i = 1; i <= steps; i++) { const k = ease(i / steps), u = 1 - k;
      cur = { x: u * u * a.x + 2 * u * k * mx + k * k * x, y: u * u * a.y + 2 * u * k * my + k * k * y };
      await page.mouse.move(cur.x, cur.y); log.cursor.push({ t: Date.now() / 1000, x: cur.x, y: cur.y }); await sleep(ms / steps); }
    await sleep(60 + Math.random() * 90); };
  // opts.mark names this press: a mark with the click's own timestamp
  const click = async (x, y, ms, opts = {}) => { await mv(x, y, ms); await sleep(120);
    if (!opts.allowDanger) { const bad = await C.dangerAt(page, x, y); if (bad) throw new Error(`click at ${Math.round(x)},${Math.round(y)} refused: ${bad}; pass { allowDanger: true } if the take means it`); }
    const t = Date.now() / 1000; log.marks.push({ t, k: 'click', x, y });
    if (opts.mark) log.marks.push({ t, k: opts.mark }); await page.mouse.down(); await sleep(70); await page.mouse.up(); };
  const clickLoc = async (loc, ms, opts) => { const b = await loc.boundingBox(); if (!b) throw new Error('element not visible'); await click(b.x + b.width / 2, b.y + b.height / 2, ms, opts); };
  const safeClick = async (role, name, ms, opts) => clickLoc(await C.exactlyOne(page, role, name), ms, opts);
  // human typing: 80 to 150 ms per key with jitter (fast typing drops characters in rich text boxes); every key is logged
  const type = async (str, d = 95) => { for (const ch of str) { halt(); await page.keyboard.type(ch); log.marks.push({ t: Date.now() / 1000, k: 'key' });
      let w = d * (.85 + Math.random() * .7); if (ch === ' ') w += Math.random() < .25 ? 140 : 30; if (/[.,?]/.test(ch)) w += 180; await sleep(w); } };
  // read back the focused text box; press Enter only when it matches exactly what you typed
  const typed = async (sel = '[contenteditable=true], textarea, input[type=text]') => (await page.locator(sel).first().evaluate(e => e.value ?? e.innerText)).trim();
  const wheel = async (dy, steps = 30, ms = 1500) => { for (let i = 0; i < steps; i++) { halt(); await page.mouse.wheel(0, dy / steps); await sleep(ms / steps); } };
  const mark = k => log.marks.push({ t: Date.now() / 1000, k });
  await page.addStyleTag({ content: C.HIDE_CSS + ' #onetrust-banner-sdk,.cookie-banner{display:none!important}' }).catch(() => {});
  await page.mouse.move(cur.x, cur.y);
  page.on('framenavigated', f => { if (f === page.mainFrame()) guard(); });
  const guardTimer = setInterval(guard, 1500);
  t0 = Date.now();
  if (!DRY) await cdp.send('Page.startScreencast', { format: 'jpeg', quality: Number(process.env.JPGQ || 90), maxWidth: 3840, maxHeight: 2160, everyNthFrame: 1 });
  mark('start');
  try { await Promise.race([body({ page, C, mv, click, clickLoc, safeClick, type, typed, wheel, mark, sleep, cdp, dtext, cur: () => cur }), endP]); } catch (e) { console.log('TAKE SCRIPT ERROR', e.message); }
  mark('end'); await sleep(500); await guard(); clearInterval(guardTimer);
  // named marks (not keys or clicks) in the clock the edit uses: first frame for a real take, run start for a dry run
  const named = log.marks.filter(m => m.k !== 'key' && m.k !== 'click');
  if (DRY) { const out = path.join(C.JOB, 'capture', 'dry', name + '.json'); fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.writeFileSync(out, JSON.stringify({ take: name, dry: true, clock: 'seconds from the run start', marks: log.marks.filter(m => m.k !== 'key').map(m => ({ ...m, t: +(m.t - t0 / 1000).toFixed(3) })) }, null, 1));
    console.log('MARK clock: seconds from the run start (dry run, no frames)');
    for (const m of named) console.log('MARK', (m.t - t0 / 1000).toFixed(2), m.k);
    console.log(name, 'dry run, no frames', 'secs', ((Date.now() - t0) / 1000).toFixed(1)); console.log('wrote', path.relative(C.JOB, out));
    if (ended) { console.log('TAKE ENDED EARLY: ' + ended); process.exit(1); }
    process.exit(0); }
  await cdp.send('Page.stopScreencast');
  fs.writeFileSync(path.join(dir, 'log.json'), JSON.stringify(log));
  const f0 = log.frames.length ? log.frames[0].t : null;
  if (f0 === null) console.log('MARK clock: no frames recorded, so no recording seconds');
  else { console.log('MARK clock: recording seconds (mark t minus the first frame t in log.json, as lib/frameat.py)'); for (const m of named) console.log('MARK', (m.t - f0).toFixed(2), m.k); }
  console.log(name, 'frames', n, 'secs', ((Date.now() - t0) / 1000).toFixed(1));
  console.log('check it: python3 lib/recsheet.py', name, '5 15 30 45 60');
  const fw = Object.keys(widths).map(Number).sort((a, b) => b - a);
  if (fw.length > 1) { const narrow = fw.slice(1).reduce((k, w) => k + widths[w], 0);
    console.log(`WINDOW RESIZED: ${narrow} of ${n} frames are narrower than the rest (${fw.slice(1).join(', ')} px against ${fw[0]} px): the Chrome window changed size during the take, so those frames are cropped. Leave the window alone and record the take again.`);
    process.exit(1); }
  if (ended) { console.log('TAKE ENDED EARLY: ' + ended); process.exit(1); }
  process.exit(0);
})();
