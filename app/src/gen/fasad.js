// Muka & tapak kompleks: kantor, pos, gerbang geser, logo + kode unit, PJU surya, marka jalan, perabot luar. Vegetasi: fasad_veg.js
import { Group } from 'three';
import { PJ, fmt } from '../project.js';
import { Builder, V } from '../builder.js';
import { KOM, KU, ucx } from '../kunit.js';
import { T2S, TBUILD } from '../seq.js';
import { Y, muka, kotak, kotakM, timbul, tulis, logo, datar, lebarkan } from './fasad_util.js';
import { kantor } from './fasad_kantor.js';
export { fasadVeg } from './fasad_veg.js';
export const FASCATS = { sign: { n: 'Signage', c: '#7fd0ff' }, pju: { n: 'PJU tenaga surya', c: '#ffe08a' }, marka: { n: 'Marka & pelindung', c: '#ffd34d' } };
const G = PJ.site?.gerbang || { x: 142.48, z0: 3.25, z1: 14.33, swing: [1.67, 2.75], h: 2.4 }, GX = G.x - .2; // daun lewat di sisi dalam tembok saku (tembok x 142,36..142,60)
const HR = 7, PJUL = (KOM?.pju || []).map(([x, z, a]) => ({ x, z, d: a ? [0, z > 8 ? -1 : 1] : [-1, 0] }));
export const PJU_LAMP = PJUL.map(({ x, z, d }) => [x + d[0] * 1.75, HR - .12, z + d[1] * 1.75]);
const M = -.004; // y marka: 11 mm di atas beton −0,015 (aman dari z-fighting saat jauh)

export function buildFasad(R) { if (!KOM) return []; const B = new Builder();
  const reg = (cat, name, rows, c, box, t = -1, kind = 0, base = 0, dur = .9, src = ['Layout Plan']) => { const id = R.add({ cat, opt: '', name, qty: 1, rows, src, c, box }); B.set({ key: cat + '~', id, t: t < 0 ? -1 : T2S(t), kind: t < 0 ? 0 : kind + dur / TBUILD, base }); if (t > 0) R.items[id].tb = t; return id; };
  kantor(R, B); pos(B, reg); gerbangDiam(B, reg);

  // ---------- kode unit di segitiga pelana ----------
  const eG = Object.fromEntries((KOM.grup || []).flatMap(g => g.u.map((k, i) => [k, Math.min(87.3, Math.max(84, (g.e || 84) + .15) + i * .12)])));
  for (const u of KU) { const xc = ucx(u), s = u.d > 0 ? -1 : 1, z = u.d > 0 ? u.z0 : u.z1, h = 1.6, y = 7.62, U = V(s, 0, 0), N = V(0, 0, s); reg('sign', `Kode unit ${u.k}`, [['Fungsi', u.f || ''], ['Huruf', 'timbul, tinggi 1,60 m (konsep)']], [xc, y + h + .5, z + s * .3], [xc - 2.8, y, z - .3, xc + 2.8, y + h, z + .3], eG[u.k] ?? 85, 0, y, .7); tulis(B, 'biruI', u.k, V(xc, y, z), U, Y, N, h, .26, .1, .06); }
  // ---------- logo di dinding seng timur A1 ----------
  { const f = KU.find(u => u.k === KOM.fokus) || KU[0], x = f.x1, zc = f.z0 + 18, /* di antara pipa talang z 28 & 40 */ yc = 5.28, N = V(1, 0, 0), U = V(0, 0, -1); reg('sign', 'Logo INScom dinding timur A1', [['Papan', '8,1 × 4,2 m (konsep)'], ['Logo', 'lebar 7,5 m']], [x + .6, yc + 2.6, zc], [x, yc - 2.1, zc - 4.1, x + .4, yc + 2.1, zc + 4.1], 84.6, 2, yc - 2.1, 1); B.bx('acpW', x + .2, yc - 2.1, zc - 4.05, x + .26, yc + 2.1, zc + 4.05); for (const z of [-3.6, -1.2, 1.2, 3.6]) B.bx('steel', x + .02, yc - 1.95, zc + z - .03, x + .2, yc + 1.95, zc + z + .03); logo(B, V(x + .26, yc, zc), U, N, 7.5, .1, 0); }
  // ---------- papan nama di tembok pagar timur ----------
  { const x = 146.6, z0 = 18.4, z1 = 25.6, N = V(1, 0, 0), U = V(0, 0, -1); reg('sign', 'Papan nama tembok pagar', [['Ukuran', '7,20 × 2,20 m (konsep)']], [x + .6, 3.2, 22], [x, .2, z0, x + .3, 2.5, z1]); B.bx('acpW', x + .02, .22, z0, x + .1, 2.48, z1); B.bx('biruI', x + .02, .08, z0, x + .12, .22, z1); logo(B, V(x + .1, 1.42, 23.5), U, N, 3.3, .06, 0); tulis(B, 'acpK', 'PABRIK', V(x + .1, 1.1, 20.05), U, Y, N, .52, .05, 0, .04); for (const z of [19.6, 22, 24.4]) { B.bx('acpK', x + .02, 2.62, z - .16, x + .3, 2.68, z + .16); B.bx('lampuK', x + .12, 2.605, z - .13, x + .28, 2.62, z + .13); } }

  // ---------- PJU tenaga surya ----------
  PJUL.forEach(({ x, z, d }, i) => { reg('pju', 'PJU tenaga surya INScom', [['Tiang', '7,00 m, galvanis (asumsi)'], ['Lampu', 'LED + panel surya + baterai'], ['Jumlah', `${PJUL.length} titik`]], [x, HR + .9, z], [x - .9, 0, z - 1.9, x + .9, HR + .8, z + 1.9], 85 + i * .11, 0, 0, .9); const at = (u, y, v = 0) => V(x + d[0] * u - d[1] * v, y, z + d[1] * u + d[0] * v);
    B.cbx('concrete', x - .24, -.05, z - .24, x + .24, .3, z + .24, .03); B.bx('galv', x - .16, .3, z - .16, x + .16, .32, z + .16); for (const a of [-1, 1]) for (const b of [-1, 1]) B.rod('galv', V(x + a * .12, .3, z + b * .12), V(x + a * .12, .37, z + b * .12), .012, 5, true);
    B.rod('galv', V(x, .32, z), V(x, 2.6, z), .08, 12); B.rod('galv', V(x, 2.6, z), V(x, 5, z), .066, 12, true); B.rod('galv', V(x, 5, z), V(x, HR + .32, z), .052, 12, true); B.bx('acpK', x - .05, .75, z - .085, x + .05, 1.05, z + .085);
    B.rod('galv', at(0, HR - .62), at(.55, HR - .28), .028, 8); B.rod('galv', at(.55, HR - .28), at(1.45, HR - .08), .028, 8); B.rod('galv', at(0, HR - .72), at(0, HR - .54), .075, 12, true);
    B.plate('acpK', at(1.4, HR - .085), at(2.05, HR - .035), .27, .06, Y); B.plate('lampuK', at(1.5, HR - .115), at(1.98, HR - .078), .2, .008, Y);
    { const c = V(x, HR + .5, z), t = .21, up = V(0, Math.cos(t), -Math.sin(t)), r = V(0, Math.sin(t), Math.cos(t)); const a = c.clone().addScaledVector(r, -.36), b = c.clone().addScaledVector(r, .36); B.plate('galv', a, b, 1.24, .035, up); const h = up.clone().multiplyScalar(.022); for (const [u, w] of [[-.305, .58], [.305, .58]]) B.plate('pvS', a.clone().add(h).add(V(u, 0, 0)).addScaledVector(r, .025), b.clone().add(h).add(V(u, 0, 0)).addScaledVector(r, -.025), w, .008, up); B.rod('galv', V(x, HR + .3, z), V(x, HR + .46, z), .07, 10, true); }
    B.cbx('acpW', x - .2, HR + .06, z - .15, x + .2, HR + .28, z + .15, .02); });

  marka(B, reg); perabot(B, reg); return B.done(); }

// ---------- pos jaga (massa layout; dinding selatan miring = corong) ----------
function pos(B, reg) { const x0 = 142.48, x1 = 146.36, z0 = -7.3, h = 3.2, P = [[x0, z0], [x1, z0], [x1, -1.33], [145.475, -1.33], [x0, 1.27]];
  reg('fas', 'Pos jaga 2 ruang (fasad konsep)', [['Ukuran', '3,88 × 8,57 m, dinding selatan miring'], ['Tinggi', '3,20 m'], ['Fasad', 'jendela loket, atap datar (konsep)']], [144.4, 4.3, -3], [x0, 0, z0, x1, 3.5, 1.27]);
  const kaca = (f, s0, s1, y0, y1, d, n) => { kotak(B, f, 'kacaK', s0, s1, y0, y1, d - .005, d + .005); kotak(B, f, 'frame', s0, s1, y0, y0 + .05, d - .05, d + .05); kotak(B, f, 'frame', s0, s1, y1 - .05, y1, d - .05, d + .05); for (let i = 0; i <= n; i++) { const s = s0 + (s1 - s0) * i / n, a = i === 0 ? 0 : i === n ? -.05 : -.025; kotak(B, f, 'frame', s + a, s + a + .05, y0 + .05, y1 - .05, d - .05, d + .05); } };
  const W = muka(V(x0, 0, z0), V(0, 0, 1), V(-1, 0, 0)), N = muka(V(x1, 0, z0), V(-1, 0, 0), V(0, 0, -1));
  const hW = [[.5, 1.4, .06, 2.15], [1.8, 3.2, 1, 2.3], [4.2, 5.1, .06, 2.15], [5.45, 7.7, 1, 2.3]], hN = [[.9, 2.9, 1.2, 2.3]];
  B.wall('plasterW', x0 + .075, z0, x0 + .075, 1.1, .15, -.05, h, hW.map(a => ({ s0: a[0], s1: a[1], y0: a[2], y1: a[3] }))); B.wall('plasterW', x1, z0 + .075, x0 + .15, z0 + .075, .15, -.05, h, hN.map(a => ({ s0: a[0], s1: a[1], y0: a[2], y1: a[3] }))); B.wall('plasterW', x1 - .075, z0 + .15, x1 - .075, -1.33, .15, -.05, h);
  B.wall('acpW', 142.44, 1.305, 145.475, -1.33, .3, -.05, h, [{ s0: .88, s1: 3.3, y0: 1.03, y1: 2.32 }]); B.wall('acpW', 145.43, -1.33, x1 + .24, -1.33, .3, -.05, h);
  for (const i of [1, 3]) kaca(W, ...hW[i], -.075, i === 3 ? 3 : 2); kaca(N, ...hN[0], -.075, 2); for (const i of [0, 2]) { for (const [a, b, c, d] of [[0, .05, .06, 2.15], [hW[i][1] - hW[i][0] - .05, hW[i][1] - hW[i][0], .06, 2.15], [.05, hW[i][1] - hW[i][0] - .05, 2.1, 2.15]]) kotak(B, W, 'frame', hW[i][0] + a, hW[i][0] + b, c, d, -.12, -.03); B.set({ key: 'isik~' }); kotak(B, W, 'doorW', hW[i][0] + .06, hW[i][1] - .06, .06, 2.09, -.03, -.005); kotak(B, W, 'galv', hW[i][1] - .18, hW[i][1] - .14, .95, 1.25, -.005, .04); B.set({ key: 'fas~' }); }
  kotak(B, W, 'steelW', 5.35, 7.8, .94, 1.0, -.2, .32); // meja loket
  const L = Math.hypot(145.475 - x0, 2.6), U = V((145.475 - x0) / L, 0, -2.6 / L), D = muka(V(x0, 0, 1.27), U, V(-U.z, 0, U.x)); // muka miring: jendela loket menghadap jembatan
  kotakM(B, D, 'acpK', .75, 3.35, .95, 2.4, .13, .2); B.set({ key: 'isik~' }); kotakM(B, D, 'dalamK', .83, 3.27, 1.03, 2.32, .2, .205); B.set({ key: 'fas~' }); for (const [a, b, c, d] of [[.75, 3.35, .95, 1.03], [.75, 3.35, 2.32, 2.4], [.75, .83, 1.03, 2.32], [3.27, 3.35, 1.03, 2.32], [2.01, 2.09, 1.03, 2.32]]) kotakM(B, D, 'frame', a, b, c, d, .2, .3); kotakM(B, D, 'kacaK', .83, 3.27, 1.03, 2.32, .25, .256); kotakM(B, D, 'steelW', .65, 3.45, .88, .95, .13, .52); kotakM(B, D, 'biruI', .02, L - .1, .0, .3, .13, .17);
  B.set({ key: 'isik~' }); B.bx('pvc', x0 + .15, -.05, z0 + .15, x1 - .15, .05, -1.4); B.bx('dalamK', x0 + .15, h - .08, z0 + .15, x1 - .15, h - .04, -1.4); B.bx('dalamK', x0 + .15, .06, -3.65, x1 - .15, h - .08, -3.53); for (const z of [-5.5, -2.4]) B.bx('lampuK', 144, h - .1, z - .3, 144.3, h - .081, z + .3); B.bx('dalamK', x0 + .7, .06, -1.75, x0 + 2.6, .8, -1.5); B.set({ key: 'fas~' });
  const E = (mat, d, a, b) => B.extrude(mat, lebarkan(P, d), V(0, a, 0), V(0, b, 0), V(1, 0, 0), V(0, 0, 1)); E('acpK', .5, h, h + .2); E('acpW', .54, h + .2, h + .27); E('concrete', .2, h + .27, h + .3);
  for (const s of [.9, 2.1, 3.3]) kotakM(B, D, 'lampuK', s - .12, s + .12, h - .012, h, .28, .36);
  B.set({ key: 'sign~' }); kotakM(B, D, 'acpK', .85, 3.15, h + .02, h + .92, .56, .66); kotakM(B, D, 'biruI', .85, 3.15, h + .02, h + .1, .66, .68); tulis(B, 'lampuK', 'POS', D.p(2.0, h + .26, 0), D.U, Y, D.N, .5, .7, .66, .07); B.set({ key: 'fas~' }); }

// ---------- gerbang: bagian diam ----------
function gerbangDiam(B, reg) { const X = G.x; reg('pagar', 'Tiang, rel & motor gerbang', [['Bukaan geser', fmt(G.z1 - G.z0) + ' m'], ['Pintu motor', fmt(G.swing[1] - G.swing[0]) + ' m, engsel (swing)'], ['Rel', 'sampai z +25,40'], ['Sumber', 'Layout lembar 1']], [X, 3.1, 9], [X - .4, 0, 1.2, X + .3, 2.9, 25.5]);
  for (const [a, b] of [[1.22, 1.67], [2.75, 3.25], [14.33, 14.68]]) { B.cbx('acpK', X - .15, -.05, a - .02, X + .15, 2.74, b + .02, .015); B.bx('acpW', X - .18, 2.74, a - .05, X + .18, 2.8, b + .05); B.bx('lampuK', X - .1, 2.8, (a + b) / 2 - .1, X + .1, 2.93, (a + b) / 2 + .1); B.bx('acpK', X - .12, 2.93, (a + b) / 2 - .12, X + .12, 2.96, (a + b) / 2 + .12); }
  B.bx('concrete', GX - .14, -.12, G.z1 + 1.65, GX + .075, .0, 25.55); B.bx('steelOld', GX - .02, -.03, G.z0 - .02, GX + .02, .014, 25.45); B.bx('steel', GX - .06, 0, 25.4, GX + .06, .22, 25.46);
  for (const z of [14.45, 25.2]) { B.bx('steel', GX - .11, 0, z - .03, GX - .07, 2.6, z + .03); B.bx('steel', GX - .11, 2.54, z - .03, X, 2.6, z + .03); } // portal pengarah
  B.cbx('oranyeI', GX - .52, 0, 14.72, GX - .16, .46, 15.12, .03); B.bx('acpK', GX - .54, .46, 14.7, GX - .14, .5, 15.14); // motor geser
  B.cbx('acpK', X - .5, 0, 3.0, X - .42, 1.25, 3.1, .01); B.bx('biruI', X - .52, 1.05, 2.98, X - .4, 1.32, 3.12); }
function daun(id, L, plat) { const B = new Builder(); B.set({ key: 'gate', id, t: -1, kind: 0, base: 0 }); const h = G.h, b = (m, x0, y0, z0, x1, y1, z1) => B.bx(m, x0, y0, z0, x1, y1, z1);
  b('gateP', -.035, .07, 0, .035, .19, L); b('gateP', -.03, h - .08, 0, .03, h, L); const n = Math.max(1, Math.round(L / 2.77)); for (let i = 0; i <= n; i++) { const z = Math.min(L - .06, Math.max(0, L * i / n - .03)); b('gateP', -.03, .19, z, .03, h - .08, z + .06); }
  b('gateP', -.028, 1.0, .06, .028, 1.05, L - .06); b('biruI', -.012, 1.08, .06, .012, 1.16, L - .06); const m = Math.round(L / .115); for (let i = 1; i < m; i++) { const z = L * i / m; b('gateP', -.012, 1.16, z - .01, .012, h - .08, z + .01); } b('gateP', -.008, .19, .06, .008, 1.0, L - .06); for (let z = .3; z < L - .2; z += .3) b('gateP', -.018, .19, z - .006, .018, 1.0, z + .006);
  if (plat) { const c = L / 2; b('acpW', -.045, .98, c - 1.32, .045, 2.26, c + 1.32); logo(B, V(.045, 1.62, c), V(0, 0, -1), V(1, 0, 0), 2.1, .03, 0); logo(B, V(-.045, 1.62, c), V(0, 0, 1), V(-1, 0, 0), 2.1, .03, 0); for (const z of [.7, L * .36, L * .64, L - .7]) B.rod('galv', V(-.025, .075, z), V(.025, .075, z), .062, 14, true); b('galv', -.075, .1, .1, -.035, .14, L - .1); }
  else { b('galv', -.09, 1.18, .12, .09, 1.22, .24); b('acpK', -.06, 1.0, L - .75, -.03, 1.1, L - .05); } return B.done(); }
export function gerbang(gid, mkM) { const L = G.z1 - G.z0, S = G.swing[1] - G.swing[0], group = { }; const a = mkM(daun(gid, L, true)), b0 = mkM(daun(gid, S - .03, false)); const grp = new Group();
  a.position.set(GX, 0, G.z0); for (const m of b0.children) m.geometry.translate(0, 0, -(S - .03)); b0.position.set(GX + .02, 0, G.swing[1] - .02); // engsel di z 2,75
  for (const g of [a, b0]) { g.userData.door = 'g'; for (const m of g.children) m.userData.door = 'g'; grp.add(g); } group.group = grp; group.set = (e) => { a.position.z = G.z0 + e * L; b0.rotation.y = e * 1.5; }; group.set(0); return group; }

// ---------- marka jalan & apron, bollard ----------
function marka(B, reg) { const xa = -196, xb = 141.4, zc = 8;
  reg('marka', 'Marka jalan akses (konsep)', [['Jalan', 'lebar 16 m, dua arah'], ['Garis', 'cat termoplastik (asumsi)']], [60, .6, 8], [xa, -.02, .8, xb, .01, 15.2], 86.2, 0, 0, .3);
  for (let x = 104; x > xa; x -= 8) datar(B, 'mark', x - 3, zc - .07, x, zc + .07, M); for (let x = 111; x < 135; x += 8) datar(B, 'mark', x, zc - .07, x + 3, zc + .07, M);
  const dz = KU.map(u => [ucx(u), u.d > 0]); for (const [z, sel] of [[14.05, true], [1.95, false]]) { const ds = dz.filter(d => d[1] === sel).map(d => d[0]).sort((a, b) => a - b); let x = xa + 6; for (const d of ds) { if (d - 2.9 > x) datar(B, 'mark', x, z - .06, d - 2.9, z + .06, M); x = d + 2.9; } datar(B, 'mark', x, z - .06, 106, z + .06, M); datar(B, 'mark', 110.4, z - .06, 138.4, z + .06, M); }
  const ARW = [{ o: [[-.09, 0], [.09, 0], [.09, 2.2], [.42, 2.2], [0, 3.9], [-.42, 2.2], [-.09, 2.2]] }]; const pn = (x, z, s) => timbul(B, 'mark', ARW, V(x, 0, z), V(0, 0, s), V(s, 0, 0), Y, 1, 1, M); // s=+1 → ke +x
  for (const x of [132, 98.5, 52.7, 7.2, -49, -95, -141]) pn(x, 10.6, -1); for (const x of [-138, -92, -46, 10.4, 56, 100.5, 120]) pn(x - 4, 5.4, 1);
  for (let z = 1.3; z < 14.9; z += 1) datar(B, 'mark', 106.9, z, 109.9, z + .5, M); // zebra
  datar(B, 'mark', 137.9, 2.2, 138.25, 7.6, M); tulis(B, 'mark', 'STOP', V(134.6, 0, 4.9), V(0, 0, 1), V(1, 0, 0), Y, 2.4, M, null, .12, .45);
  // kotak bongkar di depan tiap pintu
  reg('marka', 'Kotak bongkar depan pintu (konsep)', [['Ukuran', '5,00 × 3,00 m'], ['Jumlah', '24']], [92.7, .6, 13.5], [90, -.02, 11.9, 95.5, .01, 15.1], 86.6, 0, 0, .3);
  for (const [x, s] of dz) { const z0 = s ? 11.95 : 1.0, z1 = s ? 15.0 : 4.05, a = x - 2.5, b = x + 2.5, w = .1; datar(B, 'markY', a, z0, b, z0 + w, M); datar(B, 'markY', a, z1 - w, b, z1, M); datar(B, 'markY', a, z0 + w, a + w, z1 - w, M); datar(B, 'markY', b - w, z0 + w, b, z1 - w, M); const H = z1 - z0 - 2 * w; for (let i = 0; i < 5; i++) { const q = a + .25 + i * .98, r = q + .16, e = Math.min(H * .32, b - w - r); B.quad('markY', V(q, M, z1 - w), V(r, M, z1 - w), V(r + e, M, z0 + w), V(q + e, M, z0 + w)); } }
  // slot truk di apron
  const T = [...(KOM.truk || [])].sort((a, b) => a[0] - b[0]); if (T.length) { const z0 = T[0][1] - 8.2, z1 = T[0][1] + 8.2; reg('marka', 'Slot parkir truk', [['Jumlah', `${T.length} truk kontainer`], ['Slot', '5,00 × 16,40 m']], [T[1][0], .6, z0], [T[0][0] - 2.5, -.02, z0, T[T.length - 1][0] + 2.5, .01, z1], 87, 0, 0, .3); const xs = T.map(t => t[0] - 2.5).concat(T[T.length - 1][0] + 1.95); for (const x of xs) datar(B, 'mark', x - .06, z0, x + .06, z1, M); datar(B, 'mark', xs[0], z1 - .12, xs[xs.length - 1], z1, M); T.forEach((t, i) => { tulis(B, 'mark', 'T' + (i + 1), V(t[0], 0, z0 + 1.6), V(-1, 0, 0), V(0, 0, 1), Y, 1.1, M, null, .1); B.bx('machY', t[0] - 1.1, -.02, z1 - 1.1, t[0] + 1.1, .12, z1 - .92); for (const u of [-.7, 0, .7]) B.bx('tyre', t[0] + u - .16, .0, z1 - 1.105, t[0] + u + .16, .125, z1 - .915); });
    for (const [x, z, s] of [[116, 22, 1], [116, 44, 1]]) timbul(B, 'mark', ARW, V(x, 0, z), V(-s, 0, 0), V(0, 0, s), Y, 1.2, 1.2, M); }
  // bollard kuning-hitam kiri-kanan pintu
  reg('marka', 'Bollard pelindung pintu (konsep)', [['Pipa', 'Ø168, tinggi 1,00 m, isi beton (asumsi)'], ['Jumlah', String(KU.length * 2)]], [90, 1.4, 15], [89.6, 0, 14.9, 95.8, 1, 15.2], 86.9, 0, 0, .6);
  for (const [x, s] of dz) for (const u of [-2.95, 2.95]) { const z = s ? 15.06 : .94; for (let i = 0; i < 5; i++) B.rod(i % 2 ? 'tyre' : 'machY', V(x + u, i * .2 - .02, z), V(x + u, i * .2 + .18, z), .084, 10, i === 4); } }

// ---------- perabot luar ----------
function perabot(B, reg) { reg('fas', 'Perabot luar (konsep)', [['Isi', 'tempat sampah pilah, bangku, meja payung']], [137.6, 2.8, 72], [128, 0, -40, 140, 2.6, 74]);
  const sampah = (x, z, r) => { ['drumG', 'machY', 'steelB'].forEach((m, i) => { const u = (i - 1) * .62, X = x + (r ? 0 : u), Z = z + (r ? u : 0); B.cbx(m, X - .25, .06, Z - .25, X + .25, .92, Z + .25, .04); B.cbx('acpK', X - .28, .92, Z - .28, X + .28, 1.02, Z + .28, .05); B.bx('tyre', X - .2, -.02, Z - .2, X + .2, .06, Z + .2); }); };
  sampah(106.9, 71.2, 1); sampah(133.7, 76.3, 1); sampah(129.0, -52.5, 1); sampah(141.9, -46.2, 0); sampah(110.4, -25.1, 0); sampah(139.9, 50.2, 1);
  const bangku = (x, z, r) => { const w = .9, q = (m, a, y0, b, c, y1, d) => r ? B.bx(m, x + b, y0, z + a, x + d, y1, z + c) : B.bx(m, x + a, y0, z + b, x + c, y1, z + d); for (const a of [-.7, .62]) q('acpK', a, -.03, -.2, a + .08, .42, .2); for (let i = 0; i < 4; i++) q('kayuK', -w, .42, -.21 + i * .108, w, .46, -.21 + i * .108 + .09); };
  bangku(129.35, -44.2, 1); bangku(129.35, -48.4, 1); bangku(129.35, -29.5, 1); bangku(135.6, 58.6, 1); bangku(135.4, 63.8, 1);
  for (const [x, z] of [[138.35, 59.0], [138.35, 65.2], [137.2, 72.0]]) { B.cbx('concrete', x - 1.45, -.12, z - 1.45, x + 1.45, 0, z + 1.45, .1); B.rod('acpK', V(x, 0, z), V(x, 2.62, z), .028, 8, true); B.rod('acpK', V(x, 0, z), V(x, .06, z), .28, 16, true); B.rod('kayuK', V(x, .7, z), V(x, .74, z), .5, 20, true); const n = 8, r = 1.42, yt = 2.6, yb = 2.12, p = (i, y) => V(x + Math.cos(i / n * 6.2832) * r, y, z + Math.sin(i / n * 6.2832) * r); for (let i = 0; i < n; i++) { const m = i % 2 ? 'acpW' : 'steelB'; B.tri(m, V(x, yt, z), p(i + 1, yb), p(i, yb)); B.tri(m, V(x, yt - .02, z), p(i, yb), p(i + 1, yb)); B.quad(m, p(i + 1, yb), p(i + 1, yb - .16), p(i, yb - .16), p(i, yb)); B.quad(m, p(i, yb), p(i, yb - .16), p(i + 1, yb - .16), p(i + 1, yb)); }
    for (let i = 0; i < 4; i++) { const a = i * 1.5708 + .78, X = x + Math.cos(a) * .92, Z = z + Math.sin(a) * .92; B.rod('kayuK', V(X, .42, Z), V(X, .46, Z), .19, 14, true); B.rod('acpK', V(X, 0, Z), V(X, .42, Z), .03, 6); } } }
