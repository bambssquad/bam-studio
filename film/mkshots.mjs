// Buat shots.js + proj.json + spek2.json + tb.json untuk film proyek dari shots.js acuan KIG.
// pemakaian (dari app/, setelah build.sh menyalin project.json): node ../film/mkshots.mjs <folder kerja film>
import fs from 'fs'; import vm from 'vm'; import path from 'path';
const HERE = path.dirname(new URL(import.meta.url).pathname), WD = process.argv[2]; fs.mkdirSync(WD + '/fr', { recursive: true });
const { PJ, P, F, KX, KZ, KC, LEGACY, rTop, fmt, pm } = await import(path.resolve('src/project.js'));
const { PHASES, WIN } = await import(path.resolve('src/seq.js'));
const ctx = { window: {} }; vm.runInNewContext(fs.readFileSync(HERE + '/shots.js', 'utf8'), ctx); const BASE = ctx.window.SHOTS;
const g = PJ.gudang, PR = g.profil || {}, PD = g.pondasi || {}, M = PJ.meta || {}, KT = PJ.konteks || {}, RZ = (KT.jalan || { z: -8 }).z;
const GX = ((P.gate.x0 + P.gate.x1) / 2) - 32, FZ = (z) => z < 0 ? z + (RZ + 10.4) : Math.max(4.6, z * F.zf / 17);
const DRC = (() => { const d = (g.pintu || [])[0]; return d ? (d.x0 + d.x1) / 2 : F.xr; })(), sy = F.colTop / 13, sxI = F.w / 21, szI = F.l / 30;
const mapI = (a) => [F.cx + (a[0] - 29.5) * sxI, a[1] * sy, F.cz + (a[2] - 37) * szI], mapD = (a) => [DRC + (a[0] - 23.25) * Math.min(1, sxI), a[2] > 22 ? a[1] * sy : a[1], a[2] > 22 ? F.z0 + (a[2] - 22) * szI : Math.max(.8, a[2] * F.z0 / 22)];
const mapK = (a) => KC(a), mapT = (a) => { const c = KC(a); return [c[0], +(a[1] * F.colTop / 13).toFixed(2), c[2]]; }, mapG = (a) => [a[0] + GX, a[1], FZ(a[2])], mapF = (a) => [KX(a[0]), a[1], FZ(a[2])];
const MODE = { kawasan: 'K', jalan: 'G', gerbang: 'G', halaman: 'F', sosoran: 'D', masuk: 'D', rak: 'I', rangka: 'I', spek2: 'I' };
// film.json di folder proyek (opsional): menimpa pose/teks per shot dengan koordinat proyek langsung
const FO = process.env.PROJ && fs.existsSync(process.env.PROJ + '/film.json') ? JSON.parse(fs.readFileSync(process.env.PROJ + '/film.json')) : {};
const over = (s, o) => { if (!o) return s; for (const k in o) if (o[k] === null) delete s[k]; else s[k] = o[k]; if (s.cap) s.cap = s.cap.map(S); return s; };
const S = (s) => String(s).replace(/'/g, '’');
const deg = Math.round(Math.atan(P.slope) * 180 / Math.PI), DR = (g.pintu || [])[0], ST = PD.strauss, PL = PD.plat || [2, 2, .4];
const CAP = {
  kawasan: ['01', 'Kawasan', M.lokasi || M.alamat || 'Lokasi proyek'],
  gerbang: ['02', 'Gerbang', `Gerbang geser ${fmt(P.gate.x1 - P.gate.x0, 0)} m ke halaman bongkar muat`],
  sosoran: g.sosoran ? ['03', 'Sosoran', `${fmt(F.w, 0)} × ${fmt(P.canopy.len, 0)} m, kanopi di elevasi ${pm(P.canopy.y)}`] : ['03', 'Muka gudang', DR ? `Pintu geser ${fmt(DR.x1 - DR.x0, 0)} × ${fmt(DR.h, 0)} m` : `Lebar ${fmt(F.w, 0)} m`],
  masuk: ['04', 'Di dalam gudang', `Bentang bebas ${fmt(F.w, 0)} m, tanpa kolom tengah`],
  struktur: ['05', 'Struktur', [PR.kolom && `Kolom ${PR.kolom}`, PR.kuda && `kuda-kuda ${PR.kuda}`, PR.gording && `gording ${PR.gording}`].filter(Boolean).join(', ') || 'Rangka baja portal'],
  spek2: ['06', 'Material & spek', 'Warna per komponen struktur dan selubung'],
  potongan: ['06', 'Potongan A-A', ST ? `Pondasi plat ${fmt(PL[0], 1)} × ${fmt(PL[1], 1)} m, strauss Ø${Math.round((ST.d ?? .3) * 100)} sampai ${pm(ST.bawah)}` : `Pondasi plat ${fmt(PL[0], 1)} × ${fmt(PL[1], 1)} m di ${pm(P.found)}`],
  malam: ['08', 'Siang ke malam', 'Lampu high-bay dan lampu fasad menyala'],
};
let out;
if (LEGACY) out = fs.readFileSync(HERE + '/shots.js', 'utf8');
else {
  const L = BASE.filter(s => !s.aux).map(s0 => { const s = JSON.parse(JSON.stringify(s0)); const md = MODE[s.n] || 'K'; const mp = md === 'K' ? mapK : md === 'G' ? mapG : md === 'I' ? mapI : md === 'D' ? mapD : mapF;
    s.p = s.p.map(mp); s.t = s.t.map(md === 'G' ? mapF : md === 'K' ? mapT : mp);
    if (s.sec) s.sec = s.sec.map(z => KZ(z)); if (s.n === 'malam') s.hide = [F.x0 - 16, F.x1 + 16, -400, F.zf - .5]; else if (s.hide) { const a = KC([s.hide[0], 0, s.hide[2]]), b = KC([s.hide[1], 0, s.hide[3]]); s.hide = [a[0], b[0], a[2], b[2]]; }
    if (CAP[s.n]) s.cap = CAP[s.n]; if (s.cap) s.cap = s.cap.map(S); for (const k of ['p', 't']) s[k] = s[k].map(v => v.map(x => +x.toFixed(2))); return over(s, FO.shots?.[s.n]); });
  const ser = (o) => JSON.stringify(o).replace(/"(\w+)":/g, '$1:').replace(/"/g, "'");
  const src = fs.readFileSync(HERE + '/shots.js', 'utf8'); const tail = src.slice(src.indexOf('];') + 3);
  out = 'window.SHOTS=[\n' + L.map(s => ' ' + ser(s) + ',\n').join('') + '];\n' + tail;
}
fs.writeFileSync(WD + '/shots.js', out);
// shot portrait untuk hero HP (p1..p5)
{ const srcP = fs.readFileSync(HERE + '/shots_p.js', 'utf8'); let outP = srcP;
  if (!LEGACY) { const c2 = { window: {} }; vm.runInNewContext(srcP, c2); const MP = { p1: ['K', 'T'], p2: ['G', 'F'], p3: ['I', 'I'], p4: ['D', 'D'], p5: ['K', 'T'] }, fn = { K: mapK, T: mapT, G: mapG, F: mapF, I: mapI, D: mapD };
    const L = c2.window.SHOTS.map(s0 => { const s = JSON.parse(JSON.stringify(s0)); const [a, b] = MP[s.n] || ['K', 'T']; s.p = s.p.map(v => fn[a](v).map(x => +x.toFixed(2))); s.t = s.t.map(v => fn[b](v).map(x => +x.toFixed(2))); if (s.hide) s.hide = [F.x0 - 16, F.x1 + 16, -400, F.zf - .5]; return over(s, FO.p?.[s.n]); });
    const ser = (o) => JSON.stringify(o).replace(/"(\w+)":/g, '$1:').replace(/"/g, "'"); outP = 'window.SHOTS=[\n' + L.map(s => ' ' + ser(s) + ',\n').join('') + '];\n' + srcP.slice(srcP.indexOf('];') + 3); }
  fs.writeFileSync(WD + '/shots_p.js', outP); }
// callout spek (adegan spek2) dan teks callout pembangunan
const nk = P.axesL.filter(a => !a.opt).length, LG = F.l, cnt = nk * 2; const KP = PJ.kompleks, KTOT = KP ? KP.grup.reduce((n, q) => { const us = q.u.map(k => KP.unit.find(u => u.k === k)), L = u => (u.z1 - u.z0) / 6 + 1; return us.reduce((m, u, i) => m + (i ? 0 : L(u)) + (us[i + 1] ? Math.max(L(u), L(us[i + 1])) : L(u)), n); }, 0) : 0;
const roofA = 2 * (F.w / 2 + P.eaveOver) / Math.cos(Math.atan(P.slope)) * (F.l + 2 * P.gableOver);
const cl = LEGACY ? JSON.parse(fs.readFileSync(HERE + '/spek2.json', 'utf8')).cl : [
  { c: 'kolom', p: [F.x1, 7, KZ(46)], t: [.35, 3.95], T: `Kolom ${PR.kolom || 'WF'}`, P: [`${KTOT || cnt} batang, tinggi ${fmt(P.colTop - P.ped, 0)} m`, `Jarak as ${fmt((F.l) / (nk - 1), 0)} m, bentang ${fmt(F.w, 0)} m`], o: [-60, -96] },
  { c: 'kuda', p: [KX(33.5), +(rTop(KX(33.5)) - .2).toFixed(2), KZ(46)], t: [.6, 4.1], T: `Kuda-kuda ${PR.kuda || 'WF'}`, P: [`Bentang ${fmt(F.w, 0)} m`, `Kemiringan ${deg}°`], o: [56, -70] },
  { c: 'dinding', p: [F.x0 + .2, 3.0, KZ(40)], t: [.85, 4.25], T: `Dinding ${Math.round(P.wall * 100)} cm`, P: [`Tinggi ${fmt(P.brick, 0)} m`, DR ? `Pintu ${fmt(DR.x1 - DR.x0, 0)} × ${fmt(DR.h, 0)} m` : 'Pasangan bata plester'], o: [-60, -96] }];
fs.writeFileSync(WD + '/spek2.json', JSON.stringify({ cl }));
const cldp = LEGACY ? {} : {
  kolom: [`Kolom ${PR.kolom || 'WF'}`, [`${KTOT || cnt} batang, tinggi ${fmt(P.colTop - P.ped, 0)} m`, `Level ${pm(P.ped)} sampai ${pm(P.colTop)}`]],
  kuda: [`Kuda-kuda ${PR.kuda || 'WF'}`, [`Bentang ${fmt(F.w, 0)} m`, `Kemiringan ${deg}°`]],
  gording: [`Gording ${PR.gording || 'CNP'}`, [`Jarak ${fmt(PR.gordingJarak ?? 1.2, 1)} m`, `Panjang ${fmt(F.l + 2 * P.gableOver, 0)} m`]],
  atap: ['Penutup atap', [`±${Math.round(roofA)} m², 2 sisi`, `Bubungan ${pm(g.bubungan ?? P.ridge)}`]],
  dinding: [`Dinding ${Math.round(P.wall * 100)} cm`, [`Tinggi ${fmt(P.brick, 0)} m`, 'Naik per lapis']],
  clad: ['Cladding', [`${pm(P.brick)} sampai bidang atap`]],
  kanopi: [`Sosoran ${fmt(F.w, 0)} × ${fmt(P.canopy.len, 0)} m`, [`Tepi bawah ${pm(P.canopy.y)}`]],
  pintu: ['Pintu geser 2 daun', [DR ? `Bukaan ${fmt(DR.x1 - DR.x0, 0)} × ${fmt(DR.h, 0)} m` : 'Pintu geser']],
  ...((PJ.dak || []).length ? { dak: [PJ.dak[0].nama || 'Dak mezzanine', [`${fmt(PJ.dak[0].x1 - PJ.dak[0].x0, 0)} × ${fmt(PJ.dak[0].z1 - PJ.dak[0].z0, 0)} m`, `Lantai ${pm(PJ.dak[0].y ?? 4)}`]] } : {}),
  pedestal: [`Pedestal ${fmt((PD.pedestal || [.45])[0])} × ${fmt((PD.pedestal || [.45, .3])[1])} m`, [`${pm(P.found)} sampai ${pm(P.ped)}`]],
  strauss: [ST ? `Strauss Ø${Math.round((ST.d ?? .3) * 100)}` : 'Galian pondasi', [ST ? `Sampai ${pm(ST.bawah)}` : `Sampai ${pm(P.found - PL[2])}`]],
  pondasi: [`Pondasi plat ${fmt(PL[0], 1)} × ${fmt(PL[1], 1)} m`, [`Tebal ${Math.round(PL[2] * 100)} cm`]],
  sloof: [`Sloof ${Math.round((PD.sloof || [.25])[0] * 100)} × ${Math.round((PD.sloof || [.25, .4])[1] * 100)} cm`, ['Level atas ±0,00']],
  lantai: ['Lantai kerja', [`${fmt(F.w, 0)} × ${fmt(F.l, 0)} m`, `Tebal ${Math.round((g.lantai?.tebal ?? .15) * 100)} cm`]],
};
const intro = LEGACY ? null : [M.lokasi || M.alamat || M.nama || 'Gudang baru', `${M.ukuran || `${M.blok ? M.blok + ', ' : ''}${fmt(F.w, 0)} × ${fmt(F.l, 0)} m`}`, M.pemilik || M.kop || ''].map(S);
fs.writeFileSync(WD + '/proj.json', JSON.stringify({ cldp, intro, nama: S(M.nama || 'Gudang'), pendek: S(M.singkat || (M.nama || 'Gudang').replace(/\s*\d.*$/, '')), kopL: S((M.kop || 'PT Selaras Adhi Perkasa').replace(/^PT\s+/, '')), kop: M.kop, slug: M.slug }));
console.log('shots', (out.match(/\{n:'/g) || []).length, 'cl', cl.length);
