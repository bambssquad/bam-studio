// Konfigurasi proyek (PROJECT.json disalin ke src/_project.json saat build). Semua modul membaca angka dari sini.
// Satuan meter. Origin = sudut depan-kiri tapak, +x ke kanan (timur), +z ke belakang, y ke atas.
import PJ0 from './_project.json' with { type: 'json' };
export const PJ = PJ0;
const g = PJ.gudang, M = PJ.meta || {};
const axes = [...g.axes].sort((a, b) => a.z - b.z);
const main = axes.filter(a => !a.opt), zs = main.map(a => a.z);
const slope = g.slope ?? Math.tan((g.slopeDeg ?? 14) * Math.PI / 180);
const xr = g.ridgeX ?? (g.x0 + g.x1) / 2;
const colTop = g.colTop, rTopRidge = colTop + slope * Math.max(xr - g.x0, g.x1 - xr) + (g.ridgeExtra ?? (g.profil?.kudaD ?? .25));
const door0 = (g.pintu || [])[0] || { x0: xr - 3, x1: xr + 3, h: 5 };
const cn = g.sosoran || null;
export const P = {
  site: PJ.site ? { w: PJ.site.w, d: PJ.site.d } : { w: g.x1 + 10, d: zs[zs.length - 1] + 20 }, theta: M.theta ?? 0, lat: M.lat ?? -7.25, lon: M.lon ?? 112.75,
  x0: g.x0, x1: g.x1, xr, slope, eaveOver: g.eaveOver ?? 1.0, gableOver: g.gableOver ?? 1.0,
  axes: Object.fromEntries(axes.map(a => [a.n, a.z])), axesL: axes,
  rTopRidge, ridge: rTopRidge + .21, colTop, ped: g.pondasi?.pedTop ?? 1.0, found: g.pondasi?.level ?? -1.0, foundT: g.pondasi?.plat?.[2] ?? .4, strauss: g.pondasi?.strauss?.bawah ?? -5.4,
  brick: g.dinding?.tinggi ?? 6.0, clad: colTop - .8, girtLo: colTop - .8,
  door: { x0: door0.x0, x1: door0.x1, h: door0.h, canH: .9, can0: door0.x0 - 1, can1: door0.x1 + 1 },
  canopy: cn ? { y: cn.y ?? colTop * .73, d0: .9, d1: .36, len: cn.len ?? 5 } : { y: 9.45, d0: .9, d1: .36, len: 5 },
  wall: g.dinding?.tebal ?? .15, A1: g.A1 || { x0: 1, x1: g.x0, z0: zs[0], z1: zs[zs.length - 1] + 30, xr: g.x0 / 2 }, B7: g.B7 || { z0: zs[zs.length - 1], z1: zs[zs.length - 1] + 30 },
  gate: PJ.site?.gate || { x0: xr - 5, x1: xr + 5 }, fenceH: PJ.site?.fenceH ?? 2.6,
};
export const rTop = (x) => P.rTopRidge - P.slope * Math.abs(x - P.xr);
export const sheetY = (x) => rTop(x) + 0.17;
// tapak gudang (F) dan pemetaan koordinat bingkai acuan KIG → proyek ini (dipakai untuk kamera, label, alat kerja)
const z0 = zs[0], z1 = zs[zs.length - 1], zf = axes[0].z;
export const F = { x0: g.x0, x1: g.x1, xr, z0, z1, zf, w: g.x1 - g.x0, l: z1 - z0, cx: (g.x0 + g.x1) / 2, cz: (z0 + z1) / 2, colTop, ridge: P.ridge, front: zf };
const sx = F.w / 21, sz = F.l / 30, sy = colTop / 13, su = Math.max(sx, sz);
export const KX = (x) => F.cx + (x - 29.5) * sx, KZ = (z) => F.cz + (z - 37) * sz, KY = (y) => y * sy;
export const KP = (p) => [KX(p[0]), KY(p[1]), KZ(p[2])];
export const KC = (p) => [F.cx + (p[0] - 29.5) * su, p[1] * su, F.cz + (p[2] - 37) * su]; // kamera: skala seragam
export const inNew = (x, y, z, denah) => x > P.x0 && x < P.x1 && z > (denah ? zf : z0) && z < z1 && y < sheetY(x);
export const LEGACY = PJ.mode === 'legacy-kig';
export const OPTS = PJ.opsi || [];
export const OPT0 = PJ.opsiAwal ?? (OPTS[0]?.k ?? '');
export const fmt = (v, d = 2) => (+v).toFixed(d).replace('.', ',');
export const pm = (v) => (v > 0 ? '+' : v < 0 ? '−' : '±') + fmt(Math.abs(v));
export const NAMA = M.nama || 'Gudang', PEMILIK = M.pemilik || '', ALAMAT = M.alamat || '', KOP = M.kop || 'PT Selaras Adhi Perkasa';
