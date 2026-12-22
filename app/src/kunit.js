// Data 24 unit gudang (kompleks). Tanpa dependensi selain project.js supaya bisa dipakai semua modul.
// unit: {k:'A1', f:'fungsi', zona:'IN|QC|RM|RP|PK|OUT|FG|RMA|GD', x0,x1,z0,z1, d: arah masuk (+1: pintu di z0, dalam ke +z; -1: pintu di z1, dalam ke -z), g:'A1–A4'}
import { PJ, P } from './project.js';
export const KOM = PJ.kompleks || null;
export const KU = KOM ? KOM.unit : [];
export const KG = KOM ? KOM.grup : [];
export const FK = KOM ? KU.find(u => u.k === KOM.fokus) : null; // unit fokus (dibangun gen/portal.js + con.js)
export const unitAt = (x, z, e = 0) => KU.find(u => x > u.x0 + e && x < u.x1 - e && z > u.z0 + e && z < u.z1 - e) || null;
export const uz = (u, s) => u.d > 0 ? u.z0 + s : u.z1 - s; // s = jarak dari muka pintu ke dalam (0..L)
export const uL = (u) => u.z1 - u.z0; export const ucx = (u) => (u.x0 + u.x1) / 2;
export const uTop = (u, x) => P.rTopRidge - P.slope * Math.abs(x - ucx(u)); // sisi atas kuda-kuda; lembar atap ≈ +0,17
export const EL = { eave: P.colTop, bata: P.brick, door: 6.0, doorW: 5.0, kanopi: 6.3, bubungan: PJ.gudang.bubungan ?? P.ridge };
