// Teks & kamera UI untuk proyek generik (null untuk mode legacy-kig → ui.js memakai teks KIG aslinya).
import { PJ, P, F, KC, LEGACY, OPTS, fmt, pm, rTop } from './project.js';
import { RENOV } from './kit.js';
import { DR, GATE, ROADZ } from './genscene.js';
const g = PJ.gudang, M = PJ.meta || {}, PR = g.profil || {}, PD = g.pondasi || {}, KT = PJ.konteks || {}, EK = PJ.eksisting || {};
const f2 = (v) => (+v).toFixed(2), sy = F.colTop / 13, sxI = F.w / 21, szI = F.l / 30;
const kc = (a) => KC(a), kt = (a) => { const c = KC(a); return [c[0], a[1] * sy, c[2]]; }, ki = (a) => [F.cx + (a[0] - 29.5) * sxI, a[1] * sy, F.cz + (a[2] - 37) * szI];
const DRC = DR ? (DR.x0 + DR.x1) / 2 : F.xr, kd = (a) => [DRC + (a[0] - 23.25) * Math.min(1, sxI), a[2] > 22 ? a[1] * sy : a[1], a[2] > 22 ? F.z0 + (a[2] - 22) * szI : Math.max(.8, a[2] * F.z0 / 22)];
const kg = (a) => [a[0] + (GATE.x0 + GATE.x1) / 2 - 32, a[1], a[2] < 0 ? a[2] + ROADZ + 10.4 : Math.max(4.6, a[2] * F.zf / 17)];
const ST = PD.strauss, PL = PD.plat || [2, 2, .4], area = F.w * F.l, CN = g.sosoran;
const G = LEGACY ? null : {
  kc, kt,
  sheets: PJ.sheets || null,
  s2i: (() => { const T = {}; for (const q of PJ.sheets || []) if (q.title) T[q.title] = q.k; const m = { 'Layout Plan': 'Layout plan', 'Renc. Pondasi': 'Rencana pondasi', 'Renc. Kolom': 'Rencana kolom', 'Renc. Atap': 'Rencana atap', 'Tampak Depan': 'Tampak depan', 'Tampak Samping': 'Tampak samping', 'Potongan': 'Potongan A-A', 'Potongan A-A': 'Potongan A-A', 'Potongan B-B': 'Potongan B-B' }; const o = {}; for (const k in m) if (T[m[k]]) o[k] = T[m[k]]; return o; })(),
  LV: [[P.ridge, `${pm(P.ridge)} bubungan`], [P.colTop, `${pm(P.colTop)} ujung kolom`], [P.brick, `${pm(P.brick)} dinding`], [P.ped, `${pm(P.ped)} pedestal`], [0, '±0,00 lantai'], [P.found, pm(P.found)], [P.found - PL[2], `${pm(P.found - PL[2])} dasar pondasi`], ...(ST ? [[ST.bawah, `${pm(ST.bawah)} dasar strauss`]] : [])],
  sub: [M.pemilik, M.lokasi || M.alamat].filter(Boolean).join(', ') || M.nama || 'Gudang',
  kota: M.kota || (M.alamat || 'lokasi proyek').split(',').slice(-1)[0].trim(),
  eks: { sub: EK.judul || 'Kondisi awal tapak', e: EK.ket || RENOV[0][2], b: `Gudang ${fmt(F.w, 0)} × ${fmt(F.l, 0)} m${CN ? ` dan sosoran ${fmt(F.w, 0)} × ${fmt(P.canopy.len, 0)} m` : ''} di tapak ini`, cam: [kc([14, 34, -22]), kt([31, 2, 34])] },
  eksPins: (EK.objek || []).filter(o => o.nama).map(o => o.tipe === 'tangki' ? [[o.x, (o.h ?? 6) + 2.3, o.z], o.nama] : o.x0 != null ? [[(o.x0 + o.x1) / 2, (o.h ?? 3) + 1.2, (o.z0 + o.z1) / 2], o.nama] : [[o.x ?? o.ax, 2, o.z ?? o.az], o.nama]),
  opt: OPTS.length > 1 ? OPTS.map(o => [o.k, o.n || o.k, o.ket || '']) : null,
  back: g.belakang === 'nyambung' ? (g.belakangKet || 'Bangunan di belakang') : null,
  pins: (D) => [
    [[F.xr, P.ridge + .3, F.cz + 3], `Gudang baru, ${Math.round(area)} m²`, 10, [kc([56, 22, 4]), kt([29.5, 6, 34]), 'Gudang baru', `${f2(F.w)} × ${f2(F.l)} m, tinggi kolom ${fmt(P.colTop - P.ped, 0)} m di atas pedestal ${pm(P.ped)}, bubungan ${pm(P.ridge)}`, [F.x0 + 4.5, F.zf - 3.5, Math.PI + .1]]],
    ...(CN ? [[[F.xr + 5.5, D ? P.ridge - 1 : P.canopy.y + 1.1, F.z0 - 3], `Sosoran, ${Math.round(F.w * P.canopy.len)} m²`, 9, [kd([44, 8, 1]), kd([31, 6, 20]), 'Sosoran baru', `${f2(F.w)} × ${f2(P.canopy.len)} m, kanopi ${pm(P.canopy.y)}`, [F.xr + 1.5, F.z0 - 13, Math.PI]]]] : []),
    [[(GATE.x0 + GATE.x1) / 2, 3, 0], 'Gerbang', 6, 'gate'],
    ...(KT.gudang || []).filter(o => o.nama).map(o => [[(o.x0 + o.x1) / 2, (o.h ?? 8) + 2.5, (o.z0 + o.z1) / 2], o.nama, 3, null]),
    ...(KT.bangunan || []).filter(o => o.nama).map(o => [[(o.x0 + o.x1) / 2, (o.h ?? 3.4) + .5, (o.z0 + o.z1) / 2], o.nama, 2, null]),
    ...((PJ.dak || []).map(d => [[(d.x0 + d.x1) / 2, (d.y ?? 4) + 1.6, (d.z0 + d.z1) / 2], d.nama || 'Dak mezzanine', 4, null])),
    ...(PJ.site?.pos !== false && GATE.x0 - 4.2 > 1 ? [[[GATE.x0 - 2.1, 3.6, 2.5], 'Pos jaga', 3, null]] : []),
  ],
  gateCam: [kg([33, 3.4, -13]), kg([31, 2.4, 8])],
  cams: { closeSec: [kc([70, 27, -34]), kt([27, 4, 27])], build: [kc([3, 31, -8]), kt([30, 3, 36])], explode: [kc([70, 27, -14]), kt([29.5, 10, 36])], tourEnd: [kc([88, 46, -52]), kt([26, 3, 34])], start: [kc([62, 24, -33]), kt([28, 4, 27])] },
  TOUR: [
    { d: 8, t: ['01', 'Kawasan', M.lokasi || M.alamat || 'Lokasi proyek'], h: [16.2, 16.6], a: [kc([150, 70, -130]), kt([26, 4, 30])], b: [kc([88, 38, -62]), kt([27, 4, 30])], fov: 34 },
    { d: 7, t: ['02', 'Gerbang dan halaman', `Gerbang geser ${fmt(GATE.x1 - GATE.x0, 0)} m, halaman bongkar muat di muka tapak`], h: [16.6, 16.8], a: [kg([36, 2.2, -17]), kg([30, 4, 12])], b: [kg([31, 2.6, 1.5]), kd([28.5, 5, 22])], fov: 46 },
    { d: 7, t: CN ? ['03', 'Sosoran', `${fmt(F.w, 0)} × ${fmt(P.canopy.len, 0)} m, kanopi di elevasi ${pm(P.canopy.y)}`] : ['03', 'Muka gudang', DR ? `Pintu geser ${fmt(DR.x1 - DR.x0, 0)} × ${fmt(DR.h, 0)} m` : `Lebar ${fmt(F.w, 0)} m`], h: [16.8, 16.9], a: [kd([43, 4, 6]), kd([30, 8 * (CN ? 1 : sy), 20])], b: [kd([22, 2.4, 10]), kd([32, 8.5 * (CN ? 1 : sy), 20])], fov: 48 },
    { d: 8, t: ['04', 'Di dalam gudang', `Bentang bebas ${fmt(F.w, 0)} m tanpa kolom tengah`], h: [15.2, 15.4], a: [kd([23.4, 1.8, 19]), ki([26, 3.2, 40])], b: [ki([29.6, 2.1, 28]), ki([28, 5.4, 50])], fov: 58 },
    { d: 8, t: ['05', 'Struktur', [PR.kolom && `Kolom ${PR.kolom}`, PR.kuda && `kuda-kuda ${PR.kuda}`, PR.gording && `gording ${PR.gording} tiap ${fmt(PR.gordingJarak ?? 1.2)} m`].filter(Boolean).join(', ') || 'Rangka baja portal'], h: [15.4, 15.6], a: [kc([64, 22, 2]), kt([29, 8, 37])], b: [kc([54, 13, 10]), kt([29, 9, 38])], fov: 40, spec: 1 },
    { d: 8, t: ['06', 'Potongan A-A', ST ? `Pondasi plat ${fmt(PL[0], 1)} × ${fmt(PL[1], 1)} m di atas strauss Ø${Math.round((ST.d ?? .3) * 100)} sampai ${pm(ST.bawah)}` : `Pondasi plat ${fmt(PL[0], 1)} × ${fmt(PL[1], 1)} m`], h: [15.4, 15.6], a: [kc([38, 10, -14]), kt([29.5, 6, 31.5])], b: [kc([27, 4, -10]), kt([29.5, 5, 31.5])], fov: 44, sec: F.z0 + (F.l / ((P.axesL.filter(a => !a.opt).length - 1) || 1)) * 1.5 },
    { d: 8, t: ['07', 'Musim hujan', 'Permukaan basah, genangan, dan talang bekerja'], h: [14.5, 14.8], a: [kc([48, 12, -12]), kt([27, 4, 20])], b: [kc([36, 5, 0]), kt([25, 4, 22])], fov: 42, rain: 1 },
    { d: 11, t: ['08', 'Siang ke malam', 'Lampu high-bay dan lampu fasad menyala'], h: [16.9, 19.4], a: [kc([60, 20, -22]), kt([28, 5, 26])], b: [kc([30, 7, -20]), kt([28.5, 5.5, 22])], fov: 40 },
  ],
};
export default G;
