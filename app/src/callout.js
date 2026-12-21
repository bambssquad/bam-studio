import { PJ, P, F, LEGACY, fmt, pm } from './project.js';
// Callout material & spek: label 3D dengan garis penunjuk, teks dipecah per halaman dan berganti dengan animasi.
import * as THREE from 'three';
const CLD_KIG = {
  kolom: { t: 'Kolom WF 300', p: ['{n} batang, tinggi 12 m', 'Level +1,00 sampai +13,00', 'Jarak as 6 m, bentang 21 m'] },
  kuda: { t: 'Kuda-kuda WF 250', p: ['Bentang 21 m', 'Kemiringan 14°', 'Level +13,00 sampai +15,87'] },
  gording: { t: 'Gording CNP 125', p: ['Jarak 1,2 m', 'Panjang 32 m', 'Elevasi +13,14'] },
  atap: { t: 'Penutup atap', p: ['±758 m², 2 sisi', 'Kemiringan 14°', 'Bubungan +16,08'] },
  dinding: { t: 'Dinding 15 cm', p: ['Tinggi 6 m', 'Pintu 6 × 5 m di as B'] },
  clad: { t: 'Cladding', p: ['+6,00 sampai bidang atap', 'Lapis 6,00 · 9,45 · 12,00'] },
  kanopi: { t: 'Sosoran 21 × 5 m', p: ['Tepi bawah +9,45', 'Rangka double L 50 × 50'] },
  pintu: { t: 'Pintu geser 2 daun', p: ['Bukaan 6 × 5 m'] },
  dak: { t: 'Dak mezzanine B7', p: ['12 × 24 m, lantai +4,00', 'Multiplek 18 mm di atas hollow', 'Balok WF 200, kolom grid 6 m'] },
  leger: { t: 'Leger CNP 125', p: ['Isian besi Ø12', 'Tinggi 0,8 m, +12,20 ke +13,00'] },
  tali: { t: 'Tali angin Ø16', p: ['Silang, 4 pasang per trafe', 'Trafe A–B, B–C, D–E, F–G'] },
  trek: { t: 'Trekstang Ø12', p: ['Di 1/3 bentang gording'] },
  talang: { t: 'Talang lembah', p: ['Panjang 32 m', 'Lebar ±0,44 m'] },
  pedestal: { t: 'Pedestal beton', p: ['0,45 × 0,30 m', 'Tinggi 2 m, −1,00 ke +1,00'] },
  strauss: { t: 'Strauss Ø30', p: ['2 per pondasi, panjang 4 m', '−1,40 sampai −5,40'] },
  pondasi: { t: 'Pondasi plat', p: ['2,00 × 2,00 × 0,40 m', '−1,00 sampai −1,40'] },
  sloof: { t: 'Sloof 25 × 40 cm', p: ['Level atas ±0,00'] },
  lantai: { t: 'Lantai gudang', p: ['21 × 30 m = 630 m²', 'Level ±0,00'] },
};
const g = PJ.gudang, PR = g.profil || {}, PD = g.pondasi || {}, DRr = (g.pintu || [])[0], ST = PD.strauss, PL = PD.plat || [2, 2, .4], PE = PD.pedestal || [.45, .3], SLf = PD.sloof || [.25, .4], deg = Math.round(Math.atan(P.slope) * 180 / Math.PI), nk = P.axesL.filter(a => !a.opt).length, NSP = g.nBentang || 1, SPW = g.bentang || F.w;
const roofA = 2 * (F.w / 2 + P.eaveOver) / Math.cos(Math.atan(P.slope)) * (F.l + 2 * P.gableOver), cm = (v) => Math.round(v * 100);
const CLD_GEN = {
  kolom: { t: `Kolom ${PR.kolom || 'baja'}`, p: [`{n} batang, tinggi ${fmt(P.colTop - P.ped, 1)} m`, `Level ${pm(P.ped)} sampai ${pm(P.colTop)}`, `Jarak as ${fmt(F.l / Math.max(1, nk - 1), 1)} m, bentang ${NSP > 1 ? NSP + ' × ' + fmt(SPW, 1) : fmt(F.w, 1)} m`] },
  kuda: { t: `Kuda-kuda ${PR.kuda || 'baja'}`, p: [NSP > 1 ? `Bentang ${NSP} × ${fmt(SPW, 1)} m` : `Bentang ${fmt(F.w, 1)} m`, `Kemiringan ${g.kemiringanDeg ?? deg}°`, `Level ${pm(P.colTop)} sampai ${pm(g.bubungan ?? P.rTopRidge)}`] },
  gording: { t: `Gording ${PR.gording || 'CNP'}`, p: [`Jarak ${fmt(PR.gordingJarak ?? 1.2, 1)} m`, `Panjang ${fmt(F.l + 2 * P.gableOver, 0)} m`] },
  atap: { t: 'Penutup atap', p: [`±${Math.round(roofA)} m², 2 sisi`, `Kemiringan ${g.kemiringanDeg ?? deg}°`, `Bubungan ${pm(g.bubungan ?? P.ridge)}`] },
  dinding: { t: `Dinding ${cm(P.wall)} cm`, p: [`Tinggi ${fmt(P.brick, 1)} m`, ...(DRr ? [`Pintu ${fmt(DRr.x1 - DRr.x0, 1)} × ${fmt(DRr.h, 1)} m`] : [])] },
  clad: { t: 'Cladding', p: [`${pm(P.brick)} sampai bidang atap`] },
  kanopi: { t: `Sosoran ${fmt(F.w, 0)} × ${fmt(P.canopy.len, 0)} m`, p: [`Tepi bawah ${pm(P.canopy.y)}`] },
  pintu: { t: 'Pintu geser 2 daun', p: [DRr ? `Bukaan ${fmt(DRr.x1 - DRr.x0, 1)} × ${fmt(DRr.h, 1)} m` : 'Pintu geser'] },
  dak: { t: (PJ.dak || [])[0]?.nama || 'Dak mezzanine', p: (PJ.dak || []).length ? [`${fmt(PJ.dak[0].x1 - PJ.dak[0].x0, 0)} × ${fmt(PJ.dak[0].z1 - PJ.dak[0].z0, 0)} m, lantai ${pm(PJ.dak[0].y ?? 4)}`] : [''] },
  leger: { t: `Leger ${PR.leger || PR.gording || 'CNP'}`, p: [`Di bawah ujung kolom ${pm(P.colTop)}`] },
  tali: { t: `Tali angin ${PR.tali || 'Ø16'}`, p: ['Silang di trafe ujung dan tengah'] },
  trek: { t: `Trekstang ${PR.trek || 'Ø12'}`, p: ['Di 1/3 bentang gording'] },
  talang: { t: 'Talang', p: [`Panjang ${fmt(F.l + 2 * P.gableOver, 0)} m`] },
  pedestal: { t: 'Pedestal beton', p: [`${fmt(PE[0])} × ${fmt(PE[1])} m`, `${pm(P.found)} ke ${pm(P.ped)}`] },
  strauss: { t: ST ? `Strauss Ø${cm(ST.d ?? .3)}` : 'Galian', p: ST ? [`${ST.n ?? 2} per pondasi`, `${pm(P.found - PL[2])} sampai ${pm(ST.bawah)}`] : [''] },
  pondasi: { t: 'Pondasi plat', p: [`${fmt(PL[0])} × ${fmt(PL[1])} × ${fmt(PL[2])} m`, `${pm(P.found)} sampai ${pm(P.found - PL[2])}`] },
  sloof: { t: `Sloof ${cm(SLf[0])} × ${cm(SLf[1])} cm`, p: ['Level atas ±0,00'] },
  lantai: { t: 'Lantai gudang', p: [`${fmt(F.w, 0)} × ${fmt(F.l, 0)} m = ${Math.round(F.w * F.l)} m²`, 'Level ±0,00'] },
};
export const CLD = LEGACY ? CLD_KIG : CLD_GEN;
export const HLC = new Set(['kolom', 'leger', 'kuda', 'gording', 'trek', 'tali', 'talang', 'atap', 'dinding', 'clad', 'girt', 'kanopi', 'pintu', 'dak', 'pedestal']);
const ORDER = ['kolom', 'kuda', 'gording', 'atap', 'dinding', 'clad', 'dak', 'kanopi', 'pintu', 'leger', 'tali', 'trek', 'talang', 'pedestal'];
const CSS = `#cls{position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:3}
.cl{position:absolute;left:0;top:0;will-change:transform;opacity:0;transition:opacity .3s}
.cl.on{opacity:1}
.cld{position:absolute;left:-5px;top:-5px;width:10px;height:10px;border-radius:50%;background:var(--c);box-shadow:0 0 0 2px rgba(17,19,18,.55),0 0 14px var(--c)}
.cll{position:absolute;left:0;top:0;overflow:visible;width:1px;height:1px}
.cll line{stroke:rgba(241,242,238,.85);stroke-width:1.2;stroke-dasharray:240;stroke-dashoffset:240;transition:stroke-dashoffset .45s cubic-bezier(.22,1,.36,1)}
.cl.on .cll line{stroke-dashoffset:0}
.clb{position:absolute;left:0;top:0;padding:8px 12px 9px;border-radius:10px;background:rgba(17,19,18,.86);border:1px solid rgba(241,242,238,.12);white-space:nowrap;opacity:0;transform:translateY(6px);transition:transform .42s cubic-bezier(.22,1,.36,1) .14s,opacity .3s .14s}
.cl.on .clb{opacity:1;transform:none}
.clt{display:block;font-size:13.5px;font-weight:500;color:#f1f2ee;line-height:18px}
.clt::before{content:'';display:inline-block;width:3px;height:13px;border-radius:2px;background:var(--c);margin-right:8px;vertical-align:-2px}
.clp{display:block;margin-top:2px;padding-left:11px;font-size:12.5px;line-height:17px;color:#b9beb8;font-variant-numeric:tabular-nums;min-height:17px}
.cw{display:inline-block;white-space:pre;animation:cwi .42s cubic-bezier(.22,1,.36,1) calc(var(--d,0ms) + var(--i)*38ms) both}
@keyframes cwi{from{transform:translateY(8px);opacity:0;filter:blur(3px)}}
.cout .cw{animation:cwo .2s ease-in calc(var(--i)*20ms) both}
@keyframes cwo{to{transform:translateY(-6px);opacity:0;filter:blur(3px)}}
#pins.hlo{opacity:0;pointer-events:none}
@media(max-width:600px){.clt{font-size:12.5px}.clp{font-size:11.5px}.clb{padding:7px 10px 8px}}
@media(prefers-reduced-motion:reduce){.cw,.clb,.cll line,.cl{transition:none!important;animation:none!important}}`;
export const words = (s) => s.split(/(\s+)/).filter(Boolean).map((w, i) => `<span class="cw" style="--i:${i}">${w.replace(/</g, '&lt;')}</span>`).join('');
const setText = (el, s) => { el.classList.add('cout'); setTimeout(() => { el.classList.remove('cout'); el.innerHTML = words(s); }, 230); };
export const clCss = () => { if (!document.getElementById('clcss')) { const st = document.createElement('style'); st.id = 'clcss'; st.textContent = CSS; document.head.appendChild(st); } };
export function makeCallouts({ cam, root, reg, CATS, S, pick, phone }) {
  clCss();
  const box = document.createElement('div'); box.id = 'cls'; root.appendChild(box); const v = new THREE.Vector3();
  const nSlot = () => phone() ? 2 : 3; const slots = []; let on = false, qi = 0, T = 0;
  const count = (c) => (reg.cats[c] || []).filter(i => !reg.items[i].opt || reg.items[i].opt === S.opt).length;
  const pages = (c) => CLD[c].p.map(p => p.replace('{n}', count(c)));
  const mk = () => { const e = document.createElement('div'); e.className = 'cl'; e.innerHTML = '<svg class="cll"><line x1="0" y1="0" x2="0" y2="0"/></svg><i class="cld"></i><div class="clb"><b class="clt"></b><span class="clp"></span></div>'; box.appendChild(e); return { e, ln: e.querySelector('line'), b: e.querySelector('.clb'), t: e.querySelector('.clt'), p: e.querySelector('.clp'), c: null, a: null, pg: 0, tn: 0, st: 'idle' }; };
  const scr = (p) => { v.copy(p).project(cam); return { x: (v.x + 1) / 2 * innerWidth, y: (1 - v.y) / 2 * innerHeight, ok: v.z < 1 && Math.abs(v.x) < .86 && v.y < .8 && v.y > -.72 }; };
  const anchor = (c, k, n) => { const ids = (reg.cats[c] || []).filter(i => !reg.items[i].opt || reg.items[i].opt === S.opt); const want = innerWidth * (k + .5) / n; let best = null, bd = 1e9;
    for (const i of ids) { const it = reg.items[i]; if (!it.c) continue; const p = new THREE.Vector3(...it.c), s = scr(p); if (!s.ok) continue; const d = Math.abs(s.x - want) + Math.abs(s.y - innerHeight * .45) * .6 + cam.position.distanceTo(p) * 4; if (d >= bd) continue; const h = pick(s.x, s.y); if (!h || !h.it || h.it.cat !== c) continue; best = p; bd = d; }
    return best; };
  const used = () => new Set(slots.map(s => s.c).filter(Boolean));
  const next = (s, k) => { const u = used(); for (let j = 0; j < ORDER.length; j++) { const c = ORDER[(qi + j) % ORDER.length]; if (u.has(c) || !CLD[c] || !count(c)) continue; const a = anchor(c, k, nSlot()); if (!a) continue; qi = (qi + j + 1) % ORDER.length; s.c = c; s.a = a; s.pg = 0; s.tn = 0; s.e.style.setProperty('--c', CATS[c] ? CATS[c].c : '#ee7d33'); s.t.classList.remove('cout'); s.p.classList.remove('cout'); s.t.style.setProperty('--d', '160ms'); s.p.style.setProperty('--d', '300ms'); s.t.innerHTML = words(CLD[c].t); s.p.innerHTML = words(pages(c)[0]); s.e.classList.add('on'); s.st = 'show'; return true; } s.c = null; s.st = 'idle'; return false; };
  const hide = (s) => { s.e.classList.remove('on'); s.st = 'gone'; s.tn = 0; };
  return {
    set(v2) { if (v2 === on) return; on = v2; const pe = document.getElementById('pins'); pe && pe.classList.toggle('hlo', on); if (!on) { for (const s of slots) { hide(s); s.c = null; s.st = 'idle'; } } else { T = 0; } },
    tick(dt) { if (!on || root.classList.contains('off')) { box.style.display = 'none'; return; } box.style.display = ''; const n = nSlot(); while (slots.length < 3) slots.push(mk()); T += dt;
      slots.forEach((s, k) => { if (k >= n) { if (s.st !== 'idle') { hide(s); s.c = null; s.st = 'idle'; } return; }
        s.tn += dt; if (s.st === 'idle' && T > k * .9) next(s, k); else if (s.st === 'show') { const P = pages(s.c); if (s.tn > 2.5) { s.tn = 0; s.pg++; if (s.pg >= P.length) hide(s); else { s.p.style.setProperty('--d', '0ms'); setText(s.p, P[s.pg]); } } } else if (s.st === 'gone' && s.tn > .45) { s.c = null; next(s, k); }
        if (!s.a) return; const p = scr(s.a); if (!p.ok && s.st === 'show') { hide(s); return; } const L = k === 1 ? -1 : 1, up = k === 2 ? 1 : -1; const ox = L * 30, oy = up * 58; s.e.style.transform = `translate(${p.x.toFixed(1)}px,${p.y.toFixed(1)}px)`; s.ln.setAttribute('x2', ox); s.ln.setAttribute('y2', oy);
        const w = s.b.offsetWidth, h = s.b.offsetHeight; let bx = L > 0 ? ox : ox - w; const m = 52; if (p.x + bx + w > innerWidth - m) bx = -w - 30; if (p.x + bx < m) bx = 30; bx = Math.max(m - p.x, Math.min(innerWidth - m - w - p.x, bx)); s.b.style.left = bx + 'px'; s.b.style.top = (up < 0 ? oy - h : oy) + 'px'; }); },
  };
}
