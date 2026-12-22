// Builder ber-lightmap: tiap bidang mendapat petak sendiri di atlas (uv2 = aLm). Urutan dan ukuran deterministik, jadi
// pembangun di browser dan alat bake di node menghasilkan atlas yang sama persis.
import * as THREE from 'three';
import { Builder, V } from '../builder.js';
export class LMB extends Builder {
  constructor(size = 2048) { super(); this.S = size; this.rc = []; this.dens = 18; }
  b(mat) { const b = super.b(mat); b.l ||= []; return b; }
  _rect(b, i, uv, w, h) { this.rc.push({ b, i, uv, w: Math.max(w, 1e-3), h: Math.max(h, 1e-3), d: this.dens }); }
  quad(mat, p0, p1, p2, p3, uv) { super.quad(mat, p0, p1, p2, p3, uv); const b = this.b(mat); this._rect(b, b.k - 4, [0, 0, 1, 0, 1, 1, 0, 1], (p0.distanceTo(p1) + p2.distanceTo(p3)) / 2, (p0.distanceTo(p3) + p1.distanceTo(p2)) / 2); }
  tri(mat, a, b0, c) { super.tri(mat, a, b0, c); const b = this.b(mat), L = a.distanceTo(b0) || 1e-3, e = V().subVectors(b0, a).divideScalar(L), q = V().subVectors(c, a), u = q.dot(e), h = q.addScaledVector(e, -u).length(); const lo = Math.min(0, u), hi = Math.max(L, u), w = hi - lo; this._rect(b, b.k - 3, [-lo / w, 0, (L - lo) / w, 0, (u - lo) / w, 1], w, h); }
  extrude(mat, poly, p0, p1, U, W, caps = true, smooth = false) {
    if (!smooth) return super.extrude(mat, poly, p0, p1, U, W, caps, false);
    const b = this.b(mat), k0 = b.k; super.extrude(mat, poly, p0, p1, U, W, false, true); const n = poly.length, uv = []; let per = 0; for (let i = 0; i < n; i++) { const a = poly[i], q = poly[(i + 1) % n]; per += Math.hypot(a[0] - q[0], a[1] - q[1]); }
    for (let i = 0; i <= n; i++) uv.push(i / n, 0, i / n, 1); this._rect(b, k0, uv, per, p0.distanceTo(p1));
    if (caps) { const d0 = this.dens; this.dens = d0 * .6; const at = (p, o) => V(o.x + U.x * p[0] + W.x * p[1], o.y + U.y * p[0] + W.y * p[1], o.z + U.z * p[0] + W.z * p[1]); const up = V().crossVectors(U, W).dot(V().subVectors(p1, p0)) > 0; let ar = 0; for (let i = 0; i < n; i++) { const q = poly[(i + 1) % n]; ar += poly[i][0] * q[1] - q[0] * poly[i][1]; } const pl = (ar > 0) === up ? poly : poly.slice().reverse();
      for (const [o, f] of [[p1, 1], [p0, 0]]) { const c = V(); for (const p of pl) c.add(at(p, o)); c.divideScalar(n); const st = b.k, nn = V().subVectors(p1, p0).normalize().multiplyScalar(f ? 1 : -1); let r = 0; const uvc = [.5, .5]; this._v(b, c, nn, c.x, c.z); for (let i = 0; i < n; i++) { const q = at(pl[i], o); r = Math.max(r, q.distanceTo(c)); this._v(b, q, nn, q.x, q.z); const a = i / n * Math.PI * 2; uvc.push(.5 + .5 * Math.cos(a), .5 + .5 * Math.sin(a)); } for (let i = 0; i < n; i++) { const a = st + 1 + i, q = st + 1 + (i + 1) % n; f ? b.i.push(st, a, q) : b.i.push(st, q, a); } this._rect(b, st, uvc, r * 2, r * 2); } this.dens = d0; }
  }
  // kemas atlas: rak menurut tinggi, kepadatan diturunkan sampai muat
  pack() { const S = this.S, R = this.rc.map((r, i) => ({ r, i })); let k = 1; for (let it = 0; it < 60; it++, k *= .95) { for (const q of R) { q.w = Math.min(S - 2, Math.max(2, Math.ceil(q.r.w * q.r.d * k) + 1)); q.h = Math.min(S - 2, Math.max(2, Math.ceil(q.r.h * q.r.d * k) + 1)); q.t = q.h > q.w ? 1 : 0; q.a = q.t ? q.h : q.w; q.c = q.t ? q.w : q.h; }
      const L = R.slice().sort((a, b) => b.c - a.c || b.a - a.a || a.i - b.i); let x = 1, y = 1, rh = 0, ok = 1; for (const q of L) { if (x + q.a + 1 > S) { x = 1; y += rh + 1; rh = 0; } if (y + q.c + 1 > S) { ok = 0; break; } q.x = x; q.y = y; x += q.a + 1; rh = Math.max(rh, q.c); } if (ok) { this.k = k; this.fill = (y + rh) / S; break; } }
    for (const { r, x, y, a, c, t } of R) { const l = r.b.l, n = r.uv.length / 2; for (let j = 0; j < n; j++) { const u = t ? r.uv[j * 2 + 1] : r.uv[j * 2], v = t ? r.uv[j * 2] : r.uv[j * 2 + 1]; l[(r.i + j) * 2] = (x + .5 + u * (a - 1)) / S; l[(r.i + j) * 2 + 1] = (y + .5 + v * (c - 1)) / S; } } }
  done() { this.pack(); const out = []; for (const [k, b] of this.m) { const [key, mat] = k.split('|'), g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(b.p, 3)); const ni = new Int8Array(b.k * 4); for (let i = 0; i < b.k; i++) for (let c = 0; c < 3; c++) ni[i * 4 + c] = Math.round(b.n[i * 3 + c] * 127); g.setAttribute('normal', new THREE.BufferAttribute(ni, 4, true)); g.setAttribute('uv', new THREE.Float32BufferAttribute(b.u, 2)); const lm = new Uint16Array(b.k * 2); for (let i = 0; i < b.k * 2; i++) lm[i] = Math.round((b.l[i] || 0) * 65535); g.setAttribute('aLm', new THREE.BufferAttribute(lm, 2, true)); g.setIndex(b.k > 65535 ? new THREE.Uint32BufferAttribute(b.i, 1) : new THREE.Uint16BufferAttribute(b.i, 1)); out.push({ key, mat, g }); } return out; }
}
export { V };
