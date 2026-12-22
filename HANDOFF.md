# HANDOFF — Pabrik INScom / Gudang Mojowiryo (Kemlagi, Mojokerto)

Ringkasan untuk sesi/model berikutnya. Kop PT Selaras Adhi Perkasa (PT SAP). Pemilik INScom. Bahasa kerja: Indonesia ringkas. Laporan pakai format Hasil / Status / Berikutnya. Pertanyaan ke Bam selalu pilihan ganda. Commit hanya atas nama `bambssquad <137799776+bambssquad@users.noreply.github.com>`, tanpa co-author.

## 1. Sumber kebenaran (keputusan Bam)
- **Tapak, posisi blok, jalan, lokasi & orientasi** = LAYOUT PDF lembar 1 (siteplan, `deliverables/Layout … R4b-set.pdf`, dari `work/layout.py` + `work/make.py` + `work/geom.py`).
- **DWG Kemlagi** = hanya untuk detail gudang (profil, elevasi, pondasi).
- **Konteks sekitar** = OSM (api.openstreetmap.org map.json, diambil via monid tinyfish /free/fetch, $0).
- Env layout yang disetujui: `SHIFT6=1 VERSI=TUKAR,K2030 SUMUR_JEDA=1 EAST_ATTACH=1 JEDA=10 MAT=paving`.

## 2. Data kunci
- Lahan 55.583 m², UTM 49S E 649.896 N 9.179.800 (sudut tenggara). Pusat: lat −7,417281, lon 112,356663. Utara lokal 3,96°.
- 24 gudang bentang 23 m, as 6 m. Blok A1–A4, A5–A7, A8–A12 (23×66). Blok B1–B4 (23×60), B5–B6 (23×66), B7–B8 & B9 (23×72), B10–B12 (23×96). Jeda api 10 m (saluran 1 + damkar grass block 8 + saluran 1). Jalan akses 16 m rigid.
- Kantor 20×30 (3 lt), pos, gardu, genset, musholla, WC, kantin, mess, TPS, pompa. Sungai + jalan raya di timur, jembatan.
- PARAMS gudang: kolom & kuda WF 250×125×6×9 (pilihan Bam). Gording CNP 125×50×20×2,0 @1,20. Elevasi ±0,00 / +1,50 pedestal / +7,50 kolom / +10,83 bubungan (16°). Dinding bata 0–3,00, seng 3,00–7,50. Pondasi plat 1,5×1,5×0,4 + 2 strauss Ø30 P4 m. Pintu geser 5×6 + kanopi 8×1,2.
- Cek struktur pendahuluan: WF250 **tidak memenuhi** (rasio 3,25, lendut 247 > 96 mm). Usulan WF 400×200×8×13, gording CNP 150×65×20×3,2. Keputusan akhir ahli struktur (SKK).

## 3. Yang sudah jadi
- **Gamtek LOD 400**, A1, 10 lembar (ARS-01..05, STR-01..05), PDF + DXF berlayer + DWG (LibreDWG AC1032, eksperimental) → `deliverables/`.
- **Web 3D** (mesin sap-gudang-3d, branch `engine-gudang3d`, proyek `projects/mojowiryo`):
  - Live: https://pabrik-inscom-mojowiryo.vercel.app (branch orphan `pabrik-inscom-mojowiryo`, Vercel project `prj_NGkQdwqw5Xad6iE3Y5FM45QIXeOE`) + artifact claude.ai slug `d80ebf63-43f2-4705-b89b-a6934b1bf492`.
  - Rev-75: tapak poligon asli ikut layout, semua blok, konteks OSM (digeser 7,5 m agar as jalan raya pas layout; rumah desa diturunkan sepanjang jalan OSM).
  - Rev-76: parkir mobil/motor terisi (warna campur), saluran 3D U-ditch (+grill di jalan akses), grass block jeda api + hidran, rumput/perdu/pohon, kanstin, paving, pintu blok massa, jendela kantor.
  - A1–A4 detail (GLB `work/build_glb.py`). Blok lain masih massa.
- **Film 1080p** (Rev-74, 96,9 dtk) — **masih tapak lama**, perlu render ulang.

## 4. Bingkai koordinat mesin
`x = 146,477 − u`, `z = 84,5 − v` (u ke barat, v ke utara dari sudut tenggara lahan; z=0 = tepi utara jalan akses). A4 x 12,24, A1 x 104,24, gudang A z 16–82. GLB offset [0,0,16].

## 5. Cara bangun ulang (sandbox baru)
1. Clone `bambssquad/bam-studio` branch `engine-gudang3d` ke `~/eng`, jalankan `tools/bootstrap.sh` (lihat skill `sap-gudang-3d`).
2. Clone branch `mojowiryo-src` (repo ini): salin `projects/mojowiryo` → `~/eng/projects/`, `work/` → `/home/claude/work`.
3. `pip install pyproj shapely ezdxf mapbox-earcut manifold3d trimesh`.
4. Tapak: `python3 work/site_layout.py` → tulis project.json + osm.json. Lalu `python3 tools/context.py projects/mojowiryo`.
5. Mesin: `./run.sh projects/mojowiryo bake web galeri rilis` (film: `film hero`, ±45 mnt DPR=1).
6. Cek visual: `python3 test/look.py <port> <nama> "" '[[cx,cy,cz],[tx,ty,tz],fov]'`.
7. Rilis: artifact (publish folder `out/…/deploy`) + push deploy ke branch `pabrik-inscom-mojowiryo` + `create_deployment`.
- Gamtek: `python3 work/gamtek_gudang.py` (ARS-02..05, STR-01..04), `work/jembatan2.py` (STR-05), `work/layout.py` (ARS-01). DXF via `work/dxfexport.py`, DWG via LibreDWG `dxf2dwg`.

## 6. Belum / berikutnya (urut prioritas Bam)
1. Bam review web Rev-76 → revisi bila ada.
2. Render ulang film + hero dengan tapak baru (shot jalan/gerbang perlu disesuaikan: jalan akses jadi "halaman", tanpa jalan luar di depan).
3. Opsi c: seluruh 24 gudang detail penuh (rangka, pintu, kanopi) — perluas `build_glb.py` per blok.
4. Konfirmasi pemilik: pintu darurat P2, jalusi V1, tulangan bertanda STD.
5. Keputusan ahli struktur soal profil.
6. Galeri: r6 cutaway melayang, r2/r7/r8 sudut potongan belum ideal.

Log keputusan lengkap: `work/STATE.md` (Rev-1 … Rev-76).
