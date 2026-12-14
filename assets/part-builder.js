// True Part Fabrication: part builder. Templates -> 2D flat pattern (SVG, DXF) and 3D model (preview, STL).
import * as THREE from 'three';
import { OrbitControls } from './vendor/OrbitControls.js';

const T = JSON.parse(document.getElementById('pb-templates').textContent);
const AI_URL = document.getElementById('pb').dataset.ai || '';
const $ = (s, r = document) => r.querySelector(s);
const IN = 25.4;

// ---------- materials ----------
const MATS = {
  print: [
    { id: 'PETG', name: 'PETG (rigid, general use)', rho: 1.27, color: 0xe3262f },
    { id: 'ASA', name: 'ASA (outdoors, heat and sun)', rho: 1.07, color: 0xd9d9d9 },
    { id: 'PLA', name: 'PLA (indoor, low cost)', rho: 1.24, color: 0x3a7bd5 },
    { id: 'TPU', name: 'TPU (flexible)', rho: 1.21, color: 0x222222 },
    { id: 'PA-CF', name: 'Carbon-fiber nylon (stiff, strong)', rho: 1.1, color: 0x3b3b3b }
  ],
  metal: [
    { id: 'Steel', name: 'Mild steel (A36/1008)', rho: 7.85, color: 0x8a8f96, bend: true },
    { id: 'SS304', name: '304 stainless steel', rho: 8.0, color: 0xb8bec6, bend: true },
    { id: 'AL5052', name: '5052 aluminum (bends well)', rho: 2.68, color: 0xd0d4da, bend: true },
    { id: 'AL6061', name: '6061-T6 aluminum (flat parts)', rho: 2.7, color: 0xc9ced4, bend: false }
  ]
};
const GAUGES = [['.048 in (18 ga)', .048], ['.060 in (16 ga)', .06], ['.074 in (14 ga)', .074], ['.090 in', .09], ['.125 in (1/8)', .125], ['.187 in (3/16)', .1875], ['.250 in (1/4)', .25]];

// ---------- state ----------
const S = { t: 'plate', unit: 'in', proc: 'metal', mat: 'Steel', thMetal: 0.125, thPrint: 5, qty: 1, p: {} };
const tpl = id => T.find(x => x.id === id);
function defaults(id) {
  const o = {};
  tpl(id).params.forEach(a => {
    let v = a[2];
    if (a[5] === 'len' && S.unit === 'in' && v > 0) { const st = v < 25.4 ? 1 / 16 : 1 / 4; v = Math.max(st, Math.round(v / IN / st) * st) * IN; }
    else if (a[5] === 'len' && S.unit === 'mm' && v > 0) v = v < 10 ? Math.round(v * 2) / 2 : Math.round(v);
    o[a[0]] = v;
  });
  return o;
}

// ---------- 2D geometry: loops of segments ----------
// seg: {l:[x1,y1,x2,y2]} | {a:[cx,cy,r,a0,a1]} (degrees, ccw) | {c:[cx,cy,r]}
const D2R = Math.PI / 180;
function rrect(x, y, w, h, r) {
  r = Math.max(0, Math.min(r, w / 2 - 1e-6, h / 2 - 1e-6));
  if (r < 0.01) return poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]]);
  return [
    { l: [x + r, y, x + w - r, y] }, { a: [x + w - r, y + r, r, -90, 0] },
    { l: [x + w, y + r, x + w, y + h - r] }, { a: [x + w - r, y + h - r, r, 0, 90] },
    { l: [x + w - r, y + h, x + r, y + h] }, { a: [x + r, y + h - r, r, 90, 180] },
    { l: [x, y + h - r, x, y + r] }, { a: [x + r, y + r, r, 180, 270] }];
}
function poly(pts) { return pts.map((p, i) => { const q = pts[(i + 1) % pts.length]; return { l: [p[0], p[1], q[0], q[1]] }; }); }
const circ = (cx, cy, r) => [{ c: [cx, cy, r] }];
function slot(cx, cy, len, w) {
  const r = w / 2, a = Math.max(0, (len - w) / 2);
  if (a < 0.01) return circ(cx, cy, r);
  return [{ l: [cx - a, cy - r, cx + a, cy - r] }, { a: [cx + a, cy, r, -90, 90] }, { l: [cx + a, cy + r, cx - a, cy + r] }, { a: [cx - a, cy, r, 90, 270] }];
}
function shift(loop, dx, dy) {
  return loop.map(s => s.l ? { l: [s.l[0] + dx, s.l[1] + dy, s.l[2] + dx, s.l[3] + dy] } : s.a ? { a: [s.a[0] + dx, s.a[1] + dy, ...s.a.slice(2)] } : { c: [s.c[0] + dx, s.c[1] + dy, s.c[2]] });
}
function pts(loop, n = 24) { // discretize for area / bounds
  const out = [];
  for (const s of loop) {
    if (s.l) out.push([s.l[0], s.l[1]]);
    else if (s.a) { const [cx, cy, r, a0, a1] = s.a; const k = Math.max(2, Math.ceil(n * Math.abs(a1 - a0) / 360)); for (let i = 0; i < k; i++) { const t = (a0 + (a1 - a0) * i / k) * D2R; out.push([cx + r * Math.cos(t), cy + r * Math.sin(t)]); } }
    else { const [cx, cy, r] = s.c; for (let i = 0; i < n * 2; i++) { const t = i / (n * 2) * 2 * Math.PI; out.push([cx + r * Math.cos(t), cy + r * Math.sin(t)]); } }
  }
  return out;
}
const area = P => Math.abs(P.reduce((s, p, i) => { const q = P[(i + 1) % P.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0) / 2);
const spread = (n, a, b) => n <= 0 ? [] : n === 1 ? [(a + b) / 2] : Array.from({ length: n }, (_, i) => a + (b - a) * i / (n - 1));

// ---------- templates: build(p, ctx) -> {panels, flat, bends, warn} ----------
// panel: {loops:[outer,...holes], depth, tf:{rx, x, y, z}}
function flatPart(loops, ctx) { return { panels: [{ loops, depth: ctx.t }], flat: loops, bends: [] }; }
function holeChecks(ctx, hd, edgeDist, label = 'Holes') {
  const W = ctx.warn, t = ctx.t;
  if (ctx.metal && hd > 0 && hd < t) W.push(`${label}: make the hole diameter at least the material thickness (${fmt(t)}) for clean laser cuts.`);
  const minEdge = ctx.metal ? t : 1.5;
  if (hd > 0 && edgeDist < minEdge - 1e-6) W.push(`${label} sit too close to an edge. Keep at least ${fmt(minEdge)} of material between a hole and the edge.`);
}
const B = {
  plate(p, c) {
    const L = [rrect(0, 0, p.w, p.h, p.r)], r = p.hd / 2, i = p.inset;
    const H = [[], [[p.w / 2, p.h / 2]], [[i, i], [p.w - i, i], [p.w - i, p.h - i], [i, p.h - i]], [[i, p.h / 2], [p.w - i, p.h / 2]]][p.holes] || [];
    H.forEach(h => L.push(circ(h[0], h[1], r)));
    if (p.holes >= 2) holeChecks(c, p.hd, i - r);
    if (p.holes === 1) holeChecks(c, p.hd, Math.min(p.w, p.h) / 2 - r);
    return flatPart(L, c);
  },
  disc(p, c) {
    const R = p.d / 2, L = [circ(R, R, R)];
    if (p.ch > 0) { L.push(circ(R, R, p.ch / 2)); if (p.ch >= p.d) c.warn.push('The center hole must be smaller than the disc.'); }
    for (let k = 0; k < p.n; k++) { const t = 2 * Math.PI * k / p.n + Math.PI / 2; L.push(circ(R + p.bc / 2 * Math.cos(t), R + p.bc / 2 * Math.sin(t), p.hd / 2)); }
    if (p.n) { holeChecks(c, p.hd, R - p.bc / 2 - p.hd / 2, 'Bolt holes'); if (p.ch > 0 && p.bc / 2 - p.hd / 2 - p.ch / 2 < (c.metal ? c.t : 1.5)) c.warn.push('Bolt holes overlap or crowd the center hole. Use a larger bolt circle or smaller center hole.'); }
    return flatPart(L, c);
  },
  ring(p, c) {
    if (p.id >= p.od) c.warn.push('Inside diameter must be smaller than the outside diameter.');
    const R = p.od / 2; holeChecks(c, p.id, (p.od - p.id) / 2, 'Ring wall');
    return flatPart([circ(R, R, R), circ(R, R, Math.min(p.id, p.od - 1) / 2)], c);
  },
  gusset(p, c) {
    const L = [poly([[0, 0], [p.a, 0], [0, p.b]])], r = p.hd / 2, i = p.inset;
    const xs = spread(p.n, i * 1.6, p.a * (1 - i / p.b) - i * 1.6), ys = spread(p.n, i * 1.6, p.b * (1 - i / p.a) - i * 1.6);
    if (p.n && (xs[xs.length - 1] < i || ys[ys.length - 1] < i)) c.warn.push('The holes do not fit on these legs. Use fewer holes or longer legs.');
    xs.forEach(x => L.push(circ(x, i, r))); ys.forEach(y => L.push(circ(i, y, r)));
    if (p.n) holeChecks(c, p.hd, i - r);
    return flatPart(L, c);
  },
  strap(p, c) {
    const L = [p.ends === 1 ? slot(p.l / 2, p.w / 2, p.l, p.w) : rrect(0, 0, p.l, p.w, 0)];
    spread(p.n, p.e, p.l - p.e).forEach(x => L.push(circ(x, p.w / 2, p.hd / 2)));
    if (p.n) holeChecks(c, p.hd, Math.min(p.w / 2, p.e) - p.hd / 2);
    if (p.n > 1 && (p.l - 2 * p.e) / (p.n - 1) - p.hd < (c.metal ? c.t : 1.5)) c.warn.push('Holes are too close together. Use fewer holes or a longer strap.');
    return flatPart(L, c);
  },
  slotted(p, c) {
    const L = [slot(p.l / 2, p.w / 2, p.l, p.w)], seg = p.l / p.n;
    for (let k = 0; k < p.n; k++) L.push(slot(seg * (k + .5), p.w / 2, Math.min(p.sl, seg - 2 * p.sw), p.sw));
    if (p.sl > seg - 2 * p.sw) c.warn.push('Slots were shortened to fit. Use a longer strap or fewer slots for the full slot length.');
    holeChecks(c, p.sw, (p.w - p.sw) / 2, 'Slots');
    return flatPart(L, c);
  },
  corner(p, c) {
    const L = [poly([[0, 0], [p.a, 0], [p.a, p.w], [p.w, p.w], [p.w, p.b], [0, p.b]])], r = p.hd / 2;
    [[p.a - p.e, p.w / 2], [p.w / 2, p.b - p.e], [p.w / 2, p.w / 2]].forEach(h => L.push(circ(h[0], h[1], r)));
    holeChecks(c, p.hd, Math.min(p.w / 2, p.e) - r);
    if (p.a < p.w * 1.5 || p.b < p.w * 1.5) c.warn.push('Arms are short for this width. Make each arm at least 1.5 times the width.');
    return flatPart(L, c);
  },
  lbracket(p, c) { return bent(c, p.w, [p.a, p.b], [p.na, p.nb], p.hd); },
  ubracket(p, c) { return bent(c, p.w, [p.h, p.base, p.h], [p.nl, p.nb, p.nl], p.hd); },
  grid(p, c) {
    const L = [rrect(0, 0, p.w, p.h, p.r)], gw = (p.cols - 1) * p.px, gh = (p.rows - 1) * p.py;
    for (let i = 0; i < p.cols; i++) for (let j = 0; j < p.rows; j++) L.push(circ((p.w - gw) / 2 + i * p.px, (p.h - gh) / 2 + j * p.py, p.hd / 2));
    holeChecks(c, p.hd, Math.min(p.w - gw, p.h - gh) / 2 - p.hd / 2);
    if ((p.cols > 1 && p.px - p.hd < (c.metal ? c.t : 1.5)) || (p.rows > 1 && p.py - p.hd < (c.metal ? c.t : 1.5))) c.warn.push('Holes are too close together. Increase the spacing or use smaller holes.');
    return flatPart(L, c);
  },
  vesa(p, c) {
    const pat = [75, 100, 200][p.p] || 100, s = p.s, L = [rrect(0, 0, s, s, p.r)], o = (s - pat) / 2;
    [[o, o], [s - o, o], [s - o, s - o], [o, s - o]].forEach(h => L.push(circ(h[0], h[1], p.hd / 2)));
    if (p.ch > 0) { L.push(circ(s / 2, s / 2, p.ch / 2)); if (p.ch / 2 > pat / 2 * Math.SQRT2 - p.hd) c.warn.push('The center hole runs into the mounting holes. Make it smaller.'); }
    holeChecks(c, p.hd, o - p.hd / 2);
    return flatPart(L, c);
  },
  spacer(p, c) {
    if (p.id >= p.od) c.warn.push('Inside diameter must be smaller than the outside diameter.');
    if ((p.od - p.id) / 2 < 1.2) c.warn.push('The wall is very thin for printing. Keep at least 1.2 mm (about .05 in) of wall.');
    const R = p.od / 2, L = [circ(R, R, R)]; if (p.id > 0) L.push(circ(R, R, Math.min(p.id, p.od - .5) / 2));
    return { panels: [{ loops: L, depth: p.len }], flat: null, bends: [] };
  }
};

// Bent brackets. flanges: outside lengths along the profile; holes centered on each flange's flat.
function bent(c, W, legs, holes, hd) {
  const t = c.t, ri = t, K = 0.44, BA = Math.PI / 2 * (ri + K * t), n = legs.length;
  const panels = [], flatLoopsHoles = [], bends = [], warn = c.warn;
  // 3D: flange i extruded t. L: base (i=0) flat on ground, upright (i=1) at y=0. U: legs, base, legs.
  const minFl = c.metal ? Math.max(4 * t, 6) : Math.max(2 * t, 5);
  legs.forEach((L, i) => { if (L < minFl) warn.push(`A flange is too short to ${c.metal ? 'bend' : 'print'} well. Make each leg at least ${fmt(minFl)}.`); });
  // flat lengths (metal model) for each flange
  const ends = i => (i === 0 || i === n - 1) ? 1 : 2; // number of bends touching flange
  const flatLen = legs.map((L, i) => L - ends(i) * (t + ri) + (n === 1 ? 0 : 0));
  let y = 0; const flatY = [];
  flatLen.forEach((fl, i) => { flatY.push(y); y += fl; if (i < n - 1) { bends.push(y + BA / 2); y += BA; } });
  const total = y;
  // holes: centered along flat region of each flange, spread across width
  const hp = (i) => { const near = (i === 0) ? 0 : (t + ri); const far = (i === n - 1) ? 0 : (t + ri); return { a: near, b: legs[i] - far }; };
  legs.forEach((L, i) => {
    const xs = holes[i] ? spread(holes[i], W / (holes[i] * 2), W - W / (holes[i] * 2)) : [];
    const r = hd / 2;
    // hole position along flange: middle of flat portion beyond the bend clearance
    const isEnd = (i === 0 || i === n - 1);
    let along; // distance from free end (outside) in 3D for end flanges; for middle flange, centered
    if (isEnd) { const flat = L - (t + ri); along = flat / 2; if (c.metal && flat / 2 - r < 2 * t + ri && holes[i]) warn.push(`Holes in a ${n === 2 ? 'leg' : 'flange'} are close to the bend and may stretch. Use a longer leg or smaller holes.`); }
    else along = L / 2;
    holeChecks(c, holes[i] ? hd : 0, Math.min(W / (holes[i] * 2 || 1) - r, isEnd ? along - r : 1e9));
    if (holes[i] > 1 && W / holes[i] - hd < (c.metal ? t : 1.5)) warn.push('Holes are too close together across the width. Use fewer holes.');
    // 3D panel shape in local coords: x across width, y along flange from its bend edge (outside) to free end
    const loops = [rrect(0, 0, W, L, 0)];
    xs.forEach(x => loops.push(circ(x, isEnd ? (L - along) : along, r)));
    // flat pattern holes: flange flat region starts at flatY[i]
    xs.forEach(x => {
      let fy;
      if (n === 2) fy = i === 0 ? along : flatY[1] + flatLen[1] - along; // L: base free end at flat y=0, upright free end at total
      else fy = i === 0 ? along : i === n - 1 ? total - along : flatY[i] - (t + ri) + along;
      flatLoopsHoles.push(circ(x, fy, r));
    });
    panels.push({ loops, depth: t, flange: i, L });
  });
  // place panels in 3D
  if (n === 2) { // L: base on ground (y from 0..A, bend at y=0), upright at y in [0,t], rising in z
    panels[0].tf = { rx: 0, x: 0, y: 0, z: 0, flipY: true };   // base local y: 0 at bend .. A at free end -> we use as-is
    panels[1].tf = { rx: 90, x: 0, y: t, z: 0 };
  } else { // U: base on ground spanning y 0..base, legs at both sides
    const base = legs[1];
    panels[1].tf = { rx: 0, x: 0, y: 0, z: 0 };
    panels[0].tf = { rx: 90, x: 0, y: t, z: 0 };
    panels[2].tf = { rx: 90, x: 0, y: base, z: 0 };
  }
  const metalBendOK = !c.metal || c.matObj.bend;
  if (!metalBendOK) warn.push('6061-T6 aluminum tends to crack when bent. Choose 5052 aluminum for bent parts.');
  const flat = c.metal ? [rrect(0, 0, W, total, 0), ...flatLoopsHoles] : null;
  // U bracket base panel: holes along width at center; legs reorder for 3D so base holes are on base
  if (n === 3) { // move base holes: panel[1] loops already centered (along = L/2)
  }
  return { panels, flat, bends: c.metal ? bends.map(by => [0, by, W, by]) : [], flatSize: [W, total] };
}

// ---------- units / formatting ----------
const toU = mm => S.unit === 'in' ? mm / IN : mm;
const fromU = v => S.unit === 'in' ? v * IN : v;
function fmt(mm) { return S.unit === 'in' ? (mm / IN).toFixed(3).replace(/0+$/, '').replace(/\.$/, '') + ' in' : (Math.round(mm * 10) / 10) + ' mm'; }
const thick = () => S.proc === 'metal' ? S.thMetal * IN : S.thPrint;
const matObj = () => MATS[S.proc].find(m => m.id === S.mat) || MATS[S.proc][0];

// ---------- UI ----------
const gallery = $('#pb-gallery'), form = $('#pb-params');
function drawGallery() {
  const cats = [...new Set(T.map(t => t.cat))];
  gallery.innerHTML = cats.map(cat => `<div class="pb-cat"><h3>${cat}</h3><div class="pb-tiles">` +
    T.filter(t => t.cat === cat).map(t => `<button type="button" class="pb-tile" data-t="${t.id}" aria-pressed="${t.id === S.t}"><svg viewBox="0 0 100 70" aria-hidden="true">${thumb(t.id)}</svg><span>${t.name}</span></button>`).join('') + '</div></div>').join('');
}
function thumb(id) {
  const c = { t: 3, metal: true, warn: [], matObj: MATS.metal[0] }, r = B[id](defaults(id), c);
  const L = r.flat || r.panels[0].loops;
  return svgLoops(L, 92, 62, 4, 4, r.bends, false);
}
function drawForm() {
  const t = tpl(S.t), step = S.unit === 'in' ? '0.001' : '0.1';
  $('#pb-tname').textContent = t.name; $('#pb-tdesc').textContent = t.desc;
  form.innerHTML = t.params.map(([k, label, def, mn, mx, type, opts]) => {
    const v = S.p[k];
    if (type === 'sel') return `<label>${label}<select data-k="${k}">${opts.map((o, i) => `<option value="${i}"${i === v ? ' selected' : ''}>${o}</option>`).join('')}</select></label>`;
    if (type === 'int') return `<label>${label}<input data-k="${k}" type="number" inputmode="numeric" min="${mn}" max="${mx}" step="1" value="${v}"></label>`;
    return `<label>${label} (${S.unit})<input data-k="${k}" type="number" inputmode="decimal" min="0" step="${step}" value="${+toU(v).toFixed(S.unit === 'in' ? 3 : 1)}"></label>`;
  }).join('');
  // process / material
  const procSel = $('#pb-proc'); procSel.value = S.proc;
  procSel.querySelector('option[value=metal]').disabled = !!t.printOnly;
  if (t.printOnly && S.proc === 'metal') { S.proc = 'print'; procSel.value = 'print'; }
  $('#pb-mat').innerHTML = MATS[S.proc].map(m => `<option value="${m.id}"${m.id === S.mat ? ' selected' : ''}>${m.name}</option>`).join('');
  if (!MATS[S.proc].some(m => m.id === S.mat)) S.mat = MATS[S.proc][0].id;
  $('#pb-thm').hidden = S.proc !== 'metal'; $('#pb-thp').hidden = S.proc === 'metal' || t.id === 'spacer';
  $('#pb-thm select').value = String(S.thMetal);
  const tp = $('#pb-thp input'); tp.value = +toU(S.thPrint).toFixed(S.unit === 'in' ? 3 : 1); tp.step = step;
  $('#pb-thp span').textContent = S.unit;
  $('#pb-qty').value = S.qty;
}
function readForm() {
  const t = tpl(S.t);
  t.params.forEach(([k, , def, mn, mx, type]) => {
    const el = form.querySelector(`[data-k="${k}"]`); if (!el) return;
    let v = parseFloat(el.value); if (!isFinite(v)) return;
    if (type === 'sel') v = parseInt(el.value, 10);
    else if (type === 'int') v = Math.max(mn, Math.min(mx, Math.round(v)));
    else v = Math.max(mn, Math.min(mx, fromU(v)));
    S.p[k] = v;
  });
  S.proc = $('#pb-proc').value; S.mat = $('#pb-mat').value;
  S.thMetal = parseFloat($('#pb-thm select').value);
  const tp = parseFloat($('#pb-thp input').value); if (isFinite(tp) && tp > 0) S.thPrint = Math.max(1, Math.min(100, fromU(tp)));
  S.qty = Math.max(1, Math.min(10000, parseInt($('#pb-qty').value, 10) || 1));
}

// ---------- build + render ----------
let R = null;
function build() {
  const c = { t: S.t === 'spacer' ? 0 : thick(), metal: S.proc === 'metal', warn: [], matObj: matObj() };
  if (S.t === 'spacer') c.t = S.p.len;
  R = B[S.t](S.p, c); R.warn = c.warn; R.ctx = c;
  // size, weight
  const bb = new THREE.Box3(); const meshes = makeMeshes(R, 0x888888); meshes.forEach(m => { m.updateMatrixWorld(); bb.expandByObject(m); });
  const sz = bb.getSize(new THREE.Vector3()); R.size = [sz.x, sz.y, sz.z];
  let vol = 0; R.panels.forEach(pn => { const [o, ...h] = pn.loops; vol += (area(pts(o)) - h.reduce((s, l) => s + area(pts(l)), 0)) * pn.depth; });
  R.grams = vol / 1000 * matObj().rho * (S.proc === 'print' ? 0.6 : 1);
  meshes.forEach(m => m.geometry.dispose());
  const lim = S.proc === 'metal' ? [1117, 762] : [300, 300, 300];
  const dims = [...R.size].sort((a, b) => b - a);
  if (S.proc === 'metal') { const f = R.flatSize || [R.size[0], R.size[1]]; const fd = [...f].sort((a, b) => b - a); if (fd[0] > lim[0] || fd[1] > lim[1]) R.warn.push(`Too big for sheet metal: the flat part must fit within 44 x 30 in (1117 x 762 mm).`); }
  else if (dims[0] > 300) R.warn.push('Bigger than our largest single print (300 mm, about 11.8 in). We can split it into pieces; mention it in your quote request.');
  if (S.proc === 'print' && thick() < 1.2 && S.t !== 'spacer') R.warn.push('Very thin for printing. Use at least 1.2 mm (about .05 in).');
}
function svgLoops(loops, W, H, ox, oy, bends, dims) {
  const all = loops.flatMap(l => pts(l, 12)); if (!all.length) return '';
  const xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const s = Math.min(W / (x1 - x0 || 1), H / (y1 - y0 || 1)), tx = ox + (W - (x1 - x0) * s) / 2 - x0 * s, ty = oy + (H + (y1 - y0) * s) / 2 + y0 * s;
  const X = x => tx + x * s, Y = y => ty - y * s;
  const d = loops.map(l => {
    let o = '';
    l.forEach((g, i) => {
      if (g.l) { if (i === 0) o += `M${X(g.l[0]).toFixed(2)} ${Y(g.l[1]).toFixed(2)}`; o += `L${X(g.l[2]).toFixed(2)} ${Y(g.l[3]).toFixed(2)}`; }
      else if (g.a) {
        const [cx, cy, r, a0, a1] = g.a, p0 = [cx + r * Math.cos(a0 * D2R), cy + r * Math.sin(a0 * D2R)], p1 = [cx + r * Math.cos(a1 * D2R), cy + r * Math.sin(a1 * D2R)];
        if (i === 0) o += `M${X(p0[0]).toFixed(2)} ${Y(p0[1]).toFixed(2)}`; else o += `L${X(p0[0]).toFixed(2)} ${Y(p0[1]).toFixed(2)}`;
        o += `A${(r * s).toFixed(2)} ${(r * s).toFixed(2)} 0 ${(a1 - a0) > 180 ? 1 : 0} 0 ${X(p1[0]).toFixed(2)} ${Y(p1[1]).toFixed(2)}`;
      } else { const [cx, cy, r] = g.c; o += `M${X(cx - r).toFixed(2)} ${Y(cy).toFixed(2)}a${(r * s).toFixed(2)} ${(r * s).toFixed(2)} 0 1 0 ${(2 * r * s).toFixed(2)} 0a${(r * s).toFixed(2)} ${(r * s).toFixed(2)} 0 1 0 ${(-2 * r * s).toFixed(2)} 0`; }
    });
    return o + 'Z';
  }).join('');
  let out = `<path d="${d}" fill="var(--pb-fill,rgba(227,38,47,.18))" fill-rule="evenodd" stroke="var(--pb-stroke,#e3262f)" stroke-width="${dims ? 1.5 : 1.2}" vector-effect="non-scaling-stroke"/>`;
  (bends || []).forEach(b => out += `<line x1="${X(b[0])}" y1="${Y(b[1])}" x2="${X(b[2])}" y2="${Y(b[3])}" stroke="var(--pb-bend,#f5b301)" stroke-width="1.2" stroke-dasharray="5 4"/>`);
  if (dims) {
    const fy = Y(y0) + 26, fx = X(x1) + 14;
    out += `<g fill="var(--muted,#999)" font-size="13" font-family="var(--f-mono,monospace)"><line x1="${X(x0)}" y1="${fy - 8}" x2="${X(x1)}" y2="${fy - 8}" stroke="currentColor" stroke-width=".8" style="color:var(--muted,#999)"/><text x="${(X(x0) + X(x1)) / 2}" y="${fy + 8}" text-anchor="middle">${fmt(x1 - x0)}</text>` +
      `<line x1="${fx}" y1="${Y(y0)}" x2="${fx}" y2="${Y(y1)}" stroke="currentColor" stroke-width=".8" style="color:var(--muted,#999)"/><text x="${fx + 8}" y="${(Y(y0) + Y(y1)) / 2}" dominant-baseline="middle">${fmt(y1 - y0)}</text></g>`;
  }
  return out;
}
function render() {
  readForm(); build();
  const flat = R.flat || R.panels[0].loops;
  $('#pb-svg').innerHTML = svgLoops(flat, 560, 330, 30, 20, R.bends, true);
  $('#pb-flatnote').textContent = R.flat ? (R.bends.length ? 'Flat pattern before bending. Dashed lines are bends.' : 'Cut outline, actual shape.') : (tpl(S.t).bent ? 'Printed as one solid piece; no flat pattern.' : 'Top view.');
  const m = matObj();
  $('#pb-stats').innerHTML = `<div><b>${fmt(R.size[0])} × ${fmt(R.size[1])} × ${fmt(R.size[2])}</b><span>Overall size</span></div><div><b>${R.grams < 1000 ? Math.max(0.1, R.grams).toFixed(R.grams < 10 ? 1 : 0) + ' g' : (R.grams / 1000).toFixed(2) + ' kg'} <small>(${(R.grams / 453.6).toFixed(R.grams < 45 ? 3 : 2)} lb)</small></b><span>Approx. weight each${S.proc === 'print' ? ', typical infill' : ''}</span></div><div><b>${S.proc === 'metal' ? 'Laser-cut ' + m.id.replace('AL', 'aluminum ').replace('SS', 'stainless ') + (R.bends.length ? ', bent' : '') : '3D printed ' + m.id}</b><span>${S.proc === 'metal' ? 'Thickness ' + fmt(thick()) : S.t === 'spacer' ? 'Solid wall' : 'Thickness ' + fmt(thick())}</span></div>`;
  const W = $('#pb-warn'); W.hidden = !R.warn.length; W.innerHTML = R.warn.length ? '<div class="k">Check before ordering</div><ul>' + [...new Set(R.warn)].map(w => `<li>${w}</li>`).join('') + '</ul>' : '';
  $('#pb-dxf').hidden = !R.flat;
  draw3D();
  // quote text
  const t = tpl(S.t), lines = t.params.map(([k, label, , , , type, opts]) => `- ${label}: ${type === 'sel' ? opts[S.p[k]] : type === 'int' ? S.p[k] : fmt(S.p[k])}`);
  const txt = `Custom part from the part builder: ${t.name}\nProcess: ${S.proc === 'metal' ? 'Sheet metal, laser cut' + (R.bends.length ? ' and bent' : '') : '3D printed'}\nMaterial: ${m.name}${S.t === 'spacer' ? '' : '\nThickness: ' + fmt(thick())}\n${lines.join('\n')}\nOverall size: ${R.size.map(fmt).join(' x ')}\nQuantity: ${S.qty}\nLink: ${location.href.split('#')[0]}#${hash()}`;
  $('#pb-req').setAttribute('data-part', txt);
  const ad = document.querySelector('#pb-req + .add-list'); if (ad) ad.setAttribute('data-add', txt);
  try { history.replaceState(null, '', '#' + hash()); } catch (e) { }
}
function hash() { const q = new URLSearchParams({ t: S.t, u: S.unit, pr: S.proc, m: S.mat, tm: S.thMetal, tp: +S.thPrint.toFixed(2), q: S.qty }); Object.entries(S.p).forEach(([k, v]) => q.set('p_' + k, +(+v).toFixed(3))); return q.toString(); }
function loadHash() {
  try {
    const q = new URLSearchParams(location.hash.slice(1)); if (!q.get('t') || !tpl(q.get('t'))) return false;
    S.t = q.get('t'); S.p = defaults(S.t); S.unit = q.get('u') === 'mm' ? 'mm' : 'in'; S.proc = q.get('pr') === 'print' ? 'print' : 'metal';
    S.mat = q.get('m') || S.mat; S.thMetal = parseFloat(q.get('tm')) || S.thMetal; S.thPrint = parseFloat(q.get('tp')) || S.thPrint; S.qty = parseInt(q.get('q'), 10) || 1;
    q.forEach((v, k) => { if (k.startsWith('p_') && k.slice(2) in S.p) { const n = parseFloat(v); if (isFinite(n)) S.p[k.slice(2)] = n; } });
    return true;
  } catch (e) { return false; }
}

// ---------- 3D ----------
const view = $('#pb-3d');
let renderer, scene, camera, controls, group;
function init3D() {
  try { renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: false }); } catch (e) { view.innerHTML = '<p class="pb-no3d">3D preview isn’t available on this device. The flat drawing and downloads still work.</p>'; return; }
  renderer.setPixelRatio(Math.min(2, devicePixelRatio)); view.appendChild(renderer.domElement);
  scene = new THREE.Scene(); camera = new THREE.PerspectiveCamera(35, 1, 0.1, 10000);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x303030, 2.2)); const d = new THREE.DirectionalLight(0xffffff, 2.2); d.position.set(1, 1.6, 1.2); scene.add(d); const d2 = new THREE.DirectionalLight(0xffffff, .8); d2.position.set(-1.2, -.4, -1); scene.add(d2);
  controls = new OrbitControls(camera, renderer.domElement); controls.enableDamping = true; controls.addEventListener('change', () => renderer.render(scene, camera));
  const ro = new ResizeObserver(() => { const w = view.clientWidth, h = view.clientHeight; renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); renderer.render(scene, camera); }); ro.observe(view);
  (function loop() { requestAnimationFrame(loop); if (controls.update()) renderer.render(scene, camera); })();
}
function shapeFrom(loops) {
  const add = (P, loop) => {
    loop.forEach((g, i) => {
      if (g.l) { if (i === 0) P.moveTo(g.l[0], g.l[1]); P.lineTo(g.l[2], g.l[3]); }
      else if (g.a) { const [cx, cy, r, a0, a1] = g.a; if (i === 0) P.moveTo(cx + r * Math.cos(a0 * D2R), cy + r * Math.sin(a0 * D2R)); P.absarc(cx, cy, r, a0 * D2R, a1 * D2R, false); }
      else { const [cx, cy, r] = g.c; P.moveTo(cx + r, cy); P.absarc(cx, cy, r, 0, Math.PI * 2, false); }
    });
  };
  const sh = new THREE.Shape(); add(sh, loops[0]);
  loops.slice(1).forEach(l => { const h = new THREE.Path(); add(h, l); sh.holes.push(h); });
  return sh;
}
function makeMeshes(r, color) {
  const mat = new THREE.MeshStandardMaterial({ color, metalness: S.proc === 'metal' ? .55 : .05, roughness: S.proc === 'metal' ? .38 : .6 });
  return r.panels.map(pn => {
    const g = new THREE.ExtrudeGeometry(shapeFrom(pn.loops), { depth: pn.depth, bevelEnabled: false, curveSegments: 40 });
    const m = new THREE.Mesh(g, mat);
    const tf = pn.tf || {}; m.rotation.x = (tf.rx || 0) * D2R; m.position.set(tf.x || 0, tf.y || 0, tf.z || 0);
    return m;
  });
}
function draw3D() {
  if (!renderer) return;
  if (group) { scene.remove(group); group.traverse(o => { if (o.geometry) o.geometry.dispose(); }); }
  group = new THREE.Group(); makeMeshes(R, matObj().color).forEach(m => group.add(m));
  // Z-up model -> Y-up view
  group.rotation.x = -Math.PI / 2; scene.add(group); group.updateMatrixWorld(true);
  const bb = new THREE.Box3().setFromObject(group), c = bb.getCenter(new THREE.Vector3()), s = bb.getSize(new THREE.Vector3()).length();
  group.position.sub(c); group.updateMatrixWorld(true);
  camera.near = s / 100; camera.far = s * 20; camera.position.set(s * .9, s * .75, s * 1.05); camera.lookAt(0, 0, 0); camera.updateProjectionMatrix();
  controls.target.set(0, 0, 0); controls.update(); renderer.render(scene, camera);
}

// ---------- exports ----------
function dl(name, data, type) { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([data], { type })); a.download = name; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500); }
function dxf() {
  const o = ['0', 'SECTION', '2', 'HEADER', '9', '$ACADVER', '1', 'AC1009', '9', '$INSUNITS', '70', '4', '0', 'ENDSEC', '0', 'SECTION', '2', 'ENTITIES'];
  const n = v => (+v).toFixed(4);
  R.flat.forEach(loop => loop.forEach(g => {
    if (g.l) o.push('0', 'LINE', '8', 'CUT', '10', n(g.l[0]), '20', n(g.l[1]), '30', '0', '11', n(g.l[2]), '21', n(g.l[3]), '31', '0');
    else if (g.a) o.push('0', 'ARC', '8', 'CUT', '10', n(g.a[0]), '20', n(g.a[1]), '30', '0', '40', n(g.a[2]), '50', n(((g.a[3] % 360) + 360) % 360), '51', n(((g.a[4] % 360) + 360) % 360));
    else o.push('0', 'CIRCLE', '8', 'CUT', '10', n(g.c[0]), '20', n(g.c[1]), '30', '0', '40', n(g.c[2]));
  }));
  R.bends.forEach(b => o.push('0', 'LINE', '8', 'BEND', '62', '2', '10', n(b[0]), '20', n(b[1]), '30', '0', '11', n(b[2]), '21', n(b[3]), '31', '0'));
  o.push('0', 'ENDSEC', '0', 'EOF');
  return o.join('\r\n') + '\r\n';
}
function stl() {
  const meshes = makeMeshes(R, 0); const tris = [];
  meshes.forEach(m => { m.updateMatrixWorld(true); const g = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry; g.applyMatrix4(m.matrixWorld); const p = g.attributes.position.array; for (let i = 0; i < p.length; i += 9) tris.push(p.slice(i, i + 9)); g.dispose(); });
  const buf = new ArrayBuffer(84 + tris.length * 50), dv = new DataView(buf); dv.setUint32(80, tris.length, true);
  const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
  tris.forEach((t, i) => {
    const o = 84 + i * 50; a.fromArray(t, 0); b.fromArray(t, 3); c.fromArray(t, 6);
    const nrm = b.clone().sub(a).cross(c.clone().sub(a)).normalize();
    [nrm.x, nrm.y, nrm.z, ...t].forEach((v, j) => dv.setFloat32(o + j * 4, v, true));
  });
  return buf;
}
const fname = ext => `TPF-${S.t}-${Math.round(R.size[0])}x${Math.round(R.size[1])}mm.${ext}`;

// ---------- AI ----------
async function ai() {
  const box = $('#pb-ai-text'), out = $('#pb-ai-out'), btn = $('#pb-ai-go'), text = box.value.trim();
  if (text.length < 8) { out.textContent = 'Describe the part in a sentence or two: shape, size, holes, material, and how many.'; out.hidden = false; return; }
  btn.disabled = true; btn.textContent = 'Building…'; out.hidden = false; out.className = 'pb-ai-out'; out.textContent = 'Reading your description. The first request can take up to a minute while the builder wakes up.';
  try {
    const r = await fetch(AI_URL + '/api/part', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ text, unit: S.unit }) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(j.error || 'The AI builder is busy right now. Pick a template below instead.');
    if (j.refuse) { out.className = 'pb-ai-out warn'; out.textContent = j.refuse; return; }
    if (!tpl(j.template)) throw new Error('The AI builder could not match that to a template. Pick one below, or request a custom quote.');
    S.t = j.template; S.p = defaults(S.t);
    Object.entries(j.params || {}).forEach(([k, v]) => { if (k in S.p && isFinite(+v)) S.p[k] = +v; });
    if (j.process === 'print' || j.process === 'metal') S.proc = j.process;
    if (tpl(S.t).printOnly) S.proc = 'print';
    if (j.material && MATS[S.proc].some(m => m.id === j.material)) S.mat = j.material; else S.mat = MATS[S.proc][0].id;
    if (j.thickness_mm > 0) { if (S.proc === 'metal') { const g = GAUGES.reduce((b, g) => Math.abs(g[1] * IN - j.thickness_mm) < Math.abs(b[1] * IN - j.thickness_mm) ? g : b); S.thMetal = g[1]; } else S.thPrint = Math.max(1, Math.min(100, j.thickness_mm)); }
    if (j.quantity > 0) S.qty = Math.min(10000, Math.round(j.quantity));
    drawGallery(); drawForm(); render();
    out.textContent = (j.summary || 'Here is your part.') + (j.notes ? ' ' + j.notes : '') + ' Check the dimensions below and adjust anything that isn’t right.';
    $('#pb-build').scrollIntoView({ behavior: 'smooth', block: 'start' });
  } catch (e) { out.className = 'pb-ai-out warn'; out.textContent = e.message && !/fetch|network/i.test(e.message) ? e.message : 'The AI builder isn’t reachable right now. Pick a template below instead.'; }
  finally { btn.disabled = false; btn.textContent = 'Build it'; }
}

// ---------- wire up ----------
$('#pb-thm select').innerHTML = GAUGES.map(g => `<option value="${g[1]}">${g[0]} · ${(g[1] * IN).toFixed(2)} mm</option>`).join('');
if (!loadHash()) S.p = defaults(S.t);
init3D(); drawGallery(); drawForm(); render();
gallery.addEventListener('click', e => { const b = e.target.closest('[data-t]'); if (!b) return; S.t = b.dataset.t; S.p = defaults(S.t); if (tpl(S.t).printOnly) S.proc = 'print'; gallery.querySelectorAll('[data-t]').forEach(x => x.setAttribute('aria-pressed', x === b)); drawForm(); render(); if (innerWidth < 900) $('#pb-build').scrollIntoView({ behavior: 'smooth' }); });
let tm; $('#pb-form').addEventListener('input', e => { clearTimeout(tm); tm = setTimeout(() => { if (e.target.id === 'pb-proc') { readForm(); S.mat = MATS[S.proc][0].id; drawForm(); } render(); }, 120); });
$('#pb-form').addEventListener('change', e => { if (e.target.id === 'pb-proc') { S.proc = e.target.value; S.mat = MATS[S.proc][0].id; drawForm(); render(); } });
document.querySelectorAll('[name=pb-unit]').forEach(r => { r.checked = r.value === S.unit; r.addEventListener('change', () => { readForm(); S.unit = r.value; drawForm(); render(); }); });
$('#pb-dxf').addEventListener('click', () => dl(fname('dxf'), dxf(), 'application/dxf'));
$('#pb-stl').addEventListener('click', () => dl(fname('stl'), stl(), 'model/stl'));
$('#pb-reset').addEventListener('click', () => { S.p = defaults(S.t); drawForm(); render(); });
$('#pb-ai-go').addEventListener('click', ai);
$('#pb-ai-text').addEventListener('keydown', e => { if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) ai(); });
document.querySelectorAll('[data-ex]').forEach(b => b.addEventListener('click', () => { $('#pb-ai-text').value = b.dataset.ex; $('#pb-ai-text').focus(); }));
// wake the AI service early (free hosting sleeps when idle)
if (AI_URL) fetch(AI_URL + '/health', { mode: 'cors' }).catch(() => { });
window.__pb = { S, get R() { return R; }, dxf, stl, render };
