// Tata letak per zona. Koordinat unit: dx = jarak dari as bentang (-11,25..11,25), s = jarak dari muka pintu ke dalam.
// Lorong tengah selebar pintu (|dx| < 2,5) selalu kosong; kolom di |dx| = 11,5.
import { rnd } from './interior_pf.js';
const HALF = Math.PI / 2;
export const SIGN = { IN: 'IN · RECEIVING|Inspeksi barang masuk', QC: 'QC LAB|Uji fungsi', RM: 'RM · BAHAN IMPOR|Rak selektif', RP: 'RP · REPACKING|Lini kemas ulang', PK: 'PK · KEMASAN|Label & marking', OUT: 'OUT · DISPATCH|Staging per rute', FG: 'FG · BARANG JADI|Siap kirim', RMA: 'RMA · SERVIS|Retur & garansi', GD: 'GD · CADANGAN|Ruang ekspansi' };
export function layout(u, n) {
  const L = u.z1 - u.z0, r = rnd(n + 3), it = {}, box = [], lines = [], signs = [], crew = [], still = [];
  const put = (k, dx, s, rot = 0, y = 0, sc = 1) => (it[k] ||= []).push([dx, s, rot, y, sc]);
  const col = (dx0, dx1, s0, s1, h = 1.5) => box.push([dx0, dx1, s0, s1, h]);
  const line = (dx0, s0, dx1, s1) => lines.push([dx0, s0, dx1, s1]);
  const lane = (dx0, dx1, s0, s1) => { line(dx0, s0, dx1, s0 + .1); line(dx0, s1 - .1, dx1, s1); line(dx0, s0, dx0 + .1, s1); line(dx1 - .1, s0, dx1, s1); };
  const pal = (dx, s, rot = 0, y = 0, sc = 1) => put('i_pal' + (r() * 3 | 0), dx, s, rot + (r() - .5) * .06, y, sc);
  // baris rak selektif (modul 2,78 m, 3 tingkat), isi ±80%
  const racks = (dx, s0, s1, fill = .8) => { let s = s0 + 1.39; for (; s + 1.39 <= s1; s += 2.78) { put('rack_bay', dx, s, HALF); for (const y of [0, 1.81, 3.51]) for (const d of [-.66, .66]) if (r() < fill) pal(dx, s + d, 0, y, .92); } col(dx - .62, dx + .62, s0, s - 1.39, 5.5); };
  const deep = (s0, fill = .8, dxs = [4.95, 6.2, 10.6]) => { for (const sd of [-1, 1]) for (const a of dxs) racks(sd * a, s0, L - 1.6, fill); };
  const shelves = (dx, s0, s1) => { for (let s = s0 + 1; s < s1; s += 2) put('i_rackS', dx, s, dx < 0 ? HALF : -HALF); col(dx - .3, dx + .3, s0, s1, 2); };
  const conv = (dx, s0, s1) => { let k = 0, s = s0 + 1.5; for (; s + 1.5 <= s1; s += 3, k++) { put('i_conv', dx, s); if (k % 3 !== 2) put('i_cbox', dx, s + (r() - .5) * .3); } col(dx - .45, dx + .45, s0, s - 1.5, 1.1); };
  // meja: face = arah hadap pekerja (+1 ke +dx, -1 ke -dx); kursi di belakang pekerja
  const desk = (k, dx, s, face, worker = false) => { put(k, dx, s, face * HALF); col(dx - .5, dx + .5, s - 1, s + 1, 1); if (worker) (worker === 2 ? crew : still).push([dx - face * .66, s + .62, face * HALF, 'idle']); };
  const walker = (dx, s0, s1) => crew.push([dx, s0, 0, 'walk', s1]);
  const Z = u.zona;
  signs.push([0, 7, SIGN[Z] || Z]);
  for (const sd of [-1, 1]) { put('extinguisher', sd * 11.15, 3.2, -sd * HALF, 1.0); put('extinguisher', sd * 11.15, Math.round(L / 12) * 6 + 2.6, -sd * HALF, 1.0); line(sd * 2.5 - .05, 1, sd * 2.5 + .05, L - 2); }
  put('power_box', -11.2, 9, HALF, 1.4, 1.8);
  if (Z === 'RM' || Z === 'FG' && !/proyek/.test(u.f)) {
    deep(8); for (const sd of [-1, 1]) { lane(sd > 0 ? 4.4 : -9.6, sd > 0 ? 9.6 : -4.4, 1.6, 6.6); for (const a of [5.4, 6.9, 8.4]) if (r() > .35) pal(sd * a, 3 + r() * 2.2); }
    put('i_hpal', 3.3, 5, .3); col(-9.6, -4.4, 2, 6); col(4.4, 9.6, 2, 6); walker(3.3, 9, 30); still.push([-3.4, 6, HALF, 'talk'], [8.3, 14, 0, 'idle']);
  } else if (Z === 'FG') { // tiang PJU + karton besar proyek
    for (const sd of [-1, 1]) { for (let s = 9; s < L - 12; s += 8.2) { put('i_tiang', sd * 5.2, s); put('i_tiang', sd * 7.4, s); col(sd > 0 ? 4.4 : -8.2, sd > 0 ? 8.2 : -4.4, s - 3.3, s + 3.3, 1.1); } for (let s = 8; s < L - 3; s += 1.9) if (r() > .2) { pal(sd * 10.4, s, 0, 0, 1.1); if (r() > .5) pal(sd * 10.4, s, 0, 1.68, 1.0); } col(sd > 0 ? 9.7 : -11.1, sd > 0 ? 11.1 : -9.7, 7, L - 3, 3); for (let s = L - 9; s < L - 2; s += 1.8) for (const a of [4, 6, 8]) if (r() > .25) put('i_cart', sd * a, s, r() * .2, 0, 1.45); col(sd > 0 ? 3.2 : -8.8, sd > 0 ? 8.8 : -3.2, L - 10, L - 2, 1.8); lane(sd > 0 ? 3.4 : -9.4, sd > 0 ? 9.4 : -3.4, 2, 5.6); }
    put('i_hpal', 3.2, 6.5, -.2); still.push([3.6, 9, -HALF, 'talk'], [2.9, 9.2, HALF, 'idle'], [-9, L - 11, 0, 'idle']); walker(-3.2, 10, 34);
  } else if (Z === 'IN') {
    for (const sd of [-1, 1]) for (let j = 0; j < 3; j++) { const s0 = 3 + j * 4.6; lane(sd > 0 ? 3.4 : -10.4, sd > 0 ? 10.4 : -3.4, s0, s0 + 3.4); for (let a = 4.3; a < 10; a += 1.45) if (r() > .3) pal(sd * a, s0 + 1.7); col(sd > 0 ? 3.6 : -10, sd > 0 ? 10 : -3.6, s0 + .8, s0 + 2.6); }
    for (const sd of [-1, 1]) { for (let s = 20, k = 0; s < 37; s += 3.4, k++) { desk('i_bench', sd * 6.6, s, sd, k % 2 ? 1 : 2); desk('i_bench', sd * 4.2, s, -sd, k % 3 === 0 ? 1 : false); } conv(sd * 8.6, 19, 40); shelves(sd * 10.85, 19, 39); }
    deep(42, .7, [4.95, 10.6]); put('i_hpal', 3, 17, .2); walker(-3, 6, 34);
  } else if (Z === 'QC') {
    for (const sd of [-1, 1]) { for (let s = 8, k = 0; s < 40; s += 3.6, k++) { desk('i_qc', sd * 4.6, s, sd, k % 3 === 0 ? 2 : k % 3 === 1); desk('i_qc', sd * 8.2, s, sd, k % 4 === 2); } shelves(sd * 10.85, 6, 40); conv(sd * 10, 42, 54); for (let s = 43; s < 55; s += 2.4) desk('i_bench', sd * 7.4, s, sd, s < 46); }
    deep(L - 10.5, .6, [4.95, 10.6]); put('i_cart', -4, 4, .2); put('i_cart', 4.4, 4.5, -.1); put('i_basket', 8, 4, .4); walker(-2.9, 8, 40);
  } else if (Z === 'OUT' && /commerce/i.test(u.f)) {
    for (const sd of [-1, 1]) { conv(sd * 3.6, 6, 27); for (let s = 8, k = 0; s < 27; s += 3, k++) { desk('i_bench', sd * 5.4, s, -sd, k % 3 === 0 ? 2 : k % 2); desk('i_bench', sd * 8.4, s, -sd, k % 3 === 1); } for (let s = 7; s < 27; s += 2.6) if (r() > .3) put('i_cart', sd * 10.5, s, r() * .4);
      for (const a of [3.4, 4.0, 6.4, 7.0, 9.4, 10.0]) { const dx = sd * a; for (let s = 31; s < L - 3; s += 1.85) put('i_rackS', dx, s, (a === 3.4 || a === 6.4 || a === 9.4 ? sd : -sd) * HALF); } for (const [a0, a1] of [[3.1, 4.3], [6.1, 7.3], [9.1, 10.3]]) col(sd > 0 ? a0 : -a1, sd > 0 ? a1 : -a0, 30, L - 3, 2); }
    walker(5.2, 30, L - 8); walker(-2.9, 5, 28);
  } else if (Z === 'OUT') {
    for (const sd of [-1, 1]) { for (let j = 0; j < 4; j++) { const s0 = 3 + j * 9.4; lane(sd > 0 ? 3.2 : -10.8, sd > 0 ? 10.8 : -3.2, s0, s0 + 7.6); signs.push([sd * 7, s0 + .4, `RUTE ${j * 2 + (sd > 0 ? 2 : 1)}`, 2.7]); for (let a = 4.1; a < 10.5; a += 1.5) for (let s = s0 + 1.2; s < s0 + 7; s += 1.5) if (r() < .5 - j * .05) pal(sd * a, s); else if (r() < .2) put('i_cart', sd * a, s, r()); col(sd > 0 ? 3.6 : -10.4, sd > 0 ? 10.4 : -3.6, s0 + .7, s0 + 6.9, 1.4); } }
    deep(42, .75, [4.95, 10.6]); put('i_hpal', 3, 14, .1); put('i_hpal', -3, 27, 3); walker(2.9, 5, 36); still.push([-3, 8, -HALF, 'idle'], [-3.1, 18, -HALF, 'talk'], [3, 23, HALF, 'idle']);
  } else if (Z === 'RP') {
    for (const sd of [-1, 1]) { conv(sd * 6.4, 6, L - 10); for (let s = 8, k = 0; s < L - 11; s += 3.4, k++) { desk('i_bench', sd * 5.0, s, sd, k % 5 === 1 ? 2 : k % 2 === 0); desk('i_bench', sd * 7.8, s + 1.6, -sd, k % 5 === 3 ? 2 : k % 3 === 0); if (k % 2) put('i_cart', sd * 3.4, s + 1.5, r() * .3); } shelves(sd * 10.85, 6, L - 12); for (let s = L - 8; s < L - 2; s += 1.5) for (const a of [3.8, 5.3, 6.8, 8.3, 9.8]) if (r() > .3) pal(sd * a, s); col(sd > 0 ? 3.2 : -10.4, sd > 0 ? 10.4 : -3.2, L - 8.6, L - 2.2); lane(sd > 0 ? 3.1 : -10.6, sd > 0 ? 10.6 : -3.1, L - 9, L - 1.8); }
    put('i_hpal', 2.9, L - 11, 0); walker(-2.9, 8, 44); walker(2.9, 12, 36);
  } else if (Z === 'PK' && /laser/i.test(u.f)) {
    for (const sd of [-1, 1]) { for (let s = 8, k = 0; s < 36; s += 4.6, k++) { put('i_laser', sd * 8.8, s, sd * HALF); col(sd * 8.8 - .6, sd * 8.8 + .6, s - .7, s + .7, 1.7); (k % 3 ? still : crew).push([sd * 7.6, s - .3, sd * HALF, 'idle']); desk('i_bench', sd * 4.6, s + 1.4, -sd, k % 4 === 2); } for (let s = 40, k = 0; s < L - 12; s += 2.6, k++) { put('i_printer', sd * 8.8, s, sd * HALF); if (k % 2) desk('i_bench', sd * 4.8, s, sd, k === 3); } col(sd > 0 ? 8.3 : -9.3, sd > 0 ? 9.3 : -8.3, 39, L - 12); for (let s = L - 10; s < L - 2; s += 2.4) put('i_roll', sd * 7, s); col(sd > 0 ? 6.4 : -7.6, sd > 0 ? 7.6 : -6.4, L - 11, L - 1.5, 1.9); shelves(sd * 10.85, 6, 36); conv(sd * 3.4, 40, 52); }
    walker(-2.9, 6, 38); put('i_cart', 3.6, 3.6, .3);
  } else if (Z === 'PK') {
    for (const sd of [-1, 1]) { for (let s = 8; s < 40; s += 2.4) { put('i_roll', sd * 4.4, s); put('i_roll', sd * 5.6, s); } col(sd > 0 ? 3.8 : -6.2, sd > 0 ? 6.2 : -3.8, 7, 40, 1.9); racks(sd * 10.6, 8, L - 1.6, .85); shelves(sd * 7.6, 42, L - 4); for (let s = 8; s < 40; s += 1.7) if (r() > .45) pal(sd * 8.2, s); col(sd > 0 ? 7.6 : -8.8, sd > 0 ? 8.8 : -7.6, 8, 40); for (let s = 44; s < L - 3; s += 3) desk('i_bench', sd * 4.4, s, -sd, s === 47); }
    put('i_hpal', 3, 5, -.4); walker(3, 8, 40); still.push([-3, 12, -HALF, 'idle']);
  } else if (Z === 'RMA') {
    for (const sd of [-1, 1]) { for (let s = 10, k = 0; s < 44; s += 3.8, k++) { desk('i_serv', sd * 5, s, sd, k % 3 === 0 ? 2 : k % 2); desk('i_serv', sd * 8, s, sd, k % 4 === 1); } shelves(sd * 10.85, 8, 46); for (let s = 3; s < 7.5; s += 1.3) for (const a of [4, 5.4, 6.8, 8.2]) if (r() > .3) put('i_basket', sd * a, s, r() * .3); col(sd > 0 ? 3.4 : -8.8, sd > 0 ? 8.8 : -3.4, 2.4, 7.6, 1); for (let s = 48; s < 62; s += 1.4) for (const a of [3.8, 5.2]) if (r() > .4) put('i_basket', sd * a, s, r() * .4); col(sd > 0 ? 3.2 : -5.8, sd > 0 ? 5.8 : -3.2, 47, 62, 1); }
    deep(64, .5, [4.95, 10.6]); walker(-2.9, 8, 50); still.push([3.1, 7, -HALF, 'talk']);
  } else { // GD cadangan
    for (let i = 0; i < 3; i++) for (let k = 0; k < 6 - i * 2; k++) { put('i_palE', -8.6 + i * 1.4, L - 6, 0, k * .132); put('i_palE', -8.6 + i * 1.4, L - 4.4, 0, k * .132); }
    put('i_palE', 8, 10, .3); put('i_palE', 8.2, 12, -.2); put('i_palE', 6.4, 11, .1); put('i_hpal', 7.5, 14, 2.2); col(-9.2, -5.2, L - 6.6, L - 3.8, .8);
    for (let s = 12; s < L - 4; s += 18) { put('extinguisher', -11.15, s, HALF, 1.0); put('extinguisher', 11.15, s, -HALF, 1.0); }
  }
  return { it, box, lines, signs, crew, still };
}
