/* Misi: 8 tantangan dari gampang ke susah. Ambang bintang disetel dari uji_misi.js (solver sungguhan). */
const MISI = (() => {
  const TOL = 1.004, ORANG = .75; // kN per orang
  const A_WF = n => { // luas penampang WF/H, m²
    const w = (globalThis.LabWF || {})[n];
    if (!w) return 0;
    const [h, b, tw, tf] = w.map(v => v / 1000);
    return 2 * b * tf + (h - 2 * tf) * tw;
  };
  const maks = a => a.reduce((p, q) => q > p ? q : p, 0);
  const id = (v, n = 1) => (+v).toFixed(n).replace('.', ',');
  const ubah = t => Math.abs(t) < .05 ? 'berat rangka tetap' : t < -.05 ? 'rangka ' + id(-t) + ' ton lebih ringan' : 'tambahan ' + id(Math.abs(t)) + ' ton';
  const persen = v => Math.round(v * 100) + '%';
  const jepit = v => Math.max(0, Math.min(1, v || 0));
  const kali = (list, f) => { let t = { nama: '', rasio: 0 }; for (const [nama, rasio, i] of list) if (rasio > t.rasio) t = { nama, rasio, i }; return t };
  const RUNTUH = { ok: false, terburuk: { nama: 'rumah tidak stabil', rasio: 9 } };
  const nyata = m => m && m.d ? m.d : m;

  /* Semua batas SNI dalam satu tempat. P opsional, dipakai membaca qa (bawaan 150 kPa). */
  function lolos(R, Rv, P) {
    if (!R || R.mech || (Rv && Rv.mech)) return RUNTUH;
    const qa = (P && P.qa) || R.qa || 150, L = [], M = P && P._M;
    R.mem.forEach((m, i) => m && L.push([M ? 'balok/kolom ' + M.m[i].g : 'batang ' + i, m.u, i]));
    R.dr.forEach((v, i) => L.push(['goyangan lantai ' + (i % 2 + 1) + ' arah ' + (i < 2 ? 'timur-barat' : 'utara-selatan'), v[0] / v[1]]));
    R.ft.forEach(f => L.push(['tekanan tanah di ' + f.n, f.q / qa], ['tembus pondasi ' + f.n, f.vp / (.75 * f.vc)], ['geser pondasi ' + f.n, f.v1 / (.75 * f.vc1)]));
    L.push(['pelat lantai', R.slab.M / R.slab.c]);
    R.cn.forEach(c => c && L.push(['baut ' + (c.s || ''), c.v / c.c, c.i]));
    if (Rv && Rv.df) { Rv.df.forEach(f => L.push(['lendutan ' + f.l.charAt(0).toLowerCase() + f.l.slice(1), f.v / f.lim])); L.push(['getaran kamar melayang', Rv.vb[0] / .5]) }
    const terburuk = kali(L);
    return { ok: terburuk.rasio <= TOL, terburuk };
  }
  /* Batas maksimal: kekuatan nominal, tanpa faktor reduksi. Tanah pakai angka aman 3. */
  function batasMaks(R, P) {
    if (!R || R.mech) return RUNTUH;
    const qa = (P && P.qa) || 150, L = [];
    R.mem.forEach((m, i) => m && L.push(['batang ' + i, m.x, i]));
    R.dr.forEach(v => L.push(['goyangan', v[0] / v[2]]));
    R.ft.forEach(f => L.push(['tanah di ' + f.n, f.q / (3 * qa)], ['pondasi ' + f.n, Math.max(f.vp / f.vc, f.v1 / f.vc1)]));
    L.push(['pelat lantai', R.slab.M / R.slab.n]);
    R.cn.forEach(c => c && L.push(['baut', .75 * c.v / c.c]));
    const terburuk = kali(L);
    return { ok: terburuk.rasio <= TOL, terburuk };
  }
  /* Berat struktur (ton): beton 2,4 t/m³ + baja 7,85 t/m³, balok + kolom + sloof, tanpa pelat. */
  function berat(P, R, M) {
    const d = nyata(M), cut = new Set(P.cut || []);
    let t = 0;
    d.m.forEach((m, i) => {
      if (cut.has(i)) return;
      let L = 0;
      for (const e of d.els[i]) { const a = d.el[e][0] * 3, b = d.el[e][1] * 3; L += Math.hypot(d.P[a] - d.P[b], d.P[a + 1] - d.P[b + 1], d.P[a + 2] - d.P[b + 2]) / 1000 }
      const o = P.sz && P.sz[m.g], kotak = (h, t) => 7.85 * (h * h - (h - 2 * t) ** 2);
      let q;
      if (o && o.box) q = kotak(o.h, o.t);
      else if (!o && m.box) q = kotak(m.h, m.tf);
      else if (o) q = o.k === 'S' ? 7.85 * A_WF(o.n) : 2.4 * o.b * o.h + (o.wf ? 5.45 * A_WF(o.wf) : 0);
      else if (m.w) q = 2.4 * m.b * m.h + 5.45 * (2 * m.w.b * m.w.tf + (m.w.h - 2 * m.w.tf) * m.w.tw);
      else q = m.k === 'S' ? 7.85 * (2 * m.b * m.tf + (m.h - 2 * m.tf) * m.tw) : 2.4 * m.b * m.h;
      t += q * L;
    });
    return t;
  }
  const bintang = (ok, v, dua, tiga, kecil) => !ok ? 0 : (kecil ? v <= tiga : v >= tiga) ? 3 : (kecil ? v <= dua : v >= dua) ? 2 : 1;
  const cek = (P, R, Rv, M) => lolos(R, Rv, { qa: P.qa, _M: nyata(M) });
  const sebab = c => c.terburuk.rasio >= 9 ? 'Rumahnya tidak stabil.' : 'Belum lolos: ' + c.terburuk.nama + ' ' + persen(c.terburuk.rasio) + ' dari batas.';
  const dekat = c => jepit(1 / c.terburuk.rasio);
  const C = (b, h) => ({ k: 'RC', b, h });
  const dasar = P => { // kondisi rumah sebelum misi mengubahnya
    Object.assign(P, { sys: 'KA', fc: 25, fy: 420, bj: 'BJ37', qa: 150, Ss: .8, soil: 'SD', angin: 0, tangga: 0 });
    P.load = { fin: 1.5, finA: 1, wall: 2.5, ll: 1.92, lr: .96, tank: 1 };
    P.pts = []; P.sz = {}; P.cut = [];
  };
  const awalBerat = {}; // berat awal per sistem, dihitung sekali
  const tambah = (P, R, M) => { const k = P.sys; if (awalBerat[k] == null) awalBerat[k] = berat({ sz: {}, cut: [] }, null, M); return berat(P, R, M) - awalBerat[k] };
  // kamar melayang: di timur garis kolom x 11,16, antara y 20,56 dan 24,56, lantai 2
  const diKamar = p => p.x >= 11.2 && p.x <= 15.6 && p.y >= 20.4 && p.y <= 24.8 && p.z > 2 && p.z < 5;
  const kolom1 = (P, M) => { const d = nyata(M); return new Set((P.cut || []).filter(i => d.m[i] && d.m[i].lv === 'K1').map(i => { const e = d.el[d.els[i][0]][0] * 3; return d.P[e] + ',' + d.P[e + 1] })).size };
  const patah = R => R.mem.filter(m => m && m.x > 1).length;

  const daftar = [
    {
      id: 'pesta', judul: 'Pesta di kamar melayang', singkat: 'Muat orang sebanyak mungkin tanpa lewat batas.',
      tujuan: 'Taruh orang di kamar yang menggantung di ujung lantai 2. Semua batas SNI harus tetap terpenuhi.',
      petunjuk: 'Coba kumpulkan orang di dekat garis kolom, lalu bandingkan dengan kalau mereka berdiri di ujung.',
      ajaran: 'Beban yang sama terasa jauh lebih berat di ujung kantilever, karena lengannya lebih panjang.',
      alat: ['beban'], kunci: ['sys', 'fc', 'fy', 'bj', 'qa', 'Ss', 'soil', 'load', 'sz', 'cut', 'angin', 'tangga'],
      mulai(P) { dasar(P); P.qa = 200 },
      nilai(P, R, Rv, M) {
        const n = Math.floor((P.pts || []).filter(diKamar).reduce((s, p) => s + p.kN, 0) / ORANG + .01), c = cek(P, R, null, M), ok = c.ok && n >= 30;
        return { lulus: ok, bintang: bintang(ok, n, AMB.pesta[0], AMB.pesta[1]), skor: n, satuan: 'orang', teks: !c.ok ? n + ' orang. ' + sebab(c) : n < 30 ? n + ' orang di kamar. Minimal 30 untuk lulus.' : n + ' orang dan masih aman.', maju: c.ok ? jepit(n / 30) : dekat(c) * .95 };
      }
    },
    {
      id: 'cabut', judul: 'Cabut kolom', singkat: 'Buang dua kolom lantai 1, rumah tetap di bawah batas maksimal.',
      tujuan: 'Cabut minimal satu kolom lantai 1 tanpa ada bagian yang lewat batas maksimal. Makin banyak yang bisa dibuang, makin bagus.',
      petunjuk: 'Kolom di dekat kolom lain biasanya paling aman dibuang. Yang menahan kamar melayang jangan disentuh dulu.',
      ajaran: 'Beban dari kolom yang hilang pindah ke tetangganya, jadi yang menentukan adalah jarak ke penopang berikutnya.',
      alat: ['batang'], kunci: ['sys', 'fc', 'fy', 'bj', 'qa', 'Ss', 'soil', 'load', 'pts', 'sz', 'angin', 'tangga'],
      mulai(P) { dasar(P) },
      nilai(P, R, Rv, M) {
        const n = kolom1(P, M), c = batasMaks(R, P), ok = c.ok && n >= 1, r = c.terburuk.rasio;
        return { lulus: ok, bintang: bintang(ok, n, AMB.cabut[0], AMB.cabut[1]), skor: n, satuan: 'kolom', teks: r >= 9 ? 'Rumahnya tidak stabil.' : !n ? 'Belum ada kolom lantai 1 yang dicabut.' : n + ' kolom hilang, bagian terberat ' + persen(r) + ' dari batas maksimal.', maju: n ? jepit(1 / r) : 0 };
      }
    },
    {
      id: 'domino', judul: 'Efek domino', singkat: 'Patahkan 30 batang dengan cabutan sesedikit mungkin.',
      tujuan: 'Cabut paling banyak 4 batang sampai minimal 30 batang lain lewat batas maksimal, atau rumahnya tidak stabil.',
      petunjuk: 'Cari dua kolom yang memikul paling banyak lantai di sekitar kamar melayang.',
      ajaran: 'Rumah ini bergantung pada beberapa kolom kunci, dan kolom seperti itu yang harus dijaga mutunya di lapangan.',
      alat: ['batang'], kunci: ['sys', 'fc', 'fy', 'bj', 'qa', 'Ss', 'soil', 'load', 'pts', 'sz', 'angin', 'tangga'],
      mulai(P) { dasar(P) },
      nilai(P, R) {
        const n = (P.cut || []).length, k = R.mech ? 99 : patah(R), ok = n > 0 && n <= 4 && k >= 30;
        return { lulus: ok, bintang: bintang(ok, n, AMB.domino[0], AMB.domino[1], 1), skor: n, satuan: 'cabutan', teks: (R.mech ? 'Rumah tidak stabil' : k + ' batang ikut patah') + ' dari ' + n + ' cabutan' + (n > 4 ? '. Jatahnya cuma 4.' : '.'), maju: jepit(k / 30) };
      }
    },
    {
      id: 'getar', judul: 'Kamar yang tenang', singkat: 'Redam getaran langkah tanpa rangka di tembok.',
      tujuan: 'Versi beton biasa ini tidak punya rangka tembok, jadi kamarnya bergoyang saat orang berjalan. Turunkan getaran ke 0,5% g atau kurang, semua batas lain tetap lolos.',
      petunjuk: 'Tinggi balok jauh lebih berguna daripada lebarnya. Mutu beton juga ikut menentukan kekakuan.',
      ajaran: 'Kekakuan balok naik dengan pangkat tiga tingginya, jadi menambah tinggi lebih hemat daripada menambah lebar.',
      alat: ['batang', 'material'], kunci: ['sys', 'qa', 'Ss', 'soil', 'load', 'pts', 'cut', 'angin', 'tangga'],
      mulai(P) { dasar(P); P.sys = 'B' }, layan: true,
      nilai(P, R, Rv, M) {
        const c = cek(P, R, Rv, M), t = R.mech ? 0 : tambah(P, R, M), v = Rv && Rv.vb ? Rv.vb[0] : null, ok = c.ok && v != null;
        return { lulus: ok, bintang: bintang(ok, t, AMB.getar[0], AMB.getar[1], 1), skor: +t.toFixed(1), satuan: 'ton tambahan', teks: v == null ? 'Getaran sedang dihitung.' : ok ? 'Getaran ' + id(v, 2) + '% g, ' + ubah(t) + '.' : v > .502 ? 'Getaran ' + id(v, 2) + '% g, targetnya 0,50.' : sebab(c), maju: v == null ? 0 : dekat(c) };
      }
    },
    {
      id: 'diet', judul: 'Diet struktur', singkat: 'Pangkas beton sampai tinggal yang perlu.',
      tujuan: 'Semua ukuran di rumah ini sengaja dibuat kebesaran. Kurangi sampai berat rangka maksimal ' + '%A ton, tapi tetap lolos semua batas SNI.',
      petunjuk: 'Lihat batang yang warnanya paling dingin. Di situ ada beton yang tidak bekerja.',
      ajaran: 'Struktur yang bagus itu yang hampir semua batangnya bekerja, dan yang paling tebal belum tentu paling aman.',
      alat: ['batang', 'material'], kunci: ['sys', 'qa', 'Ss', 'soil', 'load', 'pts', 'cut', 'angin', 'tangga'],
      mulai(P) { dasar(P); P.sz = { utama: C(.3, .6), 'utama 300': C(.35, .6), living: C(.3, .55), sekunder: C(.25, .4), balkon: C(.25, .4), atap: C(.3, .5), 'atap sek': C(.25, .4), sloof: C(.3, .5), kolom: C(.2, .8), 'kolom kritis': C(.2, 1), 'kolom panjang': C(.2, 1.2), 'kolom lt2': C(.2, .8), 'kolom lt2 kritis': C(.2, 1), 'kolom lt2 panjang': C(.2, 1.2) } },
      nilai(P, R, Rv, M) {
        const c = cek(P, R, null, M), t = berat(P, R, M), ok = c.ok && t <= AMB.diet[0];
        return { lulus: ok, bintang: bintang(ok, t, AMB.diet[1], AMB.diet[2], 1), skor: +t.toFixed(1), satuan: 'ton', teks: !c.ok ? id(t) + ' ton. ' + sebab(c) : 'Rangka ' + id(t) + ' ton' + (ok ? ' dan lolos.' : ', targetnya ' + AMB.diet[0] + ' ton.'), maju: c.ok ? jepit(AMB.diet[0] / t) : dekat(c) * .95 };
      }
    },
    {
      id: 'gempa', judul: 'Gempa besar', singkat: 'Tahan Ss 1,2 dengan rangka seringan mungkin.',
      tujuan: 'Percepatan gempa naik dari 0,8 ke 1,2 di tanah sedang. Buat rumahnya lolos SNI lagi. Dinding dan finishing boleh diganti yang lebih ringan, mutu bahannya tetap.',
      petunjuk: 'Memperpanjang kolom pipih saja tidak cukup, karena baloknya ikut memikul lebih banyak. Mulai dari yang membuat rumah ini berat.',
      ajaran: 'Rumah lebih berat menarik gaya gempa lebih besar. Meringankan dinding sering lebih ampuh daripada menambah beton.',
      alat: ['beban', 'batang'], kunci: ['sys', 'fc', 'fy', 'bj', 'qa', 'Ss', 'soil', 'load.ll', 'load.lr', 'load.tank', 'pts', 'cut', 'angin', 'tangga'],
      mulai(P) { dasar(P); P.Ss = 1.2 },
      nilai(P, R, Rv, M) {
        const c = cek(P, R, null, M), t = R.mech ? 0 : tambah(P, R, M), ok = c.ok;
        return { lulus: ok, bintang: bintang(ok, t, AMB.gempa[0], AMB.gempa[1], 1), skor: +t.toFixed(1), satuan: 'ton tambahan', teks: ok ? 'Lolos, ' + ubah(t) + '.' : sebab(c), maju: dekat(c) };
      }
    },
    {
      id: 'taman', judul: 'Taman di atap', singkat: 'Tanah dan rumput di dak, rangka seringan mungkin.',
      tujuan: 'Beban atap naik dari 0,96 ke 3,6 kN/m² karena dak jadi taman: tanah tipis 10 cm dan orang yang merawatnya. Buat rumahnya lolos SNI lagi. Dinding dan finishing boleh diganti yang lebih ringan.',
      petunjuk: 'Balok atap perlu diganti, tapi periksa juga tanahnya. Balok baja jauh lebih ringan daripada beton.',
      ajaran: 'Beban di atap turun sampai ke tanah, jadi menambah di atas sering harus dibayar dengan mengurangi di bawah.',
      alat: ['beban', 'batang', 'material'], kunci: ['sys', 'qa', 'Ss', 'soil', 'load.lr', 'load.ll', 'load.tank', 'pts', 'cut', 'angin', 'tangga'],
      mulai(P) { dasar(P); P.load.lr = 3.6 },
      nilai(P, R, Rv, M) {
        const c = cek(P, R, null, M), t = berat(P, R, M), ok = c.ok && P.load.lr >= 3.59;
        return { lulus: ok, bintang: bintang(ok, t, AMB.taman[0], AMB.taman[1], 1), skor: +t.toFixed(1), satuan: 'ton', teks: ok ? 'Taman aman, rangka ' + id(t) + ' ton.' : sebab(c), maju: dekat(c) };
      }
    },
    {
      id: 'lunak', judul: 'Tanah lunak', singkat: 'Cari daya dukung terendah yang masih sanggup.',
      tujuan: 'Rumah pindah ke tanah lunak (SE) dan ukuran pondasinya tetap. Buat lolos SNI di daya dukung 120 kPa, lalu turunkan lagi sejauh mungkin.',
      petunjuk: 'Pondasi tidak bisa dilebarkan, jadi yang dikurangi beratnya. Sistem rangka, dinding, dan finishing semuanya boleh diganti.',
      ajaran: 'Kalau tanahnya lemah, meringankan bangunan sering lebih murah daripada memperbesar pondasi.',
      alat: ['beban', 'material', 'batang', 'gempa'], kunci: ['Ss', 'soil', 'load.ll', 'load.lr', 'load.tank', 'pts', 'cut', 'angin', 'tangga'],
      mulai(P) { dasar(P); P.soil = 'SE'; P.qa = 120 },
      nilai(P, R, Rv, M) {
        const c = cek(P, R, null, M), ok = c.ok && P.qa <= 120;
        return { lulus: ok, bintang: bintang(ok, P.qa, AMB.lunak[0], AMB.lunak[1], 1), skor: P.qa, satuan: 'kPa', teks: c.ok ? 'Lolos di ' + P.qa + ' kPa' + (P.qa > 120 ? ', targetnya 120.' : '.') : sebab(c), maju: c.ok ? jepit(120 / P.qa) : dekat(c) * .95 };
      }
    }
  ];
  // [dua bintang, tiga bintang]; diet: [lulus, dua, tiga]
  const AMB = { pesta: [60, 100], cabut: [2, 2], domino: [3, 2], getar: [0, -1], diet: [146, 136, 129], gempa: [-4, -12], taman: [122, 106], lunak: [110, 105] };
  daftar.forEach(m => { m.tujuan = m.tujuan.replace('%A', AMB.diet[0]) });
  return Object.assign(daftar, { lolos, batasMaks, berat, patah, ambang: AMB, diKamar, kNperOrang: ORANG });
})();
if (typeof module !== 'undefined') module.exports = MISI;
globalThis.MISI = MISI;
