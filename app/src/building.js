import { P, rTop, sheetY } from './params.js';
import { Builder, V } from './builder.js';
const X0 = P.x0, X1 = P.x1, XR = P.xr, S = P.slope, CO = 1 / Math.hypot(1, S), AX = P.axes;
const Y = V(0, 1, 0);
// kategori -> label, warna sorot, urutan ledak (m)
export const CATS = {
  strauss: { n: 'Strauss Ø30', c: '#ff8a5c', lift: -3.2 }, pondasi: { n: 'Pondasi plat', c: '#ffb454', lift: -1.6 }, tulangan: { n: 'Tulangan', c: '#ff5d5d', lift: -1.6 },
  sloof: { n: 'Sloof 25×40', c: '#ffd166', lift: -.8 }, pedestal: { n: 'Pedestal', c: '#e9d8a6', lift: 0 }, lantai: { n: 'Lantai', c: '#cfd8dc', lift: 0 },
  kolom: { n: 'Kolom WF 300', c: '#5cc8ff', lift: 1.4 }, leger: { n: 'Leger', c: '#7af0c8', lift: 2.4 }, dinding: { n: 'Dinding', c: '#f1c89b', lift: .9 }, girt: { n: 'Rangka cladding', c: '#9fb7c9', lift: 2.6 }, clad: { n: 'Cladding', c: '#c7d3ea', lift: 3.4 },
  pintu: { n: 'Pintu geser', c: '#ff9ecb', lift: .9 }, kuda: { n: 'Kuda-kuda WF', c: '#4aa3ff', lift: 4.6 }, talang: { n: 'Talang', c: '#b8f2e6', lift: 5.4 }, tali: { n: 'Tali angin Ø16', c: '#ff6ad5', lift: 6.2 }, gording: { n: 'Gording CNP 125', c: '#8affc1', lift: 7.6 }, trek: { n: 'Trekstang Ø12', c: '#f7ff7a', lift: 8.8 },
  atap: { n: 'Penutup atap', c: '#dfe7ef', lift: 11.5 }, kanopi: { n: 'Kanopi sosoran', c: '#ffc857', lift: 2.4 },
};
const DW = { den: 'Renc. Pondasi', kol: 'Renc. Kolom', atp: 'Renc. Atap', aa: 'Potongan A-A', bb: 'Potongan B-B', ut: 'Tampak Utara', tm: 'Tampak Timur', lay: 'Layout Plan' };

export function buildNew(R) {
  const B = new Builder(); const K = (cat, opt = '') => cat + '~' + opt;
  const optOf = (ax) => ax === 'A' ? 'D' : '';
  const entries = Object.entries(AX);
  const seq = (ax) => 'ABCDEFG'.indexOf(ax);
  // ---------- Struktur bawah ----------
  for (const [ax, z] of entries) for (const [side, x] of [['Timur', X1], ['Barat', X0]]) {
    const o = optOf(ax), f = seq(ax) / 7, nm = `${ax} / ${side}`;
    let id = R.add({ cat: 'strauss', opt: o, name: `Strauss ${nm}`, qty: 2, rows: [['Diameter', 'Ø30 cm'], ['Panjang', '4.00 m'], ['Level', '−1.40 → −5.40'], ['Jumlah', '2 per pondasi']], src: [DW.aa, DW.den], c: [x, -3.4, z], box: [x - .8, -5.4, z - .15, x + .8, -1.4, z + .15] });
    B.set({ key: K('strauss', o), id, t: .02 + f * .03, kind: 0, base: -5.4 });
    for (const dx of [-.631, .631]) B.rod('concrete', V(x + dx, -5.4, z), V(x + dx, -1.38, z), .15, 20, true);
    id = R.add({ cat: 'pondasi', opt: o, name: `Pondasi plat ${nm}`, qty: 1, rows: [['Ukuran', '2.00 × 2.00 × 0.40 m'], ['Level', '−1.00 → −1.40'], ['Volume beton', '1.60 m³ (hitung)']], src: [DW.den, DW.aa], c: [x, -1.2, z], box: [x - 1, -1.4, z - 1, x + 1, -1, z + 1] });
    B.set({ key: K('pondasi', o), id, t: .06 + f * .03, base: -1.4 }); B.cbx('concrete', x - 1, -1.4, z - 1, x + 1, -1, z + 1, .012);
    id = R.add({ cat: 'tulangan', opt: o, name: `Tulangan pondasi ${nm}`, qty: 1, rows: [['Lapis', 'atas + bawah'], ['Jarak', '±0.11 m (terukur di gambar)'], ['Diameter', 'tidak tertulis di gambar']], src: [DW.aa], c: [x, -1.2, z], box: [x - 1, -1.4, z - 1, x + 1, -1, z + 1] });
    B.set({ key: K('tulangan', o), id, t: .05 + f * .03, kind: 1, base: -1.4 });
    for (let k = -8; k <= 8; k++) { const d = k * .1167; for (const y of [-1.35, -1.05]) { B.rod('rebar', V(x + d, y, z - .95), V(x + d, y, z + .95), .008, 5); B.rod('rebar', V(x - .95, y + .016, z + d), V(x + .95, y + .016, z + d), .008, 5); } }
    for (const dx of [-.18, -.06, .06, .18]) for (const dz of [-.1, .1]) B.rod('rebar', V(x + dx, -1.33, z + dz), V(x + dx, .95, z + dz), .008, 5);
    for (let y = -.95; y < .95; y += .15) { const a = .19, b = .11; B.rod('rebar', V(x - a, y, z - b), V(x + a, y, z - b), .005, 4); B.rod('rebar', V(x - a, y, z + b), V(x + a, y, z + b), .005, 4); B.rod('rebar', V(x - a, y, z - b), V(x - a, y, z + b), .005, 4); B.rod('rebar', V(x + a, y, z - b), V(x + a, y, z + b), .005, 4); }
    id = R.add({ cat: 'pedestal', opt: o, name: `Pedestal ${nm}`, qty: 1, rows: [['Penampang', '0.45 × 0.30 m (terukur)'], ['Level', '−1.00 → +1.00'], ['Tinggi', '2.00 m']], src: [DW.aa, DW.bb], c: [x, .5, z], box: [x - .225, -1, z - .15, x + .225, 1, z + .15] });
    B.set({ key: K('pedestal', o), id, t: .1 + f * .03, kind: 0, base: -1 }); B.cbx('concrete', x - .225, -1, z - .15, x + .225, 1, z + .15, .015);
    // ---------- Kolom ----------
    id = R.add({ cat: 'kolom', opt: o, name: `Kolom ${nm}`, qty: 1, len: 12, rows: [['Profil', 'WF 300'], ['Tinggi', '12.00 m'], ['Level', '+1.00 → +13.00'], ['Grid', `as ${ax}, bentang 21.00 m`]], src: [DW.kol, DW.aa, DW.bb], c: [x, 7, z], box: [x - .15, 1, z - .08, x + .15, 13, z + .08] });
    B.set({ key: K('kolom', o), id, t: .2 + f * .1 + (side === 'Barat' ? .007 : 0), kind: 1, base: 1 });
    B.ibeam('steel', V(x, 1.02, z), V(x, 13.0, z), .3, .15, .0065, .009, V(1, 0, 0));
    B.cbx('steel', x - .21, 1.0, z - .14, x + .21, 1.02, z + .14, .004);
    for (const dx of [-.17, .17]) for (const dz of [-.1, .1]) { B.rod('galv', V(x + dx, 1.02, z + dz), V(x + dx, 1.09, z + dz), .009, 6, true); B.rod('galv', V(x + dx, 1.02, z + dz), V(x + dx, 1.04, z + dz), .018, 6, true); }
    for (const s of [-1, 1]) { B.plate('steel', V(x, 1.02, z + s * .07), V(x, 1.2, z + s * .07), .28, .008, V(0, 0, 1)); }
    for (const y of [12.95, 12.72]) for (const s of [-1, 1]) B.bx('steel', x - .14, y - .005, z + s * .004, x + .14, y + .005, z + s * .074);
  }
  // ---------- Sloof ----------
  const sl = (o, a, b, nm, t) => { const id = R.add({ cat: 'sloof', opt: o, name: `Sloof ${nm}`, qty: 1, len: a.distanceTo(b), rows: [['Penampang', '25 × 40 cm'], ['Level atas', '±0.00'], ['Panjang as', a.distanceTo(b).toFixed(2) + ' m']], src: [DW.aa, DW.den], c: [(a.x + b.x) / 2, -.2, (a.z + b.z) / 2], box: [Math.min(a.x, b.x) - .125, -.4, Math.min(a.z, b.z) - .125, Math.max(a.x, b.x) + .125, -.01, Math.max(a.z, b.z) + .125] });
    B.set({ key: K('sloof', o), id, t, kind: 0, base: -.4 }); const dx = a.x === b.x; if (dx) B.cbx('concrete', a.x - .125, -.4, a.z, a.x + .125, -.012, b.z, .01); else B.cbx('concrete', a.x, -.4, a.z - .125, b.x, -.012, a.z + .125, .01); };
  for (let i = 0; i < 6; i++) { const [n0, z0] = entries[i], [n1, z1] = entries[i + 1]; for (const [s, x] of [['Timur', X1], ['Barat', X0]]) sl(i === 0 ? 'D' : '', V(x, 0, z0), V(x, 0, z1), `${n0}–${n1} ${s}`, .13 + i * .005); }
  sl('D', V(X0, 0, 17), V(X1, 0, 17), 'as A', .13); sl('', V(X0, 0, 22), V(X1, 0, 22), 'as B', .135); sl('', V(X0, 0, 52), V(X1, 0, 52), 'as G', .16);
  // ---------- Lantai ----------
  let id = R.add({ cat: 'lantai', opt: '', name: 'Lantai gudang', qty: 1, rows: [['Level', '±0.00'], ['Luas', '21 × 30 = 630 m²'], ['Tebal', '15 cm (asumsi, tidak tertulis)']], src: [DW.aa], c: [XR, 0, 40], box: [X0, -.15, 22, X1, 0, 52] });
  B.set({ key: K('lantai'), id, t: .17, kind: 0, base: -.15 }); B.bx('floor', X0, -.15, 22, X1, 0, 52.06);
  id = R.add({ cat: 'lantai', opt: '', name: 'Lantai sosoran', qty: 1, rows: [['Level', '±0.00'], ['Luas', '21 × 5 = 105 m²'], ['Tebal', '15 cm (asumsi)']], src: [DW.lay, DW.bb], c: [XR, 0, 19.5], box: [X0, -.15, 17, X1, 0, 22] });
  B.set({ id, t: .175 }); B.bx('floor', X0, -.15, 16.92, X1, 0, 22);
  // ---------- Kuda-kuda ----------
  for (const [ax, z] of entries) { const o = optOf(ax), f = seq(ax) / 7;
    id = R.add({ cat: 'kuda', opt: o, name: `Kuda-kuda as ${ax}`, qty: 1, len: 2 * 11.1, rows: [['Profil', 'WF 250 (Potongan A-A)'], ['Catatan', 'Potongan B-B menulis WF 200'], ['Bentang', '21.00 m'], ['Level', '+13.00 → +15.87'], ['Kemiringan', '14°']], src: [DW.aa, DW.bb, DW.atp], c: [XR + 4, rTop(XR + 4), z], box: [X0, 12.9, z - .07, 41, 15.9, z + .07] });
    B.set({ key: K('kuda', o), id, t: .34 + f * .12, kind: 1, base: 13 });
    const h = .25, c = h / 2 / CO; const cy = (x) => rTop(x) - c; const e = 41.0, w = X0 + .02;
    B.ibeam('steel', V(XR + .01, cy(XR + .01), z), V(e - .06, cy(e - .06), z), h, .125, .006, .009, Y);
    B.ibeam('steel', V(w, cy(w), z), V(XR - .01, cy(XR - .01), z), h, .125, .006, .009, Y);
    // haunch + pelat sambung + baut
    for (const s of [-1, 1]) { const xk = s > 0 ? X1 : X0, dir = -s; const p = (d, dy) => V(xk + dir * d, cy(xk + dir * d) - c * .96 - dy, z);
      const a = p(.15, 0), b = p(1.5, 0), d = p(.15, .3); const q = .003; const A = [a, b, d].map(v => v.clone().setZ(z - q)), C = [a, b, d].map(v => v.clone().setZ(z + q)); s > 0 ? (B.tri('steel', C[0], C[1], C[2]), B.tri('steel', A[0], A[2], A[1])) : (B.tri('steel', C[0], C[2], C[1]), B.tri('steel', A[0], A[1], A[2]));
      B.plate('steel', d, b, .125, .009, Y);
      for (const bx of [.3, .62, .94]) for (const sz of [-1, 1]) { const v = V(xk + dir * bx, cy(xk + dir * bx), z); B.rod('galv', v.clone().setZ(z + sz * .004), v.clone().setZ(z + sz * .022), .014, 6, true); } }
    for (const s of [-1, 1]) B.bx('steel', XR + (s > 0 ? .002 : -.014), cy(XR) - .22, z - .075, XR + (s > 0 ? .014 : -.002), cy(XR) + .13, z + .075);
    for (const y of [-.15, -.05, .06]) for (const sz of [-.045, .045]) B.rod('galv', V(XR - .035, cy(XR) + y, z + sz), V(XR + .035, cy(XR) + y, z + sz), .01, 6, true);
  }
  // ---------- Leger (lattice) ----------
  for (let i = 0; i < 6; i++) { const [n0, z0] = entries[i], [n1, z1] = entries[i + 1], o = i === 0 ? 'D' : ''; for (const [s, x] of [['Timur', X1], ['Barat', X0]]) {
    id = R.add({ cat: 'leger', opt: o, name: `Leger ${n0}–${n1} ${s}`, qty: 1, len: z1 - z0, rows: [['Tepi', 'CNP 125'], ['Isian', 'besi Ø12'], ['Tinggi', '0.80 m (+12.20 → +13.00)'], ['Bentang', (z1 - z0).toFixed(2) + ' m']], src: [DW.bb, DW.tm], c: [x, 12.6, (z0 + z1) / 2], box: [x - .06, 12.2, z0, x + .06, 13, z1] });
    B.set({ key: K('leger', o), id, t: .31 + i * .02, kind: 1, base: 12.2 }); const a = z0 + .08, b = z1 - .08;
    for (const y of [12.225, 12.975]) B.cbeam('steel', V(x, y, a), V(x, y, b), .125, .05, .015, .0032, V(1, 0, 0), y > 12.5 ? -1 : 1);
    const n = Math.round((b - a) / .5), d = (b - a) / n; for (let k = 0; k < n; k++) { const q = a + k * d; B.rod('steel', V(x - .02, 12.24, q), V(x - .02, 12.96, q + d), .006, 5); B.rod('steel', V(x + .02, 12.96, q), V(x + .02, 12.24, q + d), .006, 5); }
  } }
  // ---------- Gording ----------
  const pur = []; const eL = 11.5 / CO, wL = (XR - 19.22) / CO; for (const d of [0.03, .6, ...Array.from({ length: 9 }, (_, i) => .6 + 1.2 * (i + 1))]) { pur.push(['Timur', d]); const dw = eL - d; if (dw < wL) pur.push(['Barat', d]); } pur.push(['Barat', eL - wL + .03]);
  pur.forEach(([s, d], k) => { const run = (eL - d) * CO, x = s === 'Timur' ? XR + run : XR - run; const up = V(s === 'Timur' ? S : -S, 1, 0).normalize(); const y = rTop(x); const c = V(x, y, 0).addScaledVector(up, .066);
    for (const [o, z0, z1, L] of [['', 21, 53, 32], ['D', 16, 21, 5]]) {
      id = R.add({ cat: 'gording', opt: o, name: `Gording ${s} baris ${Math.round(d / 1.2) + 1}${o ? ' (sosoran)' : ''}`, qty: 1, len: L, rows: [['Profil', 'CNP 125'], ['Jarak', '1.20 m (tepi 0.60 m)'], ['Panjang', L + ' m'], ['Elevasi', '+' + (y + .13).toFixed(2)]], src: [DW.aa, DW.atp], c: [x, y + .1, (z0 + z1) / 2], box: [x - .1, y, z0, x + .1, y + .16, z1] });
      B.set({ key: K('gording', o), id, t: .48 + (d / eL) * .08 + (o ? .004 : 0), kind: 1, base: 13 });
      B.cbeam('galv', V(c.x, c.y, z0), V(c.x, c.y, z1), .125, .05, .02, .0032, up, s === 'Timur' ? -1 : 1);
      for (const [ax, z] of entries) if (z > z0 && z < z1) { const p = V(x, y, z); B.plate('steel', p.clone().addScaledVector(up, 0).setZ(z - .03), p.clone().addScaledVector(up, .1).setZ(z - .03), .09, .006, V(s === 'Timur' ? 1 : -1, 0, 0)); } }
  });
  // ---------- Trekstang & tali angin ----------
  const slopePt = (x, off) => V(x, rTop(x) + off / CO, 0);
  for (let i = 0; i < 6; i++) { const [n0, z0] = entries[i], [n1, z1] = entries[i + 1], o = i === 0 ? 'D' : ''; const L = z1 - z0;
    for (const k of [1, 2]) { const z = z0 + L * k / 3; id = R.add({ cat: 'trek', opt: o, name: `Trekstang ${n0}–${n1} #${k}`, qty: 1, len: 2 * 11, rows: [['Besi', 'Ø12'], ['Posisi', '1/3 bentang gording'], ['Jarak', (L / 3).toFixed(2) + ' m']], src: [DW.atp, DW.bb], c: [XR + 3, rTop(XR + 3) + .07, z], box: [X0, 13, z - .02, 41, 16, z + .02] });
      B.set({ key: K('trek', o), id, t: .57 + i * .006, kind: 2, base: 13 }); B.rod('galv', slopePt(40.9, .066).setZ(z), slopePt(XR + .4, .066).setZ(z), .006, 6); B.rod('galv', slopePt(19.3, .066).setZ(z), slopePt(XR - .4, .066).setZ(z), .006, 6); B.rod('galv', slopePt(XR - .4, .066).setZ(z), slopePt(XR + .4, .066).setZ(z), .006, 6); }
    if ([0, 1, 3, 5].includes(i)) for (let q = 0; q < 4; q++) { const xa = X0 + 5.25 * q + (q ? 0 : .1), xb = X0 + 5.25 * (q + 1) - (q === 3 ? .1 : 0); id = R.add({ cat: 'tali', opt: o, name: `Tali angin ${n0}–${n1} #${q + 1}`, qty: 2, len: 2 * Math.hypot(5.25, L), rows: [['Besi', 'Ø16'], ['Pola', 'silang, 4 pasang per trafe'], ['Trafe', 'A–B, B–C, D–E, F–G']], src: [DW.atp, DW.bb], c: [(xa + xb) / 2, rTop((xa + xb) / 2) - .1, (z0 + z1) / 2], box: [xa, 12.9, z0, xb, 16, z1] });
      B.set({ key: K('tali', o), id, t: .545 + i * .005, kind: 2, base: 13 }); const p = (x, z) => V(x, rTop(x) - .13, z); B.rod('steel', p(xa, z0 + .05), p(xb, z1 - .05), .008, 6); B.rod('steel', p(xb, z0 + .05).setY(rTop(xb) - .15), p(xa, z1 - .05).setY(rTop(xa) - .15), .008, 6);
      for (const [a, b] of [[p(xa, z0 + .05), p(xb, z1 - .05)]]) { const m = a.clone().lerp(b, .22), n = a.clone().lerp(b, .27); B.rod('galv', m, n, .016, 6, true); } } }
  // ---------- Atap ----------
  const upE = V(S, 1, 0).normalize(), upW = V(-S, 1, 0).normalize(); const yS = (x) => rTop(x) + .135 / CO;
  const idA = { Timur: {}, Barat: {} }; for (const s of ['Timur', 'Barat']) for (const [o, L, zc] of [['', 32, 37], ['D', 5, 18.5]]) idA[s][o] = R.add({ cat: 'atap', opt: o, name: `Penutup atap sisi ${s.toLowerCase()}${o ? ' (sosoran)' : ''}`, qty: 1, rows: [['Kemiringan', '14°'], ['Bubungan', '+16.08'], ['Panjang lereng', (s === 'Timur' ? eL : wL).toFixed(2) + ' m'], ['Luas', ((s === 'Timur' ? eL : wL) * L).toFixed(0) + ' m² (hitung)'], ['Jenis', 'tidak tertulis di gambar']], src: [DW.atp, DW.aa, DW.ut], c: [s === 'Timur' ? 35 : 24, sheetY(35), zc], box: [s === 'Timur' ? XR : 19.2, 13, o ? 16 : 21, s === 'Timur' ? 41 : XR, 16.1, o ? 21 : 53] });
  for (let z = 16; z < 53; z++) { const o = z < 21 ? 'D' : ''; const f = (z - 16) / 37; B.set({ key: K('atap', o), kind: 1, base: 13 });
    B.set({ id: idA.Timur[o], t: .6 + f * .08 }); B.ribs('zinc', V(41.02, yS(41.02), z), V(0, 0, 1), V(-1, S, 0).normalize(), upE, 1, () => 0, () => (41.02 - XR - .01) / CO, .2, .03, .008);
    B.set({ id: idA.Barat[o], t: .61 + f * .08 }); B.ribs('zinc', V(19.22, yS(19.22), z), V(0, 0, 1), V(1, S, 0).normalize(), upW, 1, () => 0, () => (XR - .01 - 19.22) / CO, .2, .03, .008); }
  for (const [o, z0, z1] of [['', 21, 53], ['D', 16, 21]]) { id = R.add({ cat: 'atap', opt: o, name: 'Nok bubungan', qty: 1, len: z1 - z0, rows: [['Elevasi', '+16.08'], ['Panjang', (z1 - z0) + ' m']], src: [DW.aa, DW.ut], c: [XR, 16.1, (z0 + z1) / 2], box: [29.2, 15.9, z0, 29.8, 16.2, z1] });
    B.set({ key: K('atap', o), id, t: .695, kind: 1 }); const y = yS(XR) + .045; B.extrude('zinc', [[-.32, -.32 * S], [0, 0], [.32, -.32 * S], [.32, -.32 * S + .006], [0, .012], [-.32, -.32 * S + .006]], V(XR, y, z0 - .02), V(XR, y, z1 + (o ? 0 : .02)), V(1, 0, 0), Y);
    // lisplang ujung
    // talang datar (lembah) & talang tepi
    id = R.add({ cat: 'talang', opt: o, name: 'Talang lembah as barat', qty: 1, len: z1 - z0, rows: [['Posisi', 'antara atap baru & eksisting'], ['Panjang', (z1 - z0) + ' m'], ['Ukuran', 'lebar ±0.44 m (terukur)']], src: [DW.aa, DW.ut], c: [X0, 13.2, (z0 + z1) / 2], box: [18.7, 13, z0, 19.3, 13.4, z1] });
    B.set({ key: K('talang', o), id, t: .59, kind: 2 }); B.bx('galv', 19.2, 13.18, z0, 19.217, 13.5, z1); B.extrude('galv', [[-.27, .2], [-.22, .2], [-.215, 0], [.215, 0], [.22, .2], [.27, .2], [.27, .208], [.212, .208], [.207, .008], [-.207, .008], [-.212, .208], [-.27, .208]], V(X0, 13.02, z0), V(X0, 13.02, z1), V(1, 0, 0), Y);
    id = R.add({ cat: 'talang', opt: o, name: 'Talang tepi timur', qty: 1, len: z1 - z0, rows: [['Panjang', (z1 - z0) + ' m'], ['Pipa tegak', 'menempel kolom']], src: [DW.aa, DW.ut], c: [41.1, 13.1, (z0 + z1) / 2], box: [41, 12.9, z0, 41.3, 13.4, z1] });
    B.set({ id, t: .592 }); B.extrude('galv', [[0, .2], [0, 0], [.2, 0], [.2, .22], [.23, .22], [.23, .226], [.194, .226], [.194, .006], [.006, .006], [.006, .2]], V(41.03, 13.0, z0), V(41.03, 13.0, z1), V(1, 0, 0), Y);
    for (const [ax, z] of entries) if ((z > z0 && z < z1) && 'ACEG'.includes(ax)) { const pr = .057, zz = z + .16; B.rod('pvc', V(41.13, 13.02, zz), V(41.13, 12.72, zz), pr, 12, true); B.rod('pvc', V(41.13, 12.74, zz), V(40.3, 12.62, zz), pr, 12); B.rod('pvc', V(40.3, 12.66, zz), V(40.3, .12, zz), pr, 12, true); for (let y = 2; y < 12; y += 2.4) B.rod('galv', V(40.3, y - .02, zz), V(40.3, y + .02, zz), pr + .006, 12, true); } }
  for (const [o, z] of [['P', 21], ['D', 16], ['', 53]]) { B.set({ key: K('atap', o), id: idA.Timur[o === 'D' ? 'D' : ''], t: .69, kind: 2 }); const zz = z + (z === 53 ? .012 : -.012); for (const [xa, xb] of [[41.02, XR], [19.22, XR]]) { const a = V(xa, yS(xa) - .1, zz), b = V(xb, yS(xb) - .1, zz); B.plate('zinc', a, b, .006, .3, Y); } }
  // ---------- Dinding ----------
  const W = P.wall, D = P.door; const wr = (o, nm, ext, t, rows, c, bb) => { const i = R.add({ cat: 'dinding', opt: o, name: nm, qty: 1, rows: [['Tinggi', '6.00 m (terukur di tampak)'], ['Tebal', '15 cm'], ...rows], src: ext, c, box: bb }); B.set({ key: K('dinding', o), id: i, t, kind: 0, base: 0 }); return i; };
  const doorH = [{ s0: D.x0 - X0, s1: D.x1 - X0, y0: -.2, y1: D.h }];
  const capTop = (x0, z0, x1, z1) => { const a = .1; B.bx('galv', Math.min(x0, x1) - (x0 === x1 ? a : 0), 6.0, Math.min(z0, z1) - (z0 === z1 ? a : 0), Math.max(x0, x1) + (x0 === x1 ? a : 0), 6.02, Math.max(z0, z1) + (z0 === z1 ? a : 0)); };
  wr('', 'Dinding depan as B', [DW.ut, DW.lay], .72, [['Bukaan', 'pintu 6.00 × 5.00 m']], [32, 3, 22], [X0, 0, 21.9, X1, 6, 22.1]); B.wall('plaster', X0, 22, X1, 22, W, -.02, 6, doorH); capTop(X0, 22, X1, 22);
  wr('', 'Dinding timur', [DW.tm, DW.lay], .74, [['Panjang', '30.00 m']], [40, 3, 37], [39.9, 0, 22, 40.1, 6, 52]); B.wall('plaster', X1, 22, X1, 52, W, -.02, 6); capTop(X1, 22, X1, 52);
  wr('', 'Dinding belakang as G', [DW.lay], .75, [['Panjang', '21.00 m']], [30, 3, 52], [X0, 0, 51.9, X1, 6, 52.1]); B.wall('plaster', X0, 52, X1, 52, W, -.02, 6); capTop(X0, 52, X1, 52);
  wr('', 'Dinding batas eksisting as barat', [DW.lay], .0, [['Bukaan', 'pintu gudang eksisting 6.00 m'], ['Status', 'eksisting']], [19, 3, 40], [18.9, 0, 22, 19.1, 6, 52]); B.wall('plasterOld', X0, 22, X0, 52, W, -.02, 6, [{ s0: .35, s1: 5.85, y0: -.2, y1: 4.5 }]); capTop(X0, 22, X0, 52);
  wr('D', 'Dinding depan as A', [DW.kol, DW.ut], .72, [['Bukaan', 'pintu 6.00 × 5.00 m']], [32, 3, 17], [X0, 0, 16.9, X1, 6, 17.1]); B.wall('plaster', X0, 17, X1, 17, W, -.02, 6, doorH); capTop(X0, 17, X1, 17);
  for (const x of [X0, X1]) { wr('D', `Dinding samping sosoran ${x === X1 ? 'timur' : 'barat'}`, [DW.kol, DW.lay], .73, [['Panjang', '5.00 m']], [x, 3, 19.5], [x - .1, 0, 17, x + .1, 6, 22]); B.wall('plaster', x, 17, x, 22, W, -.02, 6); capTop(x, 17, x, 22); }
  // ---------- Cladding + rangka ----------
  const clad = (o, nm, t, rows, src, c, bb) => { const i = R.add({ cat: 'clad', opt: o, name: nm, qty: 1, rows, src, c, box: bb }); B.set({ key: K('clad', o), id: i, t, kind: 2, base: 6 }); };
  const gable = (z, s, o, nm, t) => { // s: -1 hadap utara, +1 selatan
    clad(o, nm, t, [['Level', '+6.00 → bidang atap'], ['Lebar', '21.00 m'], ['Susunan', '3 lapis: 6.00 / 9.45 / 12.00']], [DW.ut], [33, 9, z], [X0, 6, z - .15, X1, 16, z + .15]);
    const U = s < 0 ? V(-1, 0, 0) : V(1, 0, 0), ox = s < 0 ? X1 + .1 : X0 - .1, N = V(0, 0, s), L = 21.2; const xx = (u) => s < 0 ? ox - u : ox + u; const z0 = z + s * .085;
    B.ribs('zincW', V(ox, 0, z0), U, Y, N, L, () => 5.92, () => 9.5, .25, .03, .006); B.ribs('zincW', V(ox, 0, z0 + s * .012), U, Y, N, L, () => 9.45, (u) => 12.05, .25, .03, .006);
    B.ribs('zincW', V(ox, 0, z0 + s * .024), U, Y, N, L, () => 12.0, (u) => Math.max(12.0, rTop(Math.min(40.1, Math.max(18.9, xx(u)))) + .15), .25, .03, .006);
    const g = R.add({ cat: 'girt', opt: o, name: 'Rangka cladding muka', qty: 1, rows: [['Status', 'asumsi, tidak ada di gambar']], src: [], c: [30, 9, z], box: [X0, 6, z - .1, X1, 15, z + .1] }); B.set({ key: K('girt', o), id: g, t: t - .03, kind: 2 });
    for (const y of [6.12, 7.6, 9.1, 10.6, 12.1]) B.cbeam('galv', V(X0 + .16, y, z), V(X1 - .16, y, z), .125, .05, .015, .0032, V(0, 0, -s), 1); for (const x of [24.25, 29.5, 34.75]) B.cbeam('steel', V(x, 6, z - s * .07), V(x, rTop(x) - .28, z - s * .07), .15, .065, .02, .004, V(0, 0, 1), 1); };
  gable(22, -1, 'P', 'Cladding muka as B', .78); gable(17, -1, 'D', 'Cladding muka as A', .78); gable(52, 1, '', 'Cladding belakang as G', .8);
  for (const [o, z0, z1] of [['', 22, 52], ['D', 17, 22]]) for (const [x, s] of [[X1, 1], [X0, -1]]) { if (x === X0 && !o) continue; clad(o, `Cladding ${s > 0 ? 'timur' : 'barat'}${o ? ' sosoran' : ''}`, .77, [['Level', '+6.00 → +12.20 (terukur)'], ['Di atasnya', 'leger terbuka = ventilasi']], [DW.tm], [x, 9, (z0 + z1) / 2], [x - .12, 6, z0, x + .12, 12.2, z1]);
    const U = s > 0 ? V(0, 0, -1) : V(0, 0, 1); let pz = z0; const seg = z1 - z0; for (let q = 0; q < Math.round(seg / 6 + .2); q++) { const L = seg / Math.round(seg / 6 + .2), a = z0 + q * L, b = a + L; B.t = .77 + q * .004; B.ribs('zincW', V(x + s * .085, 0, s > 0 ? b - .0 : a), U, Y, V(s, 0, 0), L, () => 5.92, () => 9.5, .25, .03, .006); B.ribs('zincW', V(x + s * .097, 0, s > 0 ? b : a), U, Y, V(s, 0, 0), L, () => 9.45, () => 12.2, .25, .03, .006); }
    const g = R.add({ cat: 'girt', opt: o, name: 'Rangka cladding samping', qty: 1, rows: [['Status', 'asumsi, tidak ada di gambar']], src: [], c: [x, 9, (z0 + z1) / 2], box: [x - .1, 6, z0, x + .1, 12.2, z1] }); B.set({ key: K('girt', o), id: g, t: .74, kind: 2 }); for (const y of [6.12, 7.6, 9.1, 10.6, 12.1]) for (let a = z0; a < z1 - .1; a += (z1 - z0 > 5.5 ? 6 : 5)) B.cbeam('galv', V(x, y, a + .08), V(x, y, a + (z1 - z0 > 5.5 ? 6 : 5) - .08), .125, .05, .015, .0032, V(s, 0, 0), 1); }
  clad('', 'Cladding atas dinding eksisting', 0, [['Status', 'eksisting / asumsi']], [], [X0, 9, 37], [X0 - .1, 6, 22, X0 + .1, 13, 52]); B.ribs('zincOld', V(X0, 0, 22), V(0, 0, 1), Y, V(-1, 0, 0), 30, () => 5.95, () => 12.95, .25, .03, .01);
  // ---------- Kanopi pintu ----------
  for (const [o, z] of [['P', 22], ['D', 17]]) { id = R.add({ cat: 'pintu', opt: o, name: 'Topi pintu', qty: 1, rows: [['Lebar', '8.00 m (terukur)'], ['Level', '+5.00 → +5.90']], src: [DW.ut], c: [23.25, 5.5, z - .5], box: [D.can0, 5, z - 1.2, D.can1, 5.9, z] }); B.set({ key: K('pintu', o), id, t: .84, kind: 2, base: 5 });
    const a = V(D.can1, 5.88, z - .1), run = 1.1, dr = .62; const R2 = V(0, dr, run).normalize(); const L = Math.hypot(run, dr); B.ribs('zincW', V(D.can1, 5.88 - dr, z - .1 - run), V(-1, 0, 0), R2, V(0, run, -dr).normalize(), 8, () => 0, () => L, .25, .03, .006);
    for (let x = D.can0 + .1; x < D.can1; x += 1.95) { B.lbeam('steel', V(x, 5.2, z - .09), V(x, 5.2, z - 1.15), .05, .005, Y); B.lbeam('steel', V(x, 5.2, z - 1.15), V(x, 5.8, z - .12), .05, .005, Y); } B.bx('zincW', D.can0, 5.02, z - 1.23, D.can1, 5.28, z - 1.215); }
  // rel + kusen pintu
  for (const [o, z] of [['', 22], ['D', 17]]) { id = R.add({ cat: 'pintu', opt: o, name: `Kusen & rel pintu as ${z === 22 ? 'B' : 'A'}`, qty: 1, rows: [['Bukaan', '6.00 × 5.00 m (terukur)'], ['Tipe', 'geser 2 daun']], src: [DW.ut, DW.lay], c: [23.25, 5, z], box: [D.x0, 0, z - .3, D.x1, 5.2, z + .1] }); B.set({ key: K('pintu', o), id, t: .82, kind: 2, base: 0 });
    B.bx('steel', D.x0 - .1, 5.03, z - .22, D.x1 + 6.1, 5.14, z - .12); B.bx('steel', D.x0 - .06, 0, z - .1, D.x0, 5, z + .1); B.bx('steel', D.x1, 0, z - .1, D.x1 + .06, 5, z + .1); B.bx('steel', D.x0 - .06, 5, z - .1, D.x1 + .06, 5.06, z + .1); B.bx('steel', D.x0 - .1, -.004, z - .2, D.x1 + 6.05, .012, z - .14); }
  // ---------- Kanopi sosoran (opsi potongan) ----------
  const C = P.canopy; id = R.add({ cat: 'kanopi', opt: 'P', name: 'Kuda-kuda kanopi sosoran', qty: 7, rows: [['Profil', 'double L 50 × 50 mm'], ['Gording', 'CNP 125'], ['Panjang', '5.00 m'], ['Tepi bawah', '+9.45'], ['Jarak rangka', '3.50 m (asumsi)']], src: [DW.bb, DW.tm], c: [33, 9.8, 19.5], box: [X0, 9.4, 17, X1, 10.5, 22] });
  B.set({ key: K('kanopi', 'P'), id, t: .86, kind: 1, base: 9 }); const top = (d) => 10.29 - (10.29 - 9.8) * (d - .2) / 4.75;
  B.ibeam('steel', V(X0, 9.5, 21.85), V(X1, 9.5, 21.85), .15, .075, .005, .007, Y); B.ibeam('steel', V(X0, 10.25, 21.85), V(X1, 10.25, 21.85), .15, .075, .005, .007, Y);
  for (let k = 0; k < 7; k++) { const x = X0 + .05 + k * 3.483; const pt = (d, y) => V(x, y, 22 - d); const LL = (a, b) => { B.lbeam('steel', a.clone().setX(x + .006), b.clone().setX(x + .006), .05, .005, Y, 1); B.lbeam('steel', a.clone().setX(x - .006), b.clone().setX(x - .006), .05, .005, Y, -1); };
    LL(pt(.2, 9.48), pt(4.95, 9.48)); LL(pt(.2, 10.29), pt(4.95, top(4.95))); LL(pt(.2, 9.5), pt(.2, 10.29)); LL(pt(4.95, 9.48), pt(4.95, top(4.95)));
    for (const d of [1.27, 2.27, 3.27, 4.27]) LL(pt(d, 9.5), pt(d, top(d))); LL(pt(.2, 9.5), pt(1.27, top(1.27))); LL(pt(1.27, top(1.27)), pt(2.27, 9.5)); LL(pt(2.27, 9.5), pt(3.27, top(3.27))); LL(pt(3.27, top(3.27)), pt(4.27, 9.5)); LL(pt(4.27, 9.5), pt(4.95, top(4.95))); }
  for (const d of [.3, 1.27, 2.27, 3.27, 4.27, 4.92]) B.cbeam('galv', V(X0 - .1, top(d) + .075, 22 - d), V(X1 + .1, top(d) + .075, 22 - d), .125, .05, .02, .0032, Y, 1);
  { const sl = (10.29 - 9.8) / 4.75, R3 = V(0, sl, 1).normalize(), L = 5 / R3.z; for (let q = 0; q < 21; q++) { B.t = .88 + q * .001; B.ribs('zincW', V(X1 + .15 - q * 1.0143, top(5) + .15, 17), V(-1, 0, 0), R3, V(0, R3.z, -sl).normalize(), 1.0143, () => 0, () => L, .2, .03, .006); } B.bx('zincW', X0 - .15, top(5) - .12, 16.95, X1 + .15, top(5) + .19, 16.962); B.extrude('galv', [[0, 0], [.16, 0], [.16, .14], [.154, .14], [.154, .006], [.006, .006], [.006, .14], [0, .14]], V(X0 - .15, top(5) - .02, 16.78), V(X1 + .15, top(5) - .02, 16.78), V(0, 0, 1), Y); }
  return B.done();
}
// daun pintu geser (dinamis)
export function doorLeaf(o) { const B = new Builder(); B.set({ key: 'leaf', id: o.id, t: .85, kind: 2, base: 0 }); const w = 3.04, h = 5.0; for (const x of [0, w - .06, w / 2 - .03]) B.bx('steel', x, .04, -.03, x + .06, h, .02); for (const y of [.04, 1.7, 3.35, h - .06]) B.bx('steel', 0, y, -.028, w, y + .06, .018);
  B.ribs('doorP', V(w - .02, 0, -.032), V(-1, 0, 0), Y, V(0, 0, -1), w - .04, () => .06, () => h - .02, .2, .018, .004); B.bx('galv', o.handle < 0 ? .16 : w - .2, 1.0, -.1, o.handle < 0 ? .2 : w - .16, 1.45, -.05); for (const x of [.4, w - .4]) { B.bx('steel', x - .03, h, -.02, x + .03, h + .12, 0); B.rod('galv', V(x, h + .1, -.02), V(x, h + .1, .03), .045, 12, true); } return B.done(); }
