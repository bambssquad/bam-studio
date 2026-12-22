// Alat bantu muka kompleks: huruf/logo timbul, kotak relatif muka, poligon datar.
import { ShapeUtils, Vector2 } from 'three';
import { KOM } from '../kunit.js';
import { V } from '../builder.js';
export const Y = V(0, 1, 0);
const luas = (r) => { let a = 0; for (let i = 0, j = r.length - 1; i < r.length; j = i++) a += r[j][0] * r[i][1] - r[i][0] * r[j][1]; return a / 2; };
// poligon timbul L=[{o,h}] di bidang (U kanan, W atas), N = U×W arah luar; sx,sy skala; d0..d1 tebal sepanjang N (d1 = muka). d0 null = datar tanpa sisi
export function timbul(B, mat, L, O, U, W, N, sx, sy, d1, d0 = null) {
  const at = (p, k) => V(O.x + U.x * p[0] * sx + W.x * p[1] * sy + N.x * k, O.y + U.y * p[0] * sx + W.y * p[1] * sy + N.y * k, O.z + U.z * p[0] * sx + W.z * p[1] * sy + N.z * k);
  for (const q of L) { const R = [q.o, ...(q.h || [])].map((r, i) => (luas(r) > 0) === (i === 0) ? r : r.slice().reverse()); const all = R.flat();
    for (const [a, b, c] of ShapeUtils.triangulateShape(R[0].map(p => new Vector2(p[0], p[1])), R.slice(1).map(r => r.map(p => new Vector2(p[0], p[1]))))) { const A = all[a], Q = all[b], C = all[c]; const s = (Q[0] - A[0]) * (C[1] - A[1]) - (Q[1] - A[1]) * (C[0] - A[0]); s > 0 ? B.tri(mat, at(A, d1), at(Q, d1), at(C, d1)) : B.tri(mat, at(A, d1), at(C, d1), at(Q, d1)); }
    if (d0 != null) for (const r of R) for (let i = 0; i < r.length; i++) { const a = r[i], b = r[(i + 1) % r.length]; if (Math.hypot(a[0] - b[0], a[1] - b[1]) < 1e-5) continue; B.quad(mat, at(a, d0), at(b, d0), at(b, d1), at(a, d1)); } } }
export const lebar = (s, h, sp = 0) => [...s].reduce((t, c) => t + (KOM.huruf[c] ? KOM.huruf[c].w : .35) * h, 0) + sp * (s.length - 1);
// tulisan berpusat di C (tengah lebar, garis dasar); h tinggi, kx = faktor lebar
export function tulis(B, mat, s, C, U, W, N, h, d1, d0 = null, sp = 0, kx = 1) { let u = -lebar(s, h * kx, sp) / 2; for (const c of s) { const g = KOM.huruf[c]; if (g) timbul(B, mat, g.p, V(C.x + U.x * u, C.y + U.y * u, C.z + U.z * u), U, W, N, h * kx, h, d1, d0); u += (g ? g.w : .35) * h * kx + sp; } }
// logo INScom lebar w berpusat di C (titik tengah logo)
export function logo(B, C, U, N, w, d1, d0) { const L = KOM.logo, O = V(C.x - U.x * w / 2, C.y - L.a * w / 2, C.z - U.z * w / 2); timbul(B, 'biruI', L.b, O, U, Y, N, w, w, d1, d0); timbul(B, 'oranyeI', L.o, O, U, Y, N, w, w, d1, d0); }
// muka bangunan: O kiri-bawah dilihat dari luar, U ke kanan, N ke luar; kotak [s0,s1]×[y0,y1]×[d0,d1]
export const muka = (O, U, N) => ({ O, U, N, p: (s, y, d) => V(O.x + U.x * s + N.x * d, O.y + y, O.z + U.z * s + N.z * d) });
export function kotak(B, f, mat, s0, s1, y0, y1, d0, d1) { const a = f.p(s0, y0, d0), b = f.p(s1, y1, d1); B.bx(mat, Math.min(a.x, b.x), Math.min(a.y, b.y), Math.min(a.z, b.z), Math.max(a.x, b.x), Math.max(a.y, b.y), Math.max(a.z, b.z)); }
// panel ACP dengan nat 14 mm di atas rangka gelap
export function panel(B, f, mat, s0, s1, y0, y1, ps, py, d = 0) { const n = Math.max(1, Math.round((s1 - s0) / ps)), m = Math.max(1, Math.round((y1 - y0) / py)), g = .007; kotak(B, f, 'frame', s0 + .004, s1 - .004, y0 + .004, y1 - .004, d - .2, d - .035); for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) kotak(B, f, mat, s0 + (s1 - s0) * i / n + g, s0 + (s1 - s0) * (i + 1) / n - g, y0 + (y1 - y0) * j / m + g, y0 + (y1 - y0) * (j + 1) / m - g, d - .035, d); }
export const datar = (B, mat, x0, z0, x1, z1, y) => B.quad(mat, V(x0, y, z1), V(x1, y, z1), V(x1, y, z0), V(x0, y, z0));
// offset poligon (urutan CCW di bidang x,z dilihat dari atas = arah apa pun) sejauh d ke luar
export function lebarkan(P, d) { const n = P.length, s = luas(P) > 0 ? 1 : -1, L = P.map((a, i) => { const b = P[(i + 1) % n], l = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = s * (b[1] - a[1]) / l, nz = -s * (b[0] - a[0]) / l; return [a[0] + nx * d, a[1] + nz * d, (b[0] - a[0]) / l, (b[1] - a[1]) / l]; });
  return P.map((_, i) => { const [ax, az, au, av] = L[(i + n - 1) % n], [bx, bz, bu, bv] = L[i]; const D = au * bv - av * bu; if (Math.abs(D) < 1e-6) return [bx, bz]; const t = ((bx - ax) * bv - (bz - az) * bu) / D; return [ax + au * t, az + av * t]; }); }
// kotak pada muka miring (basis f.U/f.N sembarang)
export function kotakM(B, f, mat, s0, s1, y0, y1, d0, d1) { const p = f.p, a = p(s0, y0, d1), b = p(s1, y0, d1), c = p(s1, y1, d1), d = p(s0, y1, d1), e = p(s0, y0, d0), g = p(s1, y0, d0), h = p(s1, y1, d0), i = p(s0, y1, d0); B.quad(mat, a, b, c, d); B.quad(mat, g, e, i, h); B.quad(mat, b, g, h, c); B.quad(mat, e, a, d, i); B.quad(mat, d, c, h, i); B.quad(mat, e, g, b, a); }
