# Kontrak: gambar teknik Pabrik INScom Mojowiryo Rev.1 (A1 841×594 mm, matplotlib → PDF vektor + DXF)
Permintaan pemilik proyek (Bam, arsitek): "perbaiki gambar tekniknya dan perbagus, buat aku takjub". Set lama 10 lembar: `/home/claude/gam/ref/lama.pdf` (lihat dulu lembarmu: pdftoppm -r 90). Kelemahan set lama: teks terlalu kecil (tidak terbaca di A1), banyak ruang kosong, objek kecil di panel besar, panel detail terpotong, garis potong menembus panel lain, panah utara di luar bingkai, leader menyilang, denah kosong tanpa isi, potongan tanpa kedalaman, firewall antar unit belum tergambar padahal ada di layout lembar 1.

## Kunci (tidak boleh berubah)
Semua angka dari `gparams.py` dan `geom.py` (env: SHIFT6=1 VERSI=TUKAR,K2030 SUMUR_JEDA=1 EAST_ATTACH=1 JEDA=10 MAT=paving). Bentang 23 m, as 6 m, WF 250×125×6×9 (pilihan pemilik; catatan merah hasil cek struktur + usulan WF 400×200×8×13 dan CNP 150×65×20×3,2 HARUS tetap ada: keputusan akhir ahli struktur/SKK), gording CNP 125×50×20×2,0 @1,20, ±0,00/+1,50/+3,00/+7,50/+10,83, 16°, pondasi 1,5×1,5×0,4 + 2 strauss Ø30, pintu 5×6, kanopi 8×1,2 @+6,30. Firewall: bata penuh antar unit + parapet 1,00 m di atas atap (dari ARS-01 catatan 4 + legenda) WAJIB masuk denah, potongan, tampak; beri label "firewall sesuai ARS-01". Tambahan standar tetap bertanda [STD]. Jangan mengarang spek baru; yang asumsi ditandai "(asumsi)".
Kop PT Selaras Adhi Perkasa + logo INScom tetap (fungsi kop yang ada), Rev.1 · 22-12-2026.

## Standar gambar
- Tinggi teks di kertas: catatan & leader ≥ 2,5 mm, dimensi 2,5 mm, nama ruang 4–5 mm, judul gambar 5 mm, judul panel tabel 3,5 mm. Tidak ada teks < 2,2 mm. Font yang sudah dipakai set lama.
- Tebal garis: potongan utama 0,70; tepi 0,35; detail 0,18–0,25; arsir & bantu 0,09–0,13; as putus-titik 0,13. Kontras tebal-tipis harus kuat.
- Isi lembar ≥ 80 % terpakai, panel rata grid, objek besar pada skala standar (1:100, 1:50, 1:20, 1:10, 1:5). Tiap gambar punya judul bernomor + skala + skala grafis.
- Warna hemat: baja terpotong merah bata muda, beton titik/abu, bata krem, air biru muda, tanah coklat muda bergradasi tipis, latar belakang (bukan potongan) garis abu. Bayangan jatuh tipis di tampak & siteplan. Kedalaman: benda di belakang bidang potong tampak tipis abu.
- Skala manusia, forklift, truk kontainer, rak, pallet, pohon sebagai siluet garis yang rapi.
- 0 teks bertumpuk (pakai textcheck.py yang ada), 0 benda keluar panel, leader tidak menyilang. Hatch di bawah teks dilubangi.
- Ekspor: PDF vektor per lembar ke `/home/claude/gam/out/<NO>.pdf` (mis. ARS-02.pdf) dan DXF berlayer lewat mekanisme DXF_OUT yang ada (dxfexport.py) ke `/home/claude/gam/out/<NO> <judul>.dxf`, audit ezdxf 0 error.
- Kop: nomor lembar "NN / 12": ARS-00 Sampul 01, ARS-01 Situasi 02, ARS-02 Denah 03, ARS-03 Tampak 04, ARS-04 Potongan 05, ARS-05 Detail 06, ARS-06 Aksonometri 07, STR-01 Pondasi 08, STR-02 Detail pondasi 09, STR-03 Kolom & atap 10, STR-04 Sambungan 11, STR-05 Jembatan 12.

## Cara kerja
Salinan kerjamu: `/home/claude/work_<x>` (jangan sentuh `/home/claude/work`, `/home/claude/eng*`). `gparams.py`/`gamtek_gudang.py` menunjuk path /home/claude/work: ganti ke salinanmu. CPU 2 core dipakai bersama render film berat: jalankan proses satu per satu, pakai `nice`. Cek visual: render PNG 90–110 dpi, lihat dengan Read (perkecil ke lebar ≤ 1800 px; perbesar area untuk cek teks). Maks ±5 putaran per lembar. Jangan commit/push/publish. Laporan akhir ≤ 12 baris: lembar, file, yang berubah, cek (overlap teks, DXF audit), sisa kekurangan jujur.

## TAMBAHAN 13:36 — set jadi 13 lembar
ARS-00 01/13 · ARS-01 02/13 · ARS-02 03/13 · ARS-03 04/13 · ARS-04 05/13 · ARS-05 06/13 · ARS-06 07/13 · **ARS-07 Detail gerbang, pos jaga & perkerasan 08/13 (baru)** · STR-01 09/13 · STR-02 10/13 · STR-03 11/13 · STR-04 12/13 · STR-05 13/13.
Kop seragam: kop_strip di work_d/work_e/work_f/make.py sudah disamakan (teks ≥ 2,2 mm, "Rev.1 • 22-12-2026"). Kolom/P1 = 379, strauss 758 (404 salah).
Sumber ARS-01 lama: /home/claude/work/layout.py + make.py (sheet_site, sheet_gate) dijalankan dengan env `SHIFT6=1 VERSI=TUKAR,K2030 SUMUR_JEDA=1 EAST_ATTACH=1 JEDA=10 MAT=paving`; hasil lama untuk dilihat: /home/claude/gam/pv/ARS-01-1.png dan /home/claude/gam/out/ARS-01.pdf.
Geometri tapak R4b TERKUNCI: posisi blok, jalan, batas, gerbang, parkir, pos, saluran, sumur, ukuran, luas, KDB/KDH tidak boleh berubah sedikit pun. Hanya penyajian yang diganti.
Render film sedang jalan di mesin ini (2 core, 8 GB): pakai `nice`, satu proses pada satu waktu, jangan pkill apa pun, jangan sentuh /home/claude/eng/out.
