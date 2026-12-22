// Kantor 3 lantai 20 × 30 m (fasad = konsep; massa, tinggi 11,40 dan posisi sesuai layout).
// Muka S (+z) = lobi 2 lantai + kanopi; muka T (+x) menghadap jalan raya; muka U & B = plester dengan jendela.
import { PJ } from '../project.js';
import { V } from '../builder.js'; import { T2S } from '../seq.js';
import { Y, muka, kotak, panel, logo, tulis } from './fasad_util.js';
export const KT = (PJ.konteks?.bangunan || []).find(b => /^Kantor/.test(b.nama)) || { x0: 108.24, x1: 128.24, z0: -56.5, z1: -26.5, h: 11.4 };
export function kantor(R, B) {
  const { x0: X0, x1: X1, z0: Z0, z1: Z1, h: H } = KT, LX = X1 - X0, LZ = Z1 - Z0;
  const S = muka(V(X0, 0, Z1), V(1, 0, 0), V(0, 0, 1)), T = muka(V(X1, 0, Z1), V(0, 0, -1), V(1, 0, 0)), N = muka(V(X1, 0, Z0), V(-1, 0, 0), V(0, 0, -1)), W = muka(V(X0, 0, Z0), V(0, 0, 1), V(-1, 0, 0));
  const reg = (name, rows, c, box) => { const id = R.add({ cat: 'fas', opt: '', name, qty: 1, rows, src: ['Layout Plan'], c, box }); B.set({ key: 'fas~', id, t: T2S(38), kind: 9.43, base: 0 }); }; // naik per lapis detik 38–66
  const K = (f, ...a) => kotak(B, f, ...a); let sd = 11; const rnd = () => ((sd = sd * 16807 % 2147483647) / 2147483647);
  // tinggi: lantai 1 +0,30, lantai 2 +4,10, lantai 3 +7,80, dak atap +10,75, parapet +11,40
  const F1 = .3, F2 = 4.1, F3 = 7.8, RF = 10.75, HP = H - .06, RC = .9, BL = 7.6, BR = 8.2, EL = 7.5, ER = 8.0;
  const bolong = (f, mat, s0, s1, y0, y1, d0, d1, hs) => { const xs = [s0, s1]; for (const h of hs) xs.push(h[0], h[1]); xs.sort((a, b) => a - b); for (let i = 0; i < xs.length - 1; i++) { const a = xs[i], b = xs[i + 1]; if (b - a < 1e-3) continue; const m = (a + b) / 2, q = hs.filter(h => m > h[0] && m < h[1]).sort((u, v) => u[2] - v[2]); let y = y0; for (const h of q) { if (h[2] - y > 1e-3) K(f, mat, a, b, y, h[2], d0, d1); y = h[3]; } if (y1 - y > 1e-3) K(f, mat, a, b, y, y1, d0, d1); } };
  // jendela: kusen gelap + kaca + tirai gulung (tinggi acak) di dalam
  const jendela = (f, s0, s1, y0, y1, d, pitch, tirai = 1) => { const n = Math.max(1, Math.round((s1 - s0) / pitch)), k = .05; K(f, 'kacaK', s0 + .02, s1 - .02, y0 + .02, y1 - .02, d - .006, d + .006); K(f, 'frame', s0, s1, y0, y0 + k, d - .06, d + .06); K(f, 'frame', s0, s1, y1 - k, y1, d - .06, d + .06); for (let i = 0; i <= n; i++) { const s = s0 + (s1 - s0) * i / n, w = i === 0 ? [0, k] : i === n ? [-k, 0] : [-k / 2, k / 2]; K(f, 'frame', s + w[0], s + w[1], y0 + k, y1 - k, d - .06, d + .06); if (tirai && i < n && rnd() < .55) { const h = (y1 - y0) * (.18 + rnd() * .5); const kk = B.key; B.set({ key: 'isik~' }); K(f, 'dalamK', s + .05, s + (s1 - s0) / n - .05, y1 - .05 - h, y1 - .05, d - .16, d - .145); B.set({ key: kk }); } } };
  const pita = (f, s0, s1, y0, y1, pitch) => { jendela(f, s0, s1, y0, y1, -.34, pitch); K(f, 'acpW', s0, s1, y0 - .05, y0, -.42, .02); K(f, 'acpW', s0, s1, y1, y1 + .05, -.42, 0); };

  reg('Kantor 3 lantai (fasad konsep)', [['Ukuran', '20 × 30 m, 3 lantai'], ['Tinggi', '11,40 m'], ['Fasad', 'panel ACP, kaca, sirip vertikal (konsep)'], ['Posisi', 'sesuai layout']], [X0 + LX / 2, H + .6, Z1 - 6], [X0, 0, Z0, X1, H, Z1]);
  // ---- muka S & T: volume putih di atas lantai dasar gelap ----
  for (const [f, a, b, pw] of [[S, 0, BL, 1.52], [T, ER, LZ, 1.57]]) {
    panel(B, f, 'acpW', a, b, 3.75, 4.9, pw, 1.15); panel(B, f, 'acpW', a, b, 6.9, 8.6, pw, .85); panel(B, f, 'acpW', a, b, 10.5, HP, pw, .84);
    pita(f, a, b, 4.95, 6.85, 1.24); pita(f, a, b, 8.65, 10.45, 1.24);
    // bingkai + sirip vertikal (penahan matahari)
    const e = b === LZ ? .02 : 0; K(f, 'acpW', a, b, 4.2, 4.34, .0, .46); K(f, 'acpW', a, b, 10.72, 10.86, .0, .46); K(f, 'acpW', a, a + .14, 4.34, 10.72, .0, .46); K(f, 'acpW', b - .14, b, 4.34, 10.72, .0, .46 - e);
    const n = Math.round((b - a) / .95); for (let i = 1; i < n; i++) { const s = a + (b - a) * i / n; K(f, 'kayuK', s - .025, s + .025, 4.34, 10.72, .14, .42); } for (const y of [6.86, 8.56]) K(f, 'frame', a + .14, b - .14, y, y + .05, .2, .25);
    // lantai dasar mundur 0,5 m, panel gelap + jendela
    const nb = Math.round((b - a) / 2.7), hs = []; for (let i = 0; i < nb; i++) { const c = a + (b - a) * (i + .5) / nb; hs.push([c - 1.02, c + 1.02, 1.05, 3.2]); }
    bolong(f, 'acpK', a, b - (f === T ? .2 : 0), 0, 3.72, -.7, -.5, hs); for (const h of hs) jendela(f, h[0], h[1], h[2], h[3], -.58, 1.02); K(f, 'acpW', a, b, 3.68, 3.75, -.72, 0); K(f, 'concrete', a, b, -.05, .06, -.5, .0);
    for (let i = 0; i <= nb; i++) { const s = Math.min(b - .3, a + (b - a) * i / nb + (i ? 0 : .3)); K(f, 'lampuK', s - .05, s + .05, 3.665, 3.68, -.32, -.22); } }
  // bidang L3 di atas lobi + logo
  panel(B, S, 'acpW', BR, LX, 7.56, HP, 1.475, 1.26); panel(B, T, 'acpW', 0, EL, 7.56, HP, 1.5, 1.26);
  logo(B, S.p(14.15, 9.47, 0), S.U, S.N, 5.5, .1, .005); logo(B, T.p(EL / 2, 9.47, 0), T.U, T.N, 5.2, .1, .005);
  K(S, 'biruI', BL, BR, 0, RF - .3, -RC, .5); K(S, 'biruI', BL, BR, RF - .3, H + .01, -.19, .5); K(T, 'acpK', EL, ER, 0, RF - .3, -RC, .5); K(T, 'acpK', EL, ER, RF - .3, H + .01, -.19, .5);
  // plafon kayu di bawah kantilever + downlight, lantai teras +0,30
  B.bx('kayuK', X0 + BR, 7.5, Z1 - RC - .1, X1 - .01, 7.555, Z1 - .01); B.bx('kayuK', X1 - RC - .1, 7.5, Z1 - EL, X1 - .01, 7.555, Z1 - RC - .1); for (let s = 9; s < LX - .4; s += 1.6) B.rod('lampuK', S.p(s, 7.488, -.45), S.p(s, 7.501, -.45), .07, 10, true); for (let s = 1.9; s < EL; s += 1.6) B.rod('lampuK', T.p(s, 7.488, -.45), T.p(s, 7.501, -.45), .07, 10, true);
  B.bx('concrete', X0 + BR, -.05, Z1 - RC - .1, X1, F1, Z1); B.bx('concrete', X1 - RC - .1, -.05, Z1 - EL, X1, F1, Z1 - RC - .1);
  B.rod('acpW', V(X1 - .4, F1, Z1 - .4), V(X1 - .4, 7.5, Z1 - .4), .15, 20);
  // ---- kaca lobi 2 lantai ----
  const tirai = (f, s0, s1, n, pintu) => { const da = s0 + (s1 - s0) * 4 / n, db = s0 + (s1 - s0) * 6 / n; if (pintu) { K(f, 'kacaK', s0, da, F1 + .1, 7.44, -RC - .006, -RC + .006); K(f, 'kacaK', db, s1, F1 + .1, 7.44, -RC - .006, -RC + .006); K(f, 'kacaK', da, db, 2.79, 7.44, -RC - .006, -RC + .006); } else K(f, 'kacaK', s0, s1, F1 + .1, 7.44, -RC - .006, -RC + .006); for (let i = 0; i <= n; i++) { const s = s0 + (s1 - s0) * i / n; K(f, 'frame', s - .03, s + .03, pintu && i === 5 ? 2.72 : F1, 7.5, -RC - .1, -RC + .07); } for (const [y, h] of [[F1, .1], [2.72, .07], [5.1, .07], [7.42, .08]]) if (pintu && y === F1) { K(f, 'frame', s0, da, y, y + h, -RC - .08, -RC + .05); K(f, 'frame', db, s1, y, y + h, -RC - .08, -RC + .05); } else K(f, 'frame', s0, s1, y, y + h, -RC - .08, -RC + .05);
    if (pintu) { const [a, b] = [s0 + (s1 - s0) * 4 / n, s0 + (s1 - s0) * 6 / n], m = (a + b) / 2; K(f, 'frame', a, b, 2.72, 2.86, -RC, -RC + .16); } };
  tirai(S, BR, LX - RC, 9, true); tirai(T, RC, EL, 5, false);
  // ---- kanopi masuk, undakan, ramp ----
  const cm = 14.26; K(S, 'acpK', cm - 3.1, cm + 3.1, 3.02, 3.2, -RC + .05, 2.1); K(S, 'kayuK', cm - 3.02, cm + 3.02, 2.985, 3.02, -RC + .06, 2.02); for (const u of [-2, 0, 2]) K(S, 'lampuK', cm + u - .3, cm + u + .3, 2.972, 2.985, .5, .56);
  for (const u of [-2.85, 2.85]) { B.rod('steelW', S.p(cm + u, 0, 1.75), S.p(cm + u, 2.99, 1.75), .055, 14); B.rod('galv', S.p(cm + u, -.02, 1.75), S.p(cm + u, .02, 1.75), .13, 14, true); }
  tulis(B, 'lampuK', 'KANTOR', S.p(cm, 3.21, 2.0), S.U, Y, S.N, .42, .05, -.02, .07);
  B.set({ key: 'fas~' }); K(S, 'concrete', cm - 3.1, cm + 3.1, -.04, F1, 0, .38); K(S, 'concrete', cm - 3.1, cm + 3.1, -.04, F1 / 2, .38, .7);
  { const a = cm + 3.1, b = 20.9, w0 = .06, w1 = 1.3; const p = (s, y, d) => S.p(s, y, d); B.quad('concrete', p(a, F1, w1), p(b, 0, w1), p(b, 0, w0), p(a, F1, w0)); B.tri('concrete', p(a, -.02, w1), p(b, -.02, w1), p(a, F1, w1)); B.tri('concrete', p(b, -.02, w0), p(a, -.02, w0), p(a, F1, w0)); K(S, 'concrete', a, a + .02, -.02, F1, 0, w1);
    for (const y of [.55, .9]) B.rod('galv', p(a + .05, F1 + y, w1 - .06), p(b - .05, y, w1 - .06), .022, 8, true); for (let i = 0; i <= 3; i++) { const s = a + .05 + (b - a - .1) * i / 3, y = F1 * (1 - (s - a) / (b - a)); B.rod('galv', p(s, y, w1 - .06), p(s, y + .9, w1 - .06), .02, 8); } }
  // pot tanaman panjang di muka S kiri & muka T
  for (const [f, a, b] of [[S, .4, 7.2], [T, .6, 7.2], [T, 8.8, 18.6], [T, 19.6, 29.4]]) { K(f, 'acpK', a, b, -.03, .42, .12, .62); K(f, 'soil', a + .04, b - .04, .42, .44, .16, .58); }

  // ---- muka U & B: plester, jendela kusen gelap ----
  const lub = (o) => (o || []).filter(q => q[0] === 'w').map(q => [q[1], q[1] + q[2], q[3], q[4]]);
  const bk = (PJ.konteks?.bangunan || []).find(b => /^Kantor/.test(b.nama))?.bukaan || {}; const hN = lub(bk.n), hW = lub(bk.w).filter(h => h[1] < LZ - .5);
  for (const [f, L, hs] of [[N, LX, hN], [W, LZ, hW]]) { bolong(f, 'plasterW', 0, L - (f === W ? .0 : .2), 0, HP, -.2, 0, hs); for (const h of hs) { jendela(f, ...h, -.1, .9); K(f, 'acpW', h[0] - .08, h[1] + .08, h[2] - .07, h[2], -.16, .09); K(f, 'acpK', h[0] - .15, h[1] + .15, h[3] + .02, h[3] + .08, 0, .42); } K(f, 'acpK', 0, L, 0, .32, 0, .03); for (const y of [3.7, 7.5]) K(f, 'acpK', 0, L, y, y + .07, 0, .025);
    for (let s = f === W ? 3.32 : 3.34; s < L - 2; s += f === W ? 13.33 : 10) { B.rod('pvc', f.p(s + .02, .3, .09), f.p(s + .02, HP - .2, .09), .05, 8); for (const y of [2, 5, 8, 10.6]) K(f, 'galv', s - .05, s + .09, y, y + .03, 0, .15); } }
  // unit luar AC di muka B
  const ac = (f, s, y) => { K(f, 'pvc', s, s + .82, y, y + .56, .12, .44); B.rod('acpK', f.p(s + .3, y + .28, .435), f.p(s + .3, y + .28, .448), .21, 16, true); K(f, 'acpK', s + .6, s + .76, y + .1, y + .46, .44, .447); for (const u of [.12, .66]) K(f, 'steel', s + u, s + u + .04, y - .05, y, .0, .44); };
  for (const [s, y] of [[2.9, 4.8], [9.4, 4.8], [16.3, 4.8], [6.2, 8.6], [12.8, 8.6], [22.9, 8.6]]) ac(W, s, y);

  // ---- parapet & atap ----
  K(S, 'acpK', 0, LX, HP, H, -.36, .03); K(T, 'acpK', 0.36, LZ - .36, HP, H, -.36, .03); K(N, 'acpK', 0, LX, HP, H, -.36, .03); K(W, 'acpK', .36, LZ - .36, HP, H, -.36, .03);
  for (const f of [S, N]) K(f, 'plasterW', .2, LX - .2, RF, HP, -.32, -.19); for (const f of [T, W]) K(f, 'plasterW', .32, LZ - .32, RF, HP, -.32, -.19);
  reg('Atap kantor: rumah tangga, tandon, unit AC (konsep)', [['Dak atap', '+10,75'], ['Parapet', '+11,40'], ['Unit AC', '6 unit luar VRF (asumsi)'], ['Tandon', '2 × 2.000 liter (asumsi)']], [X0 + 9, H + 1.6, Z0 + 12], [X0 + .4, RF, Z0 + .4, X1 - .4, H + 2, Z1 - .4]);
  for (const [u0, v0, u1, v1] of [[.21, .21, LX - .21, 7.18], [.21, 11.05, LX - .21, LZ - .21], [.21, 7.18, 3.96, 11.05], [6.45, 7.18, LX - .21, 11.05]]) B.bx('concrete', X0 + u0, RF - .25, Z0 + v0, X0 + u1, RF, Z0 + v1); // lubang tangga atap
  { const a = X0 + 2, b = a + 4.6, c = Z0 + 7, d = c + 5.4, y = RF; for (const [u0, v0, u1, v1, h0] of [[a, c, b, c + .1], [a, d - .1, b, d], [a, c + .1, a + .1, d - .1], [b - .1, c + .1, b, c + 4.15], [b - .1, c + 5.05, b, d - .1], [b - .1, c + 4.15, b, c + 5.05, 2.1]]) B.bx('plasterW', u0, y + (h0 || 0), v0, u1, y + 2.5, v1); B.bx('acpK', a - .3, y + 2.5, c - .3, b + .3, y + 2.64, d + .3);  B.bx('frame', b, y + 1.0, c + .8, b + .03, y + 1.9, c + 2.4); B.bx('kacaK', b + .03, y + 1.05, c + .85, b + .036, y + 1.85, c + 2.35); B.bx('lampuK', b, y + 2.24, c + 4.45, b + .08, y + 2.32, c + 4.75);
    for (let i = 0; i < 2; i++) { const x = a + 1.1 + i * 2, z = d + 2.2; for (const u of [-.55, .55]) for (const v of [-.55, .55]) B.bx('steel', x + u - .04, y, z + v - .04, x + u + .04, y + .6, z + v + .04); B.bx('steel', x - .72, y + .6, z - .72, x + .72, y + .68, z + .72); B.rod('galv', V(x, y + .68, z), V(x, y + 2.35, z), .66, 24, true); B.rod('galv', V(x, y + 2.35, z), V(x, y + 2.5, z), .3, 16, true); for (const h of [1.1, 1.6, 2.1]) B.rod('galv', V(x, y + h, z), V(x, y + h + .03, z), .675, 24); }
    for (let i = 0; i < 6; i++) { const x = X1 - 8.6 + (i % 3) * 2.3, z = Z0 + 6 + (i / 3 | 0) * 2.6; B.bx('concrete', x - .1, y, z - .1, x + 1.4, y + .12, z + .9); B.cbx('pvc', x, y + .12, z, x + 1.3, y + 1.75, z + .8, .02); for (const u of [.34, .96]) { B.rod('acpK', V(x + u, y + 1.75, z + .4), V(x + u, y + 1.8, z + .4), .28, 18, true); } B.bx('acpK', x + .08, y + .3, z + .8, x + 1.22, y + 1.6, z + .812); }
    B.bx('galv', X1 - 9.6, y + .3, Z0 + 11.2, X1 - 1.4, y + .62, Z0 + 11.65); B.bx('galv', X1 - 9.6, y + .3, Z0 + 6, X1 - 9.2, y + .62, Z0 + 11.65); B.rod('galv', V(b - .4, y + 2.6, d - .4), V(b - .4, y + 5, d - .4), .02, 8); }

  // ---- isi di balik kaca: lantai, plafon, sekat, lampu, lobi ----
  reg('Isi kantor (konsep)', [['Lantai', '+0,30 / +4,10 / +7,80'], ['Lobi', '2 lantai, meja penerima']], [X1 - 6, 3, Z1 - 5], [X0 + .3, 0, Z0 + .3, X1 - .4, RF - .3, Z1 - .8]);
  B.set({ key: 'isik~' }); const xb = X0 + BR, zb = Z1 - EL - .25, xi = X0 + .25, zi = Z0 + .25, xe = X1 - .72, zs = Z1 - .72;
  B.bx('pvc', xi, 0, zi, X1 - RC - .1, F1 - .005, Z1 - RC - .1);
  for (const [y0, y1, m] of [[F2 - .3, F2, 'pvc'], [F2 - .42, F2 - .38, 'dalamK'], [F3 - .55, F3 - .51, 'dalamK']]) { B.bx(m, xi, y0, zi, X0 + BL, y1, y0 < F2 - .05 && m === 'pvc' ? zs + .3 : zs); B.bx(m, X0 + BL, y0, zi, xe, y1, zb); }
  B.bx('pvc', xi, F3 - .22, zi, X1 - .44, F3, Z1 - .44); B.bx('dalamK', xi, RF - .35, zi, X1 - .44, RF - .3, Z1 - .44);
  for (const [f, y] of [[F1, F2 - .42], [F2, F3 - .55], [F3, RF - .35]]) { B.bx('dalamK', X1 - 5.4, f, zi, X1 - 5.3, y, zb); B.bx('dalamK', xi, f, Z1 - 6.6, X0 + BL, y, Z1 - 6.5); for (let z = zi + 1.5; z < zb - 1; z += 2.4) B.bx('lampuK', X1 - 3.6, y - .015, z, X1 - 2.4, y - .001, z + .22); for (let x = xi + 1; x < X0 + BL - 1; x += 2.2) B.bx('lampuK', x, y - .015, Z1 - 3.6, x + .22, y - .001, Z1 - 2.4); }
  { const y = F3 - .22, x1 = X1 - RC - .1, z1 = Z1 - RC - .1; B.bx('dalamK', xb, y - .1, zb, x1, y - .05, z1); B.bx('dalamK', xb, F1, zb, xb + .05, y - .1, z1); B.bx('kayuK', xb + 1.7, F1, zb, x1, y - .1, zb + .08); B.bx('dalamK', xb, F1, zb, xb + 1.7, y - .1, zb + .05);
    const lx = xb + 6.3; B.bx('acpW', lx - 2.1, 3.3, zb + .08, lx + 2.1, 5.9, zb + .13); logo(B, V(lx, 4.6, zb + .13), V(1, 0, 0), V(0, 0, 1), 3.5, .06, 0);
    B.cbx('acpW', lx - 2.1, F1, zb + 1.7, lx + 2.1, F1 + 1.05, zb + 2.35, .03); B.bx('kayuK', lx - 2.2, F1 + 1.05, zb + 1.62, lx + 2.2, F1 + 1.11, zb + 2.42); B.bx('lampuK', lx - 2.0, F1 + .06, zb + 2.352, lx + 2.0, F1 + .1, zb + 2.36);
    for (let i = 0; i < 20; i++) B.bx('concrete', xb + .15, F1 + i * .19 + .13, z1 - 1.1 - i * .255 - .29, xb + 1.5, F1 + (i + 1) * .19, z1 - 1.1 - i * .255); for (const x of [xb + .13, xb + 1.5]) B.plate('acpK', V(x, F1 - .05, z1 - 1.0), V(x, F2 - .1, z1 - 6.1), .03, .3, Y); B.plate('galv', V(xb + 1.5, F1 + 1.0, z1 - 1.1), V(xb + 1.5, F2 + .9, z1 - 6.0), .05, .05, Y);
    for (const [u, w, h] of [[3.4, 3.2, 2.2], [4.6, 2.2, 2.9], [5.7, 3.6, 1.8], [7.0, 2.6, 2.5], [8.4, 3.4, 2.1]]) { B.rod('acpK', V(xb + u, y - .1 - h, z1 - w), V(xb + u, y - .1, z1 - w), .008, 4); B.rod('lampuK', V(xb + u, y - .4 - h, z1 - w), V(xb + u, y - .1 - h, z1 - w), .15, 16, true); }
    for (let x = xb + 2.6; x < x1 - .5; x += 1.7) for (const z of [zb + 1, z1 - 1.2]) B.bx('lampuK', x, y - .115, z, x + .7, y - .1, z + .12);
    for (const [x, z, w, d] of [[x1 - 3.2, z1 - 1.5, 2.2, .85], [x1 - 1.0, z1 - 3.6, .85, 1.9]]) { B.cbx('acpK', x, F1 + .1, z, x + w, F1 + .45, z + d, .05); B.cbx('acpK', x, F1 + .45, z + (w > d ? d - .2 : 0), w > d ? x + w : x + .2, F1 + .85, z + d, .05); } B.cbx('kayuK', x1 - 2.6, F1 + .3, z1 - 3.1, x1 - 1.6, F1 + .36, z1 - 2.1, .05); B.bx('acpK', x1 - 2.2, F1, z1 - 2.7, x1 - 2.0, F1 + .3, z1 - 2.5);
    for (const [x, z] of [[x1 - .8, z1 - .8], [xb + 2.5, z1 - .8]]) B.rod('acpW', V(x, F1, z), V(x, F1 + .55, z), .26, 16, true); } B.set({ key: 'fas~' });
}
// posisi pot & tanaman kantor untuk fasadVeg: [tipe,x,z,s,y]
export function tanamKantor() { const o = [], { x0: X0, x1: X1, z1: Z1 } = KT, F1 = .3; let k = 0; const t = ['shrub_a', 'fern', 'broadleaf', 'shrub_b'];
  for (let s = .75; s < 7; s += .55) { o.push([t[k++ % 4], X0 + s, Z1 + .37, .52 + (k % 3) * .06, .42]); } for (const [a, b] of [[.9, 7], [9.1, 18.4], [19.9, 29.2]]) for (let s = a; s < b; s += .58) o.push([t[k++ % 4], X1 + .37, Z1 - s, .5 + (k % 3) * .07, .42]);
  o.push(['broadleaf', X1 - 1.8, Z1 - 1.8, 1.0, F1 + .5], ['broadleaf', X0 + 10.7, Z1 - 1.8, 1.0, F1 + .5]); return o; }
