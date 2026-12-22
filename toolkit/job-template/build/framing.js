// Labels, people and objects that are covered, cut off, off their card or too small in drawn scenes.
// usage: node build/render.js framing review/framing [--stage name] [--every 0.25] [--sketch]
//   measures the page every 0.25 s in each drawn scene and prints two lists, with a marked still for each line:
//   FIX   a label at full brightness, standing still, with the problem for 1 s or more (exit 1)
//   LOOK  shorter moments, dimmed or moving labels, labels that are large enough at another time, the built-in small
//         text of STORY.motion, and named drawings that are covered or cut off (a drawing's name is art()'s name)
//   A FIX line that is meant to be so: add it to that stage (or STORY.motion segment) once, with the problem and the
//   reason, and that one problem prints as ACCEPTED. Problems: 'covered', 'cut off', 'off its card', 'small'.
//   new Stage({ ..., framingOk: [['start of the label', 'cut off', 'why it is meant to be so']] })
//        node build/framing.js review/framing/measures.json   (judges saved measurements again, no Chrome)
// It asks the page, so it knows only page elements: text inside a recording or a picture is not checked, nor is a canvas.
// measure() runs inside the page; judge() and lines() take plain data, so another renderer that can list the same
// fields (who, text, box, px, level, cut, covered, by) can use them.
const FLOOR = 28;   // px on screen, MOTION.md (Look)

// ---------- run inside the page (page.evaluate, so it is self-contained): one moment, already drawn ----------
const measure = () => {
  const root = document.getElementById('stage'), W = 1920, H = 1080, seen = { checkOpacity: true, checkVisibilityCSS: true };
  const mg = typeof MG !== 'undefined' ? MG : null, drawn = e => e.closest('.st-stg') || (mg && mg.contains(e));
  const hit = document.createElement('style'); hit.textContent = '#stage * { pointer-events: auto !important; }'; document.head.appendChild(hit);
  const memo = fn => { const m = new Map(); return e => { if (!m.has(e)) m.set(e, fn(e)); return m.get(e); }; };
  const css = memo(e => getComputedStyle(e)), svg = e => e instanceof SVGElement, tidy = s => s.replace(/\s+/g, ' ').trim();
  const level = memo(e => (e === root || !e ? 1 : parseFloat(css(e).opacity) * level(e.parentElement)));
  const alpha = c => { if (!c || c === 'none' || c === 'transparent') return 0; const m = /rgba?\(([^)]*)\)/.exec(c), v = m && m[1].split(/[\s,\/]+/).filter(Boolean); return v && v.length > 3 ? parseFloat(v[3]) : 1; };
  const scale = memo(e => { if (svg(e)) { const m = e.getScreenCTM(); return m ? Math.sqrt(Math.abs(m.a * m.d - m.b * m.c)) : 1; }
    let k = 1; for (let x = e; x && x !== root; x = x.parentElement) { const t = css(x).transform, z = css(x).scale; if (z !== 'none') k *= parseFloat(z); if (t !== 'none') { const m = new DOMMatrix(t); k *= Math.sqrt(Math.abs(m.a * m.d - m.b * m.c)); } } return k; });
  // turned away from level: its upright box then holds corners with no letters in them
  const tilted = memo(e => { let m = svg(e) ? e.getScreenCTM() : new DOMMatrix(); if (!svg(e)) for (let x = e; x && x !== root; x = x.parentElement) { const t = css(x).transform, r = css(x).rotate; if (r !== 'none') m = new DOMMatrix(`rotate(${r})`).multiply(m); if (t !== 'none') m = new DOMMatrix(t).multiply(m); } return !!m && Math.abs(m.b) > .02 * Math.hypot(m.a, m.b); });
  const own = memo(e => [...e.childNodes].filter(n => n.nodeType === 3 && n.nodeValue.trim()).flatMap(n => { const r = document.createRange(); r.selectNodeContents(n); return [...r.getClientRects()]; }));
  const box = memo(e => e.getBoundingClientRect()), inside = (r, x, y, p = 0) => x >= r.left + p && x <= r.right - p && y >= r.top + p && y <= r.bottom - p;
  // does this element put paint at x, y? (elementsFromPoint also returns see-through boxes and strokes not drawn on yet)
  const paints = (e, x, y) => {
    const o = level(e); if (o < .3 || /^(svg|g|defs)$/i.test(e.tagName)) return false; const s = css(e);
    if (svg(e)) { const f = alpha(s.fill) * parseFloat(s.fillOpacity), k = parseFloat(s.strokeWidth) > 0 ? alpha(s.stroke) * parseFloat(s.strokeOpacity) : 0;
      const on = e.getAttribute('pathLength') !== '1' || Math.abs(parseFloat(s.strokeDashoffset)) < .05;
      if (o * f >= .3 && (/^(text|tspan)$/i.test(e.tagName) || !e.isPointInFill || e.isPointInFill(new DOMPoint(x, y).matrixTransform(e.getScreenCTM().inverse())))) return true;
      return on && o * k >= .3 && !!e.isPointInStroke && e.isPointInStroke(new DOMPoint(x, y).matrixTransform(e.getScreenCTM().inverse())); }
    if (/^(IMG|VIDEO|CANVAS|IFRAME)$/.test(e.tagName) || o * alpha(s.backgroundColor) >= .3 || /url|gradient/.test(s.backgroundImage)) return true;
    if (parseFloat(s.borderTopWidth) > 0 && o * alpha(s.borderTopColor) >= .3 && !inside(box(e), x, y, parseFloat(s.borderTopWidth) * scale(e))) return true;
    return own(e).some(r => inside(r, x, y)) && o * alpha(s.webkitTextFillColor) >= .3; };
  const who = e => { for (let x = e; x && x !== root; x = x.parentElement) if (x._who) return x._who; return null; };
  const say = e => { const w = who(e), t = tidy(e.textContent || '').slice(0, 30); return w && w !== 'a drawing' ? w : t ? `"${t}"` : w || 'something in front'; };
  const top = (x, y) => document.elementsFromPoint(x, y).filter(e => root.contains(e) && e !== root);
  const tally = m => [...m].sort((a, b) => b[1] - a[1]).map(k => k[0])[0] || '';
  const mm = (rs, a, f) => Math[f](...rs.map(r => r[a])), out = [];
  // ----- labels: text grouped into the line a person reads
  const LINE = 'text,.st-t-title,.st-nm,.st-sub,.st-oline,.st-ovl,.st-code-l,.st-code-h,.st-rc-card,.st-rc-token,.st-wt,.mg-card,.mg-req,.mg-chip,.mg-note,.mg-title,.mg-kick,.mg-label,.mg-lane-h,.mg-group-h,.mg-token';
  const lines = new Map(), tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  for (let n; (n = tw.nextNode());) { const e = n.parentElement; if (!n.nodeValue.trim() || /^(STYLE|SCRIPT)$/i.test(e.tagName) || !drawn(e) || !e.checkVisibility(seen)) continue;
    const l = e.closest(LINE) || e; if (!lines.has(l)) lines.set(l, new Set()); lines.get(l).add(e); }
  for (const [l, es] of lines) {
    const lit = [...es].filter(e => level(e) >= .3), rs = lit.flatMap(own).filter(r => r.width > 1); if (!rs.length) continue;
    const L = mm(rs, 'left', 'min'), R = mm(rs, 'right', 'max'), T = mm(rs, 'top', 'min'), B = mm(rs, 'bottom', 'max'), area = rs.reduce((s, r) => s + r.width * r.height, 0);
    if (R <= 0 || L >= W || B <= 0 || T >= H) continue;
    const part = r => Math.max(0, Math.min(r.right, W) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, H) - Math.max(r.top, 0));
    const text = tidy(l.textContent), same = e => tidy(e.textContent || '') === text;
    if (!l._framingId) l._framingId = window._framingN = (window._framingN || 0) + 1;   // the same line when its words change (a counter)
    const m = { kind: 'label', id: l._framingId, simple: !!(mg && mg.contains(l)), who: who(l) || '', text: text.slice(0, 60), box: [L, T, R - L, B - T].map(v => Math.round(v)), level: Math.max(...lit.map(level)),
      px: Math.min(...lit.map(e => parseFloat(css(e).fontSize) * scale(e))), cut: 1 - rs.reduce((s, r) => s + part(r), 0) / area };
    // points across the middle of the letters: along two rows every 2 px (a thin upright line is caught) and down
    // columns every 2 px (a flat one is); near each box's ends the letters have a margin, so 2 px are left out
    let tot = 0, cov = 0, clip = 0; const by = new Map();
    const probe = (x, y) => { if (x < 0 || y < 0 || x >= W || y >= H) return; tot++; const st = top(x, y), i = st.findIndex(e => e === l || l.contains(e));
      if (i < 0) { clip++; return; }
      const c = st.slice(0, i).find(e => !e.contains(l) && !same(e) && paints(e, x, y)); if (c) { cov++; const k = say(c); by.set(k, (by.get(k) || 0) + 1); } };
    for (const r of rs) { for (const f of [.42, .62]) for (let x = r.left + 2; x < r.right - 2; x += 2) probe(x, r.top + r.height * f);
      for (let x = r.left + 8; x < r.right - 4; x += 40) for (let y = r.top + r.height * .36; y < r.top + r.height * .7; y += 2) probe(x, y); }
    m.covered = tot ? cov / tot : 0; m.hits = cov; m.by = tally(by); const tilt = lit.some(tilted); m.clip = tot && !tilt ? clip / tot : 0;
    // the card it sits on: its own box, or the smallest filled rectangle drawn before it in the same drawing
    let card = l.closest('.st-box,.st-req,.mg-card,.mg-req'); if (card === l) card = null;
    if (!card && svg(l)) { const fr = rs[0], x = fr.left + Math.min(6, fr.width / 2), y = (fr.top + fr.bottom) / 2;
      card = [...l.ownerSVGElement.querySelectorAll('rect')].filter(q => q.compareDocumentPosition(l) & 4 && alpha(css(q).fill) > .3 && level(q) >= .3 && inside(box(q), x, y)).sort((a, b) => box(a).width - box(b).width)[0] || null; }
    if (card && !tilt) { const b = box(card); m.off = Math.round(Math.max(0, R - b.right, b.left - L, B - b.bottom, b.top - T)); }
    out.push(m);
  }
  // ----- people and objects: drawings given a name, and the traveller
  for (const e of root.querySelectorAll('.st-art,.st-req,.st-req-art')) { const w = e._who || (e.classList.contains('st-req-art') ? 'the traveller' : '');
    if (!w || w === 'a drawing' || /^drawing at/.test(w) || !e.checkVisibility(seen) || level(e) < .3) continue;
    const ps = [...e.querySelectorAll('path,line,polyline,polygon,rect,circle,ellipse,.st-rc')].filter(q => level(q) >= .3 && q.checkVisibility(seen)).map(box).filter(r => r.width + r.height > 1); if (!ps.length) continue;
    const L = mm(ps, 'left', 'min'), R = mm(ps, 'right', 'max'), T = mm(ps, 'top', 'min'), B = mm(ps, 'bottom', 'max'); if (R <= 0 || L >= W || B <= 0 || T >= H) continue;
    const vis = (Math.min(R, W) - Math.max(L, 0)) * (Math.min(B, H) - Math.max(T, 0)), by = new Map(); let tot = 0, cov = 0;
    for (let i = .5; i < 12; i++) for (let j = .5; j < 12; j++) { const x = L + (R - L) * i / 12, y = T + (B - T) * j / 12; if (x < 0 || y < 0 || x >= W || y >= H) continue;
      const st = top(x, y), k = st.findIndex(q => e.contains(q) && q !== e && paints(q, x, y)); if (k < 0) continue; tot++;
      const c = st.slice(0, k).find(q => who(q) !== w && paints(q, x, y)); if (c) { cov++; const s = say(c); by.set(s, (by.get(s) || 0) + 1); } }
    out.push({ kind: 'object', who: w, text: w, box: [L, T, R - L, B - T].map(v => Math.round(v)), level: level(e), px: null, cut: 1 - vis / Math.max(1, (R - L) * (B - T)), covered: tot ? cov / tot : 0, by: tally(by), clip: 0 });
  }
  hit.remove(); return out;
};

// ---------- decide: samples [{ stage, t, edge, items: [...] }] in time order, every step seconds ----------
// edge: the scene is sliding in or out or joining another. ok: { stage name: [[start of label, reason], ...] }
function judge(samples, step, ok = {}) {
  const PROBLEMS = ['covered', 'cut off', 'off its card', 'small'];
  for (const [s, list] of Object.entries(ok)) for (const a of list || []) if (!Array.isArray(a) || a.length < 3 || !PROBLEMS.includes(a[1])) { console.error(`framing: stage "${s}": framingOk needs [start of the label, problem, reason], problem one of ${PROBLEMS.join(', ')}; got ${JSON.stringify(a)}. Nothing was judged.`); process.exit(1); }
  const tracks = new Map();
  for (const s of samples) { if (s.edge) continue; const n = {};
    for (const m of s.items) { const id = m.id ? 'label ' + m.id : m.kind + '|' + m.who + '|' + m.text, k = [s.stage, id, n[id] = (n[id] || 0) + 1].join('|');
      if (!tracks.has(k)) tracks.set(k, []); tracks.get(k).push({ ...m, stage: s.stage, t: s.t }); } }
  const pct = v => Math.round(v * 100) + '%', found = [];
  for (const tr of tracks.values()) {
    const near = (a, b) => a && b && Math.abs(a.t - b.t) < step * 1.5 && a.box.every((v, i) => Math.abs(v - b.box[i]) <= 3);
    tr.forEach((m, i) => { m.still = near(m, tr[i - 1]) || near(m, tr[i + 1]); m.full = m.level >= .8; });
    const label = tr[0].kind === 'label', readable = tr.filter(m => m.still && m.full && m.px >= FLOOR - .5 && m.cut < .02 && !(m.hits > 1)).length * step >= 1;
    const tests = {
      covered: [m => label ? m.hits > 1 : m.covered >= .25, m => m.covered, m => `${label && m.covered < .08 ? 'crossed' : pct(m.covered) + ' covered'} by ${m.by}`],
      'cut off': [m => m.cut >= (label ? .02 : .1) && m.cut < 1, m => m.cut < .9 ? 1 + m.cut : m.cut, m => `${pct(m.cut)} outside the frame`],
      'off its card': [m => label && (m.off > 2 || (m.clip > .1 && m.cut < .02 && m.covered < .5)), m => m.off || m.clip, m => m.off > 2 ? `runs ${m.off} px past its card` : `${pct(m.clip)} hidden by the edge of its card`],
      small: [m => label && m.px < FLOOR - .5, m => -m.px, m => `${m.px.toFixed(1)} px on screen, ${FLOOR} needed`],
    };
    for (const [what, [bad, size, tell]] of Object.entries(tests)) {
      const runs = []; for (const m of tr) if (bad(m) && (m.still || what !== 'cut off')) { const r = runs[runs.length - 1]; if (r && m.t - r[r.length - 1].t < step * 2.5) r.push(m); else runs.push([m]); }
      // standing still for two moments, or moving (a label in a camera pan passes by, so 2 s) 
      const long = runs.filter(r => r.filter(m => m.still).length > 1 || (label && r.length * step >= 2)); if (!long.length) continue;
      const lasts = r => (r[r.length - 1].t - r[0].t) + step, best = long.reduce((a, r) => lasts(r) > lasts(a) ? r : a), sure = m => m.still && m.full && !(what === 'cut off' && m.cut >= .9), firm = long.filter(r => r.filter(sure).length * step >= 1);   // a last sliver at the frame edge is only a LOOK
      const pool = firm.length ? firm.flat().filter(sure) : best, most = Math.max(...pool.map(size)), like = pool.filter(m => size(m) >= most - Math.abs(most) * .02), worst = like[Math.floor(like.length / 2)];   // the middle one, so the picture shows it settled
      let list = label && firm.length ? 'FIX' : 'LOOK', note = '';
      if (list === 'FIX' && what === 'small' && readable) { list = 'LOOK'; note = 'large enough at another time'; }
      if (list === 'FIX' && what === 'small' && worst.simple) { list = 'LOOK'; note = 'STORY.motion text'; }
      if (label && !firm.length && !best.some(m => m.still)) note = 'while it moves';
      const why = (ok[worst.stage] || []).find(([a, b]) => a && b === what && worst.text.toLowerCase().startsWith(String(a).toLowerCase())); if (why && list === 'FIX') { list = 'ACCEPTED'; note = why[2]; }
      found.push({ list, stage: worst.stage, what, kind: worst.kind, text: worst.text, detail: tell(worst), note, at: worst.t, box: worst.box,
        runs: (list === 'LOOK' ? long : firm).map(r => [r[0].t, r[r.length - 1].t]), secs: long.reduce((a, r) => a + lasts(r), 0) });
    }
  }
  const order = ['FIX', 'LOOK', 'ACCEPTED'], out = [];
  const beside = ([x, y, w, h], [a, b, c, d]) => x < a + c && a < x + w && y < b + 2 * d && b < y + h + d;   // one under the other, about a line apart
  found.sort((a, b) => order.indexOf(a.list) - order.indexOf(b.list) || a.runs[0][0] - b.runs[0][0]);
  // the lines of one card share a cause and a time: one finding, with a box round all of them
  for (const f of found) { const z = f.runs[f.runs.length - 1][1], g = out.find(o => o.kind === 'label' && f.kind === 'label' && ['list', 'stage', 'what', 'note'].every(k => o[k] === f[k]) && Math.abs(o.runs[0][0] - f.runs[0][0]) < 1 && Math.abs(o.runs[o.runs.length - 1][1] - z) < 1 && beside(o.box, f.box));
    if (!g) { out.push({ ...f, more: [] }); continue; }
    g.more.push(f.text); const [x, y, w, h] = g.box, [a, b, c, d] = f.box, L = Math.min(x, a), T = Math.min(y, b); g.box = [L, T, Math.max(x + w, a + c) - L, Math.max(y + h, b + d) - T]; }
  return out;
}
const clock = t => { const c = Math.round(t * 10); return `${Math.floor(c / 600)}:${(c % 600 / 10).toFixed(1).padStart(4, '0')}`; };
const line = f => { const r = f.runs.slice(0, 3).map(([a, b]) => `${clock(a)} to ${clock(b)}`).join(', ') + (f.runs.length > 3 ? ` and ${f.runs.length - 3} more` : '');
  return `${f.list}  ${r}  ${f.kind === 'label' ? `"${f.text}"${f.more.length ? ` and ${f.more.length} more beside it` : ''}` : f.text}: ${f.detail}${f.note ? ` (${f.note})` : ''}  [${f.stage}]`; };
const summary = (found, n) => `framing: ${n} moments measured; ${['FIX', 'LOOK', 'ACCEPTED'].map(l => `${found.filter(f => f.list === l).length} ${l}`).join(', ')}`;

module.exports = { measure, judge, line, summary };
if (require.main === module) {
  const d = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8')), found = judge(d.samples, d.step, d.ok);
  for (const f of found) console.log(line(f)); console.log(summary(found, d.samples.length)); process.exitCode = found.some(f => f.list === 'FIX') ? 1 : 0;
}
