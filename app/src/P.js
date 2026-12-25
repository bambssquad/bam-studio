// Parameter terkunci Allaun Peneleh. Satuan meter. x = timur, z = selatan, y = atas, ±0 = muka plaza.
// Sumber: PDF PA 3 hal. 22-31 (denah, tampak, potongan). Skala dikunci dengan mencocokkan tepi sungai di denah ke Kali Mas di OpenStreetMap (selisih rata-rata 0,60 m).
export const M = .0981295;                                  // meter per piksel denah (lebar halaman 2296 px)
export const pz = (p) => [(p[0] - 1130) * M, (p[1] - 620) * M];
export const PZ = (l) => l.map(pz);
export const LOK = { lat: -7.2551, lon: 112.7378, theta: 0 };
export const AIR = -1.62;                                    // muka air rata-rata (potongan hal. 30: -1,74 s/d -1,6)
export const DASAR = -3.4;                                   // dasar sungai / kaki tanggul

// ---------- A. Peneleh Market Garden ----------
const O = [-51.06, 22.91], A8 = [-25.40, 5.70], B0 = [-30.25, 54.09];
export const A = {
  O, bay: 3.862, n: 8, D: 37.49,
  eu: [(A8[0] - O[0]) / 30.9, (A8[1] - O[1]) / 30.9], ev: [(B0[0] - O[0]) / 37.49, (B0[1] - O[1]) / 37.49],
  h0: 4.20, tebal: .30,
  // panjang mendatar bilah dari tepi utara / selatan (kiri, kanan) dan tinggi ujung atas (kiri, kanan)
  LN: [[18.15, 18.15], [7.09, 7.09], [16.49, 14.19], [9.42, 9.44], [14.31, 14.35], [17.74, 17.72], [6.58, 6.37], [13.62, 13.62]],
  HN: [[7.8, 7.3], [8.9, 8.2], [11.9, 10.7], [9.5, 10.4], [13.4, 14.8], [8.6, 9.5], [9.35, 8.5], [4.3, 4.3]],
  VS: [[19.32, 19.37], [30.48, 30.41], [21.01, 23.36], [17.48, 17.50], [21.53, 21.54], [25.15, 25.17], [20.33, 20.31], [24.02, 24.02]],
  HS: [[7.6, 7.1], [9.2, 8.45], [11.75, 10.7], [17.0, 18.9], [13.4, 14.7], [9.0, 9.65], [9.7, 9.0], [4.4, 4.4]],
  upvc: [4.62, 4.62, 5.05, 5.05, 5.25, 5.25, 4.95, 4.62],     // atap datar tembus cahaya di celah bilah (potongan hal. 29)
  // profil bilah (potongan 2, hal. 29): t = jarak dari tepi / panjang, f = kenaikan / tinggi total, s = lendut (m)
  prof: { t: [0, .12, .27, .42, .58, .69, .81, .87, .935, 1], f: [0, 0, 0, .015, .075, .172, .335, .46, .68, 1], s: [0, -.13, -.17, -.12, -.03, 0, 0, 0, 0, 0] },
  kolom: [[3.78, 10.09, 15.82, 18.15, 19.32, 21.72, 25.96, 31.12, 35.94], [3.14, 7.09, 9.45, 15.34, 18.14, 19.37, 26.06, 30.48, 35.62], [7.09, 13.58, 16.49, 21.01, 30.41, 35.97], [9.42, 11.66, 14.19, 17.48, 19.64, 23.36], [9.44, 12.13, 14.31, 17.5, 20.09, 21.53, 22.89], [10.57, 12.8, 14.35, 17.74, 21.54, 23.61, 25.15], [6.58, 9.98, 14.56, 17.72, 20.33, 22.97, 25.17], [6.37, 13.62, 20.31, 22.6, 24.02, 30.11], [6.16, 13.6, 24.0, 30.87]],
  kolomX: [[5.38, 15.82]],
  kaca: { h: 4.0, baris: [1.02, 2.04, 3.02], barat: 28, timur: 36, masuk: [13.6, 23.2, 2.04], pintu: [[8.33, 11.45], [25.0, 28.12]] },
  fasad: { h: 3.45, buka: 1.80, kaki: 1.27, tebal: 1.0, sel: [[1.98, 2.42], [2.68, 3.10]] },
};
export const mA = (u, v) => [A.O[0] + A.eu[0] * u * A.bay + A.ev[0] * v, A.O[1] + A.eu[1] * u * A.bay + A.ev[1] * v];

// ---------- B. Peneleh Creative Walk + Allaun Clock ----------
export const B = {
  utara: PZ([[954, 461], [973, 468], [1022, 484], [1068, 493.5], [1117, 498], [1150, 493.5], [1196, 469], [1211, 447], [1223, 408], [1227, 373]]),
  selatan: PZ([[1106, 799], [1122, 748], [1144, 706], [1164, 682], [1199, 654], [1244, 633], [1297, 621], [1357, 617]]),
  barat: PZ([[954, 461], [1003, 625], [1106, 799]]), timur: PZ([[1227, 373], [1330, 572], [1357, 617]]),
  kolomDalam: PZ([[976, 512], [1008, 584], [1041, 655], [1258, 430]]),
  dek: .9, kolomH: 3.32, kanopi: 4.45,
  cincin: { c: [7.8, 14.3, 1.2], yaw: 15, miring: 27, R: 7.2, r: .45, layar: 6.78 },
  ujung: { NW: [-20.2, -17.9], NE: [8.97, -27.4], SE: [25.0, 1.2], SW: [-1.97, 21.3] },
  // hasil pencocokan siluet kulit ke 4 tampak (hal. 27-28): sudut cincin untuk NW, NE, SE, SW; lalu b, w, q di 8 stasiun
  loft: { sudut: [110.715, 25.205, -29.882, 206.004], b: [1.294, 1.605, 0.855, 0.2, 1.172, 2.2, 1.283, 1.14], w: [0.627, 0.496, 0.552, 0.864, 0.435, 0.45, 0.462, 0.899], q: [0.41, 0.232, 0.456, 0.003, 0.422, 0.35, 0.624, 0.153] },
};
// ---------- Jembatan gantung ----------
export const J = { a: pz([1118, 813.6]), b: pz([1385, 636]), lebar: 3.2, per: 16.6, puncak: pz([1178.5, 773.5]), tengah: { c: 1.23, A: 2.62 }, samping: { c: -.55, A: 1.55, geser: [1.06, 2.1], off: 2.2 } };
export default {};
