// Dak mezzanine di gudang B7 (usulan Bam): 12 × 24 m, lantai +4,00, multiplek 18 mm di atas hollow 50×100 @60 cm,
// balok induk WF 200×100, anak balok WF 150 @2 m, kolom WF 200×200 grid 6 m, tangga baja di sisi barat belakang.
import { Builder, V } from '../builder.js';
import { PJ, fmt, pm } from '../project.js';
const D0 = (PJ.dak || [])[0] || null;
const grid = (a, b, g) => { const n = Math.max(1, Math.round((b - a) / g)); return Array.from({ length: n + 1 }, (_, i) => a + .1 + (b - a - .2) * i / n); };
export const DAK = D0 ? { x0: D0.x0, x1: D0.x1, z0: D0.z0, z1: D0.z1, y: D0.y ?? 4, cx: grid(D0.x0, D0.x1, D0.grid ?? 6), cz: grid(D0.z0, D0.z1, D0.grid ?? 6), st: { z0: D0.z1 - 2.8, z1: D0.z1 - 1.7, x1: D0.x0 } } : null;
export const HASDAK = !!D0;
export const DAKCAT = { n: D0?.nama || 'Dak mezzanine', c: '#7ee0b6', lift: 4.5 };
export const DAKBOX = (() => { if (!DAK) return []; const o = [], b = (x0, x1, z0, z1, y0, y1) => ({ x0, x1, z0, z1, y0, y1 }); for (const x of DAK.cx) for (const z of DAK.cz) o.push(b(x - .12, x + .12, z - .12, z + .12, 0, 4)); const s = DAK.st; o.push(b(s.x1 - 5.8, s.x1, s.z0 - .05, s.z1 + .05, 0, 4.1)); return o; })();
export function buildDak(R) {
  const B = new Builder(); if (!DAK) return B.done(); const Y = V(0, 1, 0), X = V(1, 0, 0), Z = V(0, 0, 1); const { x0, x1, z0, z1, y, cx, cz } = DAK;
  const W = x1 - x0, Lz = z1 - z0; const id = R.add({ cat: 'dak', opt: '', name: DAKCAT.n, qty: 1, rows: [['Ukuran', `${fmt(W, 0)} × ${fmt(Lz, 0)} m`], ['Elevasi lantai', pm(y) + ' m'], ['Lantai', D0.lantai || 'multiplek 18 mm di atas hollow 50×100 @60 cm'], ['Balok', D0.balok || 'WF 200×100, anak balok WF 150 @2 m'], ['Kolom', D0.kolom || `WF 200×200, grid ${fmt(D0.grid ?? 6, 0)} m`], ['Tangga', 'baja, lebar 1,1 m']], src: [D0.sumber || 'Gambar kerja'], c: [(x0 + x1) / 2, y + 1.4, (z0 + z1) / 2], box: [x0, 0, z0, x1, y + 1.1, z1] });
  const at = (t, kind = 1, base = 0) => B.set({ key: 'dak~', id, t, kind, base, F: null });
  const yP = y - .018, yJ = yP - .1, yB = yJ, yBc = yB - .1;
  at(.88, 0, 0); for (const x of cx) for (const z of cz) { B.cbx('concrete', x - .25, -.02, z - .25, x + .25, .1, z + .25, .02); B.bx('steelOld', x - .15, .1, z - .15, x + .15, .12, z + .15); }
  at(.885, 1, 1); for (const x of cx) for (const z of cz) B.ibeam('steel', V(x, .12, z), V(x, yB - .2, z), .2, .2, .008, .012, X);
  at(.895, 1, 4); for (const x of cx) B.ibeam('steel', V(x, yBc, z0 - .05), V(x, yBc, z1 + .05), .2, .1, .0055, .008, Y); for (const z of cz) B.ibeam('steel', V(x0 - .05, yBc, z), V(x1 + .05, yBc, z), .2, .1, .0055, .008, Y);
  for (let z = z0 + 2; z < z1 - .4; z += 2) if (!cz.some(c => Math.abs(c - z) < .5)) B.ibeam('steel', V(x0, yB - .075, z), V(x1, yB - .075, z), .15, .075, .005, .007, Y);
  B.cbeam('steel', V(x0 - .02, yB - .1, z0), V(x0 - .02, yB - .1, z1), .2, .075, .02, .003, Y, -1); B.cbeam('steel', V(x0, yB - .1, z0 - .02), V(x1, yB - .1, z0 - .02), .2, .075, .02, .003, Y, -1);
  at(.905, 1, 4); for (let x = x0 + .3; x < x1; x += .6) B.bx('galv', x - .025, yJ, z0, x + .025, yP, z1);
  at(.915, 2, y); for (let x = x0; x < x1 - .01; x += 1.22) for (let z = z0; z < z1 - .01; z += 2.44) { const xa = Math.min(x1, x + 1.22), za = Math.min(z1, z + 2.44); B.bx('plywood', x + .002, yP, z + .002, xa - .002, y, za - .002); }
  // railing sisi barat & depan, bukaan tangga
  at(.925, 2, y); const s = DAK.st; const post = (x, z) => B.bx('steel', x - .02, y, z - .02, x + .02, y + 1.0, z + .02);
  const rail = (a, b) => { for (const h of [.5, .98]) B.plate('steel', V(a.x, y + h, a.z), V(b.x, y + h, b.z), .04, .04, Y); B.bx('steel', Math.min(a.x, b.x) - .01, y, Math.min(a.z, b.z) - .01, Math.max(a.x, b.x) + .01, y + .1, Math.max(a.z, b.z) + .01); const L = a.distanceTo(b), n = Math.max(1, Math.round(L / 1.5)); for (let i = 0; i <= n; i++) { const p = V().lerpVectors(a, b, i / n); post(p.x, p.z); } };
  rail(V(x0 + .03, 0, z0 + .03), V(x1 - .03, 0, z0 + .03)); rail(V(x0 + .03, 0, z0 + .03), V(x0 + .03, 0, s.z0)); rail(V(x0 + .03, 0, s.z1), V(x0 + .03, 0, z1 - .03));
  // tangga
  at(.92, 1, 1); const nR = Math.max(8, Math.round(y / .18)), rH = y / nR, tD = .27, run = (nR - 1) * tD, xb = s.x1 - run;
  for (const z of [s.z0, s.z1]) B.cbeam('steel', V(xb - .15, 0, z), V(s.x1, y - .05, z), .2, .075, .02, .004, V(-y / run, 1, 0).normalize(), z === s.z0 ? 1 : -1);
  for (let i = 0; i < nR - 1; i++) { const xa = xb + i * tD, ya = (i + 1) * rH; B.bx('steelOld', xa, ya - .03, s.z0 + .02, xa + tD + .02, ya, s.z1 - .02); }
  for (const z of [s.z0 - .03, s.z1 + .03]) { for (let i = 0; i <= 4; i++) { const xa = xb + run * i / 4, ya = y * i / 4; B.bx('steel', xa - .02, ya, z - .02, xa + .02, ya + 1.0, z + .02); } B.plate('steel', V(xb, 1.0, z), V(s.x1, y + 1.0, z), .04, .04, Z); }
  return B.done();
}
