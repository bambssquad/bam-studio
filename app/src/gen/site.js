// Tapak generik dari PROJECT.json: pagar + gerbang, paving di luar tapak gudang, pos jaga, gudang/bangunan sebelah, saluran, marka.
import { PJ, P, F, rTop, fmt } from '../project.js';
import { Builder, V } from '../builder.js';
import { ShapeUtils, Vector2 } from 'three';
const Y = V(0, 1, 0), S = P.slope, CO = 1 / Math.hypot(1, S);
export const SITECATS = { eks: { n: 'Bangunan sekitar', c: '#9ad0ff' }, fas: { n: 'Fasilitas', c: '#ffd59e' }, pagar: { n: 'Pagar & gerbang', c: '#d0f0c0' }, blok: { n: 'Blok gudang lain (massa)', c: '#a9c1ff' }, lahan: { n: 'Lahan', c: '#cfc8b8' } };
export function buildSite(R) {
  const B = new Builder(); const K = (c) => c + '~'; const ST = PJ.site || {}, KT = PJ.konteks || {};
  const reg = (cat, name, rows, c, box, src = ['Layout Plan']) => { const id = R.add({ cat, opt: '', name, qty: 1, rows, src, c, box }); B.set({ key: K(cat), id, t: -1, kind: 0, base: 0 }); return id; };
  const shed = (nm, x0, x1, z0, z1, xr, ry, rows, o) => {
    const MW = o.m || { w: MW.w, z: MW.z, s: MW.s }; reg(o.cat || 'eks', nm, rows, [(x0 + x1) / 2, 9, z0 + 6], [x0, 0, z0, x1, ry, z1]);
    B.base = 13; const yr = (x) => ry - S * Math.abs(x - xr), sh = (x) => yr(x) + .135 / CO;
    B.base = 0; for (const w of o.walls) { B.wall(MW.w, ...w.l, .15, -.02, 6, w.h || []); const [ax, az, bx, bz] = w.l; const L = Math.hypot(bx - ax, bz - az), U = V((bx - ax) / L, 0, (bz - az) / L), N = w.n; const flip = V().crossVectors(U, Y).dot(N) < 0; const st = flip ? V(bx, 0, bz) : V(ax, 0, az), U2 = flip ? U.clone().negate() : U; st.addScaledVector(N, .08);
      B.ribs(MW.z, st, U2, Y, N, L, () => 5.92, w.g ? (u) => yr(st.x + U2.x * u) + .05 : () => w.top || 12.9, .25, .03, .008); B.bx('galv', Math.min(ax, bx) - .08, 5.96, Math.min(az, bz) - .08, Math.max(ax, bx) + .08, 5.98, Math.max(az, bz) + .08); }
    B.base = 13; for (let z = z0 + .3; z <= z1; z += (z1 - z0 - .6) / Math.round((z1 - z0) / 6)) { for (const x of o.cols) { B.ibeam(MW.s, V(x, 0, z), V(x, yr(x) - .25, z), .3, .15, .007, .009, V(1, 0, 0)); } B.ibeam(MW.s, V(xr, yr(xr) - .13, z), V(o.rx1, yr(o.rx1) - .13, z), .25, .125, .006, .009, Y); B.ibeam(MW.s, V(o.rx0, yr(o.rx0) - .13, z), V(xr, yr(xr) - .13, z), .25, .125, .006, .009, Y); }
    for (const sd of [1, -1]) { const xe = sd > 0 ? o.rx1 : o.rx0, run = Math.abs(xe - xr), up = V(sd * S, 1, 0).normalize(); for (let d = .05; d < run; d += 1.2) { const x = xr + sd * d; const c = V(x, yr(x), 0).addScaledVector(up, .066); B.bx('galv', c.x - .025, c.y - .06, z0 - .4, c.x + .025, c.y + .06, z1 + .4); }
      const L0 = z1 - z0 + 1.2, N = 12; B.ribs(MW.z, V(xe, sh(xe), z0 - .6), V(0, 0, 1), V(-sd, S, 0).normalize(), up, L0, () => 0, () => (run - .01) / CO, .25, .03, .01); }
    const y = sh(xr) + .04; B.extrude(MW.z, [[-.32, -.32 * S], [0, 0], [.32, -.32 * S], [.32, -.32 * S + .006], [0, .012], [-.32, -.32 * S + .006]], V(xr, y, z0 - .62), V(xr, y, z1 + .62), V(1, 0, 0), Y);
    // roof skylight + turbin
    for (let z = z0 + 5; z < z1; z += 9) for (const sd of [1, -1]) { const x = xr + sd * 4.2, up = V(sd * S, 1, 0).normalize(); B.plate('fibre', V(xr + sd * 2.2, sh(xr + sd * 2.2) + .05, z), V(xr + sd * 6.4, sh(xr + sd * 6.4) + .05, z), 1.0, .006, up); } };

  for (const s of KT.gudang || []) { const xr = s.ridgeX ?? (s.x0 + s.x1) / 2, ry = (s.h ?? 8) + .25 + S * Math.max(xr - s.x0, s.x1 - xr); const cols = [s.x0 + .2, s.x1 - .4];
    const walls = [{ l: [s.x0, s.z0, s.x1, s.z0], n: V(0, 0, -1), g: 1, h: [] }, { l: [s.x1, s.z0, s.x1, s.z1], n: V(1, 0, 0), top: (s.h ?? 8) - .1 }, { l: [s.x0, s.z1, s.x1, s.z1], n: V(0, 0, 1), g: 1 }, { l: [s.x0, s.z0, s.x0, s.z1], n: V(-1, 0, 0), top: (s.h ?? 8) - .1 }];
    shed(s.nama || 'Gudang sekitar', s.x0, s.x1, s.z0, s.z1, xr, ry, [['Ukuran', `${fmt(s.x1 - s.x0, 0)} × ${fmt(s.z1 - s.z0, 0)} m`], ['Status', s.status || 'eksisting']], { cols, rx0: s.x0 - .5, rx1: s.x1 + .5, walls, cat: s.baru ? 'blok' : 'eks', m: s.baru ? { w: 'plaster', z: 'zinc', s: 'steel' } : null }); }
  const hut = (cat, nm, x0, x1, z0, z1, h, rows, ops) => { reg(cat, nm, rows, [(x0 + x1) / 2, h + .3, (z0 + z1) / 2], [x0, 0, z0, x1, h + .4, z1]);
    const side = { n: [x0, z0, x1, z0, V(0, 0, -1)], s: [x0, z1, x1, z1, V(0, 0, 1)], w: [x0, z0, x0, z1, V(-1, 0, 0)], e: [x1, z0, x1, z1, V(1, 0, 0)] };
    for (const [k, [ax, az, bx, bz, n]] of Object.entries(side)) { const hs = (ops[k] || []).map(o => ({ s0: o[1], s1: o[1] + o[2], y0: o[0] === 'd' || o[0] === 'r' ? -.2 : o[3], y1: o[4], k: o[0] })); if (!ops['no' + k]) B.wall('plasterW', ax, az, bx, bz, .15, -.02, h, hs);
      const U = V(bx - ax, 0, bz - az).normalize(); for (const o of hs) { const a = V(ax, 0, az).addScaledVector(U, o.s0), b = V(ax, 0, az).addScaledVector(U, o.s1), lo = Math.max(0, o.y0), q = .03; const bar = (p, r, y0, y1) => B.bx('frame', Math.min(p.x, r.x) - Math.abs(n.x) * .05, y0, Math.min(p.z, r.z) - Math.abs(n.z) * .05, Math.max(p.x, r.x) + Math.abs(n.x) * .05, y1, Math.max(p.z, r.z) + Math.abs(n.z) * .05);
        const e = U.clone().multiplyScalar(.05); bar(a, a.clone().add(e), lo, o.y1); bar(b.clone().sub(e), b, lo, o.y1); bar(a, b, o.y1 - .05, o.y1); if (o.k === 'w') { bar(a, b, lo, lo + .05); const m = a.clone().lerp(b, .5); bar(m.clone().sub(e.clone().multiplyScalar(.4)), m.clone().add(e.clone().multiplyScalar(.4)), lo, o.y1); }
        const g = (mat, t) => B.bx(mat, Math.min(a.x, b.x) - Math.abs(n.x) * t + (n.x ? 0 : .04), lo + .04, Math.min(a.z, b.z) - Math.abs(n.z) * t + (n.z ? 0 : .04), Math.max(a.x, b.x) + Math.abs(n.x) * t - (n.x ? 0 : .04), o.y1 - .04, Math.max(a.z, b.z) + Math.abs(n.z) * t - (n.z ? 0 : .04)); if (o.k === 'w') g('glass', .006); else if (o.k === 'd') g('doorW', .02); else { const L = o.s1 - o.s0 - .08; const flip = V().crossVectors(U, Y).dot(n) < 0; const st = (flip ? b : a).clone().addScaledVector(flip ? U : U, flip ? -.04 : .04).addScaledVector(n, -.02); B.ribs('galv', V(st.x, .02, st.z), Y, flip ? U.clone().negate() : U, n, o.y1 - .06, () => 0, () => L, .1, .02, .004); } } }
    const ov = ops.ov ?? .45; B.cbx('plasterW', x0 - ov, h, z0 - ov, x1 + ov, h + .12, z1 + ov, .01); B.cbx('plasterW', x0 - ov, h + .12, z0 - ov, x1 + ov, h + .42, z0 - ov + .1, .01); B.cbx('plasterW', x0 - ov, h + .12, z1 + ov - .1, x1 + ov, h + .42, z1 + ov, .01); B.cbx('plasterW', x0 - ov, h + .12, z0 - ov + .1, x0 - ov + .1, h + .42, z1 + ov - .1, .01); B.cbx('plasterW', x1 + ov - .1, h + .12, z0 - ov + .1, x1 + ov, h + .42, z1 + ov - .1, .01); B.bx('concrete', x0 - .3, -.05, z0 - .3, x1 + .3, .02, z1 + .3); };

  for (const h of KT.bangunan || []) hut(h.fas ? 'fas' : 'eks', h.nama || 'Bangunan', h.x0, h.x1, h.z0, h.z1, h.h ?? 3.4, [['Ukuran', `${fmt(h.x1 - h.x0)} × ${fmt(h.z1 - h.z0)} m`]], h.bukaan || { n: [['w', .6, 1.6, .9, 2.2], ['d', Math.max(.2, (h.x1 - h.x0) / 2 - .45), .9, 0, 2.1]] });
  const SW = P.site.w, SD = P.site.d, G = P.gate, H = P.fenceH;
  if (ST.pos !== false) { const g0 = G.x0, px1 = g0 - .6, px0 = px1 - 3; if (px0 > 1) hut('fas', 'Pos jaga', px0, px1, 1, 4, 3, [['Ukuran', '3 × 3 m'], ['Posisi', 'di samping gerbang']], { e: [['d', .4, .9, 0, 2.1], ['w', 1.6, 1.1, .9, 2.2]], n: [['w', .9, 1.4, .9, 2.2]] }); }
  // zona permukaan & massa dari layout (poligon nyata, boleh berlubang)
  const MM = { grassBlock: 'grass', drain: 'steelOld' }; const area = (r) => { let a = 0; for (let i = 0, j = r.length - 1; i < r.length; j = i++) a += (r[j][0] + r[i][0]) * (r[j][1] - r[i][1]); return Math.abs(a) / 2; };
  const bb = (L, y0, y1) => { const P_ = L.flatMap(p => p.o); const xs = P_.map(q => q[0]), zs = P_.map(q => q[1]); return [Math.min(...xs), y0, Math.min(...zs), Math.max(...xs), y1, Math.max(...zs)]; };
  const fill = (mat, p, y) => { const c = p.o.map(q => new Vector2(q[0], q[1])), hs = (p.h || []).map(h => h.map(q => new Vector2(q[0], q[1]))), all = [c, ...hs].flat();
    for (const [a, b, d] of ShapeUtils.triangulateShape(c, hs)) { const A = V(all[a].x, y, all[a].y), Bv = V(all[b].x, y, all[b].y), D = V(all[d].x, y, all[d].y); if ((Bv.x - A.x) * (D.z - A.z) - (Bv.z - A.z) * (D.x - A.x) > 0) B.tri(mat, A, D, Bv); else B.tri(mat, A, Bv, D); } };
  for (const z of ST.zona || []) { const L = z.p; const ar = L.reduce((s, p) => s + area(p.o) - (p.h || []).reduce((t, h) => t + area(h), 0), 0); const b = bb(L, z.y - .05, z.y);
    reg('lahan', z.n || 'Lahan', [['Luas', fmt(ar, 0) + ' m²'], ['Sumber', ST.sumber || 'Layout Plan']], [(b[0] + b[3]) / 2, .2, (b[2] + b[5]) / 2], b); for (const p of L) fill(MM[z.mat] || z.mat, p, z.y); }
  for (const m of ST.massa || []) { const b = bb(m.p, m.y0, m.y1); reg(/^pagar/i.test(m.n || '') ? 'pagar' : 'fas', m.n || 'Massa', [['Tinggi', fmt(m.y1 - m.y0) + ' m'], ['Sumber', ST.sumber || 'Layout Plan']], [(b[0] + b[3]) / 2, m.y1, (b[2] + b[5]) / 2], b);
    for (const p of m.p) { fill(m.mat, p, m.y1); for (const r of [p.o, ...(p.h || [])]) for (let i = 0; i < r.length; i++) { const a = r[i], c = r[(i + 1) % r.length]; const q = [V(a[0], m.y0, a[1]), V(c[0], m.y0, c[1]), V(c[0], m.y1, c[1]), V(a[0], m.y1, a[1])]; B.quad(m.mat, ...q); B.quad(m.mat, q[1], q[0], q[3], q[2]); } } }
  // pagar
  if (ST.pagar !== false) { reg('pagar', 'Pagar batas tapak', [['Tapak', `${fmt(SW)} × ${fmt(SD)} m`], ['Tinggi', fmt(H) + ' m' + (ST.fenceH ? '' : ' (asumsi)')]], [SW / 2, H / 2, 0], [0, 0, 0, SW, H, SD]);
    const fen = (ax, az, bx, bz) => { if (Math.hypot(bx - ax, bz - az) < .3) return; B.wall('plasterW', ax, az, bx, bz, .15, -.1, H); const L = Math.hypot(bx - ax, bz - az), n = Math.max(1, Math.round(L / 3)); for (let i = 0; i <= n; i++) { const x = ax + (bx - ax) * i / n, z = az + (bz - az) * i / n; B.cbx('plasterW', x - .16, -.1, z - .16, x + .16, H + .12, z + .16, .01); } B.cbx('concrete', Math.min(ax, bx) - .1, H, Math.min(az, bz) - .1, Math.max(ax, bx) + .1, H + .06, Math.max(az, bz) + .1, .01); };
    fen(0, 0, G.x0 - .3, 0); fen(G.x1 + .3, 0, SW, 0); fen(0, 0, 0, SD); fen(0, SD, SW, SD); fen(SW, 0, SW, SD);
    for (const x of [G.x0 - .35, G.x1 + .35]) { B.cbx('plasterW', x - .3, -.1, -.3, x + .3, 3.4, .3, .02); B.cbx('concrete', x - .36, 3.4, -.36, x + .36, 3.5, .36, .02); } B.bx('steel', G.x0 - (G.x1 - G.x0) / 2 - .2, -.02, .33, G.x1 + .2, .012, .39); }
  if (ST.halaman !== false) {
  // lahan: paving di luar tapak gudang (supaya tanah urug terlihat saat konstruksi)
  reg('lahan', 'Halaman', [['Muka tanah', '±0,00'], ['Penutup', ST.penutup || 'paving (asumsi)']], [SW / 2, 0, F.zf / 2], [0, -.1, 0, SW, 0, SD]);
  const pv = (x0, z0, x1, z1) => { if (x1 - x0 < .05 || z1 - z0 < .05) return; B.quad('paving', V(x0, -.03, z1), V(x1, -.03, z1), V(x1, -.03, z0), V(x0, -.03, z0)); };
  const fx0 = F.x0 - .02, fx1 = F.x1 + .02, fz0 = F.zf - .1, fz1 = F.z1 + .1; const occ = [...(KT.gudang || []), ...(KT.bangunan || [])];
  const cut = (x0, z0, x1, z1) => { // potong kotak bangunan sekitar dari paving (sederhana: hanya lewati kalau tumpang tindih penuh)
    for (const o of occ) if (o.x0 <= x0 && o.x1 >= x1 && o.z0 <= z0 && o.z1 >= z1) return; pv(x0, z0, x1, z1); };
  cut(0, 0, SW, fz0); cut(0, fz1, SW, SD); cut(0, fz0, fx0, fz1); cut(fx1, fz0, SW, fz1);
  for (const o of KT.gudang || []) B.quad('floorOld', V(o.x0, -.01, o.z1), V(o.x1, -.01, o.z1), V(o.x1, -.01, o.z0), V(o.x0, -.01, o.z0));
  // saluran depan
  { const a = .12, b = .42, c = 1.2, d = SD - .4; B.bx('concrete', a - .08, -.3, c, a, 0, d); B.bx('concrete', b, -.3, c, b + .08, 0, d); for (let z = c; z < d; z += .6) B.bx('steelOld', a, -.03, z, b, -.01, z + .5); }
  }
  // marka lantai gudang
  B.set({ key: 'markaIn~' }); const yy = .004, xa = F.xr - F.w * .14, xb = F.xr + F.w * .14; for (const x of [xa, xb]) B.quad('markY', V(x, yy, F.z1 - 1), V(x + .1, yy, F.z1 - 1), V(x + .1, yy, F.z0 + 1.5), V(x, yy, F.z0 + 1.5));
  return B.done();
}
export function gateLeaf(id) { const B = new Builder(); B.set({ key: 'gate', id, t: -1 }); const w = (P.gate.x1 - P.gate.x0) / 2 + .02, h = 2.5; for (const x of [0, w / 2 - .03, w - .06]) B.bx('gateP', x, .08, -.03, x + .06, h, .03); for (const y of [.08, 1.0, h - .06]) B.bx('gateP', 0, y, -.032, w, y + .06, .032); for (let x = .12; x < w - .1; x += .125) B.bx('gateP', x, .12, -.012, x + .022, h + .12, .012); B.bx('gateP', .06, .14, -.006, w - .06, 1.0, .006); for (const x of [.6, w - .6]) B.rod('galv', V(x, .05, -.03), V(x, .05, .03), .06, 14, true); return B.done(); }
