// Foto 360 langsung dari halaman depan: tanpa memuat model 3D, jadi cepat dibuka di HP.
import { WebGLRenderer } from 'three';
import { makePano } from '../pano.js';
let R3 = null, el = null, P = null, raf = 0, last = 0;
const ukuran = () => { R3.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); R3.setSize(innerWidth, innerHeight, false); };
const putar = (t) => { raf = requestAnimationFrame(putar); const dt = Math.min(.05, (t - last) / 1000 || .016); last = t; P.tick(dt); if (P.on) P.gambar(); };
export function buka(k) {
  if (!el) { el = document.createElement('div'); el.id = 'p360'; el.style.cssText = 'position:fixed;inset:0;z-index:60;background:#0b0d0e;color:#f3f1ea;font-size:14px'; const c = document.createElement('canvas'); c.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;display:block'; el.append(c); document.body.append(el); R3 = new WebGLRenderer({ canvas: c, antialias: false, alpha: false, powerPreference: 'high-performance' }); R3.setClearColor(0x0b0d0e, 1); ukuran(); addEventListener('resize', () => el && el.style.display !== 'none' && ukuran());
    P = makePano({ R3, root: el, touch: matchMedia('(pointer:coarse)').matches, label: 'Tutup foto 360', tutup: 1, onEnd: () => { cancelAnimationFrame(raf); raf = 0; el.style.display = 'none'; P.bersih(); document.body.style.overflow = ''; window.__foto && window.__foto.focus && window.__foto.focus(); } }); }
  el.style.display = ''; document.body.style.overflow = 'hidden'; ukuran(); R3.clear(); last = performance.now(); if (!raf) raf = requestAnimationFrame(putar); return P.pergi(k);
}
