// Kondisi eksisting area A6 (tangki, kolam, platform, sosoran lama) + alat bongkar.
// Sumber: foto lapangan + foto layar CAD Bam. Stage negatif = tahap renovasi (lihat RENOV).
// kind 3 = dibongkar turun ke base, kind 4 = diangkat naik lalu hilang, kind 5 = muncul di t, hilang di base.
import { P, rTop } from './params.js';
import { Builder, V } from './builder.js';
export const EKSCATS = { a6: { n: 'Eksisting A6, dibongkar', c: '#ffb08a' }, alat: { n: 'Alat bongkar', c: '#ffd23f' } };
export const RMIN = -.62;
export const RENOV = [
  [-.62, 'Kondisi eksisting', 'Tangki 500 m³ dan 120 m³ di kolam penampung area A6'],
  [-.56, 'Kosongkan halaman', 'Palet, IBC, drum, dan truk dipindahkan'],
  [-.5, 'Kuras kolam penampung', 'Air dipompa keluar, pipa diputus'],
  [-.445, 'Bongkar platform pengisian', 'Atap, dek, dan kolom baja dilepas'],
  [-.39, 'Bongkar sosoran lama', 'Atap seng, gording, dan kolom pipa di sisi gudang A1'],
  [-.335, 'Potong tangki 500 m³', 'Cincin Ø8,64 m dipotong per lapis, diangkat mobile crane'],
  [-.235, 'Potong tangki 120 m³', 'Cincin Ø6,14 m, empat lapis pelat'],
  [-.165, 'Bongkar dinding kolam dan pit', 'Pit collecting 3 × 6 m dan buffer tank ikut dibongkar'],
  [-.1, 'Pecah slab K.350', 'Slab beton 25 cm dan cincin pondasi tangki dipecah breaker'],
  [-.055, 'Urug dan padatkan', 'Tanah urug dipadatkan roller, siap untuk strauss'],
];
export const T1 = { x: 32.2, z: 26.3, rr: 4.321, r: 4.0, h: 11 }, T2 = { x: 32.2, z: 43.6, rr: 3.072, r: 2.75, h: 6 };
export const A6 = { x0: 26.3, x1: 38.3, z0: 21, z1: 52, fl: -.04, wt: 1.25, wl: .32 };
const PITS = [[35.3, 38.0, 32.3, 38.3], [36.6, 38.0, 46.3, 51.7]];
const Y = V(0, 1, 0);
// kotak tabrakan untuk jalan kaki saat eksisting
export const EKSBOX = (() => { const b = (x0, x1, z0, z1, y1) => ({ x0, x1, z0, z1, y0: 0, y1 }); const o = [];
  for (const T of [T1, T2]) { const s = T.rr * .86; o.push(b(T.x - s, T.x + s, T.z - s, T.z + s, 12)); }
  const { x0, x1, z0, z1, wt } = A6; o.push(b(x0 - .02, x0 + .3, z0, z1, wt), b(x1 - .3, x1 + .02, z0, z1, wt), b(x0, x1, z0 - .02, z0 + .3, wt), b(x0, x1, z1 - .3, z1 + .02, wt));
  for (const x of [27.5, 33.5]) for (const z of [16.2, 20.6]) o.push(b(x - .15, x + .15, z - .15, z + .15, 8)); for (const z of [22.3, 28.3, 34.3, 40.3, 46.3, 51.8]) o.push(b(25.7, 26, z - .12, z + .12, 6));
  o.push(b(24.6, 27.2, 16.3, 20.7, 2), b(22.8, 24.1, 16.8, 19.4, 1.4), b(23.2, 25.8, 38.2, 43), b(21.3, 24, 24.3, 32.5, 3.2), b(39.85, 40.15, 16.8, 52.2, 2.8));
  o.push(b(18.9, 19.1, 27.85, 58, 13), b(19, 40, 52.1, 52.3, 13)); return o; })();
export function buildEks(R) {
  const B = new Builder(); const PI = Math.PI;
  const reg = (cat, name, rows, c, box, src = ['Foto lapangan', 'Layout A6 (layar CAD)']) => R.add({ cat, opt: '', name, qty: 1, rows, src, c, box });
  const at = (key, id, t, kind = 3, base = 0) => B.set({ key: key + '~', id, t, kind, base, F: null });
  const circ = (r, n) => Array.from({ length: n }, (_, i) => [Math.cos(i / n * PI * 2) * r, Math.sin(i / n * PI * 2) * r]);
  const cyl = (m, cx, cz, r, y0, y1, n = 40, caps = false) => B.extrude(m, circ(r, n), V(cx, y0, cz), V(cx, y1, cz), V(1, 0, 0), V(0, 0, 1), caps, true);
  const q4 = (m, a, b, c, d, dir) => { const n = V().subVectors(b, a).cross(V().subVectors(d, a)); if (n.dot(dir) < 0) B.quad(m, a, d, c, b); else B.quad(m, a, b, c, d); };
  const ann = (m, cx, cz, y, r0, r1, n, dir) => { for (let i = 0; i < n; i++) { const a = i / n * PI * 2, b = (i + 1) / n * PI * 2; q4(m, V(cx + Math.cos(a) * r0, y, cz + Math.sin(a) * r0), V(cx + Math.cos(b) * r0, y, cz + Math.sin(b) * r0), V(cx + Math.cos(b) * r1, y, cz + Math.sin(b) * r1), V(cx + Math.cos(a) * r1, y, cz + Math.sin(a) * r1), dir); } };
  const arc = (m, cx, cz, r, y, a0, a1, n, rr) => { for (let i = 0; i < n; i++) { const a = a0 + (a1 - a0) * i / n, b = a0 + (a1 - a0) * (i + 1) / n; B.rod(m, V(cx + Math.cos(a) * r, y, cz + Math.sin(a) * r), V(cx + Math.cos(b) * r, y, cz + Math.sin(b) * r), rr, 5); } };
  const flat = (m, x0, z0, x1, z1, y) => q4(m, V(x0, y, z0), V(x1, y, z0), V(x1, y, z1), V(x0, y, z1), Y);
  const sheet = (m, o, U, R2, len, L) => { const N = V().crossVectors(R2, U).normalize(); if (N.y < 0) N.negate(); B.ribs(m, o, U, R2, N, len, () => 0, () => L, .2, .03, .008); B.F = null; };
  const { x0, x1, z0, z1, fl, wt, wl } = A6;

  // ---------- tangki ----------
  const tank = (T, o) => {
    const id = reg('a6', o.name, o.rows, [T.x, T.h + 2, T.z], [T.x - T.rr, fl, T.z - T.rr, T.x + T.rr, T.h + 1.8, T.z + T.rr]);
    at('a6k', id, -.095 + o.j, 3, fl - .01); cyl('concrete', T.x, T.z, T.rr, fl - .02, .55, 56, true);
    const nC = Math.round(T.h / 1.57), ch = T.h / nC, y0 = .55, top = y0 + T.h;
    at('tank', id, o.t0 - .012, 4); cyl('rustS', T.x, T.z, T.r + .05, y0, y0 + .1, 48);
    for (let c = 0; c < nC; c++) { at('tank', id, o.t0 + (nC - 1 - c) * o.dt, 4); const a = y0 + c * ch, b = a + ch; cyl(o.mat, T.x, T.z, T.r, a, b, 56); if (c < nC - 1) cyl(o.mat, T.x, T.z, T.r + .007, b - .012, b + .012, 56); if (c === o.ring) { cyl('rustS', T.x, T.z, T.r + .075, b - .05, b + .05, 56); ann('rustS', T.x, T.z, b + .05, T.r, T.r + .075, 56, Y); ann('rustS', T.x, T.z, b - .05, T.r, T.r + .075, 56, V(0, -1, 0)); } }
    at('tank', id, o.t0 - .006, 4); cyl('rustS', T.x, T.z, T.r + .045, top - .12, top, 56); ann('rustS', T.x, T.z, top, T.r - .02, T.r + .045, 56, Y);
    at('tankr', id, o.t0 - .006, 4);
    const ap = V(T.x, top + o.rise, T.z); for (let i = 0; i < 40; i++) { const a = i / 40 * PI * 2, b = (i + 1) / 40 * PI * 2; const p = V(T.x + Math.cos(a) * (T.r - .02), top, T.z + Math.sin(a) * (T.r - .02)), q = V(T.x + Math.cos(b) * (T.r - .02), top, T.z + Math.sin(b) * (T.r - .02)); const n = V().subVectors(q, p).cross(V().subVectors(ap, p)); if (n.y > 0) B.tri(o.mat, p, q, ap); else B.tri(o.mat, p, ap, q); }
    // pagar atap
    at('tank', id, o.t0 - .006, 4);
    const g0 = o.lad + .32, g1 = o.lad + PI * 2 - (o.full ? .32 : 1.9); const rr = T.r - .1;
    for (let a = g0; a <= g1 + 1e-3; a += (g1 - g0) / Math.max(1, Math.round((g1 - g0) * rr / 1.6))) B.rod('ladY', V(T.x + Math.cos(a) * rr, top, T.z + Math.sin(a) * rr), V(T.x + Math.cos(a) * rr, top + 1.1, T.z + Math.sin(a) * rr), .022, 5);
    for (const y of [top + .55, top + 1.1]) arc('ladY', T.x, T.z, rr, y, g0, g1, Math.max(6, Math.round((g1 - g0) * 9)), .02);
    // tangga kurungan
    const n = V(Math.cos(o.lad), 0, Math.sin(o.lad)), t = V(-n.z, 0, n.x), lp = (u, y, d) => V(T.x + n.x * (T.r + d) + t.x * u, y, T.z + n.z * (T.r + d) + t.z * u);
    for (const u of [-.22, .22]) B.rod('ladY', lp(u, y0, .22), lp(u, top + 1.1, .22), .028, 6); for (let y = y0 + .3; y < top; y += .3) B.rod('ladY', lp(-.22, y, .22), lp(.22, y, .22), .014, 5);
    for (const u of [-.22, .22]) for (const y of [y0 + 2, top - .4]) B.rod('ladY', lp(u, y, .02), lp(u, y, .22), .02, 5);
    const hc = (y) => { const c = lp(0, y, .62); const P2 = []; for (let i = 0; i <= 8; i++) { const a = -PI * .62 + PI * 1.24 * i / 8; P2.push(V(c.x + (n.x * Math.cos(a) + t.x * Math.sin(a)) * .42, y, c.z + (n.z * Math.cos(a) + t.z * Math.sin(a)) * .42)); } return P2; };
    const hs = []; for (let y = y0 + 2.4; y < top + .9; y += .9) { const L = hc(y); hs.push(L); for (let i = 0; i < 8; i++) B.rod('ladY', L[i], L[i + 1], .016, 5); }
    for (const k of [0, 2, 4, 6, 8]) B.rod('ladY', hs[0][k], hs[hs.length - 1][k], .014, 4);
    // pipa
    at('a6p', id, -.505 + o.j, 3, fl); const pa = o.lad - .5, pn = V(Math.cos(pa), 0, Math.sin(pa)), pp = (y, d = .14) => V(T.x + pn.x * (T.r + d), y, T.z + pn.z * (T.r + d));
    B.rod('pvc', pp(1.35), pp(top + .35), .05, 8); B.rod('pvc', pp(top + .35), V(T.x + pn.x * (T.r - .6), top + .35, T.z + pn.z * (T.r - .6)), .05, 8);
    B.rod('pvc', pp(1.35), V(x0 + .2, 1.35, pp(1.35).z), .05, 8); B.rod('pvc', V(x0 + .2, 1.35, pp(1.35).z), V(x0 + .2, wt + .2, pp(1.35).z), .05, 8);
    const bn = V(Math.cos(o.out), 0, Math.sin(o.out)); const b0 = V(T.x + bn.x * (T.r + .05), .5, T.z + bn.z * (T.r + .05)); B.rod('rustP', b0, V(b0.x + bn.x * 2.2, .5, b0.z + bn.z * 2.2), .085, 8); B.rod('rustS', V(b0.x + bn.x * .4, .5, b0.z + bn.z * .4), V(b0.x + bn.x * .46, .5, b0.z + bn.z * .46), .16, 10, true);
    if (o.mh != null) { at('tank', id, o.t0 + (nC - 1) * o.dt, 4); const m = V(Math.cos(o.mh), 0, Math.sin(o.mh)), c = V(T.x + m.x * T.r, 1.25, T.z + m.z * T.r); B.rod('rustS', V(c.x - m.x * .05, 1.25, c.z - m.z * .05), V(c.x + m.x * .32, 1.25, c.z + m.z * .32), .34, 18, true); B.rod(o.mat, V(c.x + m.x * .32, 1.25, c.z + m.z * .32), V(c.x + m.x * .37, 1.25, c.z + m.z * .37), .45, 20, true); }
    return id;
  };
  tank(T1, { name: 'Tangki bahan baku 500 m³', rows: [['Kapasitas', '500 m³'], ['Cincin pondasi', 'Ø8,64 m'], ['Badan', '±Ø8,0 × 11 m, dua susun (estimasi foto)'], ['Status', 'dibongkar untuk gudang baru']], mat: 'tankR', t0: -.322, dt: .012, ring: 3, rise: .32, lad: PI * 1.04, out: -PI / 2, mh: PI * .62, full: false, j: 0 });
  tank(T2, { name: 'Tangki produk 120 m³', rows: [['Kapasitas', '120 m³'], ['Cincin pondasi', 'Ø6,14 m'], ['Badan', '±Ø5,5 × 6 m (estimasi foto)'], ['Status', 'dibongkar untuk gudang baru']], mat: 'tankW', t0: -.225, dt: .012, ring: -1, rise: .22, lad: -PI / 2, out: PI * .8, mh: null, full: true, j: .006 });

  // ---------- kolam penampung, slab, pit ----------
  const kid = reg('a6', 'Kolam penampung A6', [['Luas', '±12 × 31 m'], ['Lantai', 'slab beton 25 cm K.350'], ['Dinding', '±1,6 m, cat biru mengelupas'], ['Status', 'dibongkar, diurug']], [x0 + 1, wt + .6, z0 + 2], [x0, fl, z0, x1, wt + .1, z1]);
  const W = .3; let k = 0; const seg = (ax, az, bx, bz) => { const L = Math.hypot(bx - ax, bz - az), n = Math.max(1, Math.round(L / 3.4)); for (let i = 0; i < n; i++) { const a = i / n, b = (i + 1) / n, X0 = ax + (bx - ax) * a, X1 = ax + (bx - ax) * b, Z0 = az + (bz - az) * a, Z1 = az + (bz - az) * b; at('a6w', kid, -.165 + (k++) * .0016, 3, fl - .1); const xa = Math.min(X0, X1), xb = Math.max(X0, X1), za = Math.min(Z0, Z1), zb = Math.max(Z0, Z1); if (ax === bx) { const xi = ax === x0 ? x0 : x1 - W; B.cbx('bundW', xi, fl - .1, za, xi + W, wt, zb, .02); B.cbx('concrete', xi - .04, wt, za, xi + W + .04, wt + .08, zb, .015); } else { const zi = az === z0 ? z0 : z1 - W; B.cbx('bundW', xa, fl - .1, zi, xb, wt, zi + W, .02); B.cbx('concrete', xa, wt, zi - .04, xb, wt + .08, zi + W + .04, .015); } } };
  seg(x0, z0, x1, z0); seg(x1, z0, x1, z1); seg(x1, z1, x0, z1); seg(x0, z1, x0, z0);
  const ix0 = x0 + W, ix1 = x1 - W, iz0 = z0 + W, iz1 = z1 - W;
  const xs = [...new Set([ix0, ix1, ...PITS.flatMap(p => [p[0], p[1]])])].filter(x => x >= ix0 && x <= ix1).sort((a, b) => a - b);
  const zs = [...new Set([iz0, iz1, ...PITS.flatMap(p => [p[2], p[3]]), ...Array.from({ length: 10 }, (_, i) => iz0 + (i + 1) * 3).filter(z => z < iz1)])].sort((a, b) => a - b);
  for (let j = 0; j < zs.length - 1; j++) for (let i = 0; i < xs.length - 1; i++) { const cx = (xs[i] + xs[i + 1]) / 2, cz = (zs[j] + zs[j + 1]) / 2; if (PITS.some(p => cx > p[0] && cx < p[1] && cz > p[2] && cz < p[3])) continue; at('a6s', kid, -.1 + (cz - z0) / 31 * .035, 3, fl - .01); flat('floorOld', xs[i], zs[j], xs[i + 1], zs[j + 1], fl); }
  const pid = reg('a6', 'Pit collecting dan buffer tank', [['Collecting', '3 × ±6 m'], ['Buffer tank', '±1,5 × 5,5 m'], ['Konstruksi', 'beton bertulang, lapisan mild steel'], ['Status', 'dibongkar']], [36.6, 1, 35.3], [35.3, fl - 1.6, 32.3, 38, wt, 51.7]);
  for (const [a, b, c, d] of PITS) { at('a6w', pid, -.152 + c * .0002, 3, fl - 1.6); const D = fl - .55; B.bx('rustS', a, D, c, a + .02, fl, d); B.bx('rustS', b - .02, D, c, b, fl, d); B.bx('rustS', a, D, c, b, fl, c + .02); B.bx('rustS', a, D, d - .02, b, fl, d); flat('rustS', a, c, b, d, D); for (const [p, q, r, s] of [[a - .2, a, c - .2, d + .2], [b, b + .2, c - .2, d + .2], [a, b, c - .2, c], [a, b, d, d + .2]]) B.cbx('concrete', p, fl - .02, r, q, fl + .18, s, .01); }
  at('air', kid, -.5, 3, fl + .03); flat('pond', ix0, iz0, ix1, iz1, wl);

  // ---------- platform pengisian ----------
  const plid = reg('a6', 'Platform pengisian', [['Ukuran', '±6 × 4,4 m, atap ±8,4 × 7,1 m'], ['Dek', '+4,2 m, pelat bordes'], ['Rangka', 'WF 150, cat biru'], ['Status', 'dibongkar']], [30.5, 8.8, 18.4], [26.3, 0, 14.9, 34.7, 8.3, 22]);
  const PX = [27.5, 33.5], PZ = [16.2, 20.6], yR = (z) => 7.15 + (z - 14.9) * .085, DK = 4.2;
  at('plat', plid, -.1, 3, -.06); for (const x of PX) for (const z of PZ) B.cbx('concrete', x - .25, -.05, z - .25, x + .25, .22, z + .25, .02);
  at('plat', plid, -.424, 3, 0); for (const x of PX) for (const z of PZ) B.ibeam('steelB', V(x, .22, z), V(x, yR(z) - .1, z), .15, .15, .007, .01, V(1, 0, 0));
  for (const z of PZ) { B.rod('steelB', V(PX[1], .4, z), V(PX[1], DK - .2, z === PZ[0] ? PZ[1] : PZ[0]), .02, 5); }
  at('plat', plid, -.43, 4); for (const z of PZ) B.ibeam('steelB', V(PX[0] - .1, DK - .08, z), V(PX[1] + .1, DK - .08, z), .15, .1, .006, .009, Y); for (const x of [27.5, 29.5, 31.5, 33.5]) B.ibeam('steelB', V(x, DK - .1, PZ[0]), V(x, DK - .1, PZ[1]), .12, .08, .005, .008, Y); B.cbx('steelOld', 27.3, DK, 16, 33.7, DK + .06, 20.8, .01);
  for (const x of [28.1, 30.9]) for (const z of [17.3, 19.4]) { B.rod('rustP', V(x, DK + .06, z), V(x, DK + .6, z), .07, 8); B.rod('rustS', V(x - .2, DK + .6, z), V(x + .2, DK + .6, z), .06, 8); }
  B.rod('rustP', V(30.5, DK + .45, 20.4), V(30.5, DK + .45, 23.2), .08, 8); B.rod('rustP', V(30.5, DK + .45, 23.2), V(30.5, wt + .3, 23.2), .08, 8);
  at('plat', plid, -.433, 3, DK); const rail = (a, b) => { const L = a.distanceTo(b), n = Math.max(1, Math.round(L / 1.5)); for (let i = 0; i <= n; i++) { const p = V().lerpVectors(a, b, i / n); B.rod('ladY', p, V(p.x, p.y + 1.1, p.z), .022, 5); } for (const h of [.5, 1.1]) B.rod('ladY', V(a.x, a.y + h, a.z), V(b.x, b.y + h, b.z), .022, 5); };
  rail(V(27.35, DK + .06, 20.75), V(27.35, DK + .06, 16.05)); rail(V(27.35, DK + .06, 16.05), V(33.65, DK + .06, 16.05)); rail(V(33.65, DK + .06, 16.05), V(33.65, DK + .06, 20.75));
  at('plat', plid, -.43, 3, 0); for (const u of [28.2, 28.65]) B.rod('steelB', V(u, 0, 15.75), V(u, DK + 1.0, 15.75), .025, 6); for (let y = .3; y < DK + .9; y += .3) B.rod('steelB', V(28.2, y, 15.75), V(28.65, y, 15.75), .014, 5);
  at('plat', plid, -.437, 4); for (const z of PZ) B.ibeam('steelB', V(26.4, yR(z) - .02, z), V(34.6, yR(z) - .02, z), .15, .1, .006, .009, Y); for (const x of [27.5, 30.5, 33.5]) B.cbeam('steelB', V(x, yR(14.9) + .08, 14.9), V(x, yR(22) + .08, 22), .15, .065, .02, .003, Y);
  at('plat', plid, -.44, 4); for (let z = 15.1; z < 22; z += 1.15) B.cbeam('galv', V(26.3, yR(z) + .2, z), V(34.7, yR(z) + .2, z), .1, .05, .015, .002, Y);
  at('plat', plid, -.445, 4); { const R2 = V(0, yR(22) - yR(14.9), 7.1).normalize(); sheet('zincOld', V(26.3, yR(14.9) + .26, 14.9), V(1, 0, 0), R2, 8.4, 7.1 / R2.z); }

  // ---------- sosoran lama sisi A1 ----------
  const sid = reg('a6', 'Sosoran lama sisi gudang A1', [['Ukuran', '±7 × 30 m'], ['Tinggi', '±6,4 m ke 5,6 m'], ['Rangka', 'kolom pipa, kasau WF, atap seng'], ['Status', 'dibongkar']], [22.5, 7.2, 30], [19, 0, 22, 26.3, 6.6, 52]);
  const CZ = [22.3, 28.3, 34.3, 40.3, 46.3, 51.8], yS = (x) => 6.42 - (x - 19.1) * .125, SL = Math.hypot(7.1, .89);
  at('sos', sid, -.1, 3, -.06); for (const z of CZ) B.cbx('concrete', 25.6, -.05, z - .25, 26.1, .12, z + .25, .02);
  at('sos', sid, -.34, 3, 0); for (const z of CZ) B.rod('steelW', V(25.85, .12, z), V(25.85, yS(25.85) - .12, z), .1, 10, true);
  at('sos', sid, -.345, 4); B.cbeam('steelW', V(25.85, yS(25.85) - .1, 22), V(25.85, yS(25.85) - .1, 52), .2, .075, .02, .003, Y, -1); B.cbx('zincW', 26.08, yS(26.1) - .3, 22, 26.28, yS(26.1) - .1, 52, .01); for (const z of [28.3, 46.3]) B.rod('pvc', V(26.18, .1, z + .4), V(26.18, yS(26.1) - .2, z + .4), .055, 8);
  at('sos', sid, -.35, 4); for (const z of CZ) B.ibeam('steelW', V(19.12, yS(19.12) - .1, z), V(26.15, yS(26.15) - .1, z), .2, .1, .005, .008, Y);
  at('sos', sid, -.355, 4); for (let x = 19.5; x < 26.1; x += 1.05) B.cbeam('galv', V(x, yS(x) + .02, 22), V(x, yS(x) + .02, 52), .1, .05, .015, .002, Y);
  for (let i = 0; i < 5; i++) { at('sos', sid, -.39 + (4 - i) * .006, 4); const za = 22 + i * 6, R2 = V(7.1, -.89, 0).normalize(); sheet('zincW', V(19.05, yS(19.05) + .1, za), V(0, 0, 1), R2, 6, SL + .1); }
  at('sos', sid, -.098, 3, -.06); for (let z = 22; z < 52; z += 6) flat('paving', 19, z, x0, Math.min(52, z + 6), -.03); flat('floorOld', x1, z0, 40, z1, -.02);

  // ---------- dinding & pagar eksisting yang nanti diganti gudang baru ----------
  const wid = reg('a6', 'Dinding eksisting A1, B7, dan pagar timur', [['A1 sisi timur', 'pintu geser eksisting 5,5 × 4,8 m'], ['Pagar', 'panel beton pracetak + bata'], ['Status', 'diganti dinding gudang baru']], [19.3, 9, 40], [18.8, 0, 22, 19.2, 13.3, 58]);
  at('eksw', wid, .705, 3, 0); const ryA = rTop(P.x0) + P.slope * 9, yA = (x) => ryA - P.slope * Math.abs(x - 10);
  const wallC = (ax, az, bx, bz, holes, N, top) => { B.wall('plasterOld', ax, az, bx, bz, .15, -.02, 6, holes); const L = Math.hypot(bx - ax, bz - az), U = V((bx - ax) / L, 0, (bz - az) / L); const flip = V().crossVectors(U, Y).dot(N) < 0; const st = flip ? V(bx, 0, bz) : V(ax, 0, az), U2 = flip ? U.clone().negate() : U; st.addScaledVector(N, .08); B.ribs('zincOld', st, U2, Y, N, L, () => 5.92, (u) => top(st.x + U2.x * u, st.z + U2.z * u), .25, .03, .008); B.F = null; B.bx('galv', Math.min(ax, bx) - .08, 5.96, Math.min(az, bz) - .08, Math.max(ax, bx) + .08, 5.98, Math.max(az, bz) + .08); };
  wallC(19, 22, 19, 58, [{ s0: .35, s1: 5.85, y0: -.2, y1: 4.8 }], V(1, 0, 0), () => yA(19) - .05);
  wallC(19, 52.2, 40, 52.2, [], V(0, 0, -1), (x) => rTop(x) + .05);
  B.cbx('doorP', 19.18, 0, 25.4, 19.3, 4.85, 30.9, .01); for (let y = .55; y < 4.8; y += .6) B.bx('frame', 19.3, y, 25.45, 19.32, y + .03, 30.85); B.bx('galv', 19.2, 4.85, 22, 19.32, 4.95, 31.6);
  B.wall('concrete', 40, 16.8, 40, 52.2, .12, -.1, 2.05); for (let z = 16.8; z <= 52.3; z += 2.4) B.cbx('concrete', 39.88, -.1, z - .1, 40.12, 2.1, z + .1, .01); B.wall('brickE', 40, 16.8, 40, 52.2, .13, 2.05, 2.85); B.cbx('concrete', 39.9, 2.85, 16.8, 40.1, 2.92, 52.2, .01);

  // ---------- isi halaman: palet, IBC, drum, terpal ----------
  const iid = reg('a6', 'Palet, IBC, dan drum', [['Isi', 'palet kayu, IBC 1.000 L, drum 200 L'], ['Status', 'dipindahkan sebelum bongkar']], [25.8, 2.6, 18.5], [22.8, 0, 16.3, 27.2, 2.1, 20.7]);
  let rs = 11; const rnd = () => (rs = rs * 16807 % 2147483647) / 2147483647;
  const pallet = (x, y, z, rot) => { const [w, d] = rot ? [1.0, 1.2] : [1.2, 1.0]; const hx = w / 2, hz = d / 2; if (!rot) { for (const u of [-hx + .05, 0, hx - .05]) B.bx('wood', x + u - .05, y + .022, z - hz, x + u + .05, y + .122, z + hz); for (const v of [-hz + .05, -hz * .5, 0, hz * .5, hz - .05]) B.bx('wood', x - hx, y + .122, z + v - .05, x + hx, y + .144, z + v + .05); for (const v of [-hz + .05, 0, hz - .05]) B.bx('wood', x - hx, y, z + v - .05, x + hx, y + .022, z + v + .05); } else { for (const u of [-hz + .05, 0, hz - .05]) B.bx('wood', x - hx, y + .022, z + u - .05, x + hx, y + .122, z + u + .05); for (const v of [-hx + .05, -hx * .5, 0, hx * .5, hx - .05]) B.bx('wood', x + v - .05, y + .122, z - hz, x + v + .05, y + .144, z + hz); for (const v of [-hx + .05, 0, hx - .05]) B.bx('wood', x + v - .05, y, z - hz, x + v + .05, y + .022, z + hz); } };
  const stack = (x, z, n, rot) => { for (let i = 0; i < n; i++) pallet(x + (rnd() - .5) * .08, i * .146, z + (rnd() - .5) * .08, rot); };
  at('isi', iid, -.56, 3, 0); for (const [x, z, n, r] of [[25.3, 16.9, 9, 0], [26.6, 16.95, 12, 0], [25.35, 18.15, 13, 1], [26.6, 18.2, 7, 0], [25.4, 19.45, 10, 0], [26.6, 19.6, 14, 1], [25.1, 23.1, 6, 0], [25.1, 24.35, 9, 1]]) stack(x, z, n, r);
  at('isi', iid, -.552, 3, 0); for (const z of [17.4, 18.75]) { const x = 23.45; B.bx('galv', x - .6, 0, z - .5, x + .6, .14, z + .5); B.cbx('ibc', x - .55, .14, z - .47, x + .55, 1.12, z + .47, .05); B.cbx('ibcY', x - .55, .82, z - .47, x + .55, 1.12, z + .47, .05); B.rod('ibc', V(x, 1.12, z), V(x, 1.2, z), .16, 12, true); for (const u of [-.58, -.29, 0, .29, .58]) { B.rod('galv', V(x + u, .14, z - .5), V(x + u, 1.16, z - .5), .012, 4); B.rod('galv', V(x + u, .14, z + .5), V(x + u, 1.16, z + .5), .012, 4); } for (const y of [.5, .85, 1.16]) { B.rod('galv', V(x - .6, y, z - .5), V(x + .6, y, z - .5), .012, 4); B.rod('galv', V(x - .6, y, z + .5), V(x + .6, y, z + .5), .012, 4); B.rod('galv', V(x - .6, y, z - .5), V(x - .6, y, z + .5), .012, 4); B.rod('galv', V(x + .6, y, z - .5), V(x + .6, y, z + .5), .012, 4); } }
  at('isi', iid, -.548, 3, 0); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { if (i === 3 && j > 1) continue; const x = 23.55 + i * .62 + (rnd() - .5) * .06, z = 38.6 + j * .62 + (rnd() - .5) * .06; cyl(j % 3 === 2 ? 'drumG' : 'drumB', x, z, .29, 0, .88, 16, true); cyl('rustS', x, z, .3, .3, .33, 16); cyl('rustS', x, z, .3, .58, .61, 16); }
  B.cbx('tarp', 22.9, 0, 41.3, 25.6, 1.15, 42.9, .12); stack(24.9, 44.2, 5, 0); B.bx('steelOld', 23.0, 0, 43.4, 23.9, .35, 44.9);

  // ---------- alat bongkar (muncul di jendela tahap) ----------
  const win = (id, a, b) => B.set({ key: 'alat~', id, t: a, kind: 5, base: b, F: null });
  const wheel = (x, z, ax) => B.rod('tyre', V(x - (ax ? .27 : 0), .52, z - (ax ? 0 : .27)), V(x + (ax ? .27 : 0), .52, z + (ax ? 0 : .27)), .52, 14, true);
  const crane = (id, px, pz, tx, tz, ty, a, b) => { win(id, a, b);
    B.cbx('machY', px - 1.25, .85, pz - 5, px + 1.25, 1.55, pz + 4.6, .04); B.cbx('machY', px - 1.2, .7, pz + 4.6, px + 1.2, 3.0, pz + 6.4, .08); B.cbx('glass', px - 1.05, 1.9, pz + 6.38, px + 1.05, 2.85, pz + 6.42, .01);
    for (const z of [-3.9, -2.6, 2.4, 3.7]) for (const s of [-1, 1]) wheel(px + s * 1.05, pz + z, true);
    for (const z of [-4.2, 3.2]) { B.bx('machY', px - 3.1, .62, z + pz - .15, px + 3.1, .85, z + pz + .15); for (const s of [-1, 1]) { B.bx('frame', px + s * 3 - .08, 0, pz + z - .08, px + s * 3 + .08, .62, pz + z + .08); B.cbx('steelOld', px + s * 3 - .35, -.01, pz + z - .35, px + s * 3 + .35, .07, pz + z + .35, .01); } }
    const pv = V(px, 2.7, pz - 1.4); B.cbx('machY', px - 1.1, 1.55, pz - 3, px + 1.1, 2.6, pz - .3, .06); B.cbx('steelOld', px - 1.05, 1.6, pz - 4.6, px + 1.05, 2.5, pz - 3, .05); B.cbx('machY', px + .45, 1.55, pz - .8, px + 1.15, 3.0, pz + .6, .05);
    const tip = V(tx, ty, tz), d = V().subVectors(tip, pv), L = d.length(); d.normalize(); const P3 = (f) => V().copy(pv).addScaledVector(d, L * f);
    B.plate('machY', P3(0), P3(.42), .85, .95, Y); B.plate('machY', P3(.4), P3(.72), .7, .78, Y); B.plate('machY', P3(.7), P3(1), .55, .62, Y); B.rod('steelOld', V(px, 1.9, pz + .1), P3(.28), .13, 8);
    B.rod('frame', V(tx, ty - .3, tz), V(tx, ty - 3.4, tz), .018, 4); B.cbx('machY', tx - .25, ty - 4, tz - .2, tx + .25, ty - 3.4, tz + .2, .03); };
  const crId = reg('alat', 'Mobile crane 50 t', [['Tugas', 'angkat potongan dinding tangki'], ['Posisi', 'bekas sosoran lama']], [22.6, 9, 33], [20.5, 0, 28, 25, 8, 41]);
  crane(crId, 22.6, 34.6, T1.x - 1, T1.z + .5, 18.5, -.336, -.232); crane(crId, 22.6, 34.6, T2.x - 1, T2.z - .5, 12.5, -.232, -.17);
  const exId = reg('alat', 'Excavator + breaker', [['Tugas', 'pecah dinding kolam, pit, dan slab K.350']], [31, 4, 36], [28, fl, 34, 36, 4.5, 38]);
  { win(exId, -.172, -.035); const px = 30.2, pz = 36.2, y = fl; B.cbx('tyre', px - 1.9, y, pz - 1.5, px + 1.9, y + .8, pz - .9, .15); B.cbx('tyre', px - 1.9, y, pz + .9, px + 1.9, y + .8, pz + 1.5, .15); B.cbx('steelOld', px - 1, y + .8, pz - 1, px + 1, y + 1.0, pz + 1, .02); B.cbx('machY', px - 1.6, y + 1.0, pz - 1.15, px + 1.1, y + 2.05, pz + 1.15, .06); B.cbx('steelOld', px - 1.75, y + 1.0, pz - 1.1, px - 1.2, y + 2.0, pz + 1.1, .05); B.cbx('machY', px + .2, y + 2.05, pz - 1.1, px + 1.05, y + 3.15, pz - .1, .05); B.cbx('glass', px + 1.04, y + 2.25, pz - 1.05, px + 1.07, y + 3.05, pz - .15, .01);
    const a = V(px + 1, y + 1.8, pz + .4), b = V(px + 3.8, y + 4.4, pz + .4), c = V(px + 5.3, y + 1.9, pz + .4); B.plate('machY', a, b, .4, .55, V(0, 0, 1)); B.plate('machY', b, c, .32, .42, V(0, 0, 1)); B.rod('frame', c, V(c.x + .1, y + .35, c.z), .13, 8); B.rod('steelOld', V(px + 1.1, y + 1.3, pz + .4), V().lerpVectors(a, b, .55), .09, 6); }
  const dtId = reg('alat', 'Dump truck', [['Tugas', 'angkut puing beton dan potongan baja']], [35.6, 4, 46], [34.3, fl, 42.3, 36.9, 3.5, 50]);
  { win(dtId, -.172, -.035); const px = 35.6, pz = 46, y = fl; B.cbx('steelOld', px - 1.1, y + .7, pz - 3.6, px + 1.1, y + 1.0, pz + 2.6, .02); B.cbx('machY', px - 1.15, y + .75, pz - 4.8, px + 1.15, y + 3.0, pz - 3.55, .08); B.cbx('glass', px - 1.0, y + 2.0, pz - 4.82, px + 1.0, y + 2.8, pz - 4.78, .01); B.cbx('steelOld', px - 1.2, y + 1.0, pz - 3.3, px + 1.2, y + 2.4, pz + 2.6, .04); B.cbx('soil', px - 1.05, y + 2.2, pz - 3.1, px + 1.05, y + 2.65, pz + 2.4, .3); for (const z of [-3.9, .9, 2.0]) for (const s of [-1, 1]) { const x = px + s * 1.0; B.rod('tyre', V(x - .25, y + .5, pz + z), V(x + .25, y + .5, pz + z), .5, 14, true); } }
  const rlId = reg('alat', 'Roller pemadat', [['Tugas', 'padatkan tanah urug lapis 20 cm']], [30, 3, 34], [28.5, 0, 31.5, 31.5, 3, 37]);
  { win(rlId, -.058, -.004); const px = 30, pz = 34.5, y = -.04; B.rod('steelOld', V(px - 1.05, y + .75, pz - 1.6), V(px + 1.05, y + .75, pz - 1.6), .75, 18, true); B.cbx('machY', px - .9, y + .5, pz - 1.0, px + .9, y + 1.6, pz + 1.8, .08); for (const s of [-1, 1]) B.rod('tyre', V(px + s * .75 - .22, y + .62, pz + 1.3), V(px + s * .75 + .22, y + .62, pz + 1.3), .62, 14, true); for (const [x, z] of [[-.7, .2], [.7, .2], [-.7, 1.6], [.7, 1.6]]) B.rod('frame', V(px + x, y + 1.6, pz + z), V(px + x, y + 2.8, pz + z), .04, 6); B.cbx('machY', px - .85, y + 2.8, pz + .05, px + .85, y + 2.9, pz + 1.75, .02); }
  const uid = reg('a6', 'Tanah urug', [['Material', 'tanah urug dipadatkan per 20 cm'], ['Lanjut', 'strauss Ø30, pondasi plat']], [30, 1, 37], [19, -.1, 22, 40, 0, 52]);
  B.set({ key: 'urug~', id: uid, t: -.062, kind: 5, base: -.001, F: null }); flat('soil', 19, 22, 40, 52.1, -.045);
  return B.done();
}
