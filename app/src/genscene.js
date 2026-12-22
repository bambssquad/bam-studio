// Isi adegan generik (proyek non-KIG): tabrakan, potongan, pintu, perabot, tanaman, maket, lampu. Semua dari F/P/PJ.
import { PJ, P, F, rTop, sheetY, OPTS } from './project.js'; import { KOM, KU, KG, FK, unitAt, uz, uL, ucx, uTop, EL } from './kunit.js'; import { PJU_LAMP } from './gen/fasad.js';
const g = PJ.gudang, SITE = P.site, KT = PJ.konteks || {}, ROAD = KT.jalan || { z: -8, w: 8 };
const B = (x0, x1, z0, z1, y0, y1) => ({ x0, x1, z0, z1, y0, y1 });
const AX = P.axesL.filter(a => !a.opt).map(a => a.z), HASX = P.axesL.some(a => a.opt), XOPT = HASX ? P.axesL.find(a => a.opt).opt : null;
export const DR = (g.pintu || []).filter(d => (d.sisi || 'depan') === 'depan')[0] || { x0: F.xr - 3, x1: F.xr + 3, h: 5 };
export const DW = DR.x1 - DR.x0;
// pintu geser: b = dinding depan tapak utama, a = dinding depan perpanjangan (opsi)
export const DOORS = [['b', F.z0, ''], ...(HASX ? [['a', F.zf, XOPT]] : [])];
export const GATE = { x0: P.gate.x0, x1: P.gate.x1, w: (P.gate.x1 - P.gate.x0) / 2 };
export const ROADZ = ROAD.z;
// kotak tabrakan kompleks: dinding tiap unit (celah pintu), firewall, bangunan pendukung, pagar poligon
const GB_ = KOM ? PJ.site.gerbang : null;
function komBoxes(st) { const w = .12, wall = (x0, z0, x1, z1, y1 = 7.4) => st.push(B(Math.min(x0, x1) - (x0 === x1 ? w : 0), Math.max(x0, x1) + (x0 === x1 ? w : 0), Math.min(z0, z1) - (z0 === z1 ? w : 0), Math.max(z0, z1) + (z0 === z1 ? w : 0), 0, y1));
  for (const u of KU) { const xc = ucx(u), f = uz(u, 0), r = uz(u, uL(u)); wall(u.x0, f, xc - 2.5, f); wall(xc + 2.5, f, u.x1, f); wall(u.x0, r, u.x1, r); wall(u.x0, u.z0, u.x0, u.z1); wall(u.x1, u.z0, u.x1, u.z1); }
  for (const m of PJ.site.massa || []) if (/^pagar/i.test(m.n || '')) for (const p of m.p) for (let i = 0; i < p.o.length; i++) { const a = p.o[i], b = p.o[(i + 1) % p.o.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (Math.abs(a[0] - b[0]) < .02 || Math.abs(a[1] - b[1]) < .02) { st.push(B(Math.min(a[0], b[0]) - .03, Math.max(a[0], b[0]) + .03, Math.min(a[1], b[1]) - .03, Math.max(a[1], b[1]) + .03, 0, 2.6)); continue; } const n = Math.ceil(L / 1.2); for (let k = 0; k < n; k++) { const x0 = a[0] + (b[0] - a[0]) * k / n, x1 = a[0] + (b[0] - a[0]) * (k + 1) / n, z0 = a[1] + (b[1] - a[1]) * k / n, z1 = a[1] + (b[1] - a[1]) * (k + 1) / n; st.push(B(Math.min(x0, x1), Math.max(x0, x1), Math.min(z0, z1), Math.max(z0, z1), 0, 2.6)); } } }
export class World { constructor(S) { this.S = S; this.limit = KOM ? [-202, 158, -102, SITE.d + 1] : [-60, SITE.w + 60, ROAD.z - ROAD.w, SITE.d + 1]; this.door = { b: 0, a: 0, g: 0 }; this.doorK = {}; const w = .12, st = this.st = [];
    const wall = (x0, x1, z0, z1, y1 = 6, y0 = 0) => st.push(B(Math.min(x0, x1) - (x0 === x1 ? w : 0), Math.max(x0, x1) + (x0 === x1 ? w : 0), Math.min(z0, z1) - (z0 === z1 ? w : 0), Math.max(z0, z1) + (z0 === z1 ? w : 0), y0, y1));
    const sd = KOM ? { depan: false, belakang: false, kiri: false, kanan: false } : g.dinding?.sisi || { depan: true, belakang: true, kiri: true, kanan: true }; if (KOM) komBoxes(st);
    if (sd.depan !== false) { wall(F.x0, DR.x0, F.z0, F.z0); wall(DR.x1, F.x1, F.z0, F.z0); } if (sd.kanan !== false) wall(F.x1, F.x1, F.z0, F.z1); if (sd.kiri !== false) wall(F.x0, F.x0, F.z0, F.z1); if (sd.belakang !== false) { wall(F.x0, F.x1, F.z1, F.z1); st[st.length - 1].back = 1; }
    for (const x of [F.x0, F.x1]) for (const z of AX) st.push(B(x - .24, x + .24, z - .18, z + .18, 0, F.colTop));
    for (const o of [...(KT.gudang || []), ...(KT.bangunan || [])]) st.push(Object.assign(B(o.x0 - .1, o.x1 + .1, o.z0 - .1, o.z1 + .1, 0, o.h ?? 4), (KT.bangunan || []).includes(o) ? { rm: o.nama } : {}));
    if (PJ.site?.pagar !== false) { wall(0, GATE.x0 - .3, 0, 0, 3); wall(GATE.x1 + .3, SITE.w, 0, 0, 3); wall(0, 0, 0, SITE.d, 3); wall(SITE.w, SITE.w, 0, SITE.d, 3); wall(0, SITE.w, SITE.d, SITE.d, 3); }
    this.D = HASX ? [B(F.x0, DR.x0, F.zf - .12, F.zf + .12, 0, 6), B(DR.x1, F.x1, F.zf - .12, F.zf + .12, 0, 6), B(F.x0 - .12, F.x0 + .12, F.zf, F.z0, 0, 6), B(F.x1 - .12, F.x1 + .12, F.zf, F.z0, 0, 6)] : []; this.props = []; }
  ground(x, z, y) { return this.rm ? this.rm.ground(x, z, y) : 0; }
  boxes() { const a = this.st.filter(b => !(b.back && this.S.back !== 'closed' && this.S.stage > .7)).concat(this.props); if (this.rm) a.push(...this.rm.boxes()); if (this.S.opt === XOPT) a.push(...this.D); const inF = (b) => b.x1 > F.x0 - .3 && b.x0 < F.x1 + .3 && b.z1 > F.zf - .3 && b.z0 < F.z1 + .3; if (this.S.stage < 1.5) return this.S.stage > .75 ? a : this.S.stage < -.09 ? a.filter(b => !inF(b)).concat(this.eks || []) : a.filter(b => !inF(b));
    if (KOM) { for (const u of KU) { const e = u === FK ? this.door.b : this.doorK[u.k] ?? 1, xc = ucx(u), z = uz(u, 0) - u.d * .18; if (e < .97) a.push(B(xc - 2.5 * (1 + e), xc - 2.5 * e, z - .1, z + .1, 0, 6), B(xc + 2.5 * e, xc + 2.5 * (1 + e), z - .1, z + .1, 0, 6)); } const gg = this.door.g, h = GB_.z1 - GB_.z0; if (gg < .95) a.push(B(GB_.x - .1, GB_.x + .1, GB_.z0 + h * gg, GB_.z1, 0, 2.4)); return a; }
    const dz = (z, t) => a.push(B(DR.x0 + t * DW, DR.x1 + t * DW, z - .26, z - .1, 0, 5)); dz(F.z0, this.door.b); if (this.S.opt === XOPT) dz(F.zf, this.door.a); const gg = this.door.g; if (gg < .95 && PJ.site?.pagar !== false) a.push(B(GATE.x0, GATE.x1 - (GATE.x1 - GATE.x0) * gg, .2, .4, 0, 2.6)); return a; }
  hit(q, r) { for (const b of this._c || (this._c = this.boxes())) if (q.x > b.x0 - r && q.x < b.x1 + r && q.z > b.z0 - r && q.z < b.z1 + r && q.y > b.y0 - r && q.y < b.y1 + r) return true; if (KOM) { const u = unitAt(q.x, q.z); return !!u && q.y > uTop(u, q.x) - .15; } return q.z > F.zf - 1 && q.z < F.z1 && q.x > F.x0 && q.x < F.x1 && q.y > sheetY(q.x) - .3; }
  tick() { this._c = null; } }
export const inside = (p, opt, eks) => KOM ? (() => { const u = unitAt(p.x, p.z, -.1); return !!u && !eks && p.y < uTop(u, p.x) + .1; })() : p.x > F.x0 && p.x < F.x1 && p.z > (eks ? F.z1 + .3 : opt === XOPT ? F.zf : F.z0) && p.z < F.z1 && p.y < F.ridge;
// potongan A-A (melintang, sumbu z), B-B (memanjang, sumbu x), denah
const sc = Math.max(F.w, F.l) / 30;
export const SEC = { aa: { n: 'A-A', ax: 'z', min: F.zf - 6, max: F.z1 + 4, def: (AX[Math.floor(AX.length / 2) - 1] + AX[Math.floor(AX.length / 2)]) / 2 || F.cz, nrm: [0, 0, -1], sheet: PJ.lembar?.aa ?? 7, cam: (p) => [[F.cx + 4.5 * sc, 8 * sc, p - 42 * sc], [F.cx - 1, F.colTop * .4, p]] },
  bb: { n: 'B-B', ax: 'x', min: KOM ? -190 : -.5, max: SITE.w + .5, def: F.xr + .8, nrm: [1, 0, 0], sheet: PJ.lembar?.bb ?? 8, cam: (p) => [[p + 52 * sc, 8 * sc, F.cz - 2.5], [p, F.colTop * .42, F.cz - 2.5]] },
  dn: { n: 'Denah', ax: 'y', min: .3, max: F.ridge + 1, def: 1.6, nrm: [0, 1, 0], sheet: PJ.lembar?.dn ?? 3, cam: (p) => [[F.cx, 62 * sc, F.cz + 9 * sc], [F.cx, 0, F.cz - 1]] } };
// lampu: highbay di dalam gudang + flood di pintu + lampu jalan tapak
export const HB = KOM ? KU.flatMap(u => { const o = []; for (let s = 6; s < uL(u); s += 12) for (const e of [-5.75, 5.75]) o.push([ucx(u) + e, 6.2, uz(u, s)]); return o; }) : (() => { const xs = F.w > 16 ? [F.x0 + F.w / 4, F.x1 - F.w / 4] : [F.xr], o = []; for (let i = 0; i < AX.length - 1; i++) for (const x of xs) o.push([x, F.colTop - 1.5, (AX[i] + AX[i + 1]) / 2]); return o; })();
export const FLOOD = (z) => [DR.x0 + .5, (DR.x0 + DR.x1) / 2, DR.x1 - .5].map(x => [x, Math.min(DR.h + 2, F.colTop - 1), z - .22]);
export const FLOODK = KU.flatMap(u => [-3.5, 3.5].map(e => [ucx(u) + e, 7.0, uz(u, 0) - u.d * .3, u.d]));
export const STREET = KOM ? PJU_LAMP.map(([x, , z]) => [x, 0, z]) : [[Math.max(1, GATE.x0 - 1.2), 0, 1.2], [.75, 0, Math.min(SITE.d - 2, F.zf * .5 + 2)], [SITE.w - .75, 0, Math.min(SITE.d - 2, F.zf * .5 + 2)]];
export function giLamps(opt, EX) { const L = []; if (!EX) for (const p of HB) L.push({ p, c: [17, 16.2, 14.6], spot: [0, -1, 0, .62, .12] }); const fz = opt === XOPT ? F.zf : F.z0; if (KOM) { if (!EX) for (const [x, y, z, d] of FLOODK) L.push({ p: [x, y, z - d * .4], c: [15, 13.2, 10.2], spot: [0, -.84, -.54 * d, .92, .2] }); } else if (!EX) for (const p of FLOOD(fz)) L.push({ p: [p[0], p[1], p[2] - .5], c: [9, 8, 6.2], spot: [0, -.86, -.5, .85, .25] }); if (!KOM) for (const [x, , z] of STREET) L.push({ p: [x, 6.6, z], c: [9, 7.4, 5], spot: [0, -1, 0, .7, .05] }); return L; }
export const GIBOX = KOM ? { min: [-196, -.4, -100], size: [346, 13, 186], dim: [173, 13, 93] } : { min: [-5, -.4, Math.min(-5, ROAD.z + ROAD.w / 2)], size: [SITE.w + 10, Math.ceil(F.ridge + 5), SITE.d + 5 - Math.min(-5, ROAD.z + ROAD.w / 2)] };
// perabot dan aktor
export function furnish(A, ctx) { const { world, U, Path, THREE, scene, setHL } = ctx; const hb = HB;
  if (KOM) { for (const d of [1, -1]) A.many('floodlight', FLOODK.filter(f => f[3] === d).map(([x, y, z]) => [x, y, z, d > 0 ? Math.PI : 0]), A.lampG); A.fl = { P: new THREE.Group(), D: new THREE.Group() }; A.ctxG = new THREE.Group(); scene.add(A.ctxG); A.eksG = new THREE.Group(); A.root.add(A.eksG); A.eksG.visible = false; A.walk = []; const hero = A.actor('worker', scene); if (hero) { hero.o.visible = false; hero.play('idle', 0); } return hero; }
  A.many('highbay', hb, A.lampG, false);
  const rk = [], pc = [], pr = []; const rx = [F.x1 - 1.2, F.x1 - 4.9].filter(x => x > F.x0 + 6); for (const x of rx) for (let z = F.z0 + 4; z < F.z1 - 2.5; z += 2.78) rk.push([x, 0, z + .4, Math.PI / 2]); A.many('rack_bay', rk);
  rk.forEach(([x, , z], i) => { for (const [k, y] of [[0, 0], [1, 1.75], [2, 3.45]]) for (const d of [-.66, .66]) { const h = Math.sin(i * 12.9 + k * 7.1 + d) * .5 + .5; if (h > .2) (h > .58 ? pr : pc).push([x, y ? y + .06 : 0, z + d, Math.PI / 2, .92]); } world.props.push({ x0: x - .6, x1: x + .6, z0: z - 1.4, z1: z + 1.4, y0: 0, y1: 5.5 }); });
  const px = F.x0 + 2; for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { const z = F.z1 - 8 + i * 1.55; if (z < F.z0 + 3) continue; pc.push([px + j * 1.35, 0, z, (i * 7 + j) % 3 * .03]); } world.props.push({ x0: px - .7, x1: px + 3.4, z0: F.z1 - 8.8, z1: F.z1 - 1.6, y0: 0, y1: 1.6 });
  A.many('pallet_cartons', pc); A.many('pallet_rolls', pr);
  A.many('extinguisher', [[F.x0 + .35, 1.0, F.z0 + 8, Math.PI / 2], [F.x1 - .38, 1.0, F.cz, -Math.PI / 2]]); A.many('power_box', [[F.x0 + .3, 1.4, F.z0 + 9.6, Math.PI / 2]]);
  A.many('street_lamp', STREET.map(([x, y, z], i) => [x, y, z, i === 0 ? Math.PI / 2 : i === 1 ? Math.PI / 2 : -Math.PI / 2]), A.out);
  const rl = []; if (PJ.site?.tanaman !== false) for (let x = -100; x < SITE.w + 220; x += 32) if (Math.abs(x - (GATE.x0 + GATE.x1) / 2) > 8) rl.push([x, -.1, ROAD.z - ROAD.w / 2 - 1.2, 0]); A.many('street_lamp', rl, A.ctxG = new THREE.Group()); scene.add(A.ctxG);
  A.fl = {}; for (const [k, z, o] of DOORS) { A.fl[o || 'P'] = new THREE.Group(); A.many('floodlight', FLOOD(z).map(p => [...p, Math.PI]), A.fl[o || 'P']); A.lampG.add(A.fl[o || 'P']); } if (!A.fl.D) A.fl.D = new THREE.Group(); if (!A.fl.P) A.fl.P = new THREE.Group();
  if (PJ.site?.parkir) { A.many('car', PJ.site.parkir.mobil || [], A.out); A.many('motorbike', PJ.site.parkir.motor || [], A.out); }
  const pkx = Math.max(2.5, GATE.x0 - 8), pkz = Math.max(3, Math.min(F.zf - 4, 6)); A.one('car', pkx, 0, pkz, 0); A.many('motorbike', [0, 1, 2, 3].map(i => [pkx + 3 + i * 1.2, 0, pkz - 1.5, Math.PI]), A.out); world.props.push({ x0: pkx - 1, x1: pkx + 1, z0: pkz - 2.3, z1: pkz + 2.3, y0: 0, y1: 1.6 });
  const tz = Math.max(4.5, 11.4 * F.z0 / 22), tx = Math.min(SITE.w - 2.5, (DR.x0 + DR.x1) / 2 + 5.95 * Math.min(1, F.w / 21)); A.one('truck_box', tx, 0, tz, .18); world.props.push({ x0: tx - 1.3, x1: tx + 1.3, z0: tz - 3.4, z1: tz + 3.4, y0: 0, y1: 2.9 });
  A.eksG = new THREE.Group(); A.root.add(A.eksG); A.eksG.visible = false;
  const fx = (F.x0 + Math.min(...(rx.length ? rx : [F.x1])) ) / 2; const fz0 = Math.max(F.z0 + 4, F.cz - 2); const fk = A.one('forklift', fx, 0, fz0 + 1, 0, A.in); A.fork = fk && { o: fk, path: new Path([[fx + 1, fz0], [fx + 1, F.z1 - 3], [fx - 2, F.z1 - 2.5], [fx - 2.6, F.z1 - 5], [fx - 2.6, fz0 + .5], [fx - .6, fz0 - .5]], 1.9) };
  const tc = PJ.site?.tanaman === false ? null : A.one('truck_cont', -90, -.07, ROAD.z + ROAD.w * .25, Math.PI / 2, A.ctxG); A.truck = tc;
  const hero = A.actor('worker', scene); if (hero) { hero.o.visible = false; hero.play('idle', 0); } A.walk = [];
  const w1 = A.actor('npc_a'); if (w1) { const z0 = Math.max(2, F.zf - 9), z1 = F.zf - 2; w1.path = new Path([[DR.x0, z0], [DR.x0, z1], [DR.x1 + 1, z1], [DR.x1 + 1, z0]], 1.01); w1.play('walk', 0); A.walk.push(w1); }
  const w2 = A.actor('npc_a', A.in); if (w2) { w2.path = new Path([[fx - 1, F.z0 + 6], [fx - 1, F.z0 + 13], [fx + 3, F.z0 + 13], [fx + 3, F.z0 + 6]], 1.01); w2.path.d = 9; w2.play('walk', 0); A.walk.push(w2); }
  const t1 = A.actor('npc_b'); if (t1) { t1.o.position.set(tx - 2.2, 0, tz + 1); t1.o.rotation.y = -1.9; t1.play('talk', 0); } const t2 = A.actor('npc_a'); if (t2) { t2.o.position.set(tx - 3.5, 0, tz + .8); t2.o.rotation.y = 1.45; t2.play('idle', 0); }
  let li = 0; const LP = (x, y, z, gg, c, r = 1, g2 = .93, b = .82) => { if (li < 30) { U.uLampP.value[li].set(x, y, z, gg); U.uLampC.value[li++].setRGB(c * r, c * g2, c * b); } };
  for (const [x, y, z] of hb) LP(x, y, z, 0, 16); for (const p of FLOOD(F.z0)) LP(p[0], p[1], p[2] - .6, 3, 9, 1, .88, .68); for (const [x, , z] of STREET) LP(x, 7.8, z, 3, 10, 1, .82, .55); for (const x of [-36, -4, SITE.w + 20, SITE.w + 52]) LP(x, 7.8, ROAD.z - ROAD.w / 2 + 1, 4, 12, 1, .8, .5);
  return hero; }
export function plants(veg) { if (PJ.site?.tanaman === false) return; const a = (t, x, z, s, y = 0) => veg.add(t, x, z, s, y); const W = SITE.w, D = SITE.d, gx = GATE.x0;
  for (let z = .9; z < Math.min(D - 1, F.zf - 1); z += .7) { a(['shrub_a', 'broadleaf', 'fern', 'shrub_b'][(z * 3 | 0) % 4], .95, z, .72, .1); a(['shrub_b', 'fern', 'shrub_a'][(z * 4 | 0) % 3], W - .95, z, .72, .1); }
  a('palm', Math.max(1.5, gx - 1.6), 1.4, .85, .1); a('palm', Math.min(W - 1.5, GATE.x1 + 1.6), 1.4, .85, .1); a('tree_b', .95, Math.min(D - 2, F.zf * .6 + 3), .6, .1);
  const rz = ROAD.z + ROAD.w / 2 + 1.6; for (let x = -12; x < W + 30; x += 9.5) { if (x > gx - 12 && x < GATE.x1 + 30) continue; a(['tree_flower', 'tree_a', 'tree_b'][Math.abs(Math.round(x)) % 3], x, rz, .7, -.12); }
  for (let x = -20; x < W + 40; x += 13) a(['tree_a', 'tree_flower', 'tree_b'][Math.abs(Math.round(x / 13)) % 3], x, ROAD.z - ROAD.w / 2 - 3, .9, -.12);
  let s = 3; const r = () => ((s = s * 16807 % 2147483647) / 2147483647); for (let i = 0; i < 1200; i++) { const x = -30 + r() * (W + 70), z = r() < .55 ? -.6 - r() * 1.6 : ROAD.z - ROAD.w / 2 - r() * 8; if (x > gx - 2 && x < GATE.x1 + 2 && z > ROAD.z) continue; a('grass_tuft', x, z, .7 + r() * .9, -.12); } }
export const MAKET = KOM ? { x0: -206, x1: 160, z0: -108, z1: 90, road: { w: 1, h: 1, x: 0, z: -90 } } : { x0: -10, x1: SITE.w + 10, z0: ROAD.z - ROAD.w / 2 - 3, z1: SITE.d + 8, road: { w: SITE.w + 20, h: ROAD.w, x: SITE.w / 2, z: ROAD.z } };
export const POSE = KOM ? [[214, 74, -112], [58, 0, 6], 36] : [[F.cx + 88 * sc, 62 * sc, F.zf - 100 * sc], [F.cx - 3.5, 3, F.cz - 3], 38];
export const WALK0 = KOM ? [122, 9] : [(GATE.x0 + GATE.x1) / 2, Math.max(4, F.zf - 8)];
export const BOUNDS = KOM ? [-198, 144, -98, 83] : [-20, SITE.w + 20, ROAD.z - 12, SITE.d + 1];
export const truckAt = (t) => { const L = SITE.w + 340, x = ((t * 7.5) % L) - 140; return [x, ROAD.z + ROAD.w * .25, Math.PI / 2]; };
export const DOORCAT = { rows: [['Bukaan', `${DW.toFixed(2)} × ${(+DR.h).toFixed(2)} m`], ['Gerak', 'ketuk untuk buka / tutup']], c: [(DR.x0 + DR.x1) / 2, DR.h / 2, F.z0], box: [DR.x0 - .25, 0, F.z0 - .3, DR.x1 + .25, DR.h, F.z0] };
export const GATECAT = KOM ? { rows: [['Bukaan', '11,08 × 2,40 m'], ['Tipe', 'pagar geser 1 daun di rel + pintu swing motor 1,08 m'], ['Gerak', 'ketuk untuk buka / tutup']], c: [GB_.x, 1.5, 9], box: [GB_.x - .2, 0, GB_.z0, GB_.x + .2, 2.4, GB_.z1] } : { rows: [['Lebar', `${(GATE.x1 - GATE.x0).toFixed(2)} m (2 × ${GATE.w.toFixed(2)})`], ['Gerak', 'ketuk untuk buka / tutup']], c: [(GATE.x0 + GATE.x1) / 2, 1.5, 0], box: [GATE.x0, 0, 0, GATE.x1, 2.6, .4] };
