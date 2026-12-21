# Film

Urutan (shot acuan KIG, dipetakan otomatis): kawasan (9 dtk, lagu masuk di tengah) → cb1–cb7 (pembangunan, jam timeline dikunci ke ketukan: cb1 8, cb2 6, cb3 8, cb4 8, cb5 6, cb6 6, cb7 5 ketukan) → jalan + gerbang (14 ketukan jeda = build-up) → halaman, sosoran/muka, masuk, rak, rangka, struktur (spek ghost), spek2 (callout warna), potongan A-A → malam (berakhir di bar setelah drop 2) → ekor intro SAP.

Lagu: `song_analyze.py` mencari P lewat grid onset (bukan median beat_track), fase P0, drop d = awal 8 ketukan dengan lonjakan energi terbesar (bar penuh, ≥ 12 ketukan build-up sebelumnya, ≥ 32 ketukan sesudahnya).
Susunan (snd2.py): intro → drop 1 utuh (d … d+32) → ekor 2 ketukan → build-up (d−12 … d) → drop 2 diperpanjang dengan lompatan antar-bar yang mirip → outro (d+28 … akhir). Drop 1 = kolom pertama berdiri (GB(d)), drop 2 = halaman (GB(d+46)). Lagu terlalu pendek (< d+36 ketukan) → minta lagu lain atau pakai default.
Default: `film/song_default.wav` (lagu promo mykasir milik Bam). Musik dari video: kirim videonya, audio diambil otomatis.

SFX sintetis dari tb.json (waktu pasang tiap elemen): bor, breaker, mesin, clank kolom/kuda, rattle, tap, las, angin, burung, jangkrik; ducking + master −14 LUFS, peak −1 dB.

Render: 2 worker paralel per daftar shot; frame hitam (< MINB byte) menghentikan worker. Cek contact sheet frame 0 tiap shot sebelum comp. Hero lanskap: kawasan, cb4, halaman, masuk, malam; portrait p1–p5.

Intro/outro SAP (film/intro/sap_l.mp4) berisi teks KIG bawaan; comp.py menutupnya dengan patch latar (digeser dari bawah, kecerahan disamakan) lalu menulis teks proyek: kanan = lokasi/alamat · ukuran · pemilik; kiri = kop · nama pendek ©2026 (meta.singkat bila ada). Mode legacy tidak diubah.
Ukuran file: master film_1080.mp4 crf 18; kiriman Film_<slug>_1080p.mp4 crf 21 maks 9 Mbps; web film.mp4 1280×544 crf 31.
