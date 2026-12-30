'use strict';
const $ = id => document.getElementById(id);
const book = $('book'), stage = $('stage'), root = document.documentElement;
const el = (cls, html = '') => { const e = document.createElement('div'); e.className = cls; e.innerHTML = html; return e; };
const store = { get(k) { try { return localStorage.getItem(k); } catch { return null; } }, set(k, v) { try { localStorage.setItem(k, v); } catch { } } };
const GAP = 40, ZOOMS = [.8, .9, 1, 1.12, 1.25, 1.45, 1.7];

let meta, N, text = [], loading = new Map();
let two, W, H, tw, th, zoom = +(store.get('zoom') ?? 2);
let at = { p: 1, s: 0 };                // first visible leaf: page p, part s (a page splits into parts on small screens)
let sizes = new Map(), leaves = new Map();
let want = 0;                           // the page asked for, when it is the right-hand one of the pair
let busy = null, slow = 0, lite = false; // lite: this visit's turns were too slow, use the light one
let flip = store.get('flip') !== '0';   // the reader's own switch for the turn animation

/* ---------- data ---------- */
const slug = p => meta.labels[p - 1].toLowerCase().replace('ả', 'a').replace('ì', 'i').replace(' ', '-');
function chunk(c) {
  if (c < 0 || c * meta.chunk >= N) return null;
  if (!loading.has(c)) loading.set(c, fetch(`data/${c}.json`).then(r => { if (!r.ok) throw Error(r.status); return r.json(); })
    .then(a => a.forEach((h, i) => { text[c * meta.chunk + i + 1] = h; })).catch(e => { loading.delete(c); throw e; }));
  return loading.get(c);
}
const need = (a, b) => { const j = []; for (let c = Math.floor((Math.max(1, a) - 1) / meta.chunk); c <= Math.floor((Math.min(N, b) - 1) / meta.chunk); c++) j.push(chunk(c)); return Promise.all(j); };
const ready = (a, b) => { for (let p = Math.max(1, a); p <= Math.min(N, b); p++) if (text[p] === undefined) return false; return true; };

/* ---------- layout ---------- */
const probe = el('leaf'); probe.style.visibility = 'hidden'; probe.innerHTML = '<div class="clip"><div class="txt"></div></div>';
function layout() {
  const cs = stage.getBoundingClientRect(), aw = cs.width, ah = cs.height;
  two = aw >= 640 && aw >= ah * 1.05;
  const edge = two ? 28 : aw > 600 ? 24 : 0;
  H = Math.floor(ah - (ah > 500 && edge ? 12 : 0));
  const widest = H < 420 ? H * 1.7 : Math.max(H * .77, Math.min(600, H * .95));
  W = Math.floor(Math.min((aw - edge) / (two ? 2 : 1), widest));
  if (!two && aw <= 600) W = Math.floor(aw);
  const px = Math.round(Math.max(18, Math.min(60, W * .095))), pt = H < 420 ? 30 : 46, pb = H < 420 ? 26 : 38;
  tw = W - 2 * px; th = H - pt - pb;
  // the size at which a full printed page (30 lines of 52 letters) just fills the leaf
  let f = Math.sqrt(tw * th / 1130);
  f = (f < 14.6 ? (tw < 300 ? 16 : 17) : Math.min(f, 22)) * ZOOMS[zoom];
  const v = { w: W, h: H, bw: two ? 2 * W : W, spine: two ? W : 0, px, pt, pb, tw, th, f: f.toFixed(2) };
  for (const k in v) book.style.setProperty('--' + k, v[k] + 'px');
  book.classList.toggle('two', two);
  sizes.clear(); leaves.clear();
}
const single = h => h.includes('<figure') || h.startsWith('<div');
/** How page p sits on a leaf: number of parts, font scale and line height. Tries slightly tighter setting to save a part. */
function fit(p) {
  if (p < 1 || p > N) return { n: 1 };
  let r = sizes.get(p); if (r) return r;
  if (single(text[p])) r = { n: 1, k: 1, l: 1.5 };
  else {
    if (!probe.isConnected) book.append(probe);
    const t = probe.firstChild.firstChild; t.innerHTML = text[p]; t.style.fontSize = 'var(--f)'; t.style.columns = 'auto';
    // a table too wide for the leaf is set in smaller type
    const tables = [...t.querySelectorAll('table')].map(b => { let z = parseFloat(getComputedStyle(b).fontSize) / parseFloat(getComputedStyle(t).fontSize); for (let i = 0; i < 4 && b.offsetWidth > tw + 1; i++) b.style.fontSize = (z *= tw / b.offsetWidth * .985) + 'em'; return z; });
    t.style.columns = '';
    const parts = (k, l) => { t.style.fontSize = `calc(var(--f)*${k})`; t.style.lineHeight = l; return Math.max(1, Math.round((t.scrollWidth + GAP) / (tw + GAP))); };
    r = { n: parts(1, 1.55), k: 1, l: 1.55 };
    if (r.n > 1) for (const [k, l] of [[.97, 1.5], [.94, 1.45], [.9, 1.42]]) { const n = parts(k, l); if (n < r.n) { r = { n, k, l }; break; } }
    r.tables = tables; t.textContent = '';
  }
  sizes.set(p, r); return r;
}
const chapter = p => { let c = null; for (const t of meta.toc) { if (t[0] > p) break; c = t; } return c; };
function leaf(pos) {
  if (!pos || pos.p < 1 || pos.p > N) return null;
  const key = pos.p + '.' + pos.s; let e = leaves.get(key);
  if (e) { leaves.delete(key); leaves.set(key, e); return e; }
  const { n, k, l, tables } = fit(pos.p), c = chapter(pos.p), h = text[pos.p];
  e = el('leaf' + (pos.p === 1 ? ' cover' : ''),
    `<div class="rh">${pos.p > 8 && c && c[0] !== pos.p ? c[1] : ''}</div><div class="clip"><div class="txt${single(h) ? ' fix' : ''}">${h}</div></div><div class="pn">${meta.labels[pos.p - 1]}${n > 1 ? ` <span aria-hidden="true">· ${pos.s + 1}/${n}</span>` : ''}</div>`);
  e.dataset.p = pos.p;
  const t = e.querySelector('.txt'); t.style.fontSize = `calc(var(--f)*${k})`; t.style.lineHeight = l;
  if (tables) t.querySelectorAll('table').forEach((b, i) => b.style.fontSize = tables[i] + 'em');
  if (pos.s) t.style.transform = `translateX(${-pos.s * (tw + GAP)}px)`;
  leaves.set(key, e);
  if (leaves.size > 10) leaves.delete(leaves.keys().next().value);
  return e;
}

/* ---------- positions ---------- */
const fwd = a => a.s + 1 < fit(a.p).n ? { p: a.p, s: a.s + 1 } : { p: a.p + 1, s: 0 };
const back = a => a.s ? { p: a.p, s: a.s - 1 } : { p: a.p - 1, s: fit(a.p - 1).n - 1 };
const view = a => two ? [a, fwd(a)] : [a];
function step(dir) {                     // the position one turn away, or null at either end
  if (!two) { const a = dir > 0 ? fwd(at) : back(at); return a.p < 1 || a.p > N ? null : a; }
  if (dir > 0) { const a = fwd(fwd(at)); return a.p > N ? null : a; }
  if (at.p < 1) return null;
  const a = back(at); if (a.p < 1) return { p: 0, s: 0 };
  const b = back(a); return b.p < 1 ? { p: 0, s: 0 } : b;
}
function open(p) {                       // the position that shows page p; keeps even pages on the left as printed
  if (!two) return { p, s: 0 };
  if (p === 1) return { p: 0, s: 0 };
  return p % 2 && p > 1 && fit(p - 1).n === 1 ? { p: p - 1, s: 0 } : { p, s: 0 };
}
const shown = () => Math.max(1, at.p);

/* ---------- drawing ---------- */
const side = (e, right) => { if (e) { e.classList.toggle('right', !!right); e.style.cssText = ''; } return e; };
function draw() {
  const v = view(at).map(leaf), kids = [];
  if (two) { const f = shown() / N; book.style.setProperty('--sl', 2 + 9 * f + 'px'); book.style.setProperty('--sr', 11 - 9 * f + 'px'); kids.push(el('stack l'), el('stack r')); }
  v.forEach((e, i) => e && kids.push(side(e, two && i)));
  book.replaceChildren(...kids);
  book.classList.toggle('shut', two && !v[0]); book.classList.toggle('end', two && !v[1]);
  status();
  (window.requestIdleCallback || setTimeout)(prepare);
}
function prepare() {                     // build the neighbours so the next turn starts at once
  if (busy) return;
  const p = shown();
  need(p - 3, p + 5).then(() => { if (busy) return; for (const d of [1, -1]) { const a = step(d); if (a) view(a).forEach(leaf); } }).catch(() => { });
}
function status() {
  const vis = view(at).map(v => v.p), p = want && vis.includes(want) ? want : shown(), c = chapter(want === p ? p : Math.min(N, Math.max(...vis)));
  $('slide').value = p; $('slide').style.setProperty('--at', (p - 1) / (N - 1) * 100 + '%'); $('slide').setAttribute('aria-valuetext', 'Trang ' + meta.labels[p - 1]);
  if (document.activeElement !== $('num')) $('num').value = meta.labels[p - 1];
  $('where').textContent = c ? c[1] : 'Lương Định Của – Nhà nông học vì dân, vì nước';
  $('prev').disabled = two ? at.p < 1 : at.p === 1 && !at.s; $('next').disabled = !step(1);
  history.replaceState(null, '', '#' + slug(p)); store.set('page', p);
}

/* ---------- the page turn ---------- */
const cut = (poly, m, n, sign) => {      // clip a polygon by the fold line
  const out = [], d = q => ((q[0] - m[0]) * n[0] + (q[1] - m[1]) * n[1]) * sign;
  poly.forEach((a, i) => { const b = poly[(i + 1) % poly.length], x = d(a), y = d(b); if (x >= 0) out.push(a); if (x * y < 0) { const t = x / (x - y); out.push([a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])]); } });
  return out;
};
const css = pts => pts.length > 2 ? `polygon(${pts.map(q => q[0].toFixed(1) + 'px ' + q[1].toFixed(1) + 'px').join(',')})` : 'polygon(0 0,0 0,0 0)';

/** Sets up a turn to position `to`. All geometry is in sheet space: x runs 0 (spine) … W (free edge), whichever side turns. */
function Turn(to, dir) {
  const a = view(at).map(leaf), b = view(to).map(leaf), mirror = two && dir < 0, layer = el('turn');
  let front, flap;
  const under = [];
  if (two) {
    if (dir > 0) { under.push(side(a[0]), side(b[1], 1)); front = side(a[1], 1); flap = side(b[0]); }
    else { under.push(side(b[0]), side(a[1], 1)); front = side(a[0]); flap = side(b[1], 1); }
  } else { front = side(dir > 0 ? a[0] : b[0]); under.push(side(dir > 0 ? b[0] : a[0])); }
  flap = flap || el('leaf blank'); front = front || el('leaf blank');
  flap.classList.add('flap');
  const well = el('well'), shade = el('shade'), gloss = el('gloss');
  well.style.left = two && dir > 0 ? W + 'px' : 0; well.append(shade);
  layer.append(...under.filter(Boolean), well, front, flap); flap.append(gloss);
  book.replaceChildren(...[...book.children].filter(k => k.classList.contains('stack')), layer);
  book.classList.toggle('shut', two && !(dir > 0 ? b[0] : b[0])); book.classList.toggle('end', two && !b[1]);
  const start = !two && dir < 0 ? -W : W, end = -start;
  const me = { to, dir, start, end, cy: H, x: start, y: H, front, flap, gloss, layer };
  me.put = (x, y) => {
    const cy = me.cy, D = Math.hypot(W, H);
    let k = Math.hypot(x, y - cy); if (k > W) { x *= W / k; y = cy + (y - cy) * W / k; }            // the sheet is held at the spine …
    k = Math.hypot(x, y - (H - cy)); if (k > D) { x *= D / k; y = H - cy + (y - (H - cy)) * D / k; }  // … at both corners
    me.x = x; me.y = y;
    const dx = W - x, dy = cy - y, d = Math.hypot(dx, dy);
    if (d < 1) { front.style.clipPath = ''; flap.style.visibility = shade.style.visibility = 'hidden'; return; }
    flap.style.visibility = shade.style.visibility = '';
    const n = [dx / d, dy / d], m = [(W + x) / 2, (cy + y) / 2], c = m[0] * n[0] + m[1] * n[1];
    const A = 1 - 2 * n[0] * n[0], B = 2 * n[0] * n[1], E = 1 - 2 * n[1] * n[1], rect = [[0, 0], [W, 0], [W, H], [0, H]];
    const flip = q => [W - q[0], q[1]], same = q => q;
    const keep = cut(rect, m, n, -1), fold = cut(rect, m, n, 1), toF = mirror ? flip : same, toB = mirror ? same : flip;
    front.style.clipPath = css(keep.map(toF)); flap.style.clipPath = css(fold.map(toB));
    flap.style.transform = mirror ? `matrix(${-A},${-B},${B},${E},${-2 * c * n[0]},${2 * c * n[1]})` : `matrix(${-A},${B},${-B},${E},${A * W + 2 * c * n[0]},${-B * W + 2 * c * n[1]})`;
    const strip = (e, map, sx) => { const o = map(m); e.style.transform = `translate(${o[0]}px,${o[1]}px) rotate(${Math.atan2(n[1], n[0] * sx)}rad)`; };
    strip(shade, toF, mirror ? -1 : 1); strip(gloss, toB, mirror ? 1 : -1);
    shade.style.opacity = gloss.style.opacity = Math.min(1, d / 80);
  };
  me.clean = () => { gloss.remove(); flap.classList.remove('flap'); for (const e of [front, flap]) e.style.cssText = ''; };
  me.put(start, H);
  return me;
}
function settle(t, done) {               // glide to the finished (or cancelled) position
  const x0 = t.x, y0 = t.y, x1 = done ? t.end : t.start, lift = (t.cy ? -1 : 1) * H * .13, far = Math.abs(x1 - x0) / (2 * W);
  const ms = Math.max(140, (two ? 680 : 520) * far); let t0, last, gaps = [];
  t.stop = () => { cancelAnimationFrame(t.raf); finish(t, done); };
  const tick = now => {
    t0 ??= now; if (last) gaps.push(now - last); last = now;
    const u = Math.min(1, (now - t0) / ms), e = u < .5 ? 2 * u * u : 1 - (2 - 2 * u) ** 2 / 2;
    t.put(x0 + (x1 - x0) * e, y0 + (t.cy - y0) * e + lift * far * Math.sin(Math.PI * e));
    if (u < 1) { t.raf = requestAnimationFrame(tick); return; }
    if (gaps.length > 4) { slow = gaps.sort((a, b) => a - b)[gaps.length >> 1] > 42 ? slow + 1 : 0; lite = slow > 1; }   // too heavy for this device
    finish(t, done);
  };
  t.raf = requestAnimationFrame(tick);
}
function finish(t, done) { t.clean(); busy = null; if (done) at = t.to; draw(); }

function swing(to, dir) {                // light turn for slow devices: the sheet swings on the spine, transform only
  const t = Turn(to, dir), hinge = (e, right) => { e.style.transformOrigin = (right ? 0 : 100) + '% 50%'; };
  t.gloss.remove(); t.flap.style.clipPath = t.front.style.clipPath = t.flap.style.transform = ''; t.layer.querySelector('.well').remove();
  t.flap.classList.remove('flap'); t.flap.style.visibility = 'hidden';
  const run = (e, from, till, ease) => e.animate([{ transform: from }, { transform: till }], { duration: two ? 230 : 460, easing: ease, fill: 'both' });
  let anim; busy = t;
  const end = () => { t.stop = null; anim && anim.cancel(); finish(t, true); };
  t.stop = end;
  const P = 'perspective(2200px) ';
  if (!two) {                            // one page: it lifts and folds away over the left edge, as a leaf of a book does
    const veil = el('veil'), up = P + 'rotateY(0)', gone = P + 'rotateY(-90deg)', on = dir > 0;
    t.front.before(veil); hinge(t.front, true);
    veil.animate([{ opacity: on ? 1 : 0 }, { opacity: on ? 0 : 1 }], { duration: 460, fill: 'both' });
    anim = on ? run(t.front, up, gone, 'cubic-bezier(.45,.05,.75,.6)') : run(t.front, gone, up, 'cubic-bezier(.25,.4,.55,.95)');
    anim.onfinish = end; return;
  }
  hinge(t.front, dir > 0); hinge(t.flap, dir < 0);
  anim = run(t.front, P + 'rotateY(0)', P + `rotateY(${-90 * dir}deg)`, 'ease-in');
  anim.onfinish = () => { t.front.style.visibility = 'hidden'; t.flap.style.visibility = ''; const a = run(t.flap, P + `rotateY(${90 * dir}deg)`, P + 'rotateY(0)', 'ease-out'); anim.cancel(); anim = a; a.onfinish = end; };
}

function move(to, dir) {
  if (!to) return;
  if (busy) busy.stop ? busy.stop() : finish(busy, false);
  if (!flip) { at = to; draw(); return; }
  if (lite) { swing(to, dir); return; }
  busy = Turn(to, dir); settle(busy, true);
}
let ask = 0, waiting = -1, owed = 0;     // turns asked for while their pages are still loading are owed, not lost
async function turn(dir) {
  want = 0;
  if (waiting === ask) { owed += dir; return; }
  if (busy && busy.stop) busy.stop();
  const p = shown(), id = ++ask;
  if (ready(p - 3, p + 5)) return move(step(dir), dir);
  waiting = id; owed = dir;
  try { await need(p - 3, p + 5); } catch { if (id === ask && !ready(p - 2, p + 3)) { waiting = -1; return toast('Không tải được trang. Hãy kiểm tra kết nối mạng.'); } }
  if (id !== ask) return;
  waiting = -1; if (!owed) return;
  const d = Math.sign(owed); let n = Math.abs(owed);
  move(step(d), d); while (--n > 0) turn(d);
}
async function go(p) {
  const id = ++ask; p = Math.max(1, Math.min(N, p));
  try { await need(p - 2, p + 3); } catch { return toast('Không tải được trang. Hãy kiểm tra kết nối mạng.'); }
  if (id !== ask) return;
  if (busy && busy.stop) busy.stop();
  want = p;
  if (view(at).some(v => v.p === p && !v.s)) return status();
  const to = open(p); move(to, to.p > at.p || (to.p === at.p && to.s > at.s) ? 1 : -1);
}
let toastTimer;
function toast(m) { const t = $('toast'); t.textContent = m; t.classList.add('on'); clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove('on'), 3600); }

/* ---------- dragging: fingers turn from anywhere, a mouse from the outer edge (elsewhere it selects text) ---------- */
let drag = null;
const picked = () => { const s = getSelection(); return s && !s.isCollapsed; };
book.addEventListener('pointerdown', e => {
  if (e.button || !e.isPrimary || root.classList.contains('zoomed')) { drag = null; return; }
  const r = book.getBoundingClientRect(), x = e.clientX - r.left, bw = r.width, mouse = e.pointerType === 'mouse', rim = Math.max(26, parseFloat(book.style.getPropertyValue('--px')) * .85);
  const edge = x > bw - rim ? 1 : x < rim ? -1 : 0;
  drag = { x: e.clientX, y: e.clientY, t: e.timeStamp, id: e.pointerId, mouse, edge, had: picked(), top: e.clientY - r.top < r.height / 2 };
  if (mouse && edge) e.preventDefault();
});
addEventListener('pointermove', e => {
  if (!drag || e.pointerId !== drag.id) return;
  const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
  if (!drag.turn) {
    if (drag.mouse ? !drag.edge || Math.abs(dx) < 4 : Math.abs(dx) < 9) return;
    if (!drag.mouse && (Math.abs(dy) > Math.abs(dx) * .9 || e.timeStamp - drag.t > 450 || picked())) { drag = null; return; }
    const dir = dx < 0 ? 1 : -1;
    if (busy && busy.stop) busy.stop();
    if (busy || (drag.mouse && drag.edge !== dir)) { drag = null; return; }
    if (!ready(shown() - 3, shown() + 5)) { drag = null; turn(dir); return; }   // turns as soon as the pages arrive
    const to = step(dir);
    if (!to || lite || !flip) { drag = null; if (to) move(to, dir); return; }
    drag.turn = busy = Turn(to, dir); drag.turn.cy = drag.top ? 0 : H; drag.dir = dir; drag.vx = 0; drag.lx = e.clientX; drag.lt = e.timeStamp;
    ask++; want = 0;
  }
  const t = drag.turn, gain = drag.mouse && two ? 1 : two ? 1.5 : 2;
  const pull = two || drag.dir > 0 ? W - Math.max(0, -dx * drag.dir) * gain : -W + Math.max(0, dx) * gain;
  const dt = e.timeStamp - drag.lt; if (dt > 0) { drag.vx = .6 * drag.vx + .4 * (e.clientX - drag.lx) / dt; drag.lx = e.clientX; drag.lt = e.timeStamp; }
  cancelAnimationFrame(drag.raf);
  drag.raf = requestAnimationFrame(() => t.put(Math.max(-W, Math.min(W, pull)), t.cy ? Math.min(H, H + Math.min(0, dy) * .5 - 6) : Math.max(0, Math.max(0, dy) * .5 + 6)));
});
const release = e => {
  if (!drag || e.pointerId !== drag.id) return;
  const d = drag; drag = null;
  if (d.turn) { cancelAnimationFrame(d.raf); const gone = Math.abs(d.turn.x - d.turn.start) / (2 * W), v = -d.vx * d.dir; settle(d.turn, e.type === 'pointerup' && v > -.15 && (gone > .3 || v > .35)); return; }
  if (e.type !== 'pointerup' || d.had || picked() || Math.hypot(e.clientX - d.x, e.clientY - d.y) > 8 || e.timeStamp - d.t > 400) return;
  const hit = e.target.closest && e.target.closest('a,img');
  if (hit && hit.tagName === 'IMG' && !hit.closest('.cover')) return zoomIn(hit);
  if (hit && hit.tagName === 'A') return;
  const r = book.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, z = d.mouse ? .06 : .2;
  if (hit) turn(1); else if (x > 1 - z) turn(1); else if (x < z) turn(-1);
};
addEventListener('pointerup', release); addEventListener('pointercancel', release);
book.addEventListener('dragstart', e => e.preventDefault());
if (window.visualViewport) visualViewport.addEventListener('resize', () => root.classList.toggle('zoomed', visualViewport.scale > 1.05));

function zoomIn(img) { const d = $('photo'); d.firstChild.src = img.src; d.firstChild.alt = img.alt; d.lastChild.textContent = img.alt; d.showModal(); }
$('photo').onclick = () => $('photo').close();

/* ---------- contents, page grid, index ---------- */
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const link = (p, body, cls = '') => `<a href="#${slug(p)}" data-p="${p}"${cls && ` class="${cls}"`}>${body}</a>`;
function buildToc() {
  $('toc').innerHTML = meta.toc.map(([p, t, who, part, subs]) =>
    link(p, `<span>${part ? `<b>${part}</b>` : ''}${esc(t)}</span><i>${meta.labels[p - 1]}</i>${who ? `<small>${esc(who)}</small>` : ''}`, part ? 'part2' : '')
    + (subs || []).map(([q, s]) => link(q, `<span>${esc(s)}</span><i>${meta.labels[q - 1]}</i>`, 'sub')).join('')).join('');
}
function buildGrid() {
  let h = '';
  for (let a = 1; a <= N; a += 50) {
    const b = Math.min(N, a + 49), name = p => meta.labels[p - 1];
    h += `<section><h3>${name(a)} – ${name(b)}</h3><div>`;
    for (let p = a; p <= b; p++) h += link(p, name(p), /\D/.test(name(p)) ? 'im' : '');
    h += '</div></section>';
  }
  $('grid').innerHTML = h;
}
async function buildIndex() {
  const box = $('index'); if (box.firstChild) return;
  let data; try { data = await (await fetch('data/index.json')).json(); } catch { box.innerHTML = '<p class="note">Không tải được chỉ mục. Hãy kiểm tra kết nối mạng rồi mở lại.</p>'; setTimeout(() => box.textContent = '', 3000); return; }
  box.innerHTML = '<label><input type="search" placeholder="Lọc theo tên, địa danh, giống lúa…" aria-label="Lọc chỉ mục"></label>' + data.map(([g, rows]) =>
    `<section><h3>${g}</h3>${rows.map(([t, ps]) => `<p data-t="${plain(t)}"><b>${esc(t)}</b>${ps.slice(0, 14).map(p => link(p, meta.labels[p - 1])).join('')}${ps.length > 14 ? `<button data-more="${ps.slice(14)}">+${ps.length - 14} trang</button>` : ''}</p>`).join('')}</section>`).join('');
  box.querySelector('input').oninput = e => {
    const q = plain(e.target.value.trim());
    box.querySelectorAll('section').forEach(s => { let any = false; s.querySelectorAll('p').forEach(p => { p.hidden = !p.dataset.t.includes(q); any ||= !p.hidden; }); s.hidden = !any; });
  };
}
const plain = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f"]/g, '').replace(/đ/g, 'd');
function tab(name) {
  document.querySelectorAll('[role=tab]').forEach(b => b.setAttribute('aria-selected', b.dataset.tab === name));
  for (const id of ['toc', 'grid', 'index']) $(id).hidden = id !== name;
  if (name === 'grid' && !$('grid').firstChild) buildGrid();
  if (name === 'index') buildIndex();
  mark(name);
}
function mark(name) {
  const box = $(name), vis = view(at).map(v => v.p);
  box.querySelectorAll('[aria-current]').forEach(a => a.removeAttribute('aria-current'));
  if (name === 'index') return;
  const links = [...box.querySelectorAll('a')], hit = name === 'grid' ? links.filter(a => vis.includes(+a.dataset.p)) : links.filter(a => +a.dataset.p <= Math.max(...vis)).slice(-1);
  hit.forEach(a => a.setAttribute('aria-current', 'page')); if (hit[0]) hit[0].scrollIntoView({ block: 'center' });
}
$('menu').onclick = () => { $('panel').showModal(); mark(document.querySelector('[role=tab][aria-selected=true]').dataset.tab); };
$('panel').onclick = e => {
  const t = e.target.closest('[data-tab]'), more = e.target.closest('[data-more]');
  if (e.target === $('panel') || e.target.closest('#close')) return $('panel').close();
  if (t) return tab(t.dataset.tab);
  if (more) more.outerHTML = more.dataset.more.split(',').map(p => link(+p, meta.labels[p - 1])).join('');
};
document.addEventListener('click', e => { const a = e.target.closest('a[data-p]'); if (!a) return; e.preventDefault(); if ($('panel').open) $('panel').close(); go(+a.dataset.p); });

/* ---------- controls ---------- */
$('prev').onclick = () => turn(-1); $('next').onclick = () => turn(1);
$('slide').oninput = e => { e.target.style.setProperty('--at', (e.target.value - 1) / (N - 1) * 100 + '%'); $('num').value = meta.labels[e.target.value - 1]; $('where').textContent = chapter(+e.target.value)?.[1] ?? ''; };
$('slide').onchange = e => go(+e.target.value);
$('num').onfocus = e => e.target.select();
$('num').onblur = () => status();
$('jump').onsubmit = e => {
  e.preventDefault(); const raw = $('num').value.trim().toLowerCase(), n = parseInt(raw, 10);
  let p = meta.labels.findIndex(l => l.toLowerCase() === raw) + 1;
  if (!p && n) { p = meta.labels.findIndex(l => +l >= n) + 1 || N; if (n === 388 || n === 389) toast('Bản quét gốc thiếu trang 388 và 389.'); }
  if (!p) return toast(`Hãy nhập số trang từ 1 đến ${meta.labels[N - 1]}.`);
  $('num').blur(); go(p);
};
function resize() { if (busy) busy.stop ? busy.stop() : finish(busy, false); const p = want || shown(), old = fit(p), part = at.p === p ? at.s / old.n : 0; layout(); want = p; at = open(p); const n = fit(p).n; if (at.p === p && n > 1) at.s = Math.min(n - 1, Math.floor(part * n + .01)); draw(); }
const setZoom = d => { const z = Math.max(0, Math.min(ZOOMS.length - 1, zoom + d)); if (z === zoom) return toast(d > 0 ? 'Đã là cỡ chữ lớn nhất.' : 'Đã là cỡ chữ nhỏ nhất.'); zoom = z; store.set('zoom', z); resize(); };
$('smaller').onclick = () => setZoom(-1); $('bigger').onclick = () => setZoom(1);
const THEMES = {
  'Trang sáng, chữ tối': { white: 'Trắng', ivory: 'Giấy ngà', rice: 'Đồng lúa', sky: 'Trời xanh', lotus: 'Hồng sen', cover: 'Bìa sách', leaf: 'Xanh lá', grey: 'Xám' },
  'Trang tối, chữ sáng': { night: 'Đêm xanh', black: 'Đen' },
};
function paint(t) {
  if (!Object.values(THEMES).some(g => g[t])) t = 'white';
  root.dataset.theme = t; document.querySelector('[name=theme-color]').content = getComputedStyle(root).getPropertyValue('--desk').trim();
  document.querySelectorAll('#themes button').forEach(b => b.setAttribute('aria-pressed', b.dataset.pick === t));
}
$('themes').innerHTML = Object.entries(THEMES).map(([group, list]) => `<h3>${group}</h3><div>` + Object.entries(list).map(([t, name]) =>
  `<button data-pick="${t}"><i data-theme="${t}" aria-hidden="true">Aa</i>${name}</button>`).join('') + '</div>').join('') + '<label><input type="checkbox" id="flip"> Hiệu ứng lật trang</label>';
$('flip').checked = flip;
$('flip').onchange = e => { flip = e.target.checked; store.set('flip', flip ? '1' : '0'); };
$('theme').onclick = () => $('themes').showModal();
$('themes').onclick = e => { const b = e.target.closest('[data-pick]'); if (b) { store.set('theme', b.dataset.pick); paint(b.dataset.pick); } else if (e.target === $('themes')) $('themes').close(); };
paint(store.get('theme'));
addEventListener('keydown', e => {
  if (e.target.matches('input') || document.querySelector('dialog[open]') || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return;
  const k = { ArrowRight: 1, PageDown: 1, ArrowLeft: -1, PageUp: -1 }[e.key];
  if (k) { e.preventDefault(); turn(k); } else if (e.key === 'Home') go(1); else if (e.key === 'End') go(N);
});
const fromHash = () => { const h = decodeURIComponent(location.hash.slice(1)); for (let p = 1; h && p <= N; p++) if (slug(p) === h) return p; return 0; };
addEventListener('hashchange', () => { const p = fromHash(); if (p) go(p); });

/* ---------- start ---------- */
(async () => {
  try {
    meta = await (await fetch('data/meta.json')).json(); N = meta.n;
    const p = fromHash() || Math.min(N, +store.get('page') || 1);
    const font = document.fonts ? document.fonts.load('16px Book') : Promise.resolve();
    await Promise.all([need(p - 2, p + 3), Promise.race([font, new Promise(r => setTimeout(r, 1500))]).catch(() => { })]);   // pages are measured in the book's own type
    $('slide').max = N; $('of').textContent = '/ ' + meta.labels[N - 1];
    layout(); at = open(want = p); draw(); buildToc();
  } catch (e) { console.error(e); book.replaceWith(el('note', 'Không tải được sách. Hãy kiểm tra kết nối mạng rồi tải lại trang.')); return; }
  let size = stage.clientWidth + 'x' + stage.clientHeight, timer;
  new ResizeObserver(() => { const s = stage.clientWidth + 'x' + stage.clientHeight; if (s === size || document.activeElement === $('num')) return; clearTimeout(timer); timer = setTimeout(() => { size = s; resize(); }, 120); }).observe(stage);
  if (document.fonts) document.fonts.ready.then(() => { if (!drag) resize(); });
  if ('serviceWorker' in navigator && location.protocol === 'https:') {
    const sw = navigator.serviceWorker, had = sw.controller;     // a new version found while opening is shown at once
    sw.addEventListener('controllerchange', () => { if (had && performance.now() < 15000) location.reload(); });
    sw.register('sw.js').catch(() => { });
  }
})();
