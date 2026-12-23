# HANDOFF — Pabrik INScom / Gudang Mojowiryo (Kemlagi, Mojokerto)

Ringkasan untuk sesi/model berikutnya. Kop PT Selaras Adhi Perkasa (PT SAP). Pemilik INScom. Bahasa kerja: Indonesia ringkas. Laporan pakai format Hasil / Status / Berikutnya. Pertanyaan ke Bam selalu pilihan ganda. Commit hanya atas nama `bambssquad <137799776+bambssquad@users.noreply.github.com>`, tanpa co-author.

## 1. Sumber kebenaran (keputusan Bam)
- **Tapak, posisi blok, jalan, lokasi & orientasi** = LAYOUT PDF lembar 1 (siteplan, `deliverables/Layout … R4b-set.pdf`, dari `work/layout.py` + `work/make.py` + `work/geom.py`).
- **DWG Kemlagi** = hanya untuk detail gudang (profil, elevasi, pondasi).
- **Konteks sekitar** = OSM (api.openstreetmap.org map.json, diambil via monid tinyfish /free/fetch, $0).
- Env layout yang disetujui: `SHIFT6=1 VERSI=TUKAR,K2030 SUMUR_JEDA=1 EAST_ATTACH=1 JEDA=10 MAT=paving`.

## 2. Data kunci
- Lahan 55.583 m², UTM 49S E 649.896 N 9.179.800 (sudut tenggara). Pusat: lat −7,417281, lon 112,356663. Utara lokal 3,96°.
- 24 gudang bentang 23 m, as 6 m. Blok A1–A4, A5–A7, A8–A12 (23×66). Blok B1–B4 (23×60), B5–B6 (23×66), B7–B8 & B9 (23×72), B10–B12 (23×96). Jeda api 10 m (saluran 1 + damkar grass block 8 + saluran 1). Jalan akses 16 m (paving K-450 14,40 + U-ditch 2 × 0,80). Kolom 24 unit = 379.
- Kantor 20×30 (3 lt), pos, gardu, genset, musholla, WC, kantin, mess, TPS, pompa. Sungai + jalan raya di timur, jembatan.
- PARAMS gudang: kolom & kuda WF 250×125×6×9 (pilihan Bam). Gording CNP 125×50×20×2,0 @1,20. Elevasi ±0,00 / +1,50 pedestal / +7,50 kolom / +10,83 bubungan (16°). Dinding bata 0–3,00, seng 3,00–7,50. Pondasi plat 1,5×1,5×0,4 + 2 strauss Ø30 P4 m. Pintu geser 5×6 + kanopi 8×1,2.
- Cek struktur pendahuluan: WF250 **tidak memenuhi** (rasio 3,25, lendut 247 > 96 mm). Usulan WF 400×200×8×13, gording CNP 150×65×20×3,2. Keputusan akhir ahli struktur (SKK).

## 3. Yang sudah jadi
- **Gambar teknik Rev.1 (22-12-2026)**, 13 lembar A1: ARS-00 sampul, ARS-01 situasi, ARS-02 denah, ARS-03 tampak, ARS-04 potongan + perspektif, ARS-05 detail, ARS-06 aksonometri terurai, ARS-07 gerbang/pos/perkerasan, STR-01..05. PDF vektor + 13 DXF berlayer → `deliverables/`. DWG belum dibuat ulang (LibreDWG tidak ada di sandbox).
- **Web 3D** (mesin sap-gudang-3d, branch `engine-gudang3d`, proyek `projects/mojowiryo`):
  - Live: https://pabrik-inscom-mojowiryo.vercel.app (branch orphan `pabrik-inscom-mojowiryo`, Vercel project `prj_NGkQdwqw5Xad6iE3Y5FM45QIXeOE`) + artifact claude.ai slug `d80ebf63-43f2-4705-b89b-a6934b1bf492`.
  - Rev-77: 24 gudang detail penuh (pondasi → atap, firewall, pintu buka-tutup, isi sesuai fungsi layout), animasi pembangunan bertahap per blok, kantor/pos/gerbang konsep, truk + forklift + pekerja, 16 PJU surya, langit/sawah/kampung baru, TAA + AgX + DoF, panel "Pilih gudang", penampil 13 lembar + unduh PDF.
  - Rev-79: interior 12 bangunan (konsep) bisa dimasuki orang pertama/ketiga, lightmap path-traced, panel "Masuk bangunan", tur 10 titik, bagian Interior di halaman depan. Kode `app/src/rumah/`, bake `app/bake_int.sh projects/mojowiryo [grup] [spp]`, uji jalan `work/rev1/jalan.py <port>`.
- **Path tracing (Blender Cycles)**: `cycles/dump.py` → `cycles/cyc.py`; GPU `cycles/gpu_modal.py` belum diuji, menunggu Bam memilih penyedia.
- **Film 1080p + hero** dengan tapak baru (Rev-77) → `deliverables/`.

## 4. Bingkai koordinat mesin
`x = 146,477 − u`, `z = 84,5 − v` (u ke barat, v ke utara dari sudut tenggara lahan; z=0 = tepi utara jalan akses). A4 x 12,24, A1 x 104,24, gudang A z 16–82. GLB offset [0,0,16].

## 5. Cara bangun ulang (sandbox baru)
1. Clone `bambssquad/bam-studio` branch `engine-gudang3d` ke `~/eng`, jalankan `tools/bootstrap.sh` (lihat skill `sap-gudang-3d`).
2. Clone branch `mojowiryo-src` (repo ini): salin `projects/mojowiryo` → `~/eng/projects/`, `work/` → `/home/claude/work`.
3. `pip install pyproj shapely ezdxf mapbox-earcut manifold3d trimesh`.
4. Tapak: `python3 work/site_layout.py` → tulis project.json + osm.json. Lalu `python3 tools/context.py projects/mojowiryo`.
5. Data 24 unit: `python3 work/kompleks.py` → `project.json.kompleks`. Pose film/hero/galeri: `projects/mojowiryo/film.json`.
6. Mesin: `./run.sh projects/mojowiryo bake web galeri rilis`. Film: `MINB=25000 DPR=1.25 SHD=4 ./run.sh projects/mojowiryo film hero` (±60 mnt di 2 core; jangan menjalankan browser/ekspor berat bersamaan, memori 8 GB habis).
7. Cek visual: `python3 work/rev1/multi.py <port> <tag> poses.json high`, `cek_shot.py` (frame awal/akhir tiap shot), `ui2.py` (panel).
8. Rilis: artifact (publish folder `out/…/deploy`) + push deploy ke branch `pabrik-inscom-mojowiryo` + `create_deployment`.
- Gambar teknik: salin `work/` → `/home/claude/work`, lalu untuk x di d, e, f: `cp -r work work_x && cp -r work/rev1/work_x/* work_x/`. Jalankan `work_d/gamtek_ars.py [ARS-02 …]`, `work_e/gamtek_str.py`, `work_e/jembatan2.py` (OUTJ, DXF_OUT), `work_f/gamtek_tapak.py`, `work_f/gamtek_aks.py [ARS-00 ARS-06]` (hero: `gam/ref/hero.jpg`). Gabung + sinkron ke web: `work/rev1/lembar.py`.

## 6. Belum / berikutnya
1. Bam review web, film, dan set gambar Rev.1.
2. Keputusan ahli struktur: profil WF250 → WF400, sambungan, beban firewall pada sloof, sondir.
3. Pilih penyedia GPU untuk film/gambar path tracing (lihat STATE Rev-79).
4. Keputusan pemilik: P2, V1, tulangan [STD], konsep kantor/pos/papan nama, posisi 8 hidran, KDB/KDH.
5. P2 dan V1 belum dimodelkan di web 3D.

Log keputusan lengkap: `work/STATE.md` (Rev-1 … Rev-79).

## Rev-79b
Lihat work/STATE.md bagian Rev-79b: paket render path tracing di laptop MSI, menunggu hasil.

## Film v6 dan web gaya film (23-12-2026)
- Film 4 menit 1 detik (5789 bingkai, 364 ketukan): udara, gerbang, 24 gudang (massing menyala, lalu satu per satu), jalan 16 m, 4 jeda api, strip pinggir lahan, isi A1 A2 A3 A8 A11 B3 B1, kantor + fasilitas, malam. Jadwal di `work/film_pt/rakit/jadwal.py`, kamera di `work/film_pt/adegan_g.py`.
- Alur: `adegan_g.py` → paket `pg`/`pg2` → laptop (`MULAI RENDER 2.bat`, antrean `paket2/antre.json`, warna + peta jarak `zp`) → `klip.py` → `lapis.py` (massing, kartu, garis ukur, denah kecil utara di atas) → `film.py` (env `HANYA=a-b` untuk sebagian) → gabung + `audio/film.wav`.
- Web: langit dan gradasi film, mobil film, tombol "Foto 360" (25 titik, `assets/pano`, sumber `pano.py` + `pano_olah.py`), bagian Foto 360 di halaman depan, tautan langsung `#360=<kode titik>`.
- Aturan denah: utara di atas, Jalan Raya di kanan (sama dengan ARS-01).
