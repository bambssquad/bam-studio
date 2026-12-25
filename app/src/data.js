// Katalog: bagian bangunan + spek (dari PDF), tahap pembangunan, potongan, titik masuk, tur
import { mA, A, B, J, AIR } from './P.js'; import { jp, JL } from './geom/j.js'; import { C0, eN, LANTAI_KACA } from './geom/b.js';
const q = LANTAI_KACA; export const LK = (s, w) => [q.c[0] + q.d[0] * s - q.d[1] * w, q.c[1] + q.d[1] * s + q.d[0] * w];
export const BANGUNAN = { a: 'Market Garden', b: 'Creative Walk', c: 'Dock Pavilion', j: 'Jembatan gantung', s: 'Tapak' };
// k: kunci, n: nama, c: kategori geometri, w: warna sorot, s: spek singkat, h: halaman PDF, lift: tinggi urai
export const BAGIAN = [
  { k: 'atap', n: 'Bilah atap kayu', b: 'a', c: ['a_atap'], w: '#e0a04a', s: 'Panel kayu melengkung, 16 bilah, dua arah. Puncak tertinggi +18,9 m di sisi selatan.', h: '25, 29' },
  { k: 'upvc', n: 'Atap UPVC', b: 'a', c: ['a_upvc'], w: '#8ed0ea', s: 'Panel UPVC tembus cahaya di celah antar bilah, rangka baja.', h: '25, 37' },
  { k: 'kolom', n: 'Kolom baja', b: 'a', c: ['a_kolom'], w: '#f06a4a', s: 'Kolom baja, tinggi mengikuti lengkung atap.', h: '25, 29' },
  { k: 'kaca', n: 'Dinding kaca', b: 'a', c: ['a_kaca', 'b_kaca'], w: '#6fb4ff', s: 'Curtain wall Market Garden 4,0 m, kaca lengkung Creative Walk 3,3 m.', h: '25, 30' },
  { k: 'fasad', n: 'Fasad kayu', b: 'a', c: ['a_fasad'], w: '#c98a3a', s: 'Fasad kayu di dua muka, dua baris celah.', h: '25, 28' },
  { k: 'layar', n: 'Layar LED dan proyektor', b: 'b', c: ['b_layar'], w: '#ff4d6d', s: 'Layar Ø 13,6 m: jam, cuaca, atau hologram 3D.', h: '25, 33, 34' },
  { k: 'cincin', n: 'Cincin baja', b: 'b', c: ['b_ring'], w: '#ffb347', s: 'Cincin baja lapis kayu Ø 15,3 m, puncak +21,1 m.', h: '25, 28' },
  { k: 'kulit', n: 'Kulit ACP', b: 'b', c: ['b_kulit'], w: '#f4f4f0', s: 'Beton dengan panel ACP putih, dari cincin turun ke empat ujung.', h: '25, 30' },
  { k: 'kisi', n: 'Rangka kisi kayu', b: 'b', c: ['b_grid', 'b_kolom'], w: '#ffa62b', s: 'Gridshell baja lapis kayu: rusuk, gelang, balok tepi, kolom.', h: '25, 35' },
  { k: 'busur', n: 'Busur jembatan', b: 'j', c: ['j_busur'], w: '#ff8c42', s: 'Baja melengkung lapis kayu, turun sampai menyentuh air.', h: '25, 27' },
  { k: 'kabel', n: 'Kabel baja', b: 'j', c: ['j_kabel'], w: '#ff5d8f', s: 'Kawat baja gantung, dari busur utama ke busur samping.', h: '25, 26' },
  { k: 'pelat', n: 'Pelat beton', b: 'b', c: ['b_dek', 'j_pelat', 'a_lantai'], w: '#b9c4cc', s: 'Pelat dek di atas Kali Mas, pelat jembatan, lantai Market Garden.', h: '25, 30' },
  { k: 'dinding', n: 'Dinding lengkung', b: 'c', c: ['c_dinding'], w: '#e7b15e', s: 'Rangka baja lapis panel, 18 dinding, tinggi sampai +9 m.', h: '25, 31, 39' },
  { k: 'rumbia', n: 'Atap rumbia', b: 'c', c: ['c_rumbia'], w: '#d9a65a', s: 'Rumbia di atas rangka bambu, puncak ±8,3 m.', h: '25, 31' },
  { k: 'bambu', n: 'Rangka bambu', b: 'c', c: ['c_bambu', 'c_payung'], w: '#a8d14f', s: 'Rusuk, kolom bercabang, dan payung bambu.', h: '25, 40' },
  { k: 'bunga', n: 'Patung bunga', b: 'c', c: ['c_bunga'], w: '#ffffff', s: 'Kelopak putih ±13,2 m di tengah galeri.', h: '28, 31' },
  { k: 'tanggul', n: 'Dinding tepi sungai', b: 's', c: ['s_tanggul'], w: '#8fa7b3', s: 'Dinding beton cetak dari dasar sungai sampai ±0.', h: '27, 30' },
];
export const LIFT = { a_lantai: 0, a_kolom: 3, a_kaca: 3, a_fasad: 3, a_upvc: 12, a_atap: 19, b_dek: 0, b_pamer: 1.2, b_kolom: 3, b_kaca: 3, b_grid: 9, b_ring: 20, b_layar: 25, b_kulit: 15, j_pelat: 0, j_busur: 3.5, j_kabel: 7, c_dinding: 3, c_bunga: 6, c_bambu: 8, c_payung: 8, c_rumbia: 14 };
// tahap pembangunan: t = posisi garis waktu 0..1
export const TAHAP = [[0, 'Tapak dan Kali Mas', 'Tepi sungai Peneleh sebelum dibangun'], [.05, 'Dinding tepi sungai', 'Beton cetak dari dasar sungai sampai ±0'], [.125, 'Tiang pancang', 'Penumpu dek di sungai'], [.155, 'Pelat dan lantai', 'Market Garden, dek Creative Walk, dok, jembatan'], [.215, 'Kolom baja', 'Kolom Market Garden dan Creative Walk'], [.30, 'Bilah atap kayu', '16 bilah dipasang dari tepi ke tengah'], [.40, 'Cincin dan rangka kisi', 'Gridshell naik dari tepi dek ke cincin'], [.50, 'Dinding lengkung dok', 'Rangka baja lapis panel'], [.585, 'Kulit ACP dan fasad', 'Panel putih menutup rangka kisi'], [.645, 'Kaca dan layar', 'Curtain wall, kaca lengkung, layar jam'], [.725, 'Jembatan gantung dan rumbia', 'Busur, kabel, bambu, rumbia'], [.79, 'Patung bunga dan lantai kaca', 'Galeri dan etalase'], [.845, 'Tapak', 'Jalan, parkir, taman, lampu, bangku'], [.90, 'Isi ruang', 'Bedeng, lapak, karya, meja'], [.985, 'Allaun Peneleh', 'Selesai']];
// kamera tiap tahap: [posisi, target, fov]
export const KAM_TAHAP = [[[74, 40, 84], [8, 0, 6], 36], [[58, 16, 58], [20, -2, 16], 38], [[40, 9, 38], [6, -1, 0], 40], [[58, 30, 66], [0, 0, 8], 40], [[38, 19, 60], [-9, 2, 12], 42], [[-82, 22, 62], [-27, 7, 29], 36], [[40, 15, 50], [5, 9, -1], 38], [[94, 24, 34], [54, 3, -8], 38], [[48, 16, 56], [2, 9, 0], 38], [[24, 9, 50], [5, 9, 1], 40], [[45, 10, 43], [19, 3.6, 4], 40], [[90, 20, 14], [54, 5, -14], 38], [[-30, 52, 104], [0, 0, 8], 42], [[84, 30, 74], [14, 4, 4], 34], [[92, 30, 84], [14, 5, 4], 30]];
export const tahapDi = (t) => { let i = 0; while (i < TAHAP.length - 1 && t >= TAHAP[i + 1][0]) i++; return i; };
// potongan: n normal, w0..w1 rentang, w awal; cam(w) -> [posisi, target]
const eu = A.eu, ev = A.ev, wA = (u) => { const p = mA(u, 0); return eu[0] * p[0] + eu[1] * p[1]; };
export const POTONGAN = {
  a: { n: 'Market Garden', ket: 'Sejajar bilah atap (hal. 29)', nr: [eu[0], 0, eu[1]], w0: wA(.15), w1: wA(7.9), w: wA(3.42), dir: 1, cam: (w) => { const u = (w - wA(0)) / A.bay, c = mA(u, A.D / 2); return [[c[0] + eu[0] * 46, 8.5, c[1] + eu[1] * 46], [c[0], 6.2, c[1]]]; } },
  b: { n: 'Creative Walk', ket: 'Lewat cincin Allaun Clock (hal. 30)', nr: [0, 0, 1], w0: -15, w1: 14, w: -2.2, dir: 1, cam: (w) => [[4.5, 7.5, w + 52], [4.5, 7.2, w]] },
  c: { n: 'Dock Pavilion', ket: 'Lewat galeri, kolam, dan rumbia (hal. 31)', nr: [0, 0, 1], w0: -34, w1: 11, w: -7.4, dir: 1, cam: (w) => [[52, 7.5, w + 50], [52, 4.6, w]] },
  t: { n: 'Melintang sungai', ket: 'Creative Walk dari samping', nr: [1, 0, 0], w0: -14, w1: 21, w: 7.8, dir: 1, cam: (w) => [[w + 52, 7.5, -3], [w, 7.0, -3]] },
  d: { n: 'Denah', ket: 'Potongan datar (hal. 26)', nr: [0, 1, 0], w0: .6, w1: 12, w: 2.0, dir: 1, cam: () => [[2, 128, 14], [2, 0, 6]] },
};
const P = (u, v) => mA(u, v); const jl = (s, w) => { const p = jp(s, w, 0); return [p.x, p.z]; };
// titik masuk: [x, z, yaw] ; yaw 0 = menghadap utara
const hdp = (a, b) => Math.atan2(-(b[0] - a[0]), -(b[1] - a[1]));
const T_ = (n, ket, a, b) => ({ n, ket, at: [a[0], a[1], hdp(a, b)] });
export const MASUK = [T_('Plaza tepi sungai', 'Di antara dua bangunan', [-2.2, 25.4], [9, 2]), T_('Market Garden', 'Kebun dan lapak UMKM', P(4.08, 3.2), P(4.0, 30)), T_('Creative Walk', 'Di bawah rangka kisi', LK(-9.6, -.4), LK(4, .3)), T_('Lantai kaca', 'Karya di bawah kaki', LK(-4.5, .3), LK(6, 0)), T_('Jembatan gantung', 'Tepat di depan jam', jl(3.5, .4), jl(20, .2)), T_('Galeri dok', 'Karya di dinding lengkung', [52.8, -30.2], [46, -22]), T_('Lorong ombak', 'Jam terlihat di ujung lorong', [46.4, -9.9], [10, 0]), T_('Food court', 'Di bawah atap rumbia', [66.2, 7.4], [57, -6]), T_('Parkir', 'Jalan masuk', [-72, 34.6], [-36, 29])];
const c0 = [C0.x, C0.y, C0.z];
// sudut pandang orbit
export const SUDUT = [{ k: 'awal', n: 'Udara', p: [92, 30, 84], t: [14, 5, 4], fov: 30 }, { k: 'jam', n: 'Allaun Clock', p: [17, 9.5, 48], t: [7, 9.6, 2], fov: 40 }, { k: 'pasar', n: 'Market Garden', p: [-79, 17, 50], t: [-28, 6.5, 29], fov: 36 }, { k: 'dok', n: 'Dock Pavilion', p: [78, 24, 36], t: [50, 2.5, -8], fov: 38 }, { k: 'atas', n: 'Dari atas', p: [4, 178, 13], t: [4, 0, 8], fov: 38 }];
// tur: tiap babak kamera a->b (posisi, target), durasi, jam
export const TUR = [
  { d: 9, a: [[128, 48, 112], [12, 5, 4]], b: [[88, 28, 80], [13, 6, 3]], fov: 32, jam: 16.6, n: 'Allaun Peneleh', k: 'Tiga bangunan di Kali Mas, Surabaya' },
  { d: 9, a: [[61.55, 1.2, 69.6], [30, 4.2, 32.5]], b: [[44, 1.4, 49], [16, 7.4, 12]], fov: 42, jam: 16.6, n: 'Dari sungai', k: 'Sudut kolase hal. 33' },
  { d: 8, a: [[24, 6.2, 36], [7.6, 13, 2]], b: [[11, 9.4, 30], [7.8, 13.6, 1.4]], fov: 44, jam: 16.7, n: 'Allaun Clock', k: 'Layar Ø 13,6 m: jam, cuaca, hologram' },
  { d: 9, a: [[-71, 3.2, 41], [-30, 7.6, 27]], b: [[-62, 6.8, 52], [-27, 7.6, 28]], fov: 42, jam: 16.4, n: 'Peneleh Market Garden', k: 'Enam belas bilah atap kayu' },
  { d: 9, a: [[...P(4.12, 1.6)].flatMap((v, i) => i ? [1.75, v] : [v]), [...P(4.3, 20)].flatMap((v, i) => i ? [2.9, v] : [v])], b: [[-31.9, 1.75, 21.4], [-20, 2.6, 35]], fov: 58, jam: 10.2, n: 'Kebun kota', k: 'Belajar menanam, membeli bibit dan sayur' },
  { d: 10, a: [[-11.4, 1.75, -4.0], [6, 5.6, -5.6]], b: [[-3.6, 1.7, -1.2], [10, 6.8, -5]], fov: 66, jam: 9.6, n: 'Peneleh Creative Walk', k: 'Rangka kisi naik sampai cincin' },
  { d: 8, a: [[...LK(-8.6, .15)].flatMap((v, i) => i ? [2.6, v] : [v]), [...LK(3, 0)].flatMap((v, i) => i ? [.2, v] : [v])], b: [[...LK(-2.6, .1)].flatMap((v, i) => i ? [2.3, v] : [v]), [...LK(8, 0)].flatMap((v, i) => i ? [.4, v] : [v])], fov: 58, jam: 9.6, n: 'Lantai kaca', k: 'Karya dipajang di bawah kaki' },
  { d: 8, a: [[27, -.3, 23], [14, 2.2, 8]], b: [[20.5, .1, 17.2], [10, 4.6, 5]], fov: 52, jam: 16.4, n: 'Jembatan gantung', k: 'Busur kayu turun sampai menyentuh air' },
  { d: 9, a: [[52.8, 1.75, -30.2], [46, 2.6, -22]], b: [[50.4, 1.75, -25.6], [44.4, 2.9, -19.8]], fov: 60, jam: 15.2, n: 'Peneleh Dock Pavilion', k: 'Galeri di antara dinding lengkung' },
  { d: 8, a: [[65.8, 1.75, 6.6], [54.4, 2.5, -5]], b: [[63.8, 1.7, 4.4], [52.4, 2.9, -6.4]], fov: 60, jam: 16.6, n: 'Food court', k: 'Makan di bawah rumbia, menghadap kolam' },
  { d: 10, a: [[40, 11, 60], [8, 8, 6]], b: [[74, 19, 74], [10, 7, 4]], fov: 36, jam: 18.55, n: 'Malam di Peneleh', k: 'Jam menyala di atas Kali Mas' },
];
// label di atas model
export const PIN = [{ n: 'Allaun Clock', p: [7.6, 22.2, 0] }, { n: 'Market Garden', p: [-27, 19.6, 32] }, { n: 'Dock Pavilion', p: [52, 10, -14] }, { n: 'Creative Walk', p: [-12.5, 6.2, 5.5] }, { n: 'Jembatan gantung', p: [15, 5.2, 9] }, { n: 'Kali Mas', p: [36, -1.2, 38] }];
export const FAKTA = [['Lokasi', 'Peneleh, Surabaya, tepi Kali Mas'], ['Market Garden', '30,9 × 37,5 m, puncak atap +18,9 m'], ['Creative Walk', `dek di atas sungai, cincin Ø 15,3 m, puncak +21,1 m`], ['Dock Pavilion', '18 dinding lengkung, kolam dok, atap rumbia'], ['Jembatan gantung', `bentang ±${Math.round(JL)} m, lebar 3,2 m`], ['Muka air', `${String(AIR).replace('.', ',')} m dari plaza`]];
// banding gambar asli dengan model: r = rentang halaman (px halaman 2296) [x0,y0,x1,y1], f = rentang fokus di layar tegak
export const BANDING = {
  k33: { n: 'Kolase', h: '33', ket: 'Kamera dihitung balik dari gambar', img: 'b33', r: [0, 192, 2296, 1623], f: [700, 1640], p: { pos: [61.55, 2.14, 69.63], yaw: -40.48, pit: .27, f: 1939.4, cx: 1148, cy: 1094.7 }, jam: 16.3, gaya: 'nyata' },
  s: { n: 'Tampak selatan', h: '27', img: 'bs', r: [380, 330, 2060, 660], f: [800, 1480], o: { d: [0, 0, 1], r: [1, 0, 0], ax: 1109.4, k: 11.78, gy: 630, clip: 70 }, gaya: 'kolase' },
  u: { n: 'Tampak utara', h: '27', img: 'bu', r: [300, 1130, 2020, 1460], f: [800, 1480], o: { d: [0, 0, -1], r: [-1, 0, 0], ax: 1135.1, k: 11.34, gy: 1433, clip: 52 }, gaya: 'kolase' },
  b: { n: 'Tampak barat', h: '28', img: 'bb', r: [420, 240, 2110, 590], f: [680, 1560], o: { d: [-1, 0, 0], r: [0, 0, 1], ax: 1065, k: 14.03, gy: 553, clip: 60 }, gaya: 'kolase' },
  t: { n: 'Tampak timur', h: '28', img: 'bt', r: [340, 1000, 1960, 1390], f: [900, 1800], o: { d: [1, 0, 0], r: [0, 0, -1], ax: 1310.1, k: 15.94, gy: 1355, clip: 88 }, gaya: 'kolase' },
  d: { n: 'Denah', h: '26', img: 'bd', r: [130, 20, 2020, 1440], f: [540, 1860], o: { atas: 1, ax: 1130, k: 1 / .0981295, gy: 620 }, gaya: 'kolase', sec: ['d', 2.0] },
};
