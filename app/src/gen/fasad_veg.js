// Vegetasi kompleks: [tipe, x, z, skala, y]. Hanya di zona rumput (dicek jarak ke tepi, bangunan, pagar, saluran) + deret pohon di luar pagar & seberang jalan raya.
import { PJ } from '../project.js';
import { KU, KOM } from '../kunit.js';
import * as PK from '../pack.js';
import { tanamKantor } from './fasad_kantor.js';
const segD = (x, z, a, b) => { const dx = b[0] - a[0], dz = b[1] - a[1], l = dx * dx + dz * dz || 1e-9, t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (z - a[1]) * dz) / l)); return Math.hypot(x - a[0] - t * dx, z - a[1] - t * dz); };
const didalam = (x, z, P) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > z) !== (P[j][1] > z) && x < (P[j][0] - P[i][0]) * (z - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
const kemas = (L) => L.map(q => { const xs = q.o.map(p => p[0]), zs = q.o.map(p => p[1]); return { R: [q.o, ...(q.h || [])], b: [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)] }; });
const isi = (q, x, z) => x > q.b[0] && x < q.b[2] && z > q.b[1] && z < q.b[3] && didalam(x, z, q.R[0]) && !q.R.slice(1).some(r => didalam(x, z, r));
const tepi = (q, x, z) => { let d = 1e9; for (const r of q.R) for (let i = 0; i < r.length; i++) d = Math.min(d, segD(x, z, r[i], r[(i + 1) % r.length])); return d; };
export function fasadVeg() { if (!KOM) return []; const S = PJ.site, out = []; let sd = 77; const rnd = () => ((sd = sd * 16807 % 2147483647) / 2147483647); const pick = (a) => a[rnd() * a.length | 0];
  const zn = (re) => kemas((S.zona || []).filter(z => re.test(z.n || '')).flatMap(z => z.p)); const rumput = zn(/^Rumput/), keras = zn(/^(Paving|Rigid|Aspal|Grass block \()/), keras2 = kemas([...(S.saluran || []).flatMap(s => s.lip), ...(S.massa || []).filter(m => /^(Pagar|Kanstin|Jembatan|Hidran)/.test(m.n)).flatMap(m => m.p)]);
  const rect = [...KU, ...(PJ.konteks?.bangunan || [])]; const dR = (x, z) => { let d = 1e9; for (const r of rect) d = Math.min(d, Math.hypot(Math.max(r.x0 - x, 0, x - r.x1), Math.max(r.z0 - z, 0, z - r.z1))); return d; };
  // jarak bebas di zona rumput; −1 bila bukan rumput
  const bebas = (x, z) => { if (!rumput.some(q => isi(q, x, z))) return -1; for (const q of [...keras, ...keras2]) if (isi(q, x, z)) return -1; let d = 9; for (const q of keras) if (x > q.b[0] - 3 && x < q.b[2] + 3 && z > q.b[1] - 3 && z < q.b[3] + 3) d = Math.min(d, tepi(q, x, z)); for (const q of keras2) if (x > q.b[0] - 3 && x < q.b[2] + 3 && z > q.b[1] - 3 && z < q.b[3] + 3) d = Math.min(d, tepi(q, x, z)); return Math.min(d, dR(x, z)); };
  const jeda = (x) => (x > 2 && x < 12.5) || (x > -77 && x < -66.5) || (x > -100 && x < -89.5);
  const pju = KOM.pju || [], T = [], jauhT = (x, z, r) => T.every(t => Math.hypot(t[0] - x, t[1] - z) > r) && pju.every(p => Math.hypot(p[0] - x, p[1] - z) > 2.4);
  const pohon = (t, x, z, s, y) => { T.push([x, z]); out.push([t, x, z, s, y]); }; const POH = ['tree_a', 'tree_a', 'tree_b', 'tree_a', 'tree_b', 'tree_a', 'tree_b', 'tree_b', 'tree_a'];
  // meja payung, slot rel gerbang, papan logo A1 & loket: area kosong
  const kosong = (x, z, r) => [[138.35, 59, 1.6], [138.35, 65.2, 1.6], [137.2, 72, 1.6], [135.6, 58.6, 1], [135.4, 63.8, 1]].some(k => Math.abs(x - k[0]) < k[2] + r && Math.abs(z - k[1]) < k[2] + r) || (x > 141.6 - r && x < 142.7 + r && z < 26.2 + r && z > 14);
  // ---- pohon di dalam tapak ----
  for (const z of [31.9, 35.7, 43]) if (jauhT(145.2, z, 3)) /* z 17–27 kosong: papan nama di pagar */ pohon(z % 3 < 1 ? 'tree_b' : 'tree_a', 145.15 + rnd() * .2, z, .62 + rnd() * .14, -.05);
  for (let z = 23.1; z < 60; z += 7.3) { const x = z < 27 ? 140.6 : 141.4 + rnd() * .6; if (bebas(x, z) > .7 && !kosong(x, z, .3)) pohon(z % 19 < 6 ? 'tree_b' : 'tree_a', x, z, .5 + rnd() * .12, -.05); }
  for (const [t, x, z, s] of [['tree_a', 135.9, 70.6, .62], ['tree_a', 138.4, 62.1, .55], ['tree_a', 134.95, 79.8, .42], ['tree_b', 145.2, -10.2, .5], ['tree_flower', 116.7, -8.4, .4], ['tree_flower', 133.5, -8.5, .36]]) if (s) pohon(t, x, z, s, -.05);
  for (let z = 22; z < 81; z += 5.4) if (Math.abs(z - 34) > 6.5) pohon('palm', 105.2, z, .56 + rnd() * .1, -.05); for (let z = -4; z > -58; z -= 5.8) pohon('palm', 105.2, z, .56 + rnd() * .1, -.05); // sela gudang – tembok pembatas
  for (let z = -24; z > -55; z -= 7.5) pohon('palm', 107.3, z, .5 + rnd() * .1, -.05); for (let x = 110; x < 141; x += 6.5) if (bebas(x, -57.4) > .5) pohon('tree_b', x, -57.4, .42, -.05);
  for (let k = 0; k < 5200; k++) { const x = -201 + rnd() * 303, z = -103 + rnd() * 187; if (jeda(x)) continue; if (dR(x, z) < 1.5) continue; const c = bebas(x, z); if (c < 1 || !jauhT(x, z, 5.6)) continue; pohon(pick(POH), x, z, Math.min(.85, .42 + c * .09 + rnd() * .1), -.05); }
  // ---- semak: pagar hidup rapat dekat kamera, renggang di strip belakang ----
  const SM = ['shrub_a', 'shrub_b', 'shrub_a', 'broadleaf', 'fern']; const semak = (x, z, s, t) => { if (!kosong(x, z, .1)) out.push([t || pick(SM), x, z, s, -.05]); };
  for (let z = 16.8; z < 81.5; z += .82) { semak(104.62 + rnd() * .15, z, .62 + rnd() * .2, z % 9 < 6 ? 'shrub_a' : 'broadleaf'); if ((z * 10 | 0) % 3) semak(105.75, z + .4, .42 + rnd() * .16, 'fern'); } for (let z = -.9; z > -58.8; z -= .86) semak(104.62 + rnd() * .15, z, .62 + rnd() * .2, -z % 9 < 6 ? 'shrub_b' : 'broadleaf');
  for (let z = -5.2; z > -55; z -= .95) semak(106.85 + rnd() * .5, z, .55 + rnd() * .2); for (let x = 114.6; x < 134.7; x += .55) semak(x, -4.76, .4 + rnd() * .06, 'shrub_a');
  for (let z = 27; z < 56; z += .9) semak(139.55, z, .45 + rnd() * .1, z % 7 < 4 ? 'shrub_b' : 'shrub_a'); for (let z = 16.9; z < 27; z += .9) semak(139.55, z, .45 + rnd() * .1, 'shrub_a'); for (let z = 18.2; z < 44; z += .95) semak(145.72, z, .55 + rnd() * .18, z % 8 < 4 ? 'shrub_a' : 'broadleaf'); for (let z = -11.5; z < -7.8; z += .7) semak(145.8, z, .6 + rnd() * .1);
  for (let z = 57.2; z < 69; z += .95) if (bebas(137.35, z) > .2) semak(137.3, z, .4 + rnd() * .1, 'shrub_a'); for (let x = 116; x < 134; x += .6) for (const z of [-13.3, -8.0, -8.7]) if (bebas(x, z) > .12) semak(x, z, .4 + rnd() * .12);
  let nS = out.length; for (let k = 0; k < 2600 && out.length < nS + 150; k++) { const x = -201 + rnd() * 303, z = -103 + rnd() * 187, c = jeda(x) ? -1 : bebas(x, z); if (c < .3 || c > 1.4) continue; semak(x, z, .5 + rnd() * .3); }
  // ---- di luar pagar: deret pohon peneduh & seberang jalan raya ----
  let C = null; try { C = PK.json('ctx/context.json'); } catch { } const rumah = (C?.buildings || []).filter(b => b.p[0][0] > -240 && b.p[0][0] < 215 && Math.abs(b.p[0][1]) < 145).map(b => { const xs = b.p.map(p => p[0]), zs = b.p.map(p => p[1]); return [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)]; }); const jln = (C?.roads || []).map(r => [r.w, r.l]);
  const luar = (x, z, r) => !rumah.some(b => x > b[0] - r && x < b[2] + r && z > b[1] - r && z < b[3] + r) && !jln.some(([w, l]) => l.some((p, i) => i && segD(x, z, l[i - 1], p) < w / 2 + r * .6)) && jauhT(x, z, 3.4);
  for (let z = -100; z < 122; z += 6.2) { const x = 160.2 + rnd() * 1.4; if (luar(x, z, 2.2)) pohon(pick(POH), x, z + rnd(), .74 + rnd() * .24, -.13); } for (let z = -98; z < 122; z += 9) { const x = 166.5 + rnd() * 7; if (luar(x, z, 3)) pohon(pick(POH), x, z + rnd() * 3, .8 + rnd() * .3, -.13); }
  for (let z = -100; z < 122; z += 1.5) { const x = 158.6 + rnd() * .7; if (luar(x, z, .9)) out.push([pick(SM), x, z, .7 + rnd() * .35, -.13]); }
  const pg = [[146, -57.98], [106, -61.6], [-117, -81.2], [-119.8, -97.3], [-194.2, -103.4], [-202.8, 84.6], [106, 84.7], [146, 84.7]]; for (let i = 1; i < pg.length; i++) { const [a, b] = [pg[i - 1], pg[i]], l = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = -(b[1] - a[1]) / l, nz = (b[0] - a[0]) / l, sg = -1; for (let d = 3; d < l; d += 7.6) { const f = d / l, o = 3.4 + rnd() * 2.6, x = a[0] + (b[0] - a[0]) * f - nx * sg * o * -1, z = a[1] + (b[1] - a[1]) * f - nz * sg * o * -1; if (x < 145.5 && luar(x, z, 3)) pohon(pick(POH), x, z, .66 + rnd() * .3, -.13); } }
  out.push(...tanamKantor());
  // ---- rumput tinggi (hanya tampak < 55 m) ----
  const rr = [[139.2, 146.2, 16.5, 44.5, 420], [136.9, 143.3, 44.5, 74, 260], [104.3, 106.1, 16.3, 81.8, 190], [104.3, 106.1, -59, -.4, 170], [106.4, 108.2, -58, -4.6, 160], [142.4, 146.2, -12, -7.4, 40], [115, 131, -13.5, -7.6, 60], [-196, -191, -95, 0, 90], [108, 142, -58.4, -55.6, 120]]; for (const [x0, x1, z0, z1, n] of rr) for (let i = 0; i < n; i++) { const x = x0 + rnd() * (x1 - x0), z = z0 + rnd() * (z1 - z0); if (bebas(x, z) > .12 && !kosong(x, z, 0)) out.push(['grass_tuft', x, z, .55 + rnd() * .55, -.05]); }
  for (let i = 0; i < 620; i++) { const x = 157 + rnd() * rnd() * 16, z = -90 + rnd() * 200; if (luar(x, z, .4)) out.push(['grass_tuft', x, z, .7 + rnd() * .8, -.13]); }
  // tajuk tidak boleh menembus gudang/bangunan: kecilkan, atau ganti semak bila terlalu dekat
  return out.map(v => { if (!/^tree/.test(v[0])) return v; const q = dR(v[1], v[2]), m = q / 5.2; return v[3] <= m ? v : m >= .4 ? [v[0], v[1], v[2], m, v[4]] : ['shrub_b', v[1], v[2], .7, v[4]]; }); }
