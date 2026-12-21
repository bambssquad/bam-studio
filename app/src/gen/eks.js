// Kondisi eksisting + bongkar generik dari PROJECT.json `eksisting.objek` (tangki, bangunan, slab, dinding, isi).
// Tanpa eksisting: tahap "persiapan lahan" (pembersihan + urug) tetap diputar supaya timeline 90 dtk sama.
import { Builder, V } from '../builder.js';
import { PJ, P, F, fmt } from '../project.js';
export const EKSCATS = { a6: { n: 'Eksisting, dibongkar', c: '#ffb08a' }, alat: { n: 'Alat bongkar', c: '#ffd23f' } };
export const RMIN = -.62;
const EK = PJ.eksisting || {}, OB = EK.objek || [];
const by = (t) => OB.filter(o => o.tipe === t);
const TK = by('tangki'), BG = by('bangunan'), SB = by('slab'), DW = by('dinding'), IS = by('isi');
// jadwal: tiap kelompok dapat jendela stage di [-.56, -.07]
const plan = []; { const grp = [];
  if (IS.length) grp.push(['isi', 'Kosongkan halaman', 'Barang dan palet dipindahkan', 1]);
  for (const b of BG) grp.push(['bg', `Bongkar ${b.nama || 'bangunan lama'}`, 'Atap, gording, dan kolom dilepas', 2, b]);
  for (const t of TK) grp.push(['tk', `Potong ${t.nama || 'tangki'}`, `Cincin Ø${fmt(t.r * 2)} m dipotong per lapis, diangkat mobile crane`, 2, t]);
  if (DW.length) grp.push(['dw', 'Bongkar dinding lama', DW.map(d => d.nama || 'dinding').join(', '), 1]);
  if (SB.length) grp.push(['sb', 'Pecah slab lama', 'Slab beton dipecah breaker, puing diangkut', 1.4]);
  if (!grp.length) grp.push(['bersih', 'Pembersihan lahan', 'Semak, sampah, dan tanah humus dikupas', 1.5], ['patok', 'Pematokan & bouwplank', 'As kolom dipatok dari gambar kerja', 1]);
  const W = grp.reduce((s, g) => s + g[3], 0); let s = -.555; for (const g of grp) { const d = (.47 * g[3]) / W; plan.push({ k: g[0], n: g[1], d: g[2], a: s, b: s + d, o: g[4] }); s += d; } }
export const RENOV = [[-.62, EK.judul || (OB.length ? 'Kondisi eksisting' : 'Lahan awal'), EK.ket || (OB.length ? OB.map(o => o.nama).filter(Boolean).slice(0, 3).join(', ') : 'Tapak sebelum pekerjaan')], ...plan.map(p => [p.a, p.n, p.d]), [-.055, 'Urug dan padatkan', 'Tanah urug dipadatkan roller, siap untuk strauss']];
export const EKSBOX = [...TK.map(t => ({ x0: t.x - t.r, x1: t.x + t.r, z0: t.z - t.r, z1: t.z + t.r, y0: 0, y1: t.h })), ...BG.map(b => ({ x0: b.x0, x1: b.x1, z0: b.z0, z1: b.z1, y0: 0, y1: .1 })), ...DW.map(d => ({ x0: Math.min(d.ax, d.bx) - .1, x1: Math.max(d.ax, d.bx) + .1, z0: Math.min(d.az, d.bz) - .1, z1: Math.max(d.az, d.bz) + .1, y0: 0, y1: d.h ?? 2.5 }))];
export function buildEks(R) {
  const B = new Builder(); const PI = Math.PI, Y = V(0, 1, 0);
  const reg = (cat, name, rows, c, box) => R.add({ cat, opt: '', name, qty: 1, rows, src: EK.sumber || ['Foto lapangan'], c, box });
  const at = (key, id, t, kind = 3, base = 0) => B.set({ key: key + '~', id, t, kind, base, F: null });
  const circ = (r, n) => Array.from({ length: n }, (_, i) => [Math.cos(i / n * PI * 2) * r, Math.sin(i / n * PI * 2) * r]);
  const cyl = (m, cx, cz, r, y0, y1, n = 40, caps = false) => B.extrude(m, circ(r, n), V(cx, y0, cz), V(cx, y1, cz), V(1, 0, 0), V(0, 0, 1), caps, true);
  const q4 = (m, a, b, c, d, dir) => { const n = V().subVectors(b, a).cross(V().subVectors(d, a)); if (n.dot(dir) < 0) B.quad(m, a, d, c, b); else B.quad(m, a, b, c, d); };
  const flat = (m, x0, z0, x1, z1, y) => q4(m, V(x0, y, z0), V(x1, y, z0), V(x1, y, z1), V(x0, y, z1), Y);
  const sheet = (m, o, U, R2, len, L) => { const N = V().crossVectors(R2, U).normalize(); if (N.y < 0) N.negate(); B.ribs(m, o, U, R2, N, len, () => 0, () => L, .2, .03, .008); B.F = null; };
  const win = (id, a, b) => B.set({ key: 'alat~', id, t: a, kind: 5, base: b, F: null });
  const wheel = (x, z, ax) => B.rod('tyre', V(x - (ax ? .27 : 0), .52, z - (ax ? 0 : .27)), V(x + (ax ? .27 : 0), .52, z + (ax ? 0 : .27)), .52, 14, true);
  const crane = (id, px, pz, tx, tz, ty, a, b) => { win(id, a, b);
    B.cbx('machY', px - 1.25, .85, pz - 5, px + 1.25, 1.55, pz + 4.6, .04); B.cbx('machY', px - 1.2, .7, pz + 4.6, px + 1.2, 3.0, pz + 6.4, .08); B.cbx('glass', px - 1.05, 1.9, pz + 6.38, px + 1.05, 2.85, pz + 6.42, .01);
    for (const z of [-3.9, -2.6, 2.4, 3.7]) for (const s of [-1, 1]) wheel(px + s * 1.05, pz + z, true);
    for (const z of [-4.2, 3.2]) { B.bx('machY', px - 3.1, .62, z + pz - .15, px + 3.1, .85, z + pz + .15); for (const s of [-1, 1]) { B.bx('frame', px + s * 3 - .08, 0, pz + z - .08, px + s * 3 + .08, .62, pz + z + .08); B.cbx('steelOld', px + s * 3 - .35, -.01, pz + z - .35, px + s * 3 + .35, .07, pz + z + .35, .01); } }
    const pv = V(px, 2.7, pz - 1.4); B.cbx('machY', px - 1.1, 1.55, pz - 3, px + 1.1, 2.6, pz - .3, .06); B.cbx('steelOld', px - 1.05, 1.6, pz - 4.6, px + 1.05, 2.5, pz - 3, .05);
    const tip = V(tx, ty, tz), d = V().subVectors(tip, pv), L = d.length(); d.normalize(); const P3 = (f) => V().copy(pv).addScaledVector(d, L * f);
    B.plate('machY', P3(0), P3(.42), .85, .95, Y); B.plate('machY', P3(.4), P3(.72), .7, .78, Y); B.plate('machY', P3(.7), P3(1), .55, .62, Y);
    B.rod('frame', V(tx, ty - .3, tz), V(tx, ty - 3.4, tz), .018, 4); B.cbx('machY', tx - .25, ty - 4, tz - .2, tx + .25, ty - 3.4, tz + .2, .03); };
  const excav = (id, px, pz, y, a, b) => { win(id, a, b); B.cbx('tyre', px - 1.9, y, pz - 1.5, px + 1.9, y + .8, pz - .9, .15); B.cbx('tyre', px - 1.9, y, pz + .9, px + 1.9, y + .8, pz + 1.5, .15); B.cbx('steelOld', px - 1, y + .8, pz - 1, px + 1, y + 1.0, pz + 1, .02); B.cbx('machY', px - 1.6, y + 1.0, pz - 1.15, px + 1.1, y + 2.05, pz + 1.15, .06); B.cbx('machY', px + .2, y + 2.05, pz - 1.1, px + 1.05, y + 3.15, pz - .1, .05); B.cbx('glass', px + 1.04, y + 2.25, pz - 1.05, px + 1.07, y + 3.05, pz - .15, .01);
    const p1 = V(px + 1, y + 1.8, pz + .4), p2 = V(px + 3.8, y + 4.4, pz + .4), p3 = V(px + 5.3, y + 1.9, pz + .4); B.plate('machY', p1, p2, .4, .55, V(0, 0, 1)); B.plate('machY', p2, p3, .32, .42, V(0, 0, 1)); B.rod('frame', p3, V(p3.x + .1, y + .35, p3.z), .13, 8); };
  const dump = (id, px, pz, y, a, b) => { win(id, a, b); B.cbx('steelOld', px - 1.1, y + .7, pz - 3.6, px + 1.1, y + 1.0, pz + 2.6, .02); B.cbx('machY', px - 1.15, y + .75, pz - 4.8, px + 1.15, y + 3.0, pz - 3.55, .08); B.cbx('glass', px - 1.0, y + 2.0, pz - 4.82, px + 1.0, y + 2.8, pz - 4.78, .01); B.cbx('steelOld', px - 1.2, y + 1.0, pz - 3.3, px + 1.2, y + 2.4, pz + 2.6, .04); B.cbx('soil', px - 1.05, y + 2.2, pz - 3.1, px + 1.05, y + 2.65, pz + 2.4, .3); for (const z of [-3.9, .9, 2.0]) for (const s of [-1, 1]) { const x = px + s * 1.0; B.rod('tyre', V(x - .25, y + .5, pz + z), V(x + .25, y + .5, pz + z), .5, 14, true); } };
  const roller = (id, px, pz, a, b) => { win(id, a, b); const y = -.04; B.rod('steelOld', V(px - 1.05, y + .75, pz - 1.6), V(px + 1.05, y + .75, pz - 1.6), .75, 18, true); B.cbx('machY', px - .9, y + .5, pz - 1.0, px + .9, y + 1.6, pz + 1.8, .08); for (const s of [-1, 1]) B.rod('tyre', V(px + s * .75 - .22, y + .62, pz + 1.3), V(px + s * .75 + .22, y + .62, pz + 1.3), .62, 14, true); for (const [x, z] of [[-.7, .2], [.7, .2], [-.7, 1.6], [.7, 1.6]]) B.rod('frame', V(px + x, y + 1.6, pz + z), V(px + x, y + 2.8, pz + z), .04, 6); B.cbx('machY', px - .85, y + 2.8, pz + .05, px + .85, y + 2.9, pz + 1.75, .02); };
  const W0 = (k) => plan.find(p => p.k === k) || null;
  // tangki
  for (const T of TK) { const p = plan.find(q => q.o === T); const h = T.h ?? 6, r = T.r, rr = T.rr ?? r + .3, nC = Math.max(2, Math.round(h / 1.57)), ch = h / nC, y0 = .55, top = y0 + h;
    const id = reg('a6', T.nama || 'Tangki eksisting', [['Ukuran', `Ø${fmt(r * 2)} × ${fmt(h)} m`], ['Status', 'dibongkar']], [T.x, h + 2, T.z], [T.x - rr, -.05, T.z - rr, T.x + rr, h + 1.8, T.z + rr]);
    at('a6k', id, -.095, 3, -.06); cyl('concrete', T.x, T.z, rr, -.06, .55, 56, true); const dt = (p.b - p.a) * .8 / nC;
    for (let c = 0; c < nC; c++) { at('tank', id, p.a + .01 + (nC - 1 - c) * dt, 4); const a = y0 + c * ch; cyl(T.mat || 'tankR', T.x, T.z, r, a, a + ch, 56); }
    at('tank', id, p.a + .004, 4); cyl('rustS', T.x, T.z, r + .045, top - .12, top, 56);
    const ap = V(T.x, top + .3, T.z); for (let i = 0; i < 40; i++) { const a = i / 40 * PI * 2, b = (i + 1) / 40 * PI * 2; B.tri('rustS', V(T.x + Math.cos(b) * r, top, T.z + Math.sin(b) * r), V(T.x + Math.cos(a) * r, top, T.z + Math.sin(a) * r), ap); }
    const cr = reg('alat', 'Mobile crane', [['Tugas', 'angkat potongan tangki']], [T.x - rr - 6, 9, T.z], [T.x - rr - 9, 0, T.z - 5, T.x - rr - 3, 8, T.z + 6]); crane(cr, T.x - rr - 6, T.z - 1.5, T.x - 1, T.z, top + 7, p.a, p.b); }
  // bangunan lama (rangka + atap seng)
  for (const b of BG) { const p = plan.find(q => q.o === b); const h = b.h ?? 6, sl = b.slope ?? .12, xr = b.ridgeX ?? (b.x0 + b.x1) / 2, yR = (x) => h + (b.mono ? (x - b.x0) * -sl : -Math.abs(x - xr) * sl + sl * Math.max(xr - b.x0, b.x1 - xr));
    const id = reg('a6', b.nama || 'Bangunan lama', [['Ukuran', `±${fmt(b.x1 - b.x0, 0)} × ${fmt(b.z1 - b.z0, 0)} m`], ['Tinggi', '±' + fmt(h) + ' m'], ['Status', 'dibongkar']], [(b.x0 + b.x1) / 2, h + 1.6, (b.z0 + b.z1) / 2], [b.x0, 0, b.z0, b.x1, h + 1, b.z1]);
    const d = p.b - p.a, nz = Math.max(2, Math.round((b.z1 - b.z0) / 6) + 1), zs = Array.from({ length: nz }, (_, i) => b.z0 + .2 + (b.z1 - b.z0 - .4) * i / (nz - 1)), xs = [b.x0 + .15, b.x1 - .15];
    at('sos', id, -.1, 3, -.06); for (const x of xs) for (const z of zs) B.cbx('concrete', x - .25, -.05, z - .25, x + .25, .12, z + .25, .02);
    at('sos', id, p.a + d * .75, 3, 0); for (const x of xs) for (const z of zs) B.rod('steelW', V(x, .12, z), V(x, yR(x) - .12, z), .1, 10, true);
    if (b.dinding) { at('sos', id, p.a + d * .85, 3, 0); B.wall('plasterOld', b.x0, b.z0, b.x1, b.z0, .15, -.02, Math.min(3, h - .5)); B.wall('plasterOld', b.x1, b.z0, b.x1, b.z1, .15, -.02, Math.min(3, h - .5)); B.wall('plasterOld', b.x1, b.z1, b.x0, b.z1, .15, -.02, Math.min(3, h - .5)); B.wall('plasterOld', b.x0, b.z1, b.x0, b.z0, .15, -.02, Math.min(3, h - .5)); }
    at('sos', id, p.a + d * .5, 4); for (const z of zs) { B.ibeam('steelW', V(b.x0, yR(b.x0) - .1, z), V(xr, yR(xr) - .1, z), .2, .1, .005, .008, Y); B.ibeam('steelW', V(xr, yR(xr) - .1, z), V(b.x1, yR(b.x1) - .1, z), .2, .1, .005, .008, Y); }
    at('sos', id, p.a + d * .3, 4); for (let x = b.x0 + .4; x < b.x1; x += 1.05) B.cbeam('galv', V(x, yR(x) + .02, b.z0), V(x, yR(x) + .02, b.z1), .1, .05, .015, .002, Y);
    const n = Math.max(1, Math.round((b.z1 - b.z0) / 6)); for (let i = 0; i < n; i++) { at('sos', id, p.a + i * d * .25 / n, 4); const za = b.z0 + i * (b.z1 - b.z0) / n, len = (b.z1 - b.z0) / n; for (const [xa, xb] of [[b.x0 - .3, xr], [xr, b.x1 + .3]]) { const R2 = V(xb - xa, yR(xb) - yR(xa), 0).normalize(); sheet('zincOld', V(xa, yR(xa) + .1, za), V(0, 0, 1), R2, len, Math.hypot(xb - xa, yR(xb) - yR(xa))); } }
    at('sos', id, -.098, 3, -.06); flat('floorOld', b.x0, b.z0, b.x1, b.z1, -.02); }
  // dinding lama
  if (DW.length) { const p = W0('dw'); const id = reg('a6', DW.length > 1 ? 'Dinding lama' : (DW[0].nama || 'Dinding lama'), [['Panjang', fmt(DW.reduce((s, d) => s + Math.hypot(d.bx - d.ax, d.bz - d.az), 0), 1) + ' m'], ['Status', 'dibongkar']], [DW[0].ax, (DW[0].h ?? 2.5) + 1, DW[0].az], [Math.min(...DW.map(d => Math.min(d.ax, d.bx))) - .2, 0, Math.min(...DW.map(d => Math.min(d.az, d.bz))) - .2, Math.max(...DW.map(d => Math.max(d.ax, d.bx))) + .2, 3, Math.max(...DW.map(d => Math.max(d.az, d.bz))) + .2]);
    DW.forEach((d, i) => { at('eksw', id, p.a + (p.b - p.a) * i / DW.length, 3, 0); B.wall(d.mat || 'plasterOld', d.ax, d.az, d.bx, d.bz, .15, -.02, d.h ?? 2.5); }); }
  // slab lama
  if (SB.length) { const p = W0('sb'); for (const s of SB) { const id = reg('a6', s.nama || 'Slab lama', [['Luas', `±${fmt(s.x1 - s.x0, 0)} × ${fmt(s.z1 - s.z0, 0)} m`], ['Status', 'dipecah, diurug']], [(s.x0 + s.x1) / 2, 1, (s.z0 + s.z1) / 2], [s.x0, -.1, s.z0, s.x1, .1, s.z1]);
      for (let z = s.z0; z < s.z1 - .01; z += 3) for (let x = s.x0; x < s.x1 - .01; x += 3) { at('a6s', id, p.a + (z - s.z0) / Math.max(1, s.z1 - s.z0) * (p.b - p.a), 3, -.06); flat('floorOld', x + .01, z + .01, Math.min(s.x1, x + 3) - .01, Math.min(s.z1, z + 3) - .01, .02); } } }
  // isi halaman
  if (IS.length) { const p = W0('isi'); for (const s of IS) { const id = reg('a6', s.nama || 'Palet dan drum', [['Status', 'dipindahkan sebelum bongkar']], [s.x, 2.4, s.z], [s.x - 2, 0, s.z - 2, s.x + 2, 2, s.z + 2]); at('isi', id, p.a, 3, 0); let rs = 7; const rnd = () => (rs = rs * 16807 % 2147483647) / 2147483647; for (let i = 0; i < (s.n ?? 12); i++) { const x = s.x - 1.5 + (i % 4) * 1.05, z = s.z - 1.2 + Math.floor(i / 4) * 1.25, hh = .6 + rnd() * 1.2; B.bx('wood', x - .5, 0, z - .45, x + .5, .14, z + .45); B.cbx('drumB', x - .45, .14, z - .4, x + .45, .14 + hh, z + .4, .04); } } }
  // alat: excavator + dump truck saat pecah/bongkar, roller saat urug
  const ex0 = plan.find(p => ['sb', 'dw', 'bg', 'bersih'].includes(p.k)); const cx = F.cx, cz = F.cz;
  if (ex0) { const a = ex0.a, b = Math.max(ex0.b, -.035); const e1 = reg('alat', 'Excavator', [['Tugas', ex0.k === 'bersih' ? 'kupas humus dan bersihkan lahan' : 'pecah dan muat puing']], [cx - 2, 4, cz], [cx - 4, 0, cz - 2, cx + 4, 4.5, cz + 2]); excav(e1, cx - 3, cz - 1, -.04, a, b);
    const d1 = reg('alat', 'Dump truck', [['Tugas', 'angkut puing / tanah']], [F.x1 - 3, 4, cz + 6], [F.x1 - 4.5, 0, cz + 1, F.x1 - 1.5, 3.5, cz + 10]); dump(d1, F.x1 - 3, cz + 6, -.04, a, b); }
  const rl = reg('alat', 'Roller pemadat', [['Tugas', 'padatkan tanah urug lapis 20 cm']], [cx, 3, cz], [cx - 1.5, 0, cz - 3, cx + 1.5, 3, cz + 3]); roller(rl, cx, cz + 2, -.058, -.004);
  const uid = reg('a6', 'Tanah urug', [['Material', 'tanah urug dipadatkan per 20 cm'], ['Lanjut', 'strauss dan pondasi']], [cx, 1, cz], [F.x0, -.1, F.z0, F.x1, 0, F.z1]);
  B.set({ key: 'urug~', id: uid, t: -.062, kind: 5, base: -.001, F: null }); flat('soil', F.x0, F.zf, F.x1, F.z1 + .1, -.045);
  return B.done();
}
