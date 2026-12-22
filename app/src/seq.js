// Timeline animasi pembangunan 90 dtk: bongkar eksisting 0–13 dtk (stage RMIN..0), bangun 13–90 dtk (stage 0..1).
import { RMIN, RENOV } from './kit.js';
import { LEGACY, PJ, P, F, fmt, pm } from './project.js';
export const TOTAL = 90, TB = 13, TBUILD = TOTAL - TB;
export const T2S = (t) => (t - TB) / TBUILD; // detik → stage bangun
export const S2T = (s) => TB + s * TBUILD;
export const clockToStage = (t) => t >= TOTAL ? 2 : t < TB ? RMIN + (t / TB) * (-.0004 - RMIN) : T2S(t);
export const stageToClock = (s) => s > 1.5 ? TOTAL : s < 0 ? Math.max(0, (s - RMIN) / (-.0004 - RMIN) * TB) : S2T(s);
// jendela waktu per kategori [mulai, akhir, kind baru|null, durasi animasi per elemen (dtk)]
// 'rev' = urutan dibalik (kolom dipasang dari belakang ke depan). kind: 0 tumbuh, 1 jatuh, 2 geser, 6 muncul saat dipasang crane, 7 naik per lapis, 8 dicor menyapu sumbu z
export const WIN = {
  strauss: [13.2, 18.2, null, .8], tulangan: [14.6, 19.6, null, .7], pondasi: [15.0, 20.0, null, .8], pedestal: [16.2, 21.2, null, .9], sloof: [21.0, 23.4, null, .8],
  kolom: [26.0, 36.6, 6, .1, 'rev'], kuda: [39.4, 50.4, 6, .1], leger: [45.4, 51.2, 2, .7],
  gording: [51.2, 55.6, 2, .55], tali: [55.0, 56.6, 2, .5], trek: [55.6, 57.2, 2, .5],
  talang: [57.2, 57.6, 2, .6], atap: [57.8, 63.6, 2, .45], girt: [64.0, 65.4, 2, .7], clad: [64.8, 67.6, 2, .8],
  dinding: [68.2, 69.4, 7, 4.6], lantai: [74.2, 77.2, 8, 3.2], pintu: [78.2, 79.6, 2, .8], kanopi: [79.2, 80.8, 2, .8],
  dak: [81.4, 87.4, null, .8], leaf: [88.0, 88.6, 0, 1.2],
};
const PH_KIG = [
  ...RENOV.map(([s, n, d]) => [stageToClock(s), n, d, null]),
  [13, 'Strauss & pondasi plat', 'Bor strauss Ø30 sampai −5,40, tulangan, cor pondasi 2 × 2 m', 'strauss'],
  [16.2, 'Cor pedestal', 'Pedestal 0,45 × 0,30 m, −1,00 sampai +1,00', 'pedestal'],
  [21, 'Sloof', 'Sloof 25 × 40 cm, level atas ±0,00', 'sloof'],
  [23.6, 'Kolom WF 300', 'Diangkat dua mobile crane, didudukkan di pedestal, dibaut', 'kolom'],
  [37.2, 'Kuda-kuda WF 250', 'Dirakit di tanah, diangkat dua crane bersamaan, bentang 21 m', 'kuda'],
  [51.2, 'Gording, trekstang, tali angin', 'Gording CNP 125 jarak 1,2 m, dipasang dari tepi ke bubungan', 'gording'],
  [57.2, 'Talang & penutup atap', 'Lembaran dipasang dari depan ke belakang', 'atap'],
  [64, 'Rangka cladding & cladding', '+6,00 sampai bidang atap', 'clad'],
  [68.2, 'Dinding', 'Naik per lapis sampai 6 m', 'dinding'],
  [74, 'Cor lantai', 'Lantai gudang 21 × 30 m, dicor dari belakang ke depan', 'lantai'],
  [78.2, 'Pintu & sosoran', 'Pintu geser 6 × 5 m, kanopi sosoran +9,45', 'pintu'],
  [81.2, 'Dak mezzanine B7', '12 × 24 m di +4,00, kolom dan balok baja, lantai multiplek', 'dak'],
  [87.6, 'Finishing', 'Alat berat keluar, lansekap', null],
  [TOTAL, 'Selesai', 'Gudang baru 21 × 30 m dan sosoran 21 × 5 m', null],
];
const g = PJ.gudang, PR = g.profil || {}, PD = g.pondasi || {}, ST = PD.strauss, PL = PD.plat || [2, 2, .4], PE = PD.pedestal || [.45, .3], SL = PD.sloof || [.25, .4];
const cm = (v) => Math.round(v * 100), DR = (g.pintu || [])[0];
const PH_GEN = [
  ...RENOV.map(([s, n, d]) => [stageToClock(s), n, d, null]),
  [13, ST ? 'Strauss & pondasi plat' : 'Galian & pondasi plat', ST ? `Bor strauss Ø${cm(ST.d ?? .3)} sampai ${pm(ST.bawah)}, tulangan, cor pondasi ${fmt(PL[0], 1)} × ${fmt(PL[1], 1)} m` : `Galian ${pm(P.found - PL[2])}, tulangan, cor pondasi ${fmt(PL[0], 1)} × ${fmt(PL[1], 1)} m`, ST ? 'strauss' : 'pondasi'],
  [16.2, 'Cor pedestal', `Pedestal ${fmt(PE[0])} × ${fmt(PE[1])} m, ${pm(P.found)} sampai ${pm(P.ped)}`, 'pedestal'],
  [21, 'Sloof', `Sloof ${cm(SL[0])} × ${cm(SL[1])} cm, level atas ±0,00`, 'sloof'],
  [23.6, `Kolom ${PR.kolom || 'WF'}`, 'Diangkat dua mobile crane, didudukkan di pedestal, dibaut', 'kolom'],
  [37.2, `Kuda-kuda ${PR.kuda || 'WF'}`, `Dirakit di tanah, diangkat dua crane bersamaan, bentang ${fmt(F.w, 0)} m`, 'kuda'],
  [51.2, 'Gording, trekstang, tali angin', `Gording ${PR.gording || 'CNP'} jarak ${fmt(PR.gordingJarak ?? 1.2, 1)} m, dipasang dari tepi ke bubungan`, 'gording'],
  [57.2, 'Talang & penutup atap', 'Lembaran dipasang dari depan ke belakang', 'atap'],
  [64, 'Rangka cladding & cladding', `${pm(P.brick)} sampai bidang atap`, 'clad'],
  [68.2, 'Dinding', `Naik per lapis sampai ${fmt(P.brick, 0)} m`, 'dinding'],
  [74, 'Cor lantai', `Lantai gudang ${fmt(F.w, 0)} × ${fmt(F.l, 0)} m, dicor dari belakang ke depan`, 'lantai'],
  [78.2, g.sosoran ? 'Pintu & sosoran' : 'Pintu', DR ? `Pintu geser ${fmt(DR.x1 - DR.x0, 0)} × ${fmt(DR.h, 0)} m${g.sosoran ? `, kanopi sosoran ${pm(P.canopy.y)}` : ''}` : 'Kusen dan daun pintu', 'pintu'],
  ...((PJ.dak || []).length ? [[81.2, PJ.dak[0].nama || 'Dak mezzanine', `${fmt(PJ.dak[0].x1 - PJ.dak[0].x0, 0)} × ${fmt(PJ.dak[0].z1 - PJ.dak[0].z0, 0)} m di ${pm(PJ.dak[0].y ?? 4)}, kolom dan balok baja`, 'dak']] : []),
  [87.6, 'Finishing', 'Alat berat keluar, lansekap', null],
  [TOTAL, 'Selesai', `${PJ.meta?.ringkas || `Gudang baru ${fmt(F.w, 0)} × ${fmt(F.l, 0)} m${g.sosoran ? ` dan sosoran ${fmt(F.w, 0)} × ${fmt(P.canopy.len, 0)} m` : ''}`}`, null],
];
if (PJ.kompleks) { const i = PH_GEN.findIndex(p => p[1] === 'Finishing'); PH_GEN.splice(i, 0, [81.4, 'Gelombang barat selesai', 'Blok A8–A12 dan B9–B12 menyusul: atap, dinding, lantai, pintu', null]); PH_GEN[i + 1][2] = 'Signage, PJU surya, marka jalan, lansekap'; const q = PH_GEN.find(p => p[3] === 'pondasi' || p[3] === 'strauss'); if (q) q[2] += ', mulai A1 lalu bergelombang ke barat'; }
export const PHASES = LEGACY ? PH_KIG : PH_GEN;
export const phaseAt = (t) => { let p = PHASES[0]; for (const q of PHASES) if (t >= q[0] - 1e-6) p = q; return p; };
export const GI_ROOF = T2S(64); // GI tertutup (atap sudah terpasang)
// ubah waktu elemen hasil Builder ke timeline baru; simpan waktu pasang (detik) di reg.items[id].tb
export function retime(parts, reg) {
  const rng = {};
  for (const p of parts) { const c = p.key.split('~')[0]; if (!WIN[c]) continue; const a = p.g.attributes.aAnim.array; const o = rng[c] || (rng[c] = [9, -9]); for (let i = 0; i < a.length; i += 3) { const t = a[i]; if (t > 1e-4 && t <= 1.2) { o[0] = Math.min(o[0], t); o[1] = Math.max(o[1], t); } } }
  for (const p of parts) {
    const c = p.key.split('~')[0], w = WIN[c]; if (!w) continue; const [lo, hi] = rng[c]; const a = p.g.attributes.aAnim.array, ids = p.g.attributes.aId.array, pos = p.g.attributes.position.array;
    let zmin = null; if (w[2] === 8) { zmin = {}; for (let i = 0; i < ids.length; i++) { const k = ids[i]; zmin[k] = Math.max(zmin[k] ?? -1e9, pos[i * 3 + 2]); } }
    for (let i = 0; i < ids.length; i++) {
      const t = a[i * 3]; if (!(t > 1e-4 && t <= 1.2)) continue;
      const f = hi > lo ? (t - lo) / (hi - lo) : 0; const sec = w[0] + (w[4] === 'rev' ? 1 - f : f) * (w[1] - w[0]); const kd = w[2] ?? Math.round(a[i * 3 + 1]);
      a[i * 3] = T2S(sec); a[i * 3 + 1] = kd + Math.min(.45, Math.max(.0006, w[3] / TBUILD)); if (kd === 8) a[i * 3 + 2] = -zmin[ids[i]]; else if (kd === 7 || (w[2] === 0 && c === 'leaf')) a[i * 3 + 2] = 0;
      const it = reg.items[ids[i]]; if (it) { if (!(it.tb >= sec)) it.tb = sec; it.kb = kd; }
    }
    p.g.attributes.aAnim.needsUpdate = true;
  }
  return parts;
}
