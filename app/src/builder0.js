import * as THREE from 'three';
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const _a = V(), _b = V(), _n = V();
class Bucket {
  constructor() { this.p = []; this.n = []; this.u = []; this.i = []; this.id = []; this.an = []; this.c = []; this.fn = []; this.k = 0; }
}
// Registry elemen: id -> {cat,name,spec...}
export class Registry {
  constructor() { this.items = [null]; this.cats = {}; }
  add(o) { const id = this.items.length; o.id = id; this.items.push(o); (this.cats[o.cat] ||= []).push(id); return id; }
}
export class Builder {
  constructor() { this.m = new Map(); this.id = 0; this.t = 0; this.kind = 0; this.base = 0; this.ao = 1; this.key = ''; this.F = null; }
  // set state: kategori, id elemen, waktu bangun t, jenis animasi, y dasar
  set(o) { Object.assign(this, o); return this; }
  b(mat) { const k = this.key + '|' + mat; let b = this.m.get(k); if (!b) this.m.set(k, b = new Bucket()); return b; }
  _v(b, p, n, u, v) { b.p.push(p.x, p.y, p.z); b.n.push(n.x, n.y, n.z); b.u.push(u, v); b.id.push(this.id); b.an.push(this.t, this.kind, this.base); const F = this.F || n; b.fn.push(F.x * 127, F.y * 127, F.z * 127, 0); return b.k++; }
  quad(mat, p0, p1, p2, p3, uv) { // ccw
    const b = this.b(mat); _n.copy(_a.subVectors(p1, p0)).cross(_b.subVectors(p3, p0)); if (_n.lengthSq() < 1e-14) _n.copy(_a.subVectors(p2, p1)).cross(_b.subVectors(p3, p1));
    _n.normalize(); const n = _n.clone();
    let U; if (uv) U = uv; else {
      const ax = Math.abs(n.x), ay = Math.abs(n.y), az = Math.abs(n.z);
      const f = ay > .7 ? (p) => [p.x, p.z] : ax > az ? (p) => [p.z, p.y] : (p) => [p.x, p.y]; U = [f(p0), f(p1), f(p2), f(p3)].flat();
    }
    const i = this._v(b, p0, n, U[0], U[1]); this._v(b, p1, n, U[2], U[3]); this._v(b, p2, n, U[4], U[5]); this._v(b, p3, n, U[6], U[7]);
    b.i.push(i, i + 1, i + 2, i, i + 2, i + 3);
  }
  tri(mat, p0, p1, p2) { const b = this.b(mat); const n = _a.subVectors(p1, p0).cross(_b.subVectors(p2, p0)).normalize().clone();
    const ax = Math.abs(n.x), ay = Math.abs(n.y), az = Math.abs(n.z), f = ay > .7 ? (p) => [p.x, p.z] : ax > az ? (p) => [p.z, p.y] : (p) => [p.x, p.y];
    const i = this._v(b, p0, n, ...f(p0)); this._v(b, p1, n, ...f(p1)); this._v(b, p2, n, ...f(p2)); b.i.push(i, i + 1, i + 2); }
  // box min/max
  bx(mat, x0, y0, z0, x1, y1, z1) {
    const a = V(x0, y0, z0), b = V(x1, y0, z0), c = V(x1, y1, z0), d = V(x0, y1, z0), e = V(x0, y0, z1), f = V(x1, y0, z1), g = V(x1, y1, z1), h = V(x0, y1, z1);
    this.quad(mat, e, f, g, h); this.quad(mat, b, a, d, c); this.quad(mat, f, b, c, g); this.quad(mat, a, e, h, d); this.quad(mat, h, g, c, d); this.quad(mat, a, b, f, e);
  }
  // kotak dengan sisi dipinggul (chamfer) untuk highlight tepi
  cbx(mat, x0, y0, z0, x1, y1, z1, r = .01) {
    const s = new THREE.Shape(); s.moveTo(x0 + r, z0); s.lineTo(x1 - r, z0); s.lineTo(x1, z0 + r); s.lineTo(x1, z1 - r); s.lineTo(x1 - r, z1); s.lineTo(x0 + r, z1); s.lineTo(x0, z1 - r); s.lineTo(x0, z0 + r);
    this.extrude(mat, s.getPoints().slice(0, 8).map(p => [p.x, p.y]), V(0, y0, 0), V(0, y1, 0), V(1, 0, 0), V(0, 0, 1));
  }
  // extrude poligon tertutup [[u,v]...] dari p0 ke p1; basis U,V
  extrude(mat, poly, p0, p1, U, W, caps = true, smooth = false) {
    const len = p0.distanceTo(p1), dir = V().subVectors(p1, p0).normalize();
    let ar = 0; for (let i = 0; i < poly.length; i++) { const q = poly[(i + 1) % poly.length]; ar += poly[i][0] * q[1] - q[0] * poly[i][1]; }
    const right = V().crossVectors(U, W).dot(dir) > 0; let pl = poly; if ((ar > 0) !== right) pl = poly.slice().reverse();
    const at = (p, o) => V(o.x + U.x * p[0] + W.x * p[1], o.y + U.y * p[0] + W.y * p[1], o.z + U.z * p[0] + W.z * p[1]);
    let per = 0; const n = pl.length;
    if (smooth) { const b = this.b(mat), st = b.k; for (let i = 0; i <= n; i++) { const p = pl[i % n], a = pl[(i - 1 + n) % n], c = pl[(i + 1) % n]; const tx = c[0] - a[0], ty = c[1] - a[1], l = Math.hypot(tx, ty) || 1; const s = right ? 1 : -1;
        const nn = V().addScaledVector(U, s * ty / l).addScaledVector(W, -s * tx / l); if (!right) nn.negate(); const qq = at(p, p0); const ctr = p0; if (nn.dot(V().subVectors(qq, ctr)) < 0) nn.negate();
        this._v(b, qq, nn, per, 0); this._v(b, at(p, p1), nn, per, len); if (i < n) { const q = pl[(i + 1) % n]; per += Math.hypot(q[0] - p[0], q[1] - p[1]); } }
      for (let i = 0; i < n; i++) { const a = st + i * 2; b.i.push(a, a + 2, a + 3, a, a + 3, a + 1); } }
    else for (let i = 0; i < n; i++) { const a = pl[i], c = pl[(i + 1) % n], l = Math.hypot(c[0] - a[0], c[1] - a[1]); if (l < 1e-6) continue; this.quad(mat, at(a, p0), at(c, p0), at(c, p1), at(a, p1), [per, 0, per + l, 0, per + l, len, per, len]); per += l; }
    if (caps) { const c = pl.map(p => new THREE.Vector2(p[0], p[1])); const T = THREE.ShapeUtils.triangulateShape(c, []); for (const t of T) { let [a, b2, d] = t; const A = [pl[a], pl[b2], pl[d]]; const s = (A[1][0] - A[0][0]) * (A[2][1] - A[0][1]) - (A[2][0] - A[0][0]) * (A[1][1] - A[0][1]); const up = (s > 0) === (V().crossVectors(U, W).dot(dir) > 0);
        const [x, y, z] = up ? A : [A[0], A[2], A[1]]; this.tri(mat, at(x, p1), at(y, p1), at(z, p1)); this.tri(mat, at(x, p0), at(z, p0), at(y, p0)); } }
  }
  frame(p0, p1, up) { const d = V().subVectors(p1, p0).normalize(); const U = V().crossVectors(d, up); if (U.lengthSq() < 1e-8) U.set(1, 0, 0); U.normalize(); const W = V().crossVectors(U, d).normalize(); return [U, W]; }
  // profil I: h arah W(up), b arah U
  ibeam(mat, p0, p1, h, b, tw, tf, up) { const [U, W] = this.frame(p0, p1, up), H = h / 2, B = b / 2, t = tw / 2;
    this.extrude(mat, [[-B, -H], [B, -H], [B, -H + tf], [t, -H + tf], [t, H - tf], [B, H - tf], [B, H], [-B, H], [-B, H - tf], [-t, H - tf], [-t, -H + tf], [-B, -H + tf]], p0, p1, U, W); }
  // kanal C berbibir (CNP): h arah W, buka ke +U*s
  cbeam(mat, p0, p1, h, b, lip, t, up, s = 1) { const [U0, W] = this.frame(p0, p1, up), U = U0.clone().multiplyScalar(s), H = h / 2;
    this.extrude(mat, [[0, -H], [b, -H], [b, -H + lip], [b - t, -H + lip], [b - t, -H + t], [t, -H + t], [t, H - t], [b - t, H - t], [b - t, H - lip], [b, H - lip], [b, H], [0, H]], p0, p1, U, W); }
  lbeam(mat, p0, p1, a, t, up, s = 1) { const [U0, W] = this.frame(p0, p1, up), U = U0.clone().multiplyScalar(s); this.extrude(mat, [[0, 0], [a, 0], [a, t], [t, t], [t, a], [0, a]], p0, p1, U, W); }
  rod(mat, p0, p1, r, seg = 6, caps = false) { const [U, W] = this.frame(p0, p1, Math.abs(p1.y - p0.y) > .9 * p0.distanceTo(p1) ? V(0, 0, 1) : V(0, 1, 0)); const pl = []; for (let i = 0; i < seg; i++) { const a = i / seg * Math.PI * 2; pl.push([Math.cos(a) * r, Math.sin(a) * r]); } this.extrude(mat, pl, p0, p1, U, W, caps, true); }
  // pelat miring: p0->p1 sepanjang arah, lebar w arah U, tebal t arah W
  plate(mat, p0, p1, w, t, up) { const [U, W] = this.frame(p0, p1, up); this.extrude(mat, [[-w / 2, -t / 2], [w / 2, -t / 2], [w / 2, t / 2], [-w / 2, t / 2]], p0, p1, U, W); }
  // lembaran bergelombang. o: titik awal, U: arah profil, R: arah rusuk, N: normal luar. v0(u), v1(u) batas sepanjang rusuk
  ribs(mat, o, U, R, N, len, v0, v1, pitch = .2, depth = .035, th = .012) {
    const prof = []; const a = pitch; const n = Math.ceil(len / a);
    for (let i = 0; i < n; i++) { const s = i * a; prof.push([s, 0], [s + a * .56, 0], [s + a * .68, depth], [s + a * .88, depth]); } prof.push([n * a, 0]);
    const cut = []; for (const p of prof) { if (p[0] <= len + 1e-6) cut.push(p); else { const q = cut[cut.length - 1]; const f = (len - q[0]) / (p[0] - q[0]); if (f > 1e-4) cut.push([len, q[1] + (p[1] - q[1]) * f]); break; } }
    const at = (u, v, d) => V(o.x + U.x * u + R.x * v + N.x * d, o.y + U.y * u + R.y * v + N.y * d, o.z + U.z * u + R.z * v + N.z * d);
    const Nm = N.clone().negate(); this.F = N; const flip = V().crossVectors(U, R).dot(N) < 0; const Q = (a, b, c, d, uv) => flip ? this.quad(mat, b, a, d, c, [uv[2], uv[3], uv[0], uv[1], uv[6], uv[7], uv[4], uv[5]]) : this.quad(mat, a, b, c, d, uv);
    for (let i = 0; i < cut.length - 1; i++) { const [u0, d0] = cut[i], [u1, d1] = cut[i + 1]; const a0 = v0(u0), a1 = v0(u1), b0 = v1(u0), b1 = v1(u1); if (b0 - a0 < .002 && b1 - a1 < .002) continue; const uv = [u0, a0, u1, a1, u1, b1, u0, b0];
      Q(at(u0, a0, d0), at(u1, a1, d1), at(u1, b1, d1), at(u0, b0, d0), uv); this.F = Nm; Q(at(u1, a1, d1 - th), at(u0, a0, d0 - th), at(u0, b0, d0 - th), at(u1, b1, d1 - th), uv); this.F = N;
      Q(at(u0, a0, d0 - th), at(u1, a1, d1 - th), at(u1, a1, d1), at(u0, a0, d0), uv); Q(at(u0, b0, d0), at(u1, b1, d1), at(u1, b1, d1 - th), at(u0, b0, d0 - th), uv); }
    this.F = N; const [e0] = cut, e1 = cut[cut.length - 1]; for (const [e, s] of [[e0, 0], [e1, 1]]) { const f = [at(e[0], v0(e[0]), e[1]), at(e[0], v0(e[0]), e[1] - th), at(e[0], v1(e[0]), e[1] - th), at(e[0], v1(e[0]), e[1])]; const uv = [0, 0, .01, 0, .01, 1, 0, 1]; s ? Q(f[1], f[0], f[3], f[2], uv) : Q(f[0], f[1], f[2], f[3], uv); }
    this.F = null; }
  // dinding lurus dgn bukaan: dari (a) ke (b) bidang xz, tebal t ke arah N, tinggi y0..y1, holes [{s0,s1,y0,y1}]
  wall(mat, ax, az, bx, bz, t, y0, y1, holes = [], top) {
    const L = Math.hypot(bx - ax, bz - az), U = V((bx - ax) / L, 0, (bz - az) / L), N = V(-U.z, 0, U.x); const O = V(ax, 0, az).addScaledVector(N, -t / 2);
    const xs = [0, L]; for (const h of holes) xs.push(h.s0, h.s1); xs.sort((a, b) => a - b);
    const ab = (s0, s1, lo, hi) => { if (s1 - s0 < 1e-4 || hi - lo < 1e-4) return; const pt = (s, y, d) => V(O.x + U.x * s + N.x * d, y, O.z + U.z * s + N.z * d); const a = pt(s0, lo, 0), b = pt(s1, lo, 0), c = pt(s1, hi, 0), d = pt(s0, hi, 0), e = pt(s0, lo, t), f = pt(s1, lo, t), g = pt(s1, hi, t), h = pt(s0, hi, t);
      this.quad(mat, e, f, g, h, [s0, lo, s1, lo, s1, hi, s0, hi]); this.quad(mat, b, a, d, c, [s1, lo, s0, lo, s0, hi, s1, hi]); this.quad(mat, f, b, c, g, [0, lo, t, lo, t, hi, 0, hi]); this.quad(mat, a, e, h, d, [0, lo, t, lo, t, hi, 0, hi]); this.quad(mat, h, g, c, d); this.quad(mat, a, b, f, e); };
    for (let i = 0; i < xs.length - 1; i++) { const s0 = xs[i], s1 = xs[i + 1], m = (s0 + s1) / 2; const hs = holes.filter(h => m > h.s0 && m < h.s1).sort((a, b) => a.y0 - b.y0); let y = y0; for (const h of hs) { ab(s0, s1, y, h.y0); y = h.y1; } ab(s0, s1, y, y1); }
  }
  // gabungkan jadi geometri per key|mat
  done() { const out = []; for (const [k, b] of this.m) { const [key, mat] = k.split('|'); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(b.p, 3));
      const ni = new Int8Array(b.k * 4); for (let i = 0; i < b.k; i++) { ni[i * 4] = Math.round(b.n[i * 3] * 127); ni[i * 4 + 1] = Math.round(b.n[i * 3 + 1] * 127); ni[i * 4 + 2] = Math.round(b.n[i * 3 + 2] * 127); } g.setAttribute('normal', new THREE.BufferAttribute(ni, 4, true));
      g.setAttribute('aFn', new THREE.BufferAttribute(new Int8Array(b.fn), 4, true)); g.setAttribute('uv', new THREE.Float32BufferAttribute(b.u, 2)); g.setAttribute('aId', new THREE.Float32BufferAttribute(b.id, 1)); g.setAttribute('aAnim', new THREE.Float32BufferAttribute(b.an, 3)); g.setIndex(b.k > 65535 ? new THREE.Uint32BufferAttribute(b.i, 1) : new THREE.Uint16BufferAttribute(b.i, 1)); out.push({ key, mat, g }); } return out; }
}
export { V };
