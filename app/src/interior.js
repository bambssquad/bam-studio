// Isi 24 gudang sesuai fungsi + kehidupan tapak (truk, forklift, pekerja) + parkir LOD.
import * as THREE from 'three';
import { KU, KOM, FK, ucx, uz, uL } from './kunit.js';
import { PJ } from './project.js';
import { patch } from './mats.js';
import { prefabs, setM, mb, group, signMat } from './interior_pf.js';
import { layout } from './interior_layout.js';

const HBY = 6.2;
// lampu highbay: 2 baris tiap 12 m -> [x, y, z, kode unit]
export const HB_ALL = KU.flatMap(u => { const o = []; for (let s = 6; s < uL(u) - 2; s += 12) for (const d of [-5.75, 5.75]) o.push([ucx(u) + d, HBY, uz(u, s), u.k]); return o; });

let PK = null; // blok parkir
export function parkir(A, ctx) {
  if (PK) return PK; PK = []; const P = PJ.site?.parkir; if (!P) return PK; setM(ctx.M || {});
  if (!A.lib.i_motoB) prefabs(A.lib);
  const full = (ctx.tier === 'low') ? 22 : 40;
  for (const [n, list, prox] of [['motorbike', P.motor || [], ['i_motoB', 'i_motoD']], ['car', P.mobil || [], ['i_carB', 'i_carD']]]) {
    const cell = new Map(); for (const it of list) { const k = Math.floor(it[0] / 18) + ',' + Math.floor(it[2] / 18); (cell.get(k) || cell.set(k, []).get(k)).push(it); }
    for (const L of cell.values()) { const hi = new THREE.Group(), lo = new THREE.Group(); A.out.add(hi, lo); const VR = n === 'car' && A.lib.car_a ? ['car_a', 'car_b', 'car_c'] : null; if (VR) VR.forEach((v, vi) => A.many(v, L.filter((_, i) => (i * 7 + Math.floor(Math.abs(L[0][0]))) % 3 === vi), hi)); else A.many(n, L, hi); hi.visible = false;
      const T = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), c = new THREE.Color();
      prox.forEach((p, pi) => { const src = A.lib[p].children[0]; const im = new THREE.InstancedMesh(src.geometry, src.material, L.length); L.forEach(([x, y, z, r = 0, s = 1, col = 0x888888], i) => { T.compose(new THREE.Vector3(x, y, z), q.setFromAxisAngle(up, r), new THREE.Vector3(s, s, s)); im.setMatrixAt(i, T); if (pi === 0) im.setColorAt(i, c.setHex(col)); }); im.receiveShadow = true; im.castShadow = ctx.tier === 'high'; im.computeBoundingSphere(); lo.add(im); });
      const b = new THREE.Box3(); for (const [x, , z] of L) b.expandByPoint(new THREE.Vector3(x, .8, z)); PK.push({ hi, lo, b, full }); } }
  return PK;
}

// pose statis: hasil skinning dibekukan jadi geometri biasa (bisa di-instancing)
function freeze(A, name, anim, t) { const a = A.actor(name, A.out); if (!a) return null; a.play(anim, 0); a.mx.update(t); a.o.updateMatrixWorld(true); const g = new THREE.Group(), v = new THREE.Vector3();
  a.o.traverse(o => { if (!o.isMesh) return; const src = o.geometry, p = src.attributes.position, arr = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); if (o.isSkinnedMesh) o.applyBoneTransform(i, v); v.applyMatrix4(o.matrixWorld); arr.set([v.x, v.y, v.z], i * 3); }
    const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.BufferAttribute(arr, 3)); for (const k in src.attributes) if (k !== 'position' && k !== 'skinIndex' && k !== 'skinWeight' && k !== 'normal' && k !== 'tangent') ge.setAttribute(k, src.attributes[k]); ge.setIndex(src.index); ge.computeVertexNormals(); ge.computeBoundingSphere(); const m = new THREE.Mesh(ge, o.material); m.castShadow = true; m.receiveShadow = true; g.add(m); });
  a.o.removeFromParent(); A.mix.splice(A.mix.indexOf(a), 1); return g; }

export function buildInterior(A, ctx) {
  const { world, S, cam, tier, M } = ctx; if (!KOM) return { tick() { } };
  setM(M); if (!A.lib.i_motoB) prefabs(A.lib);
  // buang perabot contoh generik (genscene) di unit fokus & di jalan akses
  for (const w of A.walk || []) w.o.visible = false;
  A.in.clear(); A.fork = null; A.ctxG?.clear(); A.truck = null; // truk & lampu jalan generik (z -8) menembus gudang B
  const inFK = (b) => FK && b.x0 > FK.x0 - 1 && b.x1 < FK.x1 + 1 && b.z0 > FK.z0 - 1 && b.z1 < FK.z1 + 1;
  world.props = world.props.filter(b => !inFK(b) && !(b.x0 > 90 && b.x1 < 126 && b.z0 > -1 && b.z1 < 16));
  const P = PJ.site?.parkir, lm = (n) => { const s = new Set(); A.lib[n]?.traverse(o => o.isMesh && s.add(o.geometry)); return s; }; const gm = lm('motorbike'), gc = lm('car'), gt = lm('truck_box');
  const skinned = (o) => { let k = false; o.traverse(c => { if (c.isSkinnedMesh) k = true; }); return k; };
  for (const o of [...A.out.children]) { if (o.isInstancedMesh) { if ((gm.has(o.geometry) && (o.count === 4 || o.count === (P?.motor || []).length)) || (gc.has(o.geometry) && o.count === (P?.mobil || []).length)) A.out.remove(o); } else if (o.isGroup) { if (skinned(o)) o.visible = false; else { let hit = false; o.traverse(c => { if (c.isMesh && (gc.has(c.geometry) || gt.has(c.geometry))) hit = true; }); if (hit) A.out.remove(o); } } }
  parkir(A, ctx);

  // pekerja pose statis
  const ST = []; if (A.ch) for (const [n, a, t] of [['worker', 'idle', .6], ['npc_a', 'idle', 1.7], ['npc_b', 'talk', .9]]) { const g = freeze(A, n, a, t); if (g) { A.lib['i_orang' + ST.length] = g; ST.push('i_orang' + ST.length); } }

  const units = [], cast = tier === 'high', far = tier === 'low' ? 26 : 45;
  const byName = {}; for (const [x, y, z, k] of HB_ALL) (byName[k] ||= []).push([x, y, z]);
  KU.forEach((u, n) => {
    const G = new THREE.Group(); G.name = 'isi-' + u.k; G.visible = false; A.in.add(G);
    const cx = ucx(u), W = (dx, s) => [cx + dx, uz(u, s)], R = (r) => u.d > 0 ? r : Math.PI - r;
    const lay = layout(u, n);
    for (const [k, L] of Object.entries(lay.it)) A.many(k, L.map(([dx, s, r, y, sc]) => [cx + dx, y, uz(u, s), R(r), sc]), G, cast && !/pal|cbox|extinguisher|power/.test(k));
    A.many('highbay', byName[u.k] || [], G, false);
    // marka lantai kuning + papan zona
    const B = mb(); for (const [a, s0, b, s1] of lay.lines) { const x0 = cx + Math.min(a, b), x1 = cx + Math.max(a, b), z0 = Math.min(uz(u, s0), uz(u, s1)), z1 = Math.max(uz(u, s0), uz(u, s1)); B.quad('markY', new THREE.Vector3(x0, .006, z1), new THREE.Vector3(x1, .006, z1), new THREE.Vector3(x1, .006, z0), new THREE.Vector3(x0, .006, z0)); }
    for (const [dx, s, , h = 4.3] of lay.signs) { const [x, z] = W(dx, s), w = h < 3 ? 1.6 : 3.2; for (const e of [-w / 2 + .2, w / 2 - .2]) B.bx('frame', x + e - .012, h + .4, z - .012, x + e + .012, 7.3, z + .012); B.bx('frame', x - w / 2, h - .42, z - .02, x + w / 2, h + .42, z + .02); }
    const stat = group(B, false); G.add(stat);
    for (const [dx, s, txt, h = 4.3] of lay.signs) { const [x, z] = W(dx, s), w = (h < 3 ? 1.6 : 3.2) / 2 - .03, hh = .39; const pos = [], uv = []; for (const sg of [1, -1]) { const zz = z + sg * .024, q = [[-w * sg, -hh, 0, 0], [w * sg, -hh, 1, 0], [w * sg, hh, 1, 1], [-w * sg, -hh, 0, 0], [w * sg, hh, 1, 1], [-w * sg, hh, 0, 1]]; for (const [a, b, c, d] of q) { pos.push(x + a, h + b, zz); uv.push(c, d); } }
      const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); ge.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); ge.computeVertexNormals(); const nv = pos.length / 3; ge.setAttribute('aId', new THREE.Float32BufferAttribute(new Float32Array(nv), 1)); ge.setAttribute('aAnim', new THREE.Float32BufferAttribute(Array.from({ length: nv }, () => [-1, 0, 0]).flat(), 3)); ge.setAttribute('aFn', new THREE.Int8BufferAttribute(Array.from({ length: nv }, () => [0, 127, 0, 0]).flat(), 4, true)); G.add(new THREE.Mesh(ge, signMat(txt))); }
    // pekerja statis: meja + stasiun animasi (saat tidak diambil aktor) dipakai dari daftar terpisah
    if (ST.length) { const by = ST.map(() => []); lay.still.forEach(([dx, s, r, a], i) => { const [x, z] = W(dx, s); by[a === 'talk' ? 2 % ST.length : (i + n) % Math.min(2, ST.length)].push([x, 0, z, R(r)]); }); by.forEach((L, i) => A.many(ST[i], L, G, cast)); }
    for (const [a, b, s0, s1, h] of lay.box) { const x0 = cx + Math.min(a, b), x1 = cx + Math.max(a, b), z0 = Math.min(uz(u, s0), uz(u, s1)), z1 = Math.max(uz(u, s0), uz(u, s1)); world.props.push({ x0, x1, z0, z1, y0: 0, y1: h }); }
    const crew = lay.crew.map(([dx, s, r, a, s1]) => { const [x, z] = W(dx, s); return { x, z, r: R(r), a, z1: s1 == null ? null : uz(u, s1) }; });
    units.push({ u, G, crew, d: 1e9, box: new THREE.Box3(new THREE.Vector3(u.x0, 0, u.z0), new THREE.Vector3(u.x1, 11, u.z1)) });
  });

  // ---------- kehidupan luar ----------
  const out = new THREE.Group(); out.name = 'hidup'; A.out.add(out);
  const U1 = Object.fromEntries(KU.map(u => [u.k, u]));
  const trucks = []; const park = (x, z, r) => { if (A.lib.truck_cont) { trucks.push([x, 0, z, r]); const hx = Math.abs(Math.sin(r)) > .5 ? 5.05 : 1.55, hz = hx > 2 ? 1.55 : 5.05; world.props.push({ x0: x - hx, x1: x + hx, z0: z - hz, z1: z + hz, y0: 0, y1: 4.1 }); } };
  // mundur ke pintu: ekor di muka pintu (B: z0..; A: z16)
  for (const [k, ox] of [['B1', 0], ['B3', 0], ['A4', 0]]) { const u = U1[k]; if (u) park(ucx(u) + ox, uz(u, -5.2), u.d > 0 ? Math.PI : 0); }
  for (const [x, z] of KOM.truk || []) park(x, z, Math.PI);
  A.many('truck_cont', trucks, out, true);
  // truk box keluar-masuk lewat gerbang: masuk dari selatan (lajur kiri), putar di depan B2, keluar ke utara
  const box = A.one('truck_box', 151.5, 0, 110, Math.PI, out);
  const curve = new THREE.CatmullRomCurve3([[151.5, 110], [151.5, 50], [151.5, 22], [150, 12.5], [146, 9.4], [140, 9], [133, 10.4], [126, 12.4], [112, 12.6], [96, 12.6], [84, 12.5], [74, 12.5], [67, 12.2], [63.2, 9.8], [62.8, 7], [65, 4.9], [70, 4.5], [76, 5.6], [81, 9.8], [86, 12.4], [96, 12.6], [112, 12.6], [126, 12], [134, 9.8], [141, 9], [147, 8.4], [150.6, 4], [151.5, -6], [151.5, -50], [151.5, -100]].map(([x, z]) => new THREE.Vector3(x, 0, z)), false, 'centripetal'); curve.arcLengthDivisions = 600;
  const CL = curve.getLength(); let cd = CL * .2; const tmp = new THREE.Vector3(), tg = new THREE.Vector3();
  const drive = (dt) => { if (!box) return 0; const p = box.position, slow = p.x > 128 && p.x < 156 && Math.abs(p.z - 9) < 14, turn = p.x < 90 && p.x > 55; cd = (cd + dt * (turn ? 2.6 : slow ? 3 : p.x > 149 ? 9 : 4.5)) % CL; const f = cd / CL; curve.getPointAt(f, tmp); curve.getTangentAt(f, tg); p.copy(tmp); box.rotation.y = Math.atan2(tg.x, tg.z); return p.x > 130 && p.x < 156 && Math.abs(p.z - 9) < 12 ? 1 : 0; };
  // forklift: maju masuk, mundur keluar
  const forks = []; [['A7', 5, 26, 0], ['B6', 7, 24, .45], ['A8', 6, 30, .75]].forEach(([k, out0, inS, ph]) => { const u = U1[k]; if (!u) return; const x = ucx(u) + (k === 'A8' ? .9 : -.6), za = uz(u, -(16 - out0 - (u.d > 0 ? 0 : 0))), zb = uz(u, inS); const o = A.one('forklift', x, 0, za, u.d > 0 ? 0 : Math.PI, out); if (o) { const wheels = []; o.traverse(q => { if (q.name.startsWith('wheel')) wheels.push(q); }); forks.push({ o, za, zb, t: ph, T: Math.abs(zb - za) / 1.7, wheels }); } });
  const forkStep = (f, dt) => { f.t = (f.t + dt / (f.T * 2.3)) % 1; const k = f.t < .43 ? f.t / .43 : f.t < .5 ? 1 : f.t < .93 ? 1 - (f.t - .5) / .43 : 0; const e = k * k * (3 - 2 * k), z = f.za + (f.zb - f.za) * e, v = (z - f.o.position.z) / .33; f.o.position.z = z; for (const w of f.wheels) w.rotation.x += v * Math.cos(f.o.rotation.y); };
  // pekerja luar: statis
  if (ST.length) { const P2 = [[95.4, 3.4, -1.9], [96.1, 4.8, 3.6], [43, 3, 1.8], [50.6, 13.2, -1.6], [129.4, 33, .5], [134.4, 32.6, -.4], [140.6, 2.6, .3], [70.8, 1.6, .2], [-2, 1.6, -.3]]; const by = ST.map(() => []); P2.forEach(([x, z, r], i) => by[i % ST.length].push([x, 0, z, r])); by.forEach((L, i) => A.many(ST[i], L, out, true)); }
  // aktor beranimasi: 5 luar (tetap) + 8 dalam (pindah ke stasiun terdekat)
  const ext = []; if (A.ch) { const W2 = [['npc_a', [[96.2, 2.5], [96.2, 9.6], [102, 9.6], [102, 2.5]]], ['worker', [[-6, 14.6], [-30, 14.6], [-30, 15.4], [-6, 15.4]]], ['npc_b', [[110, 20], [110, 72], [112, 72], [112, 20]]], ['worker', [[-60, 1.6], [-84, 1.6], [-84, 2.6], [-60, 2.6]]]];
    for (const [n, pts] of W2) { const a = A.actor(n, out); if (!a) continue; a.path = new ctx.Path(pts, 1.05); a.path.d = ext.length * 11; a.path.step(0, a.o, 99); a.play('walk', 0); ext.push(a); }
    const g = A.actor('npc_b', out); if (g) { g.o.position.set(141.5, 0, 3.0); g.o.rotation.y = .9; g.play('talk', 0); ext.push(g); } }
  const pool = []; if (A.ch) for (let i = 0; i < 8; i++) { const a = A.actor(['worker', 'npc_a', 'worker', 'npc_b'][i % 4], A.out); if (a) { a.o.visible = false; a.st = null; pool.push(a); } }

  const api = { wantGate: 0, units, tick, truk: box, out };
  let acc = 1, T = 0; const cp = new THREE.Vector3();
  function assign() { const want = []; for (const q of units) if (q.G.visible && q.d < 40) for (const st of q.crew) want.push([st, Math.hypot(st.x - cp.x, st.z - cp.z)]); want.sort((a, b) => a[1] - b[1]); const sel = want.slice(0, pool.length).map(w => w[0]), set = new Set(sel);
    const free = pool.filter(a => !set.has(a.st)); for (const a of free) a.st = null; const have = new Set(pool.map(a => a.st));
    for (const st of sel) { if (have.has(st)) continue; const a = free.shift(); if (!a) break; a.st = st; a.o.position.set(st.x, 0, st.z); a.o.rotation.y = st.r; a.ph = 0; a.play(st.a === 'walk' ? 'walk' : st.a === 'talk' ? 'talk' : 'idle', 0); }
    for (const a of pool) a.o.visible = !!a.st && set.has(a.st) && A.in.visible; }
  function walkers(dt) { for (const a of pool) { const st = a.st; if (!st || st.z1 == null || !a.o.visible) continue; const L = Math.abs(st.z1 - st.z); a.ph = (a.ph + dt * 1.05 / (2 * L)) % 1; const up = a.ph < .5, k = up ? a.ph * 2 : 2 - a.ph * 2; a.o.position.z = st.z + (st.z1 - st.z) * k; a.o.rotation.y = (st.z1 > st.z) === up ? 0 : Math.PI; } }
  function tick(dt) {
    acc += dt; T += dt; const live = S.stage > 1.5;
    out.visible = live;
    if (live) { api.wantGate = drive(dt); for (const f of forks) forkStep(f, dt); for (const a of ext) if (a.o.visible && a.path) a.path.step(dt, a.o); walkers(dt); } else api.wantGate = 0;
    if (acc < .2 && dt) return; acc = 0; cp.copy(cam.position);
    for (const q of units) { q.d = q.box.distanceToPoint(cp); q.G.visible = live && !!S.vis.isi && q.d < (S.vis.atap ? far : far + 45); }
    for (const b of PK) { const near = b.b.distanceToPoint(cp) < b.full; b.hi.visible = near && S.stage > 1.5; b.lo.visible = !near && S.stage > 1.5; }
    for (const a of ext) a.o.visible = live && a.o.position.distanceTo(cp) < 70;
    assign(); if (!live) for (const a of pool) a.o.visible = false;
  }
  tick(0); api.cue = (m) => { cd = m; drive(0); }; // film: taruh truk box di meter ke-m lintasannya
  return api;
}
