# Pelajaran (jangan diulang)

- Jangan oper namespace `THREE` sebagai nilai (mis. ke fungsi lain): esbuild tidak bisa tree-shake → bundle +130 KB. Oper konstruktor yang dipakai saja.
- Replace string di shader: pastikan pengganti `${...}` hanya di dalam template literal, dan jangan ikut mengganti definisi konstanta itu sendiri.
- `python -m http.server` membaca path folder saat request: aman membuat ulang dist, tapi matikan server lama per port sebelum start (run.sh `serve`).
- Render swiftshader tidak deterministik (animasi uTime, crane smoothing): banding build lewat beberapa kamera, selisih kecil wajar.
- Shot dalam gudang harus pakai peta non-seragam (I) supaya kamera tidak keluar dinding / di atas atap; shot muka pintu relatif ke tengah pintu (D); halaman diskala ke kedalaman halaman depan dan z ≥ 4,6 (pos jaga z 1–4).
- Konteks sintetis: kosongkan zona depan & sekeliling tapak (≥ 14 m) supaya kamera film tidak tertutup gudang tetangga; pohon jalan dikosongkan dekat gerbang & jalur kamera "jalan".
- Repo baru di GitHub tidak bisa dibuat (403): pakai branch orphan di bambssquad/bam-studio. Commit hanya atas nama bambssquad.
- Video > 2 MB via blob gagal di WebKit: landing memutar URL langsung dulu.
- DWG butuh dwg2dxf (LibreDWG). Tidak tersedia → PDF + minta DXF; jangan menebak skala dari PDF tanpa dimensi tertulis.
- Bake GI ulang setiap geometri berubah (bake.sh), kalau tidak interior gelap/terang salah.
- Ketukan lagu: beat_track median meleset ±1,5 %; pakai pencarian grid onset (song_analyze.py) dan cek drop dengan profil energi per ketukan.
- Render film DPR 2 ≈ 5 dtk/frame/worker (swiftshader 2 core) → ±100 mnt; DPR 1 ≈ 2,2 dtk → ±45 mnt. Default run.sh: DPR=2 (kualitas), set DPR=1 untuk uji cepat.
- Teks yang terpanggang di video intro harus diganti per proyek (lihat film.md); deteksi teks relatif ke latar (bg+55), bukan ambang mutlak, karena ada frame kilat terang.
- Posisi forklift/truk/NPC jangan di titik kamera galeri atau film (forklift di paruh belakang, truk di sisi kanan pintu).
