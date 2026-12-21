# STATE — sap-gudang-3d (mesin generik dari Gudang KIG)

## 2026-12-21 — v1
- Permintaan Bam: skill sap-gudang-3d; kirim DWG/PDF/model 3D lain → langsung jadi web 3D + film 1080p + hero + Vercel, mode AUTO. Penyimpanan: branch `engine-gudang3d` di bambssquad/bam-studio.
- Arsitektur: project.json per proyek → project.js (P, F, peta KX/KZ/KP/KC) → kit.js memilih modul KIG asli (mode legacy-kig) atau generator generik src/gen/*.
- KIG lewat mesin: render identik dengan build asli (selisih rata-rata 0,03 pada 4 kamera; beda kecil hanya animasi non-deterministik).
- Generik teruji: contoh 18 × 36 m (tanpa sosoran/eksisting/dak) dan contoh-model (GLB impor mode ganti): web, animasi pembangunan, galeri, film.
- Lagu: song_analyze.py (grid onset) → P, P0, drop d; comp/snd memakai d (KIG tetap konstanta manual).
- DWG: dwg2dxf tidak tersedia; membangun LibreDWG dari sumber diblokir mode auto → DWG minta DXF/PDF.
- Asumsi default: lahan kosong bila tanpa eksisting; lagu default = lagu promo mykasir; konteks sintetis bila tanpa OSM.
- Uji ujung-ke-ujung contoh 18 × 36: ekstrak → bake → web → galeri → film (DPR 1, 96,9 dtk, −13,9 LUFS) → hero → rilis staging; clone segar branch + bootstrap + run.sh berhasil.
- Intro SAP: teks KIG bawaan diganti teks proyek di comp.py. Master audio dibatasi limiter (puncak ≈ −0,8 dBTP).
- run.sh: server lokal dijalankan sebagai job biasa (pipe tidak menggantung), render menunggu PID worker saja.
