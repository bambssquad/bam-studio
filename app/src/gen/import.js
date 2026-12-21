// Model 3D impor (assets/imp/model.json + model.bin dari tools/model_import.py) → bagian Builder ber-kategori dengan waktu bangun.
import * as PK from '../pack.js';
import { Builder, V } from '../builder.js';
import { PJ, fmt } from '../project.js';
const ORDZ = new Set(['kolom', 'kuda', 'gording', 'atap', 'lantai', 'clad', 'talang', 'kanopi']);
export const HAS_IMP = () => !!PJ.model && PK.has('imp/model.json');
export function importParts(R) {
  const J = PK.json('imp/model.json'), A = new Float32Array(PK.buffer('imp/model.bin')); const B = new Builder();
  const byCat = {}; for (const p of J.parts) (byCat[p.cat] ||= []).push(p);
  for (const [c, L] of Object.entries(byCat)) {
    L.sort((a, b) => ORDZ.has(c) ? (a.box[2] + a.box[5]) - (b.box[2] + b.box[5]) : (a.box[1] - b.box[1]) || (a.box[2] - b.box[2]));
    L.forEach((p, i) => { const [x0, y0, z0, x1, y1, z1] = p.box;
      const id = R.add({ cat: c, opt: '', name: p.n || `${c} ${i + 1}`, qty: 1, rows: [['Ukuran', `${fmt(x1 - x0)} × ${fmt(y1 - y0)} × ${fmt(z1 - z0)} m`], ['Sumber', 'model 3D impor']], src: [PJ.model.file || 'model 3D'], c: [(x0 + x1) / 2, y1 + .3, (z0 + z1) / 2], box: [x0, y0, z0, x1, y1, z1] });
      B.set({ key: c + '~', id, t: c === 'lain' ? .9 : .01 + .98 * (L.length > 1 ? i / (L.length - 1) : 0), kind: c === 'lain' ? 0 : ['kolom', 'kuda'].includes(c) ? 1 : ['dinding', 'pondasi', 'lantai', 'sloof'].includes(c) ? 0 : 2, base: y0, F: null });
      for (let k = p.o; k < p.o + p.c; k++) { const j = k * 9; const a = V(A[j], A[j + 1], A[j + 2]), b = V(A[j + 3], A[j + 4], A[j + 5]), d = V(A[j + 6], A[j + 7], A[j + 8]); if (V().subVectors(b, a).cross(V().subVectors(d, a)).lengthSq() < 1e-12) continue; B.tri(p.mat, a, b, d); } }); }
  return B.done();
}
