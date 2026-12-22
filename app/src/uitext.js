// Teks & kamera UI untuk proyek generik (null untuk mode legacy-kig → ui.js memakai teks KIG aslinya).
import { PJ, P, F, KC, LEGACY, OPTS, fmt, pm, rTop } from './project.js';
import { RENOV } from './kit.js';
import { DR, GATE, ROADZ, POSE } from './genscene.js'; import { KOM, KU, uz, uL, ucx, EL } from './kunit.js';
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
// ---------- kompleks 24 unit: kamera, tur, pin, panel unit ----------
export const ZN = { IN: ['Receiving', '#7fd0ff'], QC: ['QC & uji', '#b9a5ff'], RM: ['Bahan impor', '#f4b740'], RP: ['Repacking', '#ff8a5c'], PK: ['Kemasan & marking', '#ff9ecb'], OUT: ['Dispatch & e-commerce', '#8affc1'], FG: ['Barang jadi', '#5cc8ff'], RMA: ['Retur & servis', '#ff6b6b'], GD: ['Cadangan', '#8f979a'] };
export const uCam = (u) => [[ucx(u) + 11, 29, uz(u, -36)], [ucx(u) - 1, 1, uz(u, 9)]];
export const uIn = (u) => [ucx(u), uz(u, 3.5), u.d > 0 ? Math.PI : 0];
export const uTopCam = (u) => [[ucx(u) + 7, 46, uz(u, uL(u) / 2 - 34)], [ucx(u), 0, uz(u, uL(u) / 2)]];
if (KOM && G) {
  const bub = pm(EL.bubungan); G.LV[0] = [P.ridge, `${bub} bubungan`]; G.far = 460; G.unit = true;
  G.eks = { sub: 'Lahan 55.583 m²', e: 'Lahan siap bangun: pagar keliling, jalan akses, saluran.', b: '24 gudang bentang 23 m, 38.364 m²', cam: [POSE[0], POSE[1]] };
  G.gateCam = [[168, 5.5, 20], [140, 2.4, 7]];
  G.pins = () => [
    ...KU.map(u => [[ucx(u), 12.4, uz(u, 9)], u.k, u.k === 'A1' || u.k === 'B1' ? 8 : 5, [...uCam(u), `Gudang ${u.k}`, `${u.f}. 23 × ${fmt(uL(u), 0)} m = ${fmt(23 * uL(u), 0)} m²`, uIn(u)]]),
    [[142.5, 3.6, 9], 'Gerbang', 7, 'gate'], [[118.2, 13.6, -41], 'Kantor', 7, [[158, 17, 4], [119, 5, -40], 'Kantor 3 lantai', '20 × 30 m. Lobi, 14 ruang kerja dan rapat, tangga sampai atap (konsep)', [122.5, -24.9, 0]]], [[126, 3, 40], 'Apron truk', 4, [[160, 26, 74], [124, 0, 40], 'Apron manuver truk', 'Paving K-450, parkir truk T1 sampai T3', null]],
    ...(KT.bangunan || []).filter(o => o.nama && !/^Kantor/.test(o.nama)).map(o => [[(o.x0 + o.x1) / 2, (o.h ?? 3.4) + .8, (o.z0 + o.z1) / 2], o.nama, 2, [[(o.x0 + o.x1) / 2 - 13, 9, o.z1 + 15], [(o.x0 + o.x1) / 2, 1, (o.z0 + o.z1) / 2], o.nama, `${fmt(o.x1 - o.x0)} × ${fmt(o.z1 - o.z0)} m`, /^Pos/.test(o.nama) ? [o.x0 - 1.6, o.z0 + 4.65, -Math.PI / 2] : (() => { for (const [k, f] of [['s', m => [o.x0 + m, o.z1 + 1.4, 0]], ['n', m => [o.x0 + m, o.z0 - 1.4, Math.PI]], ['w', m => [o.x0 - 1.5, o.z0 + m, -Math.PI / 2]], ['e', m => [o.x1 + 1.5, o.z0 + m, Math.PI / 2]]]) { const d = (o.bukaan?.[k] || []).find(q => q[0] === 'd'); if (d) return f(d[1] + d[2] / 2); } return null; })()]]),
  ];
  G.masuk = [
    ['Kantor, lantai 1', [['Lobi', 'Lobi & resepsionis'], ['Rapat tamu', 'Rapat tamu'], ['Operasional', 'Operasional gudang'], ['HRD', 'HRD & umum'], ['Kendali CCTV', 'Kendali CCTV & server'], ['Pantri', 'Pantri & ruang makan']]],
    ['Kantor, lantai 2', [['Kantor terbuka', 'Kantor terbuka'], ['Rapat besar', 'Rapat besar'], ['Keuangan', 'Keuangan & pajak'], ['Manajer gudang', 'Manajer gudang'], ['Rapat kecil', 'Rapat kecil']]],
    ['Kantor, lantai 3', [['Direktur', 'Direktur'], ['Rapat direksi', 'Rapat direksi'], ['Manajemen', 'Manajemen & teknik'], ['Pelatihan', 'Ruang pelatihan'], ['Sekretariat', 'Sekretariat']]],
    ['Bangunan lain', [['Kantin', 'Kantin'], ['Musholla', 'Musholla'], ['Pos jaga', 'Pos jaga: kendali gerbang'], ['Mess', 'Mess karyawan'], ['Toilet & wudhu', 'Toilet & tempat wudhu'], ['Toilet utara', 'Toilet utara'], ['Genset', 'Ruang genset'], ['Gardu', 'Gardu & panel listrik'], ['Pompa', 'Ruang pompa hydrant'], ['TPS B3', 'TPS limbah B3'], ['TPS', 'TPS']]],
  ];
  G.cams = { closeSec: POSE, build: [[196, 82, -104], [42, 0, 12]], explode: [[150, 40, -34], [92, 12, 44]], tourEnd: POSE, start: POSE };
  G.TOUR = [
    { d: 9, t: ['01', 'Kawasan', 'Mojowiryo, Kemlagi, Mojokerto. 24 gudang di lahan 55.583 m²'], h: [16.3, 16.5], a: [[330, 128, -236], [10, 0, 0]], b: [[222, 70, -124], [52, 0, 4]], fov: 34 },
    { d: 8, t: ['02', 'Gerbang', 'Pagar geser 11,08 m, jalur motor terpisah, pos jaga 2 ruang'], h: [16.5, 16.6], a: [[176, 3.4, 13], [138, 3.4, 5]], b: [[152, 2.4, 9], [112, 4, 8]], fov: 46 },
    { d: 9, t: ['03', 'Jalan akses 16 m', '12 gudang di tiap sisi, pintu geser 5 × 6 m menghadap jalan'], h: [16.6, 16.8], a: [[126, 3.2, 8.6], [60, 4.4, 8]], b: [[84, 2.6, 8.6], [0, 5, 8]], fov: 50 },
    { d: 8, t: ['04', 'Lobi kantor', 'Dua lantai, marmer, meja resepsionis, tangga ke lantai 2 (konsep)'], h: [15.4, 15.6], a: [[122.8, 2.1, -27.9], [121.6, 3.2, -34]], b: [[126.3, 2.0, -29.6], [118.6, 3.0, -33.6]], fov: 62, dalam: 1 },
    { d: 8, t: ['05', 'Kantor terbuka', 'Lantai 2: 40 meja kerja, sekat kaca, jendela ke jalan raya (konsep)'], h: [15.2, 15.4], a: [[119.2, 5.75, -35.2], [124, 5.1, -47]], b: [[119.4, 5.75, -41.5], [126, 5.0, -52]], fov: 60, dalam: 1 },
    { d: 8, t: ['06', 'Dispatch B1', 'Jalur staging per rute, muat langsung di pintu'], h: [15.6, 15.8], a: [[93.4, 1.9, 3], [92, 2.6, -40]], b: [[92.6, 2.1, -15], [91, 3.4, -58]], fov: 58 },
    { d: 8, t: ['07', 'Lini repacking A8', 'Lampu dan PJU: konveyor, meja kerja, QC akhir'], h: [15.8, 15.9], a: [[-88, 1.9, 18.5], [-89, 2.4, 60]], b: [[-85, 3.4, 34], [-91, 1.4, 58]], fov: 58 },
    { d: 8, t: ['08', 'Struktur', [PR.kolom && `Kolom ${PR.kolom}`, PR.kuda && `kuda-kuda ${PR.kuda}`, PR.gording && `gording ${PR.gording} tiap ${fmt(PR.gordingJarak ?? 1.2)} m`].filter(Boolean).join(', ')], h: [15.4, 15.6], a: [[158, 30, -18], [84, 4, 44]], b: [[138, 17, 2], [86, 5, 44]], fov: 40, spec: 1 },
    { d: 8, t: ['09', 'Potongan A-A', ST ? `Pondasi plat ${fmt(PL[0], 1)} × ${fmt(PL[1], 1)} m di atas strauss Ø${Math.round((ST.d ?? .3) * 100)} sampai ${pm(ST.bawah)}` : 'Pondasi plat'], h: [15.4, 15.6], a: [[122, 13, -8], [74, 2, 37]], b: [[104, 6, 2], [80, 2, 37]], fov: 44, sec: 37 },
    { d: 11, t: ['10', 'Siang ke malam', 'Lampu gudang dan PJU surya menyala'], h: [17.0, 18.15], a: [[206, 46, -84], [66, 0, 8]], b: [[170, 13, -26], [84, 4, 8]], fov: 40 },
  ];
}
export default G;
