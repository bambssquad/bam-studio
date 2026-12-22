// Generator gudang rangka portal baja (atap pelana) dari PROJECT.json. Kategori, waktu, dan baris spek
// sama dengan mesin KIG supaya highlight, callout, animasi bangun, dan film langsung jalan.
import { PJ, P, rTop, fmt, pm } from '../project.js';
import { Builder, V } from '../builder.js';
import { HAS_IMP, importParts } from './import.js';
const g = PJ.gudang, PR = g.profil || {}, PD = g.pondasi || {}, DN = g.dinding || {};
const X0 = P.x0, X1 = P.x1, XR = P.xr, S = P.slope, CO = 1 / Math.hypot(1, S), CT = P.colTop, Y = V(0, 1, 0);
const AXL = P.axesL, MAIN = AXL.filter(a => !a.opt), Z0 = MAIN[0].z, Z1 = MAIN[MAIN.length - 1].z, EXT = AXL.filter(a => a.opt);
const EXTOPT = EXT[0]?.opt || '', OTHER = (PJ.opsi || []).map(o => o.k).find(k => k !== EXTOPT) || '';
const ZF = AXL[0].z, SPAN = X1 - X0, KD = PR.kudaD ?? .25, KB = PR.kudaB ?? .125, CD = PR.kolomD ?? .3, CB = PR.kolomB ?? .15;
const LEM = (g.talang?.kiri === 'lembah'), XE = X1 + P.eaveOver, XW = LEM ? X0 + .22 : X0 - P.eaveOver;
const deg = (Math.atan(S) * 180 / Math.PI).toFixed(0);
const plat = PD.plat || [2, 2, .4], ped = PD.pedestal || [.45, .3], PT = PD.pedTop ?? 1, FL = PD.level ?? -1, ST = PD.strauss, SL = PD.sloof || [.25, .4];
const DW = { den: 'Renc. Pondasi', kol: 'Renc. Kolom', atp: 'Renc. Atap', aa: 'Potongan', ut: 'Tampak Depan', tm: 'Tampak Samping', lay: 'Layout Plan' };
export const CATS = { lain: { n: 'Elemen model', c: '#d6d2c8' },
  strauss: { n: `Strauss Ø${Math.round((ST?.d ?? .3) * 100)}`, c: '#ff8a5c', lift: -3.2 }, pondasi: { n: 'Pondasi plat', c: '#ffb454', lift: -1.6 }, tulangan: { n: 'Tulangan', c: '#ff5d5d', lift: -1.6 },
  sloof: { n: `Sloof ${Math.round(SL[0] * 100)}×${Math.round(SL[1] * 100)}`, c: '#ffd166', lift: -.8 }, pedestal: { n: 'Pedestal', c: '#e9d8a6', lift: 0 }, lantai: { n: 'Lantai', c: '#cfd8dc', lift: 0 },
  kolom: { n: `Kolom ${PR.kolom || 'WF 300'}`, c: '#5cc8ff', lift: 1.4 }, leger: { n: 'Leger', c: '#7af0c8', lift: 2.4 }, dinding: { n: 'Dinding', c: '#f1c89b', lift: .9 }, girt: { n: 'Rangka cladding', c: '#9fb7c9', lift: 2.6 }, clad: { n: 'Cladding', c: '#c7d3ea', lift: 1.6 },
  pintu: { n: 'Pintu geser', c: '#ff9ecb', lift: .9 }, kuda: { n: `Kuda-kuda ${PR.kuda || 'WF 250'}`, c: '#4aa3ff', lift: 4.6 }, talang: { n: 'Talang', c: '#b8f2e6', lift: 5.4 }, tali: { n: `Tali angin ${PR.tali || 'Ø16'}`, c: '#ff6ad5', lift: 6.2 }, gording: { n: `Gording ${PR.gording || 'CNP 125'}`, c: '#8affc1', lift: 8 }, trek: { n: `Trekstang ${PR.trek || 'Ø12'}`, c: '#f7ff7a', lift: 8.6 },
  atap: { n: 'Penutup atap', c: '#dfe7ef', lift: 11.5 }, kanopi: { n: 'Kanopi sosoran', c: '#ffc857', lift: 2.4 },
};
const wfH = (s) => { const m = /(\d{3})/.exec(s || ''); return m ? +m[1] / 1000 : null; };
export function buildNew(R) {
  if (HAS_IMP() && PJ.model.mode !== 'tambah') return importParts(R);
  const OUT = buildGen(R); return HAS_IMP() ? [...OUT, ...importParts(R)] : OUT;
}
function buildGen(R) {
  const B = new Builder(); const K = (cat, opt = '') => cat + '~' + opt; const n = AXL.length, seq = (a) => AXL.indexOf(a);
  // ---------- pondasi + kolom per as ----------
  for (const a of AXL) for (const [side, x] of [['Kanan', X1], ['Kiri', X0]]) {
    const o = a.opt || '', f = seq(a) / Math.max(1, n - 1), nm = `${a.n} / ${side}`; const z = a.z;
    let id;
    if (ST) { id = R.add({ cat: 'strauss', opt: o, name: `Strauss ${nm}`, qty: ST.n ?? 2, rows: [['Diameter', `Ø${Math.round((ST.d ?? .3) * 100)} cm`], ['Panjang', fmt(FL - plat[2] - ST.bawah) + ' m'], ['Level', `${pm(FL - plat[2])} → ${pm(ST.bawah)}`], ['Jumlah', `${ST.n ?? 2} per pondasi`]], src: [DW.aa, DW.den], c: [x, (FL - plat[2] + ST.bawah) / 2, z], box: [x - .8, ST.bawah, z - .2, x + .8, FL - plat[2], z + .2] });
      B.set({ key: K('strauss', o), id, t: .02 + f * .03, kind: 0, base: ST.bawah }); const nn = ST.n ?? 2; for (let k = 0; k < nn; k++) { const dx = nn === 1 ? 0 : (k / (nn - 1) - .5) * 1.262; B.rod('concrete', V(x + dx, ST.bawah, z), V(x + dx, FL - plat[2] + .02, z), (ST.d ?? .3) / 2, 20, true); } }
    id = R.add({ cat: 'pondasi', opt: o, name: `Pondasi plat ${nm}`, qty: 1, rows: [['Ukuran', `${fmt(plat[0])} × ${fmt(plat[1])} × ${fmt(plat[2])} m`], ['Level', `${pm(FL)} → ${pm(FL - plat[2])}`], ['Volume beton', fmt(plat[0] * plat[1] * plat[2]) + ' m³ (hitung)']], src: [DW.den, DW.aa], c: [x, FL - plat[2] / 2, z], box: [x - plat[0] / 2, FL - plat[2], z - plat[1] / 2, x + plat[0] / 2, FL, z + plat[1] / 2] });
    B.set({ key: K('pondasi', o), id, t: .06 + f * .03, base: FL - plat[2] }); B.cbx('concrete', x - plat[0] / 2, FL - plat[2], z - plat[1] / 2, x + plat[0] / 2, FL, z + plat[1] / 2, .012);
    id = R.add({ cat: 'tulangan', opt: o, name: `Tulangan pondasi ${nm}`, qty: 1, rows: [['Lapis', 'atas + bawah'], ['Diameter', 'lihat gambar']], src: [DW.aa], c: [x, FL - plat[2] / 2, z], box: [x - plat[0] / 2, FL - plat[2], z - plat[1] / 2, x + plat[0] / 2, PT, z + plat[1] / 2] });
    B.set({ key: K('tulangan', o), id, t: .05 + f * .03, kind: 1, base: FL - plat[2] });
    const hx = plat[0] / 2 - .05, hz = plat[1] / 2 - .05; for (let k = -8; k <= 8; k++) { const dx = k * hx / 8, dz = k * hz / 8; for (const y of [FL - plat[2] + .05, FL - .05]) { B.rod('rebar', V(x + dx, y, z - hz), V(x + dx, y, z + hz), .008, 5); B.rod('rebar', V(x - hx, y + .016, z + dz), V(x + hx, y + .016, z + dz), .008, 5); } }
    for (const dx of [-.4, -.13, .13, .4].map(v => v * ped[0])) for (const dz of [-.33, .33].map(v => v * ped[1])) B.rod('rebar', V(x + dx, FL - plat[2] + .07, z + dz), V(x + dx, PT - .05, z + dz), .008, 5);
    id = R.add({ cat: 'pedestal', opt: o, name: `Pedestal ${nm}`, qty: 1, rows: [['Penampang', `${fmt(ped[0])} × ${fmt(ped[1])} m`], ['Level', `${pm(FL)} → ${pm(PT)}`], ['Tinggi', fmt(PT - FL) + ' m']], src: [DW.aa], c: [x, (FL + PT) / 2, z], box: [x - ped[0] / 2, FL, z - ped[1] / 2, x + ped[0] / 2, PT, z + ped[1] / 2] });
    B.set({ key: K('pedestal', o), id, t: .1 + f * .03, kind: 0, base: FL }); B.cbx('concrete', x - ped[0] / 2, FL, z - ped[1] / 2, x + ped[0] / 2, PT, z + ped[1] / 2, .015);
    id = R.add({ cat: 'kolom', opt: o, name: `Kolom ${nm}`, qty: 1, len: CT - PT, rows: [['Profil', PR.kolom || 'WF 300'], ['Tinggi', fmt(CT - PT) + ' m'], ['Level', `${pm(PT)} → ${pm(CT)}`], ['Grid', `as ${a.n}, bentang ${fmt(SPAN)} m`]], src: [DW.kol, DW.aa], c: [x, (PT + CT) / 2, z], box: [x - CD / 2, PT, z - CB / 2, x + CD / 2, CT, z + CB / 2] });
    B.set({ key: K('kolom', o), id, t: .2 + f * .1 + (side === 'Kiri' ? .007 : 0), kind: 1, base: PT });
    B.ibeam('steel', V(x, PT + .02, z), V(x, CT, z), CD, CB, .0065, .009, V(1, 0, 0)); B.cbx('steel', x - CD * .7, PT, z - .14, x + CD * .7, PT + .02, z + .14, .004);
    for (const dx of [-.17, .17].map(v => v * CD / .3)) for (const dz of [-.1, .1]) { B.rod('galv', V(x + dx, PT + .02, z + dz), V(x + dx, PT + .09, z + dz), .009, 6, true); B.rod('galv', V(x + dx, PT + .02, z + dz), V(x + dx, PT + .04, z + dz), .018, 6, true); }
    for (const y of [CT - .05, CT - .28]) for (const s of [-1, 1]) B.bx('steel', x - CD * .47, y - .005, z + s * .004, x + CD * .47, y + .005, z + s * .074);
  }
  // ---------- sloof ----------
  const sl = (o, a, b, nm, t) => { const id = R.add({ cat: 'sloof', opt: o, name: `Sloof ${nm}`, qty: 1, len: a.distanceTo(b), rows: [['Penampang', `${Math.round(SL[0] * 100)} × ${Math.round(SL[1] * 100)} cm`], ['Level atas', '±0,00'], ['Panjang as', fmt(a.distanceTo(b)) + ' m']], src: [DW.den], c: [(a.x + b.x) / 2, -SL[1] / 2, (a.z + b.z) / 2], box: [Math.min(a.x, b.x) - .13, -SL[1], Math.min(a.z, b.z) - .13, Math.max(a.x, b.x) + .13, 0, Math.max(a.z, b.z) + .13] });
    B.set({ key: K('sloof', o), id, t, kind: 0, base: -SL[1] }); if (a.x === b.x) B.cbx('concrete', a.x - SL[0] / 2, -SL[1], a.z, a.x + SL[0] / 2, -.012, b.z, .01); else B.cbx('concrete', a.x, -SL[1], a.z - SL[0] / 2, b.x, -.012, a.z + SL[0] / 2, .01); };
  for (let i = 0; i < n - 1; i++) { const a = AXL[i], b = AXL[i + 1]; for (const [s, x] of [['Kanan', X1], ['Kiri', X0]]) sl(a.opt || '', V(x, 0, a.z), V(x, 0, b.z), `${a.n}–${b.n} ${s}`, .13 + i * .005); }
  if (EXT.length) sl(EXTOPT, V(X0, 0, ZF), V(X1, 0, ZF), `as ${AXL[0].n}`, .13); sl('', V(X0, 0, Z0), V(X1, 0, Z0), `as ${MAIN[0].n}`, .135); sl('', V(X0, 0, Z1), V(X1, 0, Z1), `as ${MAIN[MAIN.length - 1].n}`, .16);
  // ---------- lantai ----------
  const LT = g.lantai?.tebal ?? .15; let id = R.add({ cat: 'lantai', opt: '', name: 'Lantai gudang', qty: 1, rows: [['Level', '±0,00'], ['Luas', `${fmt(SPAN, 0)} × ${fmt(Z1 - Z0, 0)} = ${fmt(SPAN * (Z1 - Z0), 0)} m²`], ['Tebal', `${Math.round(LT * 100)} cm${g.lantai?.tebal ? '' : ' (asumsi)'}`]], src: [DW.aa], c: [XR, 0, (Z0 + Z1) / 2], box: [X0, -LT, Z0, X1, 0, Z1] });
  B.set({ key: K('lantai'), id, t: .17, kind: 0, base: -LT }); B.bx('floor', X0, -LT, Z0, X1, 0, Z1 + .06);
  if (EXT.length) { id = R.add({ cat: 'lantai', opt: EXTOPT, name: 'Lantai perpanjangan', qty: 1, rows: [['Level', '±0,00'], ['Luas', `${fmt(SPAN, 0)} × ${fmt(Z0 - ZF, 0)} m`]], src: [DW.lay], c: [XR, 0, (ZF + Z0) / 2], box: [X0, -LT, ZF, X1, 0, Z0] }); B.set({ key: K('lantai', EXTOPT), id, t: .175 }); B.bx('floor', X0, -LT, ZF - .08, X1, 0, Z0); }
  // ---------- kuda-kuda ----------
  const hh = KD, c0 = hh / 2 / CO, cy = (x) => rTop(x) - c0;
  for (const a of AXL) { const o = a.opt || '', f = seq(a) / Math.max(1, n - 1), z = a.z;
    id = R.add({ cat: 'kuda', opt: o, name: `Kuda-kuda as ${a.n}`, qty: 1, len: 2 * (SPAN / 2 + P.eaveOver) / CO, rows: [['Profil', PR.kuda || 'WF 250'], ['Bentang', fmt(SPAN) + ' m'], ['Level', `${pm(CT)} → ${pm(P.rTopRidge)}`], ['Kemiringan', `${deg}°`]], src: [DW.aa], c: [XR + SPAN * .19, rTop(XR + SPAN * .19), z], box: [XW, CT - .1, z - .07, XE, P.rTopRidge + .03, z + .07] });
    B.set({ key: K('kuda', o), id, t: .34 + f * .12, kind: 1, base: CT });
    B.ibeam('steel', V(XR + .01, cy(XR + .01), z), V(XE - .06, cy(XE - .06), z), hh, KB, .006, .009, Y); B.ibeam('steel', V(Math.max(XW, X0 - P.eaveOver) + .06, cy(Math.max(XW, X0 - P.eaveOver) + .06), z), V(XR - .01, cy(XR - .01), z), hh, KB, .006, .009, Y);
    for (const s of [-1, 1]) { const xk = s > 0 ? X1 : X0, dir = -s; const p = (d, dy) => V(xk + dir * d, cy(xk + dir * d) - c0 * .96 - dy, z); const A_ = p(.15, 0), B_ = p(1.5, 0), D_ = p(.15, .3); const q = .003; const A = [A_, B_, D_].map(v => v.clone().setZ(z - q)), C = [A_, B_, D_].map(v => v.clone().setZ(z + q)); s > 0 ? (B.tri('steel', C[0], C[1], C[2]), B.tri('steel', A[0], A[2], A[1])) : (B.tri('steel', C[0], C[2], C[1]), B.tri('steel', A[0], A[1], A[2])); B.plate('steel', D_, B_, KB, .009, Y);
      for (const bx of [.3, .62, .94]) for (const sz of [-1, 1]) { const v = V(xk + dir * bx, cy(xk + dir * bx), z); B.rod('galv', v.clone().setZ(z + sz * .004), v.clone().setZ(z + sz * .022), .014, 6, true); } }
    for (const s of [-1, 1]) B.bx('steel', XR + (s > 0 ? .002 : -.014), cy(XR) - .22, z - .075, XR + (s > 0 ? .014 : -.002), cy(XR) + .13, z + .075);
  }
  // ---------- leger (opsional) ----------
  if (PR.leger) for (let i = 0; i < n - 1; i++) { const a = AXL[i], b = AXL[i + 1], o = a.opt || ''; for (const [s, x] of [['Kanan', X1], ['Kiri', X0]]) {
    id = R.add({ cat: 'leger', opt: o, name: `Leger ${a.n}–${b.n} ${s}`, qty: 1, len: b.z - a.z, rows: [['Tepi', PR.leger], ['Isian', 'besi Ø12'], ['Tinggi', `0,80 m (${pm(CT - .8)} → ${pm(CT)})`], ['Bentang', fmt(b.z - a.z) + ' m']], src: [DW.aa], c: [x, CT - .4, (a.z + b.z) / 2], box: [x - .07, CT - .8, a.z, x + .07, CT, b.z] });
    B.set({ key: K('leger', o), id, t: .31 + i * .02, kind: 1, base: CT - .8 }); const za = a.z + .08, zb = b.z - .08;
    for (const y of [CT - .775, CT - .025]) B.cbeam('steel', V(x, y, za), V(x, y, zb), .125, .05, .015, .0032, V(1, 0, 0), y > CT - .4 ? -1 : 1);
    const m = Math.round((zb - za) / .5), d = (zb - za) / m; for (let k = 0; k < m; k++) { const q = za + k * d; B.rod('steel', V(x - .02, CT - .76, q), V(x - .02, CT - .04, q + d), .006, 5); B.rod('steel', V(x + .02, CT - .04, q), V(x + .02, CT - .76, q + d), .006, 5); } } }
  // ---------- gording ----------
  const gs = PR.gordingJarak ?? 1.2, eL = (XE - XR) / CO, wL = (XR - XW) / CO; const pur = [];
  for (const d of [0.03, gs / 2, ...Array.from({ length: 40 }, (_, i) => gs / 2 + gs * (i + 1))]) { if (d < eL - .3) pur.push(['Kanan', d, eL]); if (d < wL - .3) pur.push(['Kiri', d, wL]); }
  const segs = [['', Z0 - P.gableOver, Z1 + P.gableOver, Z1 - Z0 + 2 * P.gableOver]]; if (EXT.length) segs.push([EXTOPT, ZF - P.gableOver, Z0 - P.gableOver, Z0 - ZF]);
  for (const [s, d, Lr] of pur) { const run = (Lr - d) * CO, x = s === 'Kanan' ? XR + run : XR - run; const up = V(s === 'Kanan' ? S : -S, 1, 0).normalize(); const y = rTop(x); const c = V(x, y, 0).addScaledVector(up, .066);
    for (const [o, za, zb, L] of segs) {
      id = R.add({ cat: 'gording', opt: o, name: `Gording ${s.toLowerCase()} baris ${Math.round(d / gs) + 1}${o ? ' (perpanjangan)' : ''}`, qty: 1, len: L, rows: [['Profil', PR.gording || 'CNP 125'], ['Jarak', `${fmt(gs)} m (tepi ${fmt(gs / 2)} m)`], ['Panjang', fmt(L, 1) + ' m'], ['Elevasi', pm(y + .13)]], src: [DW.aa, DW.atp], c: [x, y + .07, (za + zb) / 2], box: [x - .08, y - .02, za, x + .08, y + .16, zb] });
      B.set({ key: K('gording', o), id, t: .48 + (d / Lr) * .08 + (o ? .004 : 0), kind: 1, base: CT });
      B.cbeam('galv', V(c.x, c.y, za), V(c.x, c.y, zb), .125, .05, .02, .0032, up, s === 'Kanan' ? -1 : 1);
      for (const a of AXL) if (a.z > za && a.z < zb) { const p = V(x, y, a.z); B.plate('steel', p.clone().setZ(a.z - .03), p.clone().addScaledVector(up, .1).setZ(a.z - .03), .09, .006, V(s === 'Kanan' ? 1 : -1, 0, 0)); } } }
  // ---------- trekstang & tali angin ----------
  const slopePt = (x, off) => V(x, rTop(x) + off / CO, 0); const nb = n - 1; const tb = new Set(g.taliBays || [0, Math.min(1, nb - 1), Math.floor((nb - 1) / 2) + (nb > 3 ? 1 : 0), nb - 1]);
  for (let i = 0; i < nb; i++) { const a = AXL[i], b = AXL[i + 1], o = a.opt || ''; const L = b.z - a.z;
    for (const k of [1, 2]) { const z = a.z + L * k / 3; id = R.add({ cat: 'trek', opt: o, name: `Trekstang ${a.n}–${b.n} #${k}`, qty: 1, len: SPAN, rows: [['Besi', PR.trek || 'Ø12'], ['Posisi', '1/3 bentang gording'], ['Jarak', fmt(L / 3) + ' m']], src: [DW.atp], c: [XR + 3, rTop(XR + 3) + .07, z], box: [XW, CT, z - .02, XE, P.rTopRidge + .2, z + .02] });
      B.set({ key: K('trek', o), id, t: .57 + i * .006, kind: 2, base: CT }); B.rod('galv', slopePt(XE - .1, .066).setZ(z), slopePt(XR + .4, .066).setZ(z), .006, 6); B.rod('galv', slopePt(XW + .08, .066).setZ(z), slopePt(XR - .4, .066).setZ(z), .006, 6); B.rod('galv', slopePt(XR - .4, .066).setZ(z), slopePt(XR + .4, .066).setZ(z), .006, 6); }
    if (tb.has(i)) { const q4 = 4, wq = SPAN / q4; for (let q = 0; q < q4; q++) { const xa = X0 + wq * q + (q ? 0 : .1), xb = X0 + wq * (q + 1) - (q === q4 - 1 ? .1 : 0); id = R.add({ cat: 'tali', opt: o, name: `Tali angin ${a.n}–${b.n} #${q + 1}`, qty: 2, len: 2 * Math.hypot(wq, L), rows: [['Besi', PR.tali || 'Ø16'], ['Pola', 'silang, 4 pasang per trave']], src: [DW.atp], c: [(xa + xb) / 2, rTop((xa + xb) / 2) - .14, (a.z + b.z) / 2], box: [xa, CT, a.z, xb, P.rTopRidge, b.z] });
      B.set({ key: K('tali', o), id, t: .545 + i * .005, kind: 2, base: CT }); const p = (x, z) => V(x, rTop(x) - .13, z); B.rod('steel', p(xa, a.z + .05), p(xb, b.z - .05), .008, 6); B.rod('steel', p(xb, a.z + .05).setY(rTop(xb) - .15), p(xa, b.z - .05).setY(rTop(xa) - .15), .008, 6); } } }
  if (!PJ.kompleks) {
  // ---------- atap ----------
  const upE = V(S, 1, 0).normalize(), upW = V(-S, 1, 0).normalize(); const yS = (x) => rTop(x) + .135 / CO; const zr0 = ZF - P.gableOver, zr1 = Z1 + P.gableOver;
  const idA = { R: {}, L: {} }; const seg2 = [['', Z1 - Z0 + 2 * P.gableOver, (Z0 + Z1) / 2]]; if (EXT.length) seg2.push([EXTOPT, Z0 - ZF, (ZF + Z0) / 2]);
  for (const s of ['R', 'L']) for (const [o, L, zc] of seg2) idA[s][o] = R.add({ cat: 'atap', opt: o, name: `Penutup atap sisi ${s === 'R' ? 'kanan' : 'kiri'}${o ? ' (perpanjangan)' : ''}`, qty: 1, rows: [['Kemiringan', `${deg}°`], ['Bubungan', pm(P.ridge)], ['Jenis', g.atap || 'lihat gambar'], ['Luas', fmt(((s === 'R' ? XE : XR) - (s === 'R' ? XR : XW)) / CO * L, 0) + ' m² (hitung)']], src: [DW.aa, DW.atp], c: [s === 'R' ? XR + SPAN / 4 : XR - SPAN / 4, rTop(s === 'R' ? XR + SPAN / 4 : XR - SPAN / 4) + .2, zc], box: [s === 'R' ? XR : XW, CT, zc - L / 2, s === 'R' ? XE : XR, P.ridge, zc + L / 2] });
  const NZ = Math.ceil(zr1 - zr0); for (let k = 0; k < NZ; k++) { const z = zr0 + k * (zr1 - zr0) / NZ, dz = (zr1 - zr0) / NZ; const o = EXT.length && z < Z0 - P.gableOver ? EXTOPT : ''; const f = k / NZ; B.set({ key: K('atap', o), kind: 1, base: CT });
    B.set({ id: idA.R[o], t: .6 + f * .08 }); B.ribs('zinc', V(XE + .02, yS(XE + .02), z), V(0, 0, 1), V(-1, S, 0).normalize(), upE, dz, () => 0, () => (XE + .02 - XR - .01) / CO, .2, .03, .008);
    B.set({ id: idA.L[o], t: .61 + f * .08 }); B.ribs('zinc', V(XW, yS(XW), z), V(0, 0, 1), V(1, S, 0).normalize(), upW, dz, () => 0, () => (XR - .01 - XW) / CO, .2, .03, .008); }
  for (const [o, za, zb] of [['', Z0 - P.gableOver, zr1], ...(EXT.length ? [[EXTOPT, zr0, Z0 - P.gableOver]] : [])]) { id = R.add({ cat: 'atap', opt: o, name: 'Nok bubungan', qty: 1, len: zb - za, rows: [['Elevasi', pm(P.ridge)], ['Panjang', fmt(zb - za, 1) + ' m']], src: [DW.aa], c: [XR, P.ridge, (za + zb) / 2], box: [XR - .3, P.ridge - .2, za, XR + .3, P.ridge + .1, zb] });
    B.set({ key: K('atap', o), id, t: .695, kind: 1 }); const y = yS(XR) + .045; B.extrude('zinc', [[-.32, -.32 * S], [0, 0], [.32, -.32 * S], [.32, -.32 * S + .006], [0, .012], [-.32, -.32 * S + .006]], V(XR, y, za - .02), V(XR, y, zb + .02), V(1, 0, 0), Y);
    // talang
    for (const sd of LEM ? ['R'] : ['R', 'L']) { const xe = sd === 'R' ? XE + .03 : XW - .23; id = R.add({ cat: 'talang', opt: o, name: `Talang tepi ${sd === 'R' ? 'kanan' : 'kiri'}`, qty: 1, len: zb - za, rows: [['Panjang', fmt(zb - za, 1) + ' m'], ['Pipa tegak', 'menempel kolom']], src: [DW.aa], c: [xe + .1, CT + .1, (za + zb) / 2], box: [xe, CT - .1, za, xe + .25, CT + .4, zb] });
      B.set({ key: K('talang', o), id, t: .59 + (sd === 'L' ? .002 : 0), kind: 2 }); B.extrude('galv', [[0, .2], [0, 0], [.2, 0], [.2, .22], [.23, .22], [.23, .226], [.194, .226], [.194, .006], [.006, .006], [.006, .2]], V(xe, CT, za), V(xe, CT, zb), V(1, 0, 0), Y);
      const xp = sd === 'R' ? XE + .13 : XW - .13, xc = sd === 'R' ? X1 + .3 : X0 - .3; AXL.forEach((a, i) => { if (a.z > za && a.z < zb && i % 2 === 0) { const pr = .057, zz = a.z + .16; B.rod('pvc', V(xp, CT + .02, zz), V(xp, CT - .28, zz), pr, 12, true); B.rod('pvc', V(xp, CT - .26, zz), V(xc, CT - .38, zz), pr, 12); B.rod('pvc', V(xc, CT - .34, zz), V(xc, .12, zz), pr, 12, true); } }); }
    if (LEM) { id = R.add({ cat: 'talang', opt: o, name: 'Talang lembah kiri', qty: 1, len: zb - za, rows: [['Posisi', 'antara atap baru & bangunan sebelah'], ['Panjang', fmt(zb - za, 1) + ' m']], src: [DW.aa], c: [X0, CT + .2, (za + zb) / 2], box: [X0 - .3, CT, za, X0 + .3, CT + .4, zb] });
      B.set({ key: K('talang', o), id, t: .59, kind: 2 }); B.extrude('galv', [[-.27, .2], [-.22, .2], [-.215, 0], [.215, 0], [.22, .2], [.27, .2], [.27, .208], [.212, .208], [.207, .008], [-.207, .008], [-.212, .208], [-.27, .208]], V(X0, CT + .02, za), V(X0, CT + .02, zb), V(1, 0, 0), Y); } }
  // lisplang ujung pelana
  for (const [o, z] of [[EXT.length ? OTHER : '', Z0 - P.gableOver], ...(EXT.length ? [[EXTOPT, zr0]] : []), ['', zr1]]) { B.set({ key: K('atap', o), id: idA.R[o === EXTOPT && EXT.length ? EXTOPT : ''], t: .69, kind: 2 }); const zz = z + (z === zr1 ? .012 : -.012); for (const [xa, xb] of [[XE + .02, XR], [XW, XR]]) { const A_ = V(xa, yS(xa) - .1, zz), B_ = V(xb, yS(xb) - .1, zz); B.plate('galv', A_, B_, .22, .012, V(0, 0, 1)); } }
  }
  // ---------- dinding ----------
  const H = P.brick, W = P.wall, doors = g.pintu || [], sides = DN.sisi || { depan: true, belakang: true, kiri: true, kanan: true }, eksW = new Set(DN.eksisting || []);
  const holes = (side, zFront) => doors.filter(d => (d.sisi || 'depan') === side).map(d => side === 'depan' || side === 'belakang' ? { s0: d.x0 - X0, s1: d.x1 - X0, y0: -.2, y1: d.h } : { s0: d.z0 - (side === 'kiri' || side === 'kanan' ? zFront : 0), s1: d.z1 - zFront, y0: -.2, y1: d.h });
  const capTop = (x0, z0, x1, z1) => { const a = .1; B.bx('galv', Math.min(x0, x1) - (x0 === x1 ? a : 0), H, Math.min(z0, z1) - (z0 === z1 ? a : 0), Math.max(x0, x1) + (x0 === x1 ? a : 0), H + .02, Math.max(z0, z1) + (z0 === z1 ? a : 0)); };
  const wr = (o, nm, t, rows, c, bb, mat = 'plaster') => { const i = R.add({ cat: 'dinding', opt: o, name: nm, qty: 1, rows: [['Tinggi', fmt(H) + ' m'], ['Tebal', Math.round(W * 100) + ' cm'], ...rows], src: [DW.ut, DW.lay], c, box: bb }); B.set({ key: K('dinding', o), id: i, t, kind: 0, base: 0 }); return mat; };
  const dlab = (side) => doors.filter(d => (d.sisi || 'depan') === side).map(d => ['Bukaan', `pintu ${fmt(Math.abs((d.x1 ?? d.z1) - (d.x0 ?? d.z0)))} × ${fmt(d.h)} m`]);
  if (sides.depan) { const m = wr('', `Dinding depan as ${MAIN[0].n}`, .72, dlab('depan'), [XR, H / 2, Z0], [X0, 0, Z0 - .1, X1, H, Z0 + .1]); B.wall(m, X0, Z0, X1, Z0, W, -.02, H, holes('depan', Z0)); capTop(X0, Z0, X1, Z0); }
  for (const [side, x, s] of [['kanan', X1, 1], ['kiri', X0, -1]]) if (sides[side]) { const ek = eksW.has(side); const m = wr('', `Dinding ${side}${ek ? ' (eksisting)' : ''}`, ek ? 0 : (side === 'kanan' ? .74 : .735), [['Panjang', fmt(Z1 - Z0) + ' m'], ...dlab(side)], [x, H / 2, (Z0 + Z1) / 2], [x - .1, 0, Z0, x + .1, H, Z1], ek ? 'plasterOld' : 'plaster'); B.wall(m, x, Z0, x, Z1, W, -.02, H, holes(side, Z0)); capTop(x, Z0, x, Z1); }
  if (sides.belakang) { const m = wr('', `Dinding belakang as ${MAIN[MAIN.length - 1].n}`, .75, [['Panjang', fmt(SPAN) + ' m'], ...dlab('belakang')], [XR, H / 2, Z1], [X0, 0, Z1 - .1, X1, H, Z1 + .1]); B.wall(m, X0, Z1, X1, Z1, W, -.02, H, holes('belakang', Z1)); capTop(X0, Z1, X1, Z1); }
  if (EXT.length) { const m = wr(EXTOPT, `Dinding depan as ${AXL[0].n}`, .72, dlab('depan'), [XR, H / 2, ZF], [X0, 0, ZF - .1, X1, H, ZF + .1]); B.wall(m, X0, ZF, X1, ZF, W, -.02, H, holes('depan', ZF)); capTop(X0, ZF, X1, ZF);
    for (const x of [X0, X1]) { wr(EXTOPT, `Dinding samping perpanjangan ${x === X1 ? 'kanan' : 'kiri'}`, .73, [['Panjang', fmt(Z0 - ZF) + ' m']], [x, H / 2, (ZF + Z0) / 2], [x - .1, 0, ZF, x + .1, H, Z0]); B.wall('plaster', x, ZF, x, Z0, W, -.02, H); capTop(x, ZF, x, Z0); } }
  // ---------- cladding + rangka ----------
  const clad = (o, nm, t, rows, c, bb) => { const i = R.add({ cat: 'clad', opt: o, name: nm, qty: 1, rows, src: [DW.ut], c, box: bb }); B.set({ key: K('clad', o), id: i, t, kind: 2, base: H }); };
  const lay = [H, (H + CT) / 2 + .7, CT - 1];
  const gable = (z, s, o, nm, t) => { clad(o, nm, t, [['Level', `${pm(H)} → bidang atap`], ['Lebar', fmt(SPAN) + ' m']], [XR + SPAN * .17, (H + CT) / 2, z], [X0, H, z - .15, X1, P.ridge, z + .15]);
    const U = s < 0 ? V(-1, 0, 0) : V(1, 0, 0), ox = s < 0 ? X1 + .1 : X0 - .1, N = V(0, 0, s), L = SPAN + .2; const xx = (u) => s < 0 ? ox - u : ox + u; const z0 = z + s * .085;
    B.ribs('zincW', V(ox, 0, z0), U, Y, N, L, () => H - .08, () => lay[1] + .05, .25, .03, .006); B.ribs('zincW', V(ox, 0, z0 + s * .012), U, Y, N, L, () => lay[1], () => lay[2] + .05, .25, .03, .006);
    B.ribs('zincW', V(ox, 0, z0 + s * .024), U, Y, N, L, () => lay[2], (u) => Math.max(lay[2], rTop(Math.min(X1 + .1, Math.max(X0 - .1, xx(u)))) + .15), .25, .03, .006);
    const gi = R.add({ cat: 'girt', opt: o, name: 'Rangka cladding muka', qty: 1, rows: [['Status', 'asumsi, tidak ada di gambar']], src: [], c: [XR, (H + CT) / 2, z], box: [X0, H, z - .1, X1, CT + 2, z + .1] }); B.set({ key: K('girt', o), id: gi, t: t - .03, kind: 2 });
    for (let y = H + .12; y < CT - .3; y += 1.5) B.cbeam('galv', V(X0 + .16, y, z), V(X1 - .16, y, z), .125, .05, .015, .0032, V(0, 0, -s), 1); for (let k = 1; k < 4; k++) { const x = X0 + SPAN * k / 4; B.cbeam('steel', V(x, H, z - s * .07), V(x, rTop(x) - .28, z - s * .07), .15, .065, .02, .004, V(0, 0, 1), 1); } };
  gable(Z0, -1, EXT.length ? OTHER : '', `Cladding muka as ${MAIN[0].n}`, .78); if (EXT.length) gable(ZF, -1, EXTOPT, `Cladding muka as ${AXL[0].n}`, .78); gable(Z1, 1, '', `Cladding belakang as ${MAIN[MAIN.length - 1].n}`, .8);
  const ctop = PR.leger ? CT - .8 : CT; for (const [o, za, zb] of [['', Z0, Z1], ...(EXT.length ? [[EXTOPT, ZF, Z0]] : [])]) for (const [x, s] of [[X1, 1], [X0, -1]]) { if (PJ.kompleks && x === X0 && sides.kiri === false) continue; if (x === X0 && eksW.has('kiri') && !o) { clad('', 'Cladding atas dinding eksisting', 0, [['Status', 'eksisting']], [x, (H + CT) / 2, (za + zb) / 2], [x - .1, H, za, x + .1, CT, zb]); B.ribs('zincOld', V(X0, 0, za), V(0, 0, 1), Y, V(-1, 0, 0), zb - za, () => H - .05, () => CT - .05, .25, .03, .01); continue; }
    clad(o, `Cladding ${s > 0 ? 'kanan' : 'kiri'}${o ? ' perpanjangan' : ''}`, .77, [['Level', `${pm(H)} → ${pm(ctop)}`], ...(PR.leger ? [['Di atasnya', 'leger terbuka = ventilasi']] : [])], [x, (H + ctop) / 2, (za + zb) / 2], [x - .1, H, za, x + .1, ctop, zb]);
    const U = s > 0 ? V(0, 0, -1) : V(0, 0, 1); const seg = zb - za, nq = Math.max(1, Math.round(seg / 6 + .2)); for (let q = 0; q < nq; q++) { const L = seg / nq, a = za + q * L, b = a + L; B.t = .77 + q * .004; B.ribs('zincW', V(x + s * .085, 0, s > 0 ? b : a), U, Y, V(s, 0, 0), L, () => H - .08, () => ctop, .25, .03, .006); }
    const gi = R.add({ cat: 'girt', opt: o, name: 'Rangka cladding samping', qty: 1, rows: [['Status', 'asumsi, tidak ada di gambar']], src: [], c: [x, (H + ctop) / 2, (za + zb) / 2], box: [x - .1, H, za, x + .1, ctop, zb] }); B.set({ key: K('girt', o), id: gi, t: .74, kind: 2 }); for (let y = H + .12; y < ctop - .2; y += 1.5) B.cbeam('galv', V(x + s * .02, y, za + .1), V(x + s * .02, y, zb - .1), .125, .05, .015, .0032, V(s, 0, 0), 1); }
  // ---------- topi + kusen pintu ----------
  if (!PJ.kompleks) doors.forEach((d, i) => { const sd = d.sisi || 'depan'; if (sd !== 'depan' && sd !== 'belakang') return; for (const [o, z0] of sd === 'depan' ? [[EXT.length ? OTHER : '', Z0], ...(EXT.length ? [[EXTOPT, ZF]] : [])] : [['', Z1]]) { const s = sd === 'depan' ? 1 : -1, z = z0; const c0x = d.x0 - 1, c1x = d.x1 + 1, hd = d.h;
    id = R.add({ cat: 'pintu', opt: o, name: `Topi pintu ${i + 1}`, qty: 1, rows: [['Lebar', fmt(c1x - c0x) + ' m'], ['Level', `${pm(hd)} → ${pm(hd + .9)}`]], src: [DW.ut], c: [(c0x + c1x) / 2, hd + .5, z - s * .5], box: [c0x, hd, Math.min(z, z - s * 1.2), c1x, hd + .9, Math.max(z, z - s * 1.2)] }); B.set({ key: K('pintu', o), id, t: .82, kind: 2, base: hd });
    const run = 1.1, dr = .62; const R2 = V(0, dr, s * run).normalize(); const L = Math.hypot(run, dr); B.ribs('zincW', V(c1x, hd + .88 - dr, z - s * (.1 + run)), V(-1, 0, 0), R2, V(0, run, -s * dr).normalize(), c1x - c0x, () => 0, () => L, .25, .03, .006);
    for (let x = c0x + .1; x < c1x; x += 1.95) { B.lbeam('steel', V(x, hd + .2, z - s * .09), V(x, hd + .2, z - s * 1.15), .05, .005, Y); B.lbeam('steel', V(x, hd + .2, z - s * 1.15), V(x, hd + .8, z - s * .12), .05, .005, Y); }
    id = R.add({ cat: 'pintu', opt: o, name: `Kusen & rel pintu ${i + 1}`, qty: 1, rows: [['Bukaan', `${fmt(d.x1 - d.x0)} × ${fmt(hd)} m`], ['Tipe', 'geser 2 daun']], src: [DW.ut, DW.lay], c: [(d.x0 + d.x1) / 2, hd, z], box: [d.x0, 0, z - .3, d.x1, hd + .2, z + .1] }); B.set({ key: K('pintu', o), id, t: .84, kind: 2, base: 0 });
    const rail = d.x1 - d.x0; B.bx('steel', d.x0 - .1, hd + .03, z - s * .22 - .05, d.x1 + rail + .1, hd + .14, z - s * .12); B.bx('steel', d.x0 - .06, 0, z - .1, d.x0, hd, z + .1); B.bx('steel', d.x1, 0, z - .1, d.x1 + .06, hd, z + .1); B.bx('steel', d.x0 - .06, hd, z - .1, d.x1 + .06, hd + .06, z + .1); } });
  // ---------- kanopi sosoran gantung (opsional) ----------
  if (g.sosoran) { const C = P.canopy, o = g.sosoran.opt ?? (EXT.length ? OTHER : ''), L5 = C.len, yb = C.y, yt0 = yb + .84, yt1 = yb + .35, nk = Math.max(2, Math.round(SPAN / 3.5) + 1);
    id = R.add({ cat: 'kanopi', opt: o, name: 'Kuda-kuda kanopi sosoran', qty: nk, rows: [['Profil', g.sosoran.profil || 'double L 50 × 50 mm'], ['Panjang', fmt(L5) + ' m'], ['Tepi bawah', pm(yb)], ['Jarak rangka', fmt(SPAN / (nk - 1)) + ' m']], src: [DW.aa, DW.tm], c: [XR + SPAN * .17, yb + .4, Z0 - L5 / 2], box: [X0, yb, Z0 - L5, X1, yt0 + .2, Z0] });
    B.set({ key: K('kanopi', o), id, t: .86, kind: 1, base: yb }); const top = (d) => yt0 - (yt0 - yt1) * (d - .2) / (L5 - .25);
    B.ibeam('steel', V(X0, yb + .05, Z0 - .15), V(X1, yb + .05, Z0 - .15), .15, .075, .005, .007, Y); B.ibeam('steel', V(X0, yt0 - .04, Z0 - .15), V(X1, yt0 - .04, Z0 - .15), .15, .075, .005, .007, Y);
    for (let k = 0; k < nk; k++) { const x = X0 + .05 + k * (SPAN - .1) / (nk - 1); const pt = (d, y) => V(x, y, Z0 - d); const LL = (a, b) => { B.lbeam('steel', a.clone().setX(x + .006), b.clone().setX(x + .006), .05, .005, Y, 1); B.lbeam('steel', a.clone().setX(x - .006), b.clone().setX(x - .006), .05, .005, Y, -1); };
      LL(pt(.2, yb + .03), pt(L5 - .05, yb + .03)); LL(pt(.2, yt0), pt(L5 - .05, top(L5 - .05))); LL(pt(.2, yb + .05), pt(.2, yt0)); LL(pt(L5 - .05, yb + .03), pt(L5 - .05, top(L5 - .05)));
      const dd = [1, 2, 3, 4].map(q => .2 + (L5 - .25) * q / 5); for (const d of dd) LL(pt(d, yb + .05), pt(d, top(d))); let up = true, prev = .2; for (const d of [...dd, L5 - .05]) { LL(pt(prev, up ? yb + .05 : top(prev)), pt(d, up ? top(d) : yb + .05)); up = !up; prev = d; } }
    for (const d of [.3, ...[1, 2, 3, 4].map(q => .2 + (L5 - .25) * q / 5), L5 - .08]) B.cbeam('galv', V(X0 - .1, top(d) + .075, Z0 - d), V(X1 + .1, top(d) + .075, Z0 - d), .125, .05, .02, .0032, Y, 1);
    const sl2 = (yt0 - yt1) / (L5 - .25), R3 = V(0, sl2, 1).normalize(), Lr = L5 / R3.z, nq = Math.round(SPAN + .2); for (let q = 0; q < nq; q++) { B.t = .88 + q * .001; B.ribs('zincW', V(X1 + .15 - q * (SPAN + .3) / nq, top(L5) + .15, Z0 - L5), V(-1, 0, 0), R3, V(0, R3.z, -sl2).normalize(), (SPAN + .3) / nq, () => 0, () => Lr, .2, .03, .006); } }
  return B.done();
}
// daun pintu geser (dinamis), lebar mengikuti pintu pertama
export function doorLeaf(o) { const d0 = (g.pintu || [])[0] || { x0: 0, x1: 6, h: 5 }; const B = new Builder(); B.set({ key: 'leaf', id: o.id, t: .85, kind: 2, base: 0 }); const w = (d0.x1 - d0.x0) / 2 + .04, h = d0.h; for (const x of [0, w - .06, w / 2 - .03]) B.bx('steel', x, .04, -.03, x + .06, h, .02); for (const y of [.04, h * .34, h * .67, h - .06]) B.bx('steel', 0, y, -.028, w, y + .06, .018);
  B.ribs('doorP', V(w - .02, 0, -.032), V(-1, 0, 0), Y, V(0, 0, -1), w - .04, () => .06, () => h - .02, .2, .018, .004); B.bx('galv', o.handle < 0 ? .16 : w - .2, 1.0, -.1, o.handle < 0 ? .2 : w - .16, 1.45, -.05); for (const x of [.4, w - .4]) { B.bx('steel', x - .03, h, -.02, x + .03, h + .12, 0); } return B.done(); }
