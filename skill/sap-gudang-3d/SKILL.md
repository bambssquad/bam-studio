---
name: sap-gudang-3d
description: Gambar kerja gudang/pabrik baja (PDF, DXF/DWG, model 3D, foto eksisting, lagu) jadi web 3D interaktif ala Gudang KIG, animasi pembangunan, film 1080p, hero, galeri, rilis Vercel.
---

# sap-gudang-3d

Mesin parametrik dari proyek Gudang KIG (gudangkigsunway.vercel.app). Satu `project.json` per proyek; geometri, timeline pembangunan, teks UI, kamera tur/film, callout, landing, dan lagu semuanya diturunkan dari situ. Mode `legacy-kig` memutar ulang KIG persis. Kop default PT Selaras Adhi Perkasa.

Hasil standar (sama dengan KIG):
- Web 3D: loader SAP → landing (hero video, galeri kartu render ⇄ gambar kerja, film) → model: orbit / orang pertama / orang ketiga, tur sinematik, animasi pembangunan 90 dtk (bongkar atau persiapan lahan 0–13 dtk, lalu bangun) dengan play/pause, 0,5–2×, label tahap + callout spek, kamera ikut; highlight material & spek; potongan A-A/B-B/denah; urai lapisan; waktu & musim; viewer lembar gambar kerja.
- Film 1080p (±1:35, 24 fps): intro SAP → kawasan → 7 shot pembangunan (drop 1 = kolom pertama berdiri) → gerbang, halaman, muka, dalam, rak, rangka, struktur, spek, potongan → siang ke malam (drop 2). SFX sintetis, −14 LUFS.
- Hero loop lanskap + portrait, poster, film web, galeri r1–r8 berpasangan d1–d8.

## 0. Siapkan mesin (sekali per sesi)
Kode mesin ada di branch `engine-gudang3d` repo `bambssquad/bam-studio` (tambahkan repo ke sesi dulu bila belum). Jalankan:

```bash
D=$HOME/eng
[ -d "$D/.git" ] && git -C "$D" pull -q || git clone -q --depth 1 -b engine-gudang3d https://github.com/bambssquad/bam-studio.git "$D"
cd "$D/app" && { [ -d node_modules/three ] || npm i -s --no-audit --no-fund; }
pip install -q --break-system-packages trimesh rhino3dm ifcopenshell librosa ezdxf playwright pillow opencv-python-headless
ls /opt/pw-browsers/chromium-*/chrome-linux64/chrome >/dev/null 2>&1 || python3 -m playwright install chromium
gcc -O3 -march=native -ffast-math -o "$D/tools/gibake" "$D/tools/gibake.c" -lm -lpthread
command -v dwg2dxf || echo "dwg2dxf belum ada"
```

Sama dengan `tools/bootstrap.sh` di repo. Tanpa GPU, gratis. Chromium lain: set `CHROME=`.
DWG butuh `dwg2dxf` (LibreDWG). Bam sudah setuju dipasang, tetapi build dari source (clone github.com/LibreDWG/libredwg, cmake ke `~/.local`) ditolak mode auto. Kalau belum ada: minta Bam menyetujuinya lewat kartu izin, atau pakai PDF + minta DXF (Save As dari AutoCAD). Jangan menebak skala dari PDF tanpa dimensi tertulis.

## 1. Clarify (AskUserQuestion pilihan ganda, maks 4, satu kali)
Baca dulu semua masukan; tanya hanya yang tidak ada di gambar. Default dalam kurung:
- Tahap awal: dibongkar dulu / lahan kosong (lahan kosong kecuali ada foto eksisting).
- Output: web + film + hero + Vercel (semua).
- Lagu: file dari Bam / lagu default (default = lagu promo mykasir).
- Model 3D (jika dikirim): ganti geometri parametrik / tambah di atasnya (ganti).
Mode AUTO ("lanjutkan semua") → pakai default, catat asumsi di STATE.md, jalan terus.

## 2. Ekstrak & kunci PARAMS → project.json (konfirmasi sebelum bake)
1. Taruh masukan di `~/eng/projects/<slug>/in/`.
2. `python3 tools/pdf_extract.py <proj> in/*.pdf` → `assets/dwg/N.webp`, galeri `assets/gal/d1–d8`, `sheets.json` (lembar dikenali: layout, pondasi, kolom, atap, tampak depan/samping, potongan A/B), `extract.json` (kandidat profil WF/CNP, elevasi, Ø, teks per halaman).
3. DXF/DWG: `python3 tools/dxf_scan.py <proj> in/file.dxf` → `dxf_scan.json` (satuan, teks as, dimensi tersering, blok kolom).
4. Model 3D: isi `"model"` lalu `python3 tools/model_import.py <proj>` (GLB/GLTF/OBJ/STL/PLY/DAE/3DM/IFC; FBX butuh Blender; SKP/RVT ekspor dulu ke GLB/IFC). Kategori dari nama layer/node/material, lalu dari bentuk.
5. Tulis `project.json` (skema di bawah). Angka HANYA dari gambar/ekstrak; yang tidak ada → tanya ABC atau default berlabel "(asumsi)" di STATE.md. Jangan mengarang profil/elevasi.
6. Tampilkan ringkasan PARAMS (bentang × panjang, as, tinggi kolom, kemiringan, profil, pondasi, pintu, opsi) → tunggu konfirmasi (kecuali AUTO).

## 3. Jalankan
`./run.sh projects/<slug>` atau per tahap: `ekstrak bake web galeri film hero rilis`. Keluaran `out/<slug>/`: `dist/` (web), `Film_<slug>_1080p.mp4`, `cek_web.jpg`, `deploy/`.
- Tahap kecil, cek tiap tahap dengan gambar sebelum lanjut, laporan Hasil/Status/Berikutnya.
- Cek web: `python3 test/look.py <port> cek 5,30,60,85` (screenshot + nama tahap + error) dan `python3 test/ui.py <port> cek` (semua panel). 0 pageerror.
- Film: `WORKERS=2`, render bisa dilanjutkan (frame yang ada dilewati). Waktu kasar (2 core, tanpa GPU): bake < 1 mnt, web 1 mnt, galeri 3 mnt, film ±100 mnt di DPR 2; `DPR=1` ±45 mnt untuk draf. Cek contact sheet frame 0 tiap shot sebelum comp.

## 4. Rilis
- Artifact: publish folder `out/<slug>/deploy` (index.html + assets). Sebut "dibuat/diperbarui", bukan "published".
- Vercel: push isi `deploy/` ke branch orphan `<slug>` di `bambssquad/bam-studio` (repo baru tidak bisa dibuat: 403). Commit HANYA `bambssquad <137799776+bambssquad@users.noreply.github.com>`, tanpa co-author Claude, `git -c push.negotiate=true push`. Lalu `create_project` (nama = slug) + `create_deployment` gitSource {github, org bambssquad, repo bam-studio, ref <slug>, sha}. Cek hash app.js live = lokal.
- Kirim film lewat SendUserFile. Catat di STATE.md + doc proyek.

## project.json (ringkas)
Satuan meter. Origin = sudut depan-kiri tapak (pagar depan z = 0), +x kanan, +z ke belakang menjauhi jalan, y atas. Contoh lengkap: `projects/contoh/project.json` (18 × 36 m) dan `projects/kig/project.json`.

```jsonc
{
  "mode": "generik",
  "meta": { "slug": "gudang-xyz", "nama": "Gudang XYZ", "singkat": "Gudang XYZ", "pemilik": "PT …", "alamat": "…", "lokasi": "Kawasan Industri …", "kota": "Gresik",
            "kop": "PT Selaras Adhi Perkasa", "lat": -7.15, "lon": 112.6, "theta": 0, "judul": "…", "ringkasan": "…" },
  "site": { "w": 40, "d": 70, "gate": { "x0": 15, "x1": 25 }, "fenceH": 2.6, "pagar": true, "pos": true },
  "gudang": {
    "x0": 10, "x1": 31, "ridgeX": 20.5, "slope": 0.25, "colTop": 10.0, "eaveOver": 1.0, "gableOver": 1.0,
    "axes": [ { "n": "A", "z": 15 }, { "n": "B", "z": 21 } ],            // {"opt":"D"} = as perpanjangan opsi
    "profil": { "kolom": "WF 300", "kolomD": 0.3, "kolomB": 0.15, "kuda": "WF 250", "kudaD": 0.25, "kudaB": 0.125, "gording": "CNP 125", "gordingJarak": 1.2, "tali": "Ø16", "trek": "Ø12" },
    "pondasi": { "plat": [2, 2, 0.4], "level": -1.0, "strauss": { "n": 2, "d": 0.3, "bawah": -5.4 }, "pedestal": [0.45, 0.3], "pedTop": 1.0, "sloof": [0.25, 0.4] },
    "lantai": { "tebal": 0.15 }, "dinding": { "tinggi": 6.0, "tebal": 0.15, "sisi": { "depan": true, "belakang": true, "kiri": true, "kanan": true } },
    "pintu": [ { "sisi": "depan", "x0": 18, "x1": 24, "h": 5 } ],
    "sosoran": { "y": 7.5, "len": 5 },                                   // hapus bila tidak ada
    "belakang": "nyambung"                                                // opsional: tembok belakang bisa dibuka
  },
  "opsi": [ { "k": "P", "n": "Versi potongan", "ket": "…" }, { "k": "D", "n": "Versi denah", "ket": "…" } ],
  "dak": [ { "nama": "Dak mezzanine", "x0": 20, "x1": 30, "z0": 40, "z1": 60, "y": 4, "grid": 6 } ],
  "eksisting": { "judul": "…", "ket": "…", "objek": [ { "tipe": "tangki", "nama": "Tangki", "x": 22, "z": 30, "r": 4, "h": 11 },
      { "tipe": "bangunan", "x0": 12, "x1": 20, "z0": 20, "z1": 40, "h": 6, "dinding": true }, { "tipe": "slab", "x0": 10, "x1": 30, "z0": 18, "z1": 50 },
      { "tipe": "dinding", "ax": 0, "az": 10, "bx": 40, "bz": 10, "h": 2.5 }, { "tipe": "isi", "x": 25, "z": 16, "n": 12 } ] },
  "konteks": { "jalan": { "z": -8, "w": 8 }, "gudang": [ { "nama": "Gudang tetangga", "x0": 45, "x1": 70, "z0": 10, "z1": 60, "h": 8 } ], "bangunan": [] },
  "model": { "file": "in/model.glb", "mode": "ganti", "unit": "m", "zUp": false, "offset": [0, 0, 0], "rotY": 0 },
  "lembar": { "aa": 7, "bb": 8, "dn": 3 }                                // diisi otomatis dari sheets.json
}
```

Peta dari gambar: bentang/panjang/as dari denah kolom; elevasi dari potongan; profil dari label WF/CNP di rencana kolom/atap; pondasi dari rencana + detail pondasi; pintu dari tampak depan; tapak/pagar/gerbang dari layout plan. Bubungan, cladding, lampu, tur, pin, potongan, callout, teks tahap dan film dihitung otomatis.

## File mesin (~/eng)
- `run.sh` orkestrator; `app/build.sh <proj> txt` (salin project.json + sheets.json, mkkit.mjs, pack aset, esbuild → dist); `app/bake.sh <proj>` (GI per opsi P, D, O atap terbuka, E eksisting).
- `app/src/project.js` (P turunan, F tapak gudang, peta KX/KZ/KP/KC bingkai KIG → proyek); `app/src/kit.js` dibuat mkkit: legacy → modul KIG asli, generik → `src/gen/*`.
- `src/gen/portal.js` (strauss, pondasi, pedestal, kolom, sloof, lantai, kuda + haunch, leger, gording, trekstang, tali angin, atap, talang, dinding, cladding, pintu, sosoran), `gen/site.js`, `gen/eks.js`, `gen/dak.js`, `gen/import.js`; `src/genscene.js` (tabrakan, potongan, pintu, perabot, tanaman, lampu); `src/uitext.js` (teks/pin/tur generik); `src/seq.js` (timeline 90 dtk); `src/con.js` (crane IK, bor, excavator, mixer, flatbed, scissor lift, perancah, pekerja, las); `src/callout.js`.
- `film/mkshots.mjs <wd>` (shots.js, shots_p.js, spek2.json, proj.json; mode peta per shot: K seragam, I dalam gudang, D muka pintu, F halaman, G jalan/gerbang), `render.py`/`render_p.py` (env PORT, DPR, STEP, MINB), `song_analyze.py`, `comp.py` → `snd2.py`.
- `tools/`: pdf_extract.py, dxf_scan.py, model_import.py, context.py (konteks sintetis bila tanpa OSM), gal.py, hero.sh, landing.py, gibake.c, bootstrap.sh.
- Revisi terarah: angka bangunan → project.json → `run.sh <proj> bake web` (film ulang hanya bila diminta: `film hero`). Teks UI/landing → uitext.js / landing.py / meta. Kamera film → MODE di mkshots.mjs.

## Film & lagu
- Urutan shot: kawasan (9 dtk) → cb1–cb7 (jam timeline dikunci ke ketukan: 8, 6, 8, 8, 6, 6, 5) → jalan + gerbang (14 ketukan = build-up) → halaman, muka, masuk, rak, rangka, struktur, spek2, potongan → malam (berakhir di bar setelah drop 2) → ekor intro SAP.
- `song_analyze.py`: P lewat pencarian grid onset (beat_track median meleset ±1,5 %), fase P0, drop d = lonjakan energi 8 ketukan terbesar (≥ 12 ketukan sebelum, ≥ 32 sesudah). Susunan: intro → drop 1 utuh (d…d+32) → ekor 2 ketukan → build-up (d−12…d) → drop 2 diperpanjang lewat lompatan antar-bar → outro (d+28…akhir). Lagu terlalu pendek → minta lagu lain atau default. Musik dari video: audio diambil otomatis.
- Intro SAP berisi teks KIG bawaan; comp.py menutupnya dan menulis teks proyek (kanan: lokasi · ukuran · pemilik; kiri: kop · nama singkat ©2026).
- Ukuran: master crf 18, kiriman `Film_<slug>_1080p.mp4` crf 21 maks 9 Mbps, web film.mp4 1280×544 crf 31; audio loudnorm + limiter (puncak ≈ −1 dBTP).

## Pelajaran (jangan diulang)
- Jangan oper namespace `THREE` sebagai nilai: esbuild tidak bisa tree-shake (+130 KB). Oper konstruktornya saja.
- Ganti konstanta shader hanya di dalam template literal, dan jangan ikut mengganti definisi konstanta itu sendiri.
- Server lokal dijalankan sebagai job biasa dengan semua output dibuang, supaya pipe tidak menggantung; tunggu hanya PID worker render.
- Render swiftshader tidak deterministik: banding build lewat beberapa kamera, selisih kecil wajar.
- Shot dalam gudang pakai peta non-seragam (I); shot muka pintu relatif ke tengah pintu (D); halaman diskala ke kedalaman halaman depan dan z ≥ 4,6 (pos jaga z 1–4).
- Konteks sintetis: kosongkan ≥ 14 m sekeliling tapak dan zona depan; pohon jalan dikosongkan dekat gerbang dan jalur kamera "jalan". Gudang tetangga di samping → tampak samping galeri dari sisi seberang.
- Forklift, truk, NPC jangan di titik kamera galeri/film (forklift di paruh belakang, truk di kanan pintu).
- Bake GI ulang setiap geometri berubah.
- Video > 2 MB via blob gagal di WebKit: landing memutar URL langsung dulu.
- Deteksi teks terpanggang di video relatif ke latar (bg+55), bukan ambang mutlak (ada frame kilat terang).

## Aturan
- Gratis dulu; generasi berbayar hanya dengan biaya disebut dan persetujuan.
- Revisi = ubah hanya yang diminta (satu field project.json atau satu modul), bangun ulang tahap terkait saja.
- Selalu verifikasi visual sebelum melapor. Laporan maks 6–8 baris: Hasil / Status / Berikutnya.
