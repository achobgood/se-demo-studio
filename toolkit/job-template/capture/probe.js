// Before filming an AI step whose answer varies, probe it off camera: send the same question N times in your own
// tagged tab, wait for a success or a failure pattern, print one line per run, then GO or NO-GO.
// usage: node capture/probe.js <tag> <runs> capture/probes/<name>.js      (ADOPT=... as with tab.js)
// The probe file exports:
//   ask: async ({ page, C, sleep, dtext }) => {}   sends the question once (type it, press Enter)
//   ok: /regex/    page text that proves the answer you will film (a result card's label, "steps completed")
//   fail: /regex/  optional, page text that proves a failure (an error message, "0 results")
//   wait: ms to wait for either: the answer time in research/AGENT_PROBE.md plus a margin (default 120000);
//   need: runs that must be OK for GO (default: most runs, 2 of 3)
//   before: optional async ({ page, C, sleep, dtext }) => {} before each run (open a new thread, clear the box)
// e.g. module.exports = { ok: /Result card/, fail: /went wrong|0 results/, need: 3,
//   ask: async ({ page, sleep }) => { await page.getByRole('textbox').fill('Which sites lost service?'); await page.keyboard.press('Enter'); } };
// Only text that appears after the question counts: each pattern's matches are counted before and after it.
// Every run is a state change in the product (a new thread, a saved answer, used quota), so each run adds a row to
// logs/state_changes.md, its address without anything after "?" or "#". Never probe while a take records.
// Prints RUN i/N OK|FAIL|TIMEOUT|ERROR <seconds> s: <matched text>, then GO or NO-GO (exit 0 on GO, 1 on NO-GO).
const C = require('./cdp'); const fs = require('fs'); const path = require('path');
(async () => {
  const [tag, n, file] = process.argv.slice(2), runs = Number(n);
  if (!tag || !(runs >= 1) || !file) { console.log('usage: node capture/probe.js <tag> <runs> capture/probes/<name>.js'); process.exit(2); }
  const P = require(path.resolve(file)), name = path.basename(file, '.js'), need = P.need || Math.floor(runs / 2) + 1;
  if (typeof P.ask !== 'function' || !(P.ok instanceof RegExp)) { console.log(`${file} must export ask (a function) and ok (a regex)`); process.exit(2); }
  const { ctx } = await C.connect({ tag }); const page = await C.tagged(ctx, tag); await C.setup(page);
  const dtext = async (k = 200000) => page.evaluate(C.DTEXT, k);
  const all = (re, s) => s.match(new RegExp(re.source, re.flags.replace('g', '') + 'g')) || [];
  const where = () => { try { return page.url().split(/[?#]/)[0]; } catch (e) { return '?'; } };
  const io = { page, C, sleep: C.sleep, dtext };
  // one row per run in the same form as lib/logchange.py (clock time, What, Where, Why)
  const LOG = path.join(C.JOB, 'logs', 'state_changes.md');
  const log = what => { try {
    if (!fs.existsSync(LOG)) { fs.mkdirSync(path.dirname(LOG), { recursive: true }); fs.writeFileSync(LOG, '# State changes made in the demo environment\n\n| When | What | Where | Why |\n|---|---|---|---|\n'); }
    const d = new Date(), p = x => String(x).padStart(2, '0'), zone = d.toLocaleTimeString('en-US', { timeZoneName: 'short' }).split(' ').pop();
    const when = `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}:${p(d.getSeconds())} ${zone}`;
    fs.appendFileSync(LOG, `| ${when} | ${what} | ${where()} | Off-camera probe before a take (capture/probe.js) |\n`);
  } catch (e) { console.log('state log not written:', e.message); } };
  let ok = 0;
  for (let i = 1; i <= runs; i++) {
    const why = await C.signInReason(page);
    if (why) { C.status(`LOGIN NEEDED: probe ${name} stopped before run ${i}/${runs}, the page looks like a sign-in page (${why}). Sign in off camera, then rerun.`); process.exit(2); }
    let res = 'TIMEOUT', got = '', sent = false; const t0 = Date.now();
    try {
      if (P.before) await P.before(io);
      const s0 = await dtext(), ok0 = all(P.ok, s0).length, fail0 = P.fail ? all(P.fail, s0).length : 0;
      await P.ask(io); sent = true;
      for (const end = Date.now() + (P.wait || 120000); Date.now() < end; await C.sleep(2000)) {
        const s = await dtext(), f = P.fail ? all(P.fail, s) : [], o = all(P.ok, s);
        if (f.length > fail0) { res = 'FAIL'; got = f[f.length - 1]; break; }
        if (o.length > ok0) { res = 'OK'; got = o[o.length - 1]; break; }
      }
    } catch (e) { res = 'ERROR'; got = C.scrub(e.message.split('\n')[0]); }
    if (res === 'OK') ok++;
    log(`Probe ${name} run ${i}/${runs}: ${sent ? 'question sent' : 'question not sent'}, ${res}`);
    console.log(`RUN ${i}/${runs} ${res} ${((Date.now() - t0) / 1000).toFixed(1)} s${got ? ': ' + got.replace(/\s+/g, ' ').slice(0, 100) : ''}`);
  }
  try { await page.evaluate(t => { window.name = t; }, tag); } catch (e) {}
  console.log(`${ok >= need ? 'GO' : 'NO-GO'}: ${ok} of ${runs} runs OK (need ${need}); tab ${tag} at ${where()}`);
  process.exit(ok >= need ? 0 : 1);
})();
