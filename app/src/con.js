// Alat kerja animasi pembangunan: 2 mobile crane (IK), proxy kolom & kuda-kuda yang diangkat, bor strauss, excavator,
// truk mixer, flatbed, scissor lift, perancah, pekerja, percik las. Semua digerakkan oleh jam timeline (detik).
import * as THREE from 'three';
import { P, rTop, sheetY } from './params.js';
import { F, KX, LEGACY, PJ } from './project.js';
import { DAK } from './kit.js';
const FZ = (z) => Math.max(1.5, F.zf + (z - 17)), CL = P.colTop - P.ped, XO = LEGACY ? 'D' : (P.axesL.find(a => a.opt)?.opt ?? '#');
const PR = PJ.gudang.profil || {};
import { stageToClock, WIN } from './seq.js'; import { KOM, KU, KG, FK, uz, uL, ucx } from './kunit.js'; import { gTime } from './gen/kompleks.js';

const V3 = THREE.Vector3, PI = Math.PI;
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), es = (x) => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2; };
const lerp = (a, b, k) => a + (b - a) * k;
function bx(w, h, d, x = 0, y = 0, z = 0) { const g = new THREE.BoxGeometry(w, h, d); g.translate(x, y, z); return g; }
function cy(r, h, x = 0, y = 0, z = 0, ax = 'y', seg = 14, r2) { const g = new THREE.CylinderGeometry(r2 ?? r, r, h, seg); if (ax === 'x') g.rotateZ(PI / 2); else if (ax === 'z') g.rotateX(PI / 2); g.translate(x, y, z); return g; }
function merge(list) { const L = list.map(g => g.index ? g.toNonIndexed() : g); let n = 0; for (const g of L) n += g.attributes.position.count; const Pp = new Float32Array(n * 3), N = new Float32Array(n * 3), U = new Float32Array(n * 2); let o = 0; for (const g of L) { Pp.set(g.attributes.position.array, o * 3); N.set(g.attributes.normal.array, o * 3); if (g.attributes.uv) U.set(g.attributes.uv.array, o * 2); o += g.attributes.position.count; } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(Pp, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); return g; }
function prep(g, id = 0) { const n = g.attributes.position.count; g.setAttribute('aId', new THREE.BufferAttribute(new Float32Array(n).fill(id), 1)); const an = new Float32Array(n * 3); for (let i = 0; i < n; i++) an[i * 3] = -1; g.setAttribute('aAnim', new THREE.BufferAttribute(an, 3)); const nr = g.attributes.normal.array, fn = new Float32Array(n * 4); for (let i = 0; i < n; i++) { fn[i * 4] = nr[i * 3]; fn[i * 4 + 1] = nr[i * 3 + 1]; fn[i * 4 + 2] = nr[i * 3 + 2]; } g.setAttribute('aFn', new THREE.BufferAttribute(fn, 4)); g.computeBoundingSphere(); return g; }
// profil I sepanjang +Y (0..L), tinggi d di x, sayap b di z
function iSec(L, d, b, tf = .014, tw = .009) { return merge([bx(tf, L, b, -d / 2 + tf / 2, L / 2, 0), bx(tf, L, b, d / 2 - tf / 2, L / 2, 0), bx(d - 2 * tf, L, tw, 0, L / 2, 0)]); }

export function makeCon({ M, reg, S, U, hidden }) {
  const grp = new THREE.Group(); grp.name = 'con'; grp.visible = false;
  const fb = { machY: '#e0a11b', tyre: '#232425', frame: '#33383d', steel: '#7f8a9c', galv: '#b4b9bc', wood: '#9c7650', concrete: '#a8a49a', pvc: '#d8d9d5', tarp: '#b54a2e', ibcY: '#d9b64a', zinc: '#c3c8ca' };
  const MT = {}; const mat = (k) => MT[k] ||= (M[k] || new THREE.MeshStandardMaterial({ color: fb[k] || '#888', roughness: .7 }));
  const mesh = (g, k, id = 0, par = grp) => { const m = new THREE.Mesh(g.attributes.aId ? g : prep(g, id), mat(k)); m.castShadow = true; m.receiveShadow = true; par.add(m); return m; };
  const items = (c) => (reg.cats[c] || []).map(i => reg.items[i]).filter(it => it && it.tb != null && (!it.opt || it.opt === S.opt) && !it.blk && !(hidden && hidden(it.id ?? reg.items.indexOf(it))));
  const idOf = (it) => it.id ?? reg.items.indexOf(it);

  // ---------- pekerja ----------
  const WG = { vest: prep(merge([bx(.42, .55, .26, 0, 1.25, 0), bx(.12, .5, .12, -.28, 1.2, 0), bx(.12, .5, .12, .28, 1.2, 0)])), legs: prep(merge([bx(.15, .8, .17, -.11, .45, 0), bx(.15, .8, .17, .11, .45, 0), bx(.4, .12, .26, 0, .9, 0)])), head: prep(merge([cy(.11, .2, 0, 1.67, 0, 'y', 10), cy(.05, .1, 0, 1.53, 0, 'y', 8), bx(.09, .09, .09, -.28, .92, 0), bx(.09, .09, .09, .28, .92, 0)])), hat: prep(merge([cy(.15, .1, 0, 1.8, 0, 'y', 12, .12), cy(.18, .02, 0, 1.75, .02, 'y', 12)])) };
  const workers = []; for (let i = 0; i < 18; i++) { const g = new THREE.Group(); mesh(WG.vest, 'tarp', 0, g); mesh(WG.legs, 'frame', 0, g); mesh(WG.head, 'wood', 0, g); mesh(WG.hat, i % 3 ? 'ibcY' : 'pvc', 0, g); g.visible = false; grp.add(g); workers.push(g); }
  let wi = 0; const wk = (x, y, z, face = 0, k = 0) => { const g = workers[wi++]; if (!g) return; g.visible = true; g.position.set(x, y + Math.max(0, Math.sin(U.uTime.value * 3.1 + k * 1.7)) * .03, z); g.rotation.set(0, face + Math.sin(U.uTime.value * .7 + k) * .25, 0); };

  // ---------- percik las ----------
  const NSP = 90, spG = new THREE.BufferGeometry(); spG.setAttribute('position', new THREE.BufferAttribute(new Float32Array(NSP * 3), 3));
  const sparks = new THREE.Points(spG, new THREE.PointsMaterial({ color: '#ffcf6a', size: .09, sizeAttenuation: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false })); sparks.frustumCulled = false; grp.add(sparks);
  let spN = 0; const spark = (x, y, z, n = 30) => { const a = spG.attributes.position.array, t = U.uTime.value; for (let i = 0; i < n && spN < NSP; i++, spN++) { const r = Math.random(), ang = Math.random() * PI * 2, h = Math.random(); a[spN * 3] = x + Math.cos(ang) * r * .45; a[spN * 3 + 1] = y + h * .35 - r * r * .3; a[spN * 3 + 2] = z + Math.sin(ang) * r * .45; } };

  // ---------- mobile crane ----------
  const cableM = new THREE.MeshStandardMaterial({ color: '#1d1f21', roughness: .6 });
  function crane() {
    const root = new THREE.Group(); grp.add(root);
    mesh(merge([bx(2.5, 1.0, 10, 0, 1.15, 0), bx(2.45, 1.55, 1.9, 0, 1.9, 4.45), bx(2.6, .3, 10.2, 0, .62, 0)]), 'machY', 0, root);
    mesh(merge([bx(2.32, .62, .06, 0, 2.3, 5.42), bx(5.4, .26, .36, 0, .95, 3.1), bx(5.4, .26, .36, 0, .95, -3.3), cy(.34, .1, 2.6, .05, 3.1), cy(.34, .1, -2.6, .05, 3.1), cy(.34, .1, 2.6, .05, -3.3), cy(.34, .1, -2.6, .05, -3.3), bx(.08, .9, .08, 2.6, .5, 3.1), bx(.08, .9, .08, -2.6, .5, 3.1), bx(.08, .9, .08, 2.6, .5, -3.3), bx(.08, .9, .08, -2.6, .5, -3.3)]), 'frame', 0, root);
    const wh = []; for (const z of [-3.9, -2.6, 1.0, 2.3, 3.7]) for (const s of [-1, 1]) wh.push(cy(.56, .46, s * 1.12, .56, z, 'x', 16)); mesh(merge(wh), 'tyre', 0, root);
    const tur = new THREE.Group(); tur.position.set(0, 1.65, -1.3); root.add(tur);
    mesh(merge([bx(2.25, 1.25, 3.7, 0, .95, -.55), bx(.95, 1.35, 1.55, 1.42, 1.0, .75)]), 'machY', 0, tur);
    mesh(merge([cy(1.15, .32, 0, .16, 0, 'y', 20), bx(2.35, 1.05, 1.15, 0, 1.05, -2.75), bx(.8, .5, .05, 1.42, 1.25, 1.53)]), 'frame', 0, tur);
    const bp = new THREE.Group(); bp.position.set(0, 1.7, .65); tur.add(bp);
    const s1 = mesh(bx(1.0, 1.05, 10.4, 0, 0, 5.2), 'machY', 0, bp), s2 = mesh(bx(.82, .86, 10, 0, 0, 5), 'machY', 0, bp), s3 = mesh(bx(.64, .68, 10, 0, 0, 5), 'machY', 0, bp), hd = mesh(merge([bx(.7, .9, .9, 0, -.1, .45), cy(.38, .5, 0, -.25, .75, 'x')]), 'frame', 0, bp);
    const cab = new THREE.Mesh(new THREE.BoxGeometry(.05, 1, .05), cableM); cab.castShadow = true; grp.add(cab);
    const hook = mesh(merge([bx(.42, .55, .3, 0, .27, 0), cy(.07, .35, 0, -.17, 0), bx(.22, .06, .06, .08, -.36, 0)]), 'machY', 0); hook.material = mat('machY');
    const o = { root, tur, bp, cab, hook, L: 24, tip: new V3(), _p: new V3() };
    o.setL = (L) => { o.L = L; s2.position.z = (L - 10.4) * .5 + .2; s3.position.z = L - 10; hd.position.z = L - .05; };
    o.vis = (v) => { root.visible = cab.visible = hook.visible = v; };
    o.pose = (x, z, head, hookW, L = 24) => { o.setL(L); root.position.set(x, 0, z); root.rotation.y = head; root.updateMatrixWorld(true); const s = tur.getWorldPosition(o._p); const th = Math.atan2(hookW.x - s.x, hookW.z - s.z); tur.rotation.y = th - head; tur.updateMatrixWorld(true); const bpw = bp.getWorldPosition(new V3()); const r = Math.hypot(hookW.x - bpw.x, hookW.z - bpw.z); const ph = Math.acos(cl(r / L, .05, .985)); bp.rotation.x = -ph; o.tip.set(bpw.x + Math.sin(th) * Math.cos(ph) * L, bpw.y + Math.sin(ph) * L - .3, bpw.z + Math.cos(th) * Math.cos(ph) * L); const hy = Math.min(hookW.y, o.tip.y - 1.2); hook.position.set(o.tip.x, hy, o.tip.z); const len = o.tip.y - (hy + .55); cab.position.set(o.tip.x, hy + .55 + len / 2, o.tip.z); cab.scale.set(1, Math.max(.1, len), 1); };
    o.travel = (x, z, head) => { o.setL(11); root.position.set(x, 0, z); root.rotation.y = head; tur.rotation.y = 0; bp.rotation.x = -.09; root.updateMatrixWorld(true); const t = bp.localToWorld(new V3(0, -.3, 11)); hook.position.set(t.x, t.y - 1.4, t.z); cab.position.set(t.x, t.y - .45, t.z); cab.scale.set(1, .7, 1); };
    return o;
  }
  const CR = [crane(), crane()]; // 0: sisi timur, 1: sisi barat
  const XS = [KX(34.4), KX(24.6)], LC = 1.25, LK = 1.35;

  // ---------- proxy kolom & kuda-kuda ----------
  const colG = merge([iSec(CL, PR.kolomD ?? .3, PR.kolomB ?? .15), bx(.45, .025, .32, 0, .012, 0), bx(.4, .02, .3, 0, CL - .01, 0)]);
  const prox = new Map(); const proxyOf = (it, mk) => { const id = idOf(it); if (!prox.has(id)) prox.set(id, mk(id)); return prox.get(id); };
  const colProxy = (it) => proxyOf(it, (id) => { const m = mesh(prep(colG.clone(), id), 'steel'); m.visible = false; return m; });
  const SL = Math.atan(P.slope);
  const rafter = (xa, xb) => { const Lh = Math.hypot(xb - xa, rTop(xa) - rTop(xb)); const g = iSec(Lh, .25, .125); g.rotateZ(-PI / 2); g.translate(0, -.125, 0); const ang = Math.atan2(rTop(xb) - rTop(xa), xb - xa); g.rotateZ(ang); g.translate(xa - P.xr, rTop(xa) - 13, 0); return g; };
  const trG = [merge([rafter(LEGACY ? F.x0 - .15 : F.x0 - P.eaveOver, P.xr), bx(.02, .9, .3, F.x0 + .15 - P.xr, rTop(F.x0 + .15) - P.colTop - .45, 0)]), merge([rafter(P.xr, F.x1 + P.eaveOver), bx(.02, .9, .3, F.x1 - .15 - P.xr, rTop(F.x1 - .15) - P.colTop - .45, 0), bx(.3, .5, .3, 0, P.rTopRidge - P.colTop - .3, 0)])];
  const trProxy = (it) => proxyOf(it, (id) => { const g = new THREE.Group(); const a = mesh(prep(trG[0].clone(), id), 'steel', id, g), b = mesh(prep(trG[1].clone(), id), 'steel', id, g); g.userData = { a, b }; g.visible = false; grp.add(g); return g; });
  const blocks = mesh(merge([bx(.3, .3, 1.2, -9, .15, 0), bx(.3, .3, 1.2, -3, .15, 0), bx(.3, .3, 1.2, 3, .15, 0), bx(.3, .3, 1.2, 9, .15, 0)]), 'wood'); blocks.visible = false;

  // ---------- alat lain ----------
  function rig() { const g = new THREE.Group(); grp.add(g); mesh(merge([bx(2.6, .8, 4.2, 0, .45, 0), bx(.7, .7, 4.4, -.95, .35, 0), bx(.7, .7, 4.4, .95, .35, 0)]), 'frame', 0, g); mesh(merge([bx(2.2, 1.2, 2.6, 0, 1.45, -.6), bx(1.1, 1.3, 1.2, .5, 1.5, 1.1)]), 'machY', 0, g); mesh(merge([bx(.42, 10, .42, 0, 6.0, 2.1), bx(.9, .5, .9, 0, 11.1, 2.1), bx(.14, 3.6, .14, 0, 3.0, 1.25)]), 'machY', 0, g); const aug = mesh(merge([cy(.16, 6.5, 0, 3.6, 0, 'y', 10), cy(.24, .5, 0, .6, 0, 'y', 8)]), 'galv', 0, g); aug.position.set(0, 0, 2.1); g.userData.aug = aug; g.visible = false; return g; }
  const RG = [rig(), rig()];
  function excavator() { const g = new THREE.Group(); grp.add(g); mesh(merge([bx(.7, .8, 4, -1.1, .4, 0), bx(.7, .8, 4, 1.1, .4, 0), bx(1.6, .4, 2.4, 0, .6, 0)]), 'frame', 0, g); const up = new THREE.Group(); up.position.y = .8; g.add(up); mesh(merge([bx(2.4, 1.0, 2.8, 0, .55, -.5), bx(1.0, 1.4, 1.1, .65, 1.25, .5)]), 'machY', 0, up); mesh(bx(2.3, .8, .7, 0, .5, -1.85), 'frame', 0, up); const a1 = new THREE.Group(); a1.position.set(-.4, 1.0, .9); up.add(a1); mesh(bx(.4, .5, 4.4, 0, 0, 2.2), 'machY', 0, a1); const a2 = new THREE.Group(); a2.position.z = 4.3; a1.add(a2); mesh(bx(.3, .4, 3.0, 0, 0, 1.5), 'machY', 0, a2); const bk = new THREE.Group(); bk.position.z = 3.0; a2.add(bk); mesh(merge([bx(.9, .6, .5, 0, -.25, .2)]), 'frame', 0, bk); g.userData = { up, a1, a2, bk }; g.visible = false; return g; }
  const EX = excavator();
  function mixer() { const g = new THREE.Group(); grp.add(g); mesh(merge([bx(2.4, 1.6, 1.9, 0, 1.75, 3.0), bx(2.3, .5, 8, 0, .95, -.4), bx(2.42, .6, .06, 0, 2.2, 3.97)]), 'pvc', 0, g); const wh = []; for (const z of [-3.2, -1.9, 2.9]) for (const s of [-1, 1]) wh.push(cy(.52, .42, s * 1.1, .52, z, 'x', 14)); mesh(merge(wh), 'tyre', 0, g); const dr = new THREE.Group(); dr.position.set(0, 2.55, -.9); dr.rotation.x = -.2; g.add(dr); mesh(merge([cy(1.15, 3.6, 0, 0, 0, 'z', 16), cy(.6, 1.2, 0, 0, -2.3, 'z', 12, 1.1)]), 'machY', 0, dr); mesh(merge([bx(.5, .14, 2.2, 0, 1.3, -4.9), bx(.12, 1.2, .12, 0, 1.6, -3.9)]), 'galv', 0, g); g.userData.dr = dr; g.visible = false; return g; }
  const MX = mixer();
  function flatbed() { const g = new THREE.Group(); grp.add(g); mesh(merge([bx(2.4, 1.6, 2, 0, 1.75, 4.6)]), 'pvc', 0, g); mesh(merge([bx(2.5, .25, 9, 0, 1.2, -.6), bx(2.3, .06, .06, 0, 2.3, 5.62)]), 'frame', 0, g); const wh = []; for (const z of [-3.8, -2.6, 4.2]) for (const s of [-1, 1]) wh.push(cy(.5, .4, s * 1.1, .5, z, 'x', 14)); mesh(merge(wh), 'tyre', 0, g); const ld = []; for (let i = 0; i < 5; i++) for (let j = 0; j < 2; j++) ld.push(bx(.32, .16, 8.4, -.6 + i * .3, 1.42 + j * .2, -.6)); mesh(merge(ld), 'steel', 0, g); g.visible = false; return g; }
  const FB = flatbed();
  function slift() { const g = new THREE.Group(); grp.add(g); mesh(merge([bx(1.2, .55, 2.4, 0, .42, 0)]), 'machY', 0, g); const wh = []; for (const z of [-.85, .85]) for (const s of [-1, 1]) wh.push(cy(.2, .14, s * .62, .2, z, 'x', 10)); mesh(merge(wh), 'tyre', 0, g); const sc = new THREE.Group(); sc.position.y = .7; g.add(sc); const xg = merge([bx(.06, .06, 2.4, -.52, 0, 0), bx(.06, .06, 2.4, .52, 0, 0)]); const ar = []; for (let i = 0; i < 4; i++) { const a = mesh(prep(xg.clone()), 'frame', 0, sc), b = mesh(prep(xg.clone()), 'frame', 0, sc); ar.push([a, b]); } const pl = mesh(merge([bx(1.25, .1, 2.6, 0, 0, 0), bx(.04, 1.0, 2.6, -.6, .5, 0), bx(.04, 1.0, 2.6, .6, .5, 0), bx(1.25, 1.0, .04, 0, .5, 1.28), bx(1.25, .04, 2.6, 0, 1.0, 0)]), 'machY', 0, sc); g.userData = { ar, pl }; g.visible = false; g.setH = (h) => { const n = 4, st = Math.max(.15, (h - .8) / n), an = Math.asin(cl(st / 2.4, .02, .99)); for (let i = 0; i < n; i++) { const [a, b] = ar[i]; a.position.y = b.position.y = st * (i + .5); a.rotation.x = an; b.rotation.x = -an; } pl.position.y = st * n + .05; }; return g; }
  const SLF = [slift(), slift()];
  // perancah dinding: rangka pipa per 2 m sepanjang dinding
  const scaf = []; let scafKey = '';
  const buildScaf = () => { for (const m of scaf) { grp.remove(m); m.geometry.dispose(); } scaf.length = 0; for (const it of items('dinding')) { const b = it.box; if (!b) continue; const alongX = (b[3] - b[0]) > (b[5] - b[2]); const L = alongX ? b[3] - b[0] : b[5] - b[2]; const out = alongX ? (b[2] < (LEGACY ? 30 : F.cz) ? -1 : 1) : (b[0] > (LEGACY ? 30 : F.xr) ? 1 : -1); const o = alongX ? (b[2] + b[5]) / 2 + out * .9 : (b[0] + b[3]) / 2 + out * .9; const gs = [], pl = []; const n = Math.max(1, Math.round(L / 2)); for (let i = 0; i <= n; i++) { const s = (alongX ? b[0] : b[2]) + L * i / n; for (const d of [0, .75]) { const x = alongX ? s : o + out * d, z = alongX ? o + out * d : s; gs.push(cy(.024, P.brick + .6, x, (P.brick + .6) / 2, z, 'y', 6)); } } for (let h = .5; h < P.brick + .6; h += 2) for (const d of [0, .75]) { const x0 = alongX ? b[0] : o + out * d, z0 = alongX ? o + out * d : b[2]; gs.push(alongX ? cy(.022, L, (b[0] + b[3]) / 2, h, z0, 'x', 6) : cy(.022, L, x0, h, (b[2] + b[5]) / 2, 'z', 6)); pl.push(alongX ? bx(L, .04, .7, (b[0] + b[3]) / 2, h + .03, o + out * .375) : bx(.7, .04, L, o + out * .375, h + .03, (b[2] + b[5]) / 2)); } const m1 = mesh(merge(gs), 'galv'), m2 = mesh(merge(pl), 'wood'); m1.userData.it = m2.userData.it = it; m1.userData.out = m2.userData.out = [alongX, o, out]; scaf.push(m1, m2); } };
  // area fabrikasi depan: tumpukan profil + meja las
  const yard = new THREE.Group(); grp.add(yard); const stacks = []; for (let i = 0; i < 4; i++) { const sg = []; for (let k = 0; k < 6; k++) for (let j = 0; j < 2; j++) sg.push(bx(.3, .16, 11.8, -.8 + k * .32, .32 + j * .17, 0)); const m = mesh(merge([...sg, bx(2.4, .22, .25, 0, .11, -4.5), bx(2.4, .22, .25, 0, .11, 4.5)]), 'steel', 0, yard); m.position.set(KX(22.5) + i * 3.1, 0, FZ(7.2)); stacks.push(m); } mesh(merge([bx(.12, .85, 1.6, KX(35.2) - 1.6, .42, FZ(10.6)), bx(.12, .85, 1.6, KX(35.2) + 1.6, .42, FZ(10.6)), bx(.3, .3, 6, KX(35.2), 1.0, FZ(10.6))]), 'frame', 0, yard); mesh(merge([bx(.7, .7, .5, KX(35.2) + 2.6, .35, FZ(12.2)), cy(.25, .6, KX(35.2) + 2.6, 1.0, FZ(12.2))]), 'machY', 0, yard); yard.visible = false;

  // tanah urug di tapak selama konstruksi + galian pondasi
  const soil = new THREE.Group(); grp.add(soil); let soilKey = ''; const soilFull = mesh(bx(F.w - .04, .02, F.z1 - F.zf + .4, F.cx, -.09, (F.z1 + F.zf - .4) / 2), 'soil', 0, soil); const pitG = new THREE.Group(); soil.add(pitG);
  const buildPits = () => { while (pitG.children.length) { const m = pitG.children.pop(); m.geometry.dispose(); } const F = items('pondasi'); const xs = [F.x0 + .02, F.x1 - .02], zs = [F.zf - .4, F.z1 - .02]; const px = [], pz = []; for (const it of F) { px.push(it.c[0] - 1.3, it.c[0] + 1.3); pz.push(it.c[2] - 1.3, it.c[2] + 1.3); } const X = [...new Set([...xs, ...px.map(v => Math.min(F.x1 - .02, Math.max(F.x0 + .02, v)))])].sort((a, b) => a - b), Z = [...new Set([...zs, ...pz.map(v => Math.min(F.z1 - .02, Math.max(F.zf - .4, v)))])].sort((a, b) => a - b); const inPit = (x, z) => F.some(it => Math.abs(x - it.c[0]) < 1.3 && Math.abs(z - it.c[2]) < 1.3); const top = [], wall = []; for (let i = 0; i < X.length - 1; i++) for (let k = 0; k < Z.length - 1; k++) { const cx = (X[i] + X[i + 1]) / 2, cz = (Z[k] + Z[k + 1]) / 2; if (X[i + 1] - X[i] < .01 || Z[k + 1] - Z[k] < .01 || inPit(cx, cz)) continue; top.push(bx(X[i + 1] - X[i], .02, Z[k + 1] - Z[k], cx, -.09, cz)); } for (const it of F) { const [x, , z] = it.c; wall.push(bx(2.6, .02, 2.6, x, -1.46, z), bx(.02, 1.4, 2.6, x - 1.3, -.78, z), bx(.02, 1.4, 2.6, x + 1.3, -.78, z), bx(2.6, 1.4, .02, x, -.78, z - 1.3), bx(2.6, 1.4, .02, x, -.78, z + 1.3)); } if (top.length) mesh(merge(top), 'soil', 0, pitG); if (wall.length) mesh(merge(wall), 'soil', 0, pitG); };
  // ---------- jadwal crane ----------
  let sch = null, schKey = '';
  const build = () => {
    const cols = items('kolom').sort((a, b) => a.tb - b.tb), trs = items('kuda').sort((a, b) => a.tb - b.tb);
    sch = [0, 1].map(si => {
      const mine = cols.filter(it => (it.c[0] > P.xr) === (si === 0)); const jobs = [];
      mine.forEach((it, k) => { const pair = mine.slice(k - (k % 2), k - (k % 2) + 2); const zs = pair.reduce((s, q) => s + q.c[2], 0) / pair.length; const xs = (si === 0 ? P.xr + 1.25 : P.xr - 1.25) + (k % 2 ? (si === 0 ? .55 : -.55) : 0); jobs.push({ k: 'c', it, t0: it.tb - LC, t1: it.tb, x: XS[si], z: zs, xs, zc: it.c[2], xl: it.c[0] }); });
      for (const it of trs) jobs.push({ k: 't', it, t0: it.tb - LK, t1: it.tb, x: XS[si], z: it.c[2] - 8, zc: it.c[2], hx: XS[si] });
      return jobs;
    });
    schKey = S.opt + ':' + cols.length + ':' + trs.length;
  };
  const colPath = (j, u, Bt, Tt) => { // posisi bawah & atas kolom selama diangkat
    if (u < .4) { const e = es(u / .4), yt = .35 + e * CL; const th = Math.asin(cl((yt - .35) / CL)); Tt.set(j.xs, yt, j.zc - CL); Bt.set(j.xs, .35, j.zc - CL + CL * Math.cos(th)); }
    else if (u < .85) { const e = es((u - .4) / .45); Bt.set(lerp(j.xs, j.xl, e), .35 + 1.25 * Math.min(1, e * 2.5) + Math.sin(e * PI) * .5, lerp(j.zc - CL, j.zc, e)); Tt.copy(Bt).y += CL; }
    else { const e = es((u - .85) / .15); Bt.set(j.xl, lerp(1.6, 1.0, e), j.zc); Tt.copy(Bt).y += 12; }
  };
  const TRG = P.colTop - .55; // jarak angkat kuda-kuda dari tanah
  const trZ = (j) => j.zc + 1.6 < F.z1 - 1 ? j.zc + 1.6 : j.zc - 1.6; const trPos = (j, u) => { const zg = trZ(j); if (u <= 0) return [-TRG, zg]; if (u < .45) return [lerp(-TRG, .8, es(u / .45)), zg]; if (u < .75) return [.8, lerp(zg, j.zc, es((u - .45) / .3))]; return [lerp(.8, 0, es((u - .75) / .25)), j.zc]; };
  const B_ = new V3(), T_ = new V3(), Q = new THREE.Quaternion(), UPV = new V3(0, 1, 0), D_ = new V3(), H_ = new V3(), H2 = new V3();
  const hookAt = (si, j, u, out) => { if (j.k === 'c') { colPath(j, u, B_, T_); return out.copy(T_).y += .45; } const [dy, z] = trPos(j, u); return out.set(j.hx, rTop(j.hx) + dy + .45, z); };
  const baseAt = (jobs, t) => { // posisi crane: masuk, pindah antar-stasiun, keluar
    const tin = jobs[0].t0 - 3.4, tout = jobs[jobs.length - 1].t1 + .5;
    if (t < tin || t > tout + 3.2) return null;
    if (KOM && (t < jobs[0].t0 - .5 || t > tout)) { const inn = t <= tout, j = inn ? jobs[0] : jobs[jobs.length - 1], e = inn ? cl((t - tin) / 2.9) : 1 - cl((t - tout) / 3.2); return e < .55 ? { x: lerp(136, j.x, es(e / .55)), z: 8.5, h: -PI / 2, mv: 1, out: !inn } : { x: j.x, z: lerp(8.5, j.z, es((e - .55) / .45)), h: 0, mv: 1, out: !inn }; }
    if (t < jobs[0].t0 - .5) { const e = es((t - tin) / 2.9); return { x: jobs[0].x, z: lerp(-24, jobs[0].z, e), mv: 1 }; }
    if (t > tout) { const e = es((t - tout) / 3.2); return { x: jobs[jobs.length - 1].x, z: lerp(jobs[jobs.length - 1].z, -24, e), mv: 1, out: 1 }; }
    for (let i = 0; i < jobs.length; i++) { const j = jobs[i], n = jobs[i + 1]; if (t <= j.t1 + .1 || !n) return { x: j.x, z: j.z }; if (t < n.t0 - .35) { const a = j.t1 + .1, b = n.t0 - .35; if (n.z === j.z) return { x: j.x, z: j.z }; const e = es((t - a) / Math.max(.05, b - a)); return { x: j.x, z: lerp(j.z, n.z, e), mv: 1 }; } }
    return { x: jobs[jobs.length - 1].x, z: jobs[jobs.length - 1].z };
  };
  // crane pembantu tiap grup lain: bergerak menyusuri unit selama kolom & kuda-kuda grup itu dipasang
  const XC = KOM ? KG.map(gr => { const us = gr.u.map(k => KU.find(u => u.k === k)).filter(u => u !== FK), c = crane(); c.vis(false); return { gr, us, c }; }) : [];
  const doXC = (t) => { for (const { gr, us, c } of XC) { const a = gTime(gr, WIN.kolom[0]) - .8, m = gTime(gr, WIN.kolom[1]), b0 = gTime(gr, WIN.kuda[0]), b = gTime(gr, WIN.kuda[1]) + 1; if (t < a || t > b) { c.vis(false); continue; } c.vis(true); const col = t < (m + b0) / 2, f = cl(col ? (t - a) / (m - a) : (t - b0) / (b - b0), 0, .999) * us.length, u = us[f | 0], q = f - (f | 0), s = q * uL(u), xc = ucx(u), x = col ? xc + Math.sin(q * 26) * 10 : xc + Math.sin(q * 9) * 2.5, zb = uz(u, Math.max(2, s - 10)); c.pose(xc + 1.5, zb, u.d > 0 ? 0 : PI, H_.set(x, (col ? P.colTop : P.ridge) + 1.2 + (1 + Math.sin(t * 5)) * 1.6, uz(u, cl(s, 2, uL(u) - 2))), 24); } };
  let act = null; const ACT = new Map();
  const doCranes = (t) => {
    for (let si = 0; si < 2; si++) {
      const jobs = sch[si], C = CR[si]; if (!jobs.length) { C.vis(false); continue; } const b = baseAt(jobs, t); if (!b) { C.vis(false); continue; } C.vis(true);
      if (b.mv && (b.out || t < jobs[0].t0 - .5)) { C.travel(b.x, b.z, b.h || 0); continue; }
      let i = jobs.findIndex(j => t < j.t1 + .45); if (i < 0) i = jobs.length - 1; const j = jobs[i], pv = jobs[i - 1];
      if (t >= j.t0) hookAt(si, j, cl((t - j.t0) / (j.t1 - j.t0)), H_); else {
        hookAt(si, j, 0, H2); if (pv) { hookAt(si, pv, 1, H_); H_.y += 1.6; H_.z += b.z - pv.z; } else H_.set(b.x + (si ? 2 : -2), 9, b.z + 6);
        if (t > j.t0 - .55) { const e = es((t - (j.t0 - .55)) / .55); const top = Math.max(H_.y, H2.y) + 1.2; H_.set(lerp(H_.x, H2.x, e), lerp(H_.y, H2.y, e) + Math.sin(e * PI) * (top - Math.max(H_.y, H2.y)), lerp(H_.z, H2.z, e)); }
      }
      if (t > j.t1 && t < j.t1 + .45) { hookAt(si, j, 1, H_); H_.y += 1.6 * es((t - j.t1) / .45); }
      C.pose(b.x, b.z, 0, H_, 24);
    }
  };
  const doProxies = (t) => {
    for (const p of prox.values()) p.visible = false; blocks.visible = false;
    for (const j of sch[0].concat(sch[1])) {
      if (j.k === 'c') { if (t < j.t0 - 2.4 || t >= j.t1) continue; const m = colProxy(j.it); m.visible = true; colPath(j, cl((t - j.t0) / (j.t1 - j.t0)), B_, T_); D_.subVectors(T_, B_).normalize(); Q.setFromUnitVectors(UPV, D_); m.position.copy(B_); m.quaternion.copy(Q); const id = idOf(j.it); if (t > j.t0 - .2) ACT.set(id, .62); if (t >= j.t0 && (!act || act.cat !== 'kolom' || j.it.c[0] > P.xr)) act = { cat: 'kolom', p: B_.clone().lerp(T_, .55) }; if (t >= j.t0 + LC * .85) { wk(j.xl + (j.xl > P.xr ? -1.1 : 1.1), 0, j.zc - .9, j.xl > P.xr ? PI / 2 : -PI / 2, 1); wk(j.xl + (j.xl > P.xr ? -.9 : .9), 0, j.zc + 1.0, j.xl > P.xr ? PI / 2 : -PI / 2, 2); } }
      else if (sch[0].includes(j)) { // kuda-kuda: rakit di tanah lalu angkat tandem
        const ta = j.t0 - 2.5; if (t < ta || t >= j.t1) continue; const g = trProxy(j.it), { a, b } = g.userData; g.visible = true; const ua = cl((t - ta) / 2.5); const [dy, z] = trPos(j, t < j.t0 ? 0 : (t - j.t0) / (j.t1 - j.t0)); g.position.set(P.xr, 13 + dy, z);
        a.position.y = t < j.t0 ? (1 - es(ua / .3)) * 1.4 : 0; b.position.y = t < j.t0 ? (1 - es((ua - .3) / .3)) * 1.4 : 0; b.visible = ua > .3 || t >= j.t0;
        if (t < j.t0) { blocks.visible = true; blocks.position.set(P.xr, 0, z); if (ua > .6) spark(P.xr, rTop(P.xr) + dy - .2, z, 26); wk(P.xr - .9, 0, z - 1.0, .3, 3); wk(P.xr + 1.4, 0, z + 1.1, PI - .4, 4); wk(KX(21.5), 0, z - 1.0, .2, 5); wk(KX(37.5), 0, z + 1.0, PI, 6); }
        ACT.set(idOf(j.it), .62); act = { cat: 'kuda', p: new V3(KX(33.5), rTop(KX(33.5)) + dy, z) };
      }
    }
  };
  const near = (list, t, lead = .8, tail = .9) => list.filter(it => t > it.tb - lead && t < it.tb + tail);
  const update = (stage) => {
    const t = stageToClock(stage), on = stage >= 0 && stage < 1.5 && t > 13 && t < 89.6; grp.visible = on; act = null; ACT.clear(); if (!on) { S.act = null; return; }
    const k = S.opt + ':' + items('kolom').length + ':' + items('kuda').length; if (!sch || k !== schKey) build();
    wi = 0; spN = 0; for (const g of workers) g.visible = false;
    for (const g of [EX, MX, FB, ...RG, ...SLF]) g.visible = false; yard.visible = t > 21 && t < 52;
    if (yard.visible) { const left = items('kolom').filter(it => it.tb > t).length + items('kuda').filter(it => it.tb > t).length * 2; stacks.forEach((m, i) => m.visible = left > i * 5); spark(KX(35.2), 1.25, FZ(10.6) + Math.sin(U.uTime.value * 1.3) * 1.5, 22); wk(KX(35.2) - .6, 0, FZ(11.6), PI, 7); wk(KX(35.2) + 1.2, 0, FZ(9.4), 0, 8); }
    // pondasi: bor strauss per titik, excavator, mixer cor pedestal
    const fnd = items('pondasi').sort((a, b) => a.tb - b.tb), sts = items('strauss').sort((a, b) => a.tb - b.tb);
    if (t > 12.6 && t < 21) for (let si = 0; si < 2; si++) { const L = sts.filter(it => (it.c[0] > P.xr) === (si === 0)); if (!L.length) continue; const R = RG[si]; let i = L.findIndex(it => t < it.tb + .6); if (i < 0) { R.visible = t < L[L.length - 1].tb + 2.5; i = L.length - 1; } else R.visible = true; const it = L[i], pv = L[i - 1] || null; const side = si === 0 ? 1 : -1; const px = it.c[0] + side * 2.2; let z = it.c[2]; if (pv && t < it.tb - .7) z = lerp(pv.c[2], it.c[2], es((t - (pv.tb + .6)) / Math.max(.1, it.tb - .7 - pv.tb - .6))); else if (!pv && t < it.tb - .7) z = lerp(it.c[2] - 9, it.c[2], es((t - 12.6) / Math.max(.1, it.tb - .7 - 12.6))); R.position.set(px, 0, z); R.rotation.y = side > 0 ? -PI / 2 : PI / 2; const dr = cl((t - (it.tb - .7)) / 1.3); R.userData.aug.rotation.y = U.uTime.value * 9; R.userData.aug.position.y = dr > 0 && dr < 1 ? -Math.sin(dr * PI) * 2.4 : 0; if (dr > 0 && dr < 1) { wk(it.c[0] - side * 1.3, 0, z + 1.2, side > 0 ? PI / 2 : -PI / 2, 9 + si); if (si === 0) act = { cat: 'strauss', p: new V3(it.c[0], .4, z) }; } }
    if (t > 14.2 && t < 21.2 && fnd.length) { EX.visible = true; const L = fnd; let i = L.findIndex(it => t < it.tb + .3); if (i < 0) i = L.length - 1; const it = L[i]; EX.position.set(P.xr + (it.c[0] > P.xr ? 4.5 : -4.5), 0, it.c[2] - 2.5); EX.rotation.y = 0; const { up, a1, a2, bk } = EX.userData; const ph = U.uTime.value * 1.6; up.rotation.y = (it.c[0] > P.xr ? 1 : -1) * (1.2 + Math.sin(ph) * .35); a1.rotation.x = .35 + Math.sin(ph * 2) * .25; a2.rotation.x = .9 + Math.cos(ph * 2) * .3; bk.rotation.x = .6 + Math.sin(ph * 2 + 1) * .5; }
    const peds = items('pedestal').sort((a, b) => a.tb - b.tb); if (t > 15.6 && t < 22.6 && peds.length) { MX.visible = true; let i = peds.findIndex(it => t < it.tb + .5); if (i < 0) i = peds.length - 1; const it = peds[i], pv = peds[Math.max(0, i - 1)]; const z = lerp(pv.c[2], it.c[2], es(cl((t - (pv.tb + .5)) / Math.max(.1, it.tb - pv.tb - 1)))); MX.position.set(P.xr, 0, z + 4.2); MX.rotation.y = 0; MX.userData.dr.rotation.z = U.uTime.value * 2.2; if (t > it.tb - .9 && t < it.tb + .4) { act = { cat: 'pedestal', p: new V3(it.c[0], .8, it.c[2]) }; wk(it.c[0] + (it.c[0] > P.xr ? -1.1 : 1.1), 0, it.c[2] + .7, it.c[0] > P.xr ? PI / 2 : -PI / 2, 11); } }
    const sl = near(items('sloof'), t, .6, .4); if (sl.length && t < 24) { const it = sl[0]; act = { cat: 'sloof', p: new V3(it.c[0], .2, it.c[2]) }; wk(it.c[0] + .8, 0, it.c[2] + .8, 0, 12); wk(it.c[0] - .9, 0, it.c[2] - .6, PI, 13); }
    // flatbed antar profil ke area fabrikasi
    if (t > 18.4 && t < 24.6) { FB.visible = true; const z = t < 21 ? lerp(-26, FZ(7.2), es((t - 18.4) / 2.6)) : t < 22.4 ? FZ(7.2) : lerp(FZ(7.2), -26, es((t - 22.4) / 2.2)); if (KOM) { const u = t < 21 ? es((t - 18.4) / 2.6) : t < 22.4 ? 1 : 1 - es((t - 22.4) / 2.2); FB.position.set(lerp(136, F.x1 + 6, u), 0, 11.5); FB.rotation.y = -PI / 2; } else { FB.position.set(KX(38.6), 0, z); FB.rotation.y = 0; } }
    if (S.opt !== soilKey) { buildPits(); soilKey = S.opt; } soil.visible = t < 80.5; pitG.visible = t < 22.8; soilFull.visible = !pitG.visible;
    doCranes(t); doProxies(t); doXC(t);
    // gording & atap: scissor lift + pekerja di atas
    const gd = items('gording'); if (t > 50.6 && t < 57.4 && gd.length) for (let si = 0; si < 2; si++) { const L = gd.filter(it => (it.c[0] > P.xr) === (si === 0)).sort((a, b) => a.tb - b.tb); if (!L.length) continue; let i = L.findIndex(it => t < it.tb + .3); if (i < 0) i = L.length - 1; const it = L[i]; const x = cl(it.c[0], F.x0 + 1.6, F.x1 - 1.6); const zz = lerp(si ? F.z1 - 4 : F.z0 + 3, si ? F.z0 + 3 : F.z1 - 4, cl((t - 51.2) / 4.4)); const SLx = SLF[si]; SLx.visible = true; SLx.position.set(x, 0, zz); SLx.rotation.y = 0; const h = rTop(x) - 2.35; SLx.setH(h); wk(x, h + .82, zz + .3, PI, 14 + si); ACT.set(idOf(it), .6); if (si === 0) act = { cat: 'gording', p: new V3(it.c[0], it.c[1], F.cz) }; }
    if (t > 57.6 && t < 64) { const za = F.zf - 1 + cl((t - 57.8) / 5.8) * (F.z1 - F.zf + 2); const zs = cl(za, F.zf, F.z1 + .5); for (const [k, x] of [[0, KX(23)], [1, KX(26.5)], [2, KX(33)], [3, KX(36.5)]]) wk(x, sheetY(x) + .02, zs + (k % 2 ? .6 : -.4), k < 2 ? PI / 2 + SL : -PI / 2 - SL, 15 + k); act = { cat: 'atap', p: new V3(KX(33), sheetY(KX(33)), zs) }; for (const it of items('atap')) ACT.set(idOf(it), .45); }
    if (t > 64.4 && t < 68) { const SLx = SLF[0]; SLx.visible = true; if (t < 66.2) { const z = lerp(F.z0 + 2, F.z1 - 2, cl((t - 64.6) / 1.6)); SLx.position.set(F.x1 + 2, 0, z); SLx.rotation.y = 0; SLx.setH(P.brick + 1.6); wk(F.x1 + 2.1, P.brick + 2.42, z, -PI / 2, 15); act = { cat: 'clad', p: new V3(F.x1 + .2, P.brick + 3.5, z) }; } else { const x = lerp(F.x0 + 3, F.x1 - 2, cl((t - 66.2) / 1.4)), zf = S.opt === XO ? F.zf : F.z0; SLx.position.set(x, 0, zf - 2); SLx.rotation.y = PI / 2; SLx.setH(P.brick + 1.6); wk(x, P.brick + 2.42, zf - 2.1, 0, 15); act = { cat: 'clad', p: new V3(x, P.brick + 3.5, zf) }; } for (const it of near(items('clad'), t, .9, 1)) ACT.set(idOf(it), .6); }
    // dinding: perancah + pekerja di lapis yang sedang dipasang
    const sk = S.opt + S.back; if (sk !== scafKey) { buildScaf(); scafKey = sk; }
    const sv = t > 67.6 && t < 75.6; for (const m of scaf) { m.visible = sv; if (sv) m.position.y = t < 68.2 ? -6.8 * (1 - es((t - 67.6) / .6)) : t > 75 ? -6.8 * es((t - 75) / .6) : 0; }
    if (t > 68.2 && t < 74.6) { const L = items('dinding'); let n = 0; for (const it of L) { const u = cl((t - it.tb) / WIN.dinding[3]); if (u <= 0 || u >= 1) continue; const h = Math.min(P.brick, (Math.floor(u * Math.round(P.brick / .25)) + 1) * .25); const b = it.box, alongX = (b[3] - b[0]) > (b[5] - b[2]); const out = alongX ? (b[2] < (LEGACY ? 30 : F.cz) ? -1 : 1) : (b[0] > (LEGACY ? 30 : F.xr) ? 1 : -1); const lv = Math.max(.5, Math.floor((h - .3) / 2) * 2 + .5) + .05; for (let q = 0; q < 2 && n < 6; q++, n++) { const s = .3 + .4 * q + Math.sin(U.uTime.value * .4 + n) * .08; const x = alongX ? lerp(b[0], b[3], s) : (b[0] + b[3]) / 2 + out * .55, z = alongX ? (b[2] + b[5]) / 2 + out * .55 : lerp(b[2], b[5], s); wk(x, lv, z, alongX ? (out > 0 ? PI : 0) : (out > 0 ? -PI / 2 : PI / 2), 20 + n); } ACT.set(idOf(it), .55); if (!act) act = { cat: 'dinding', p: new V3((b[0] + b[3]) / 2, h, (b[2] + b[5]) / 2) }; } }
    // cor lantai dari belakang ke depan: mixer mundur, pekerja meratakan
    const lt = items('lantai').sort((a, b) => a.tb - b.tb); if (t > 73.6 && t < 78.6 && lt.length) { const it = t < lt[0].tb + WIN.lantai[3] + .2 || lt.length < 2 ? lt[0] : lt[1]; const b = it.box; const u = cl((t - it.tb) / WIN.lantai[3]); const ze = Math.max(b[2], b[5] - u * (LEGACY ? 31 : F.l + 1)); MX.visible = true; MX.position.set(P.xr + 1.5, 0, ze - 5.6); MX.rotation.y = PI; MX.userData.dr.rotation.z = U.uTime.value * 2.2; for (let q = 0; q < 3; q++) wk(F.x0 + F.w * (4 + q * 6) / 21 + Math.sin(U.uTime.value * .9 + q) * 1.2, 0, Math.min(b[5] - .5, ze + 1.2 + q * .7), PI, 24 + q); ACT.set(idOf(it), .45); act = { cat: 'lantai', p: new V3(P.xr, .1, ze) }; }
    const pt = near(items('pintu').concat(items('kanopi')), t, .2, .9); if (pt.length && t > 77.8 && t < 81.6) { const it = pt[pt.length - 1]; act = { cat: it.cat, p: new V3(...it.c) }; for (const q of pt) ACT.set(idOf(q), .6); if (it.cat === 'kanopi') { const SLx = SLF[1]; SLx.visible = true; SLx.position.set(lerp(F.x0 + 3, F.x1 - 3, cl((t - 79.2) / 1.6)), 0, F.z0 - 2.5); SLx.rotation.y = PI / 2; SLx.setH(P.canopy.y - 1.25); wk(SLx.position.x, P.canopy.y - .43, F.z0 - 2.5, 0, 27); } else { const d0 = (PJ.gudang.pintu || [{ x0: F.xr - 3, x1: F.xr + 3 }])[0]; wk(d0.x0 + .95, 0, F.z0 - 1, 0, 27); wk(d0.x1 - .85, 0, F.z0 - 1, 0, 28); } }
    const dk = items('dak'); if (t > 81.2 && t < 87.8 && dk.length) { const u = cl((t - 81.4) / 6); const D = DAK, za = D.z0 + 2.4, zb = D.z1 - 3.85; act = { cat: 'dak', p: new V3((D.x0 + D.x1) / 2, D.y + .2, lerp(za, zb, u)) }; for (let q = 0; q < 4; q++) wk(D.x0 + 1.4 + q * 2.6, u > .55 ? D.y + .05 : 0, lerp(za, zb + 1, u) + (q % 2) * 1.4, PI, 29 + q); for (const it of dk) ACT.set(idOf(it), .4); if (u < .5) spark(D.x0 + 3.9 + Math.sin(U.uTime.value) * 3, D.y + .1, lerp(za, zb + 1, u), 18); }
    spG.attributes.position.needsUpdate = true; spG.setDrawRange(0, spN); sparks.visible = spN > 0;
    S.act = ACT.size ? ACT : null;
  };
  return { group: grp, update, get act() { return act; } };
}
