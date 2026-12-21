---
name: sap-gudang-3d
description: Gambar kerja gudang/pabrik baja (PDF, DWG/DXF, model 3D GLB/OBJ/IFC/3DM, foto eksisting, lagu) → web 3D interaktif ala Gudang KIG (animasi pembangunan 90 dtk, spek & highlight, potongan, jalan orang pertama/ketiga), film 1080p bermusik, hero loop + poster, galeri render vs gambar kerja, rilis artifact + Vercel. Kop PT Selaras Adhi Perkasa. Use when Bam sends drawings/model of a warehouse, steel portal building or factory and wants the 3D web, film or construction animation.
---

# sap-gudang-3d

Mesin parametrik dari proyek Gudang KIG (gudangkigsunway.vercel.app). Satu `project.json` per proyek; semua geometri, timeline pembangunan, teks UI, kamera tur/film, callout, landing, dan lagu diturunkan dari situ. Mode `legacy-kig` memutar ulang KIG persis.

Hasil standar (sama dengan KIG):
- Web 3D interaktif: loader SAP → landing (hero video, galeri kartu render ⇄ gambar kerja, film) → model 3D: orbit / orang pertama / orang ketiga, tur sinematik, animasi pembangunan 90 dtk (bongkar/persiapan 0–13 dtk lalu bangun) dengan play/pause, 0,5–2×, label tahap + callout spek, kamera ikut; highlight material & spek berwarna; potongan A-A/B-B/denah; urai lapisan; waktu & musim; viewer lembar gambar kerja.
- Film 1080p (±1:35, 24 fps): intro SAP → kawasan → 7 shot pembangunan (drop 1 = kolom pertama berdiri) → gerbang/halaman/muka/dalam/rak/rangka/struktur/spek/potongan → siang ke malam (drop 2), SFX sintetis, −14 LUFS.
- Hero loop lanskap + portrait, poster, film web, galeri r1–r8 berpasangan d1–d8.

## 0. Siapkan mesin (sekali per sesi)
`bash scripts/bootstrap.sh` → clone branch `engine-gudang3d` dari `bambssquad/bam-studio` ke `~/eng`, `npm i` (three, esbuild), pip (trimesh, rhino3dm, ifcopenshell, librosa, ezdxf, playwright), compile `tools/gibake`. Tanpa GPU, gratis. Chromium: `CHROME=` bila bukan `/opt/pw-browsers`.

## 1. Clarify (AskUserQuestion pilihan ganda, maks 4, satu kali)
Baca dulu semua masukan; tanya hanya yang tidak ada di gambar. Default dalam kurung:
- Tahap eksisting: dibongkar dulu / lahan kosong (lahan kosong kecuali ada foto eksisting).
- Output: web + film + hero + Vercel (semua).
- Lagu: file dari Bam / lagu default (default).
- Model 3D (jika dikirim): ganti geometri parametrik / tambah di atasnya (ganti).
Mode AUTO ("lanjutkan semua") → pakai default, catat asumsi di STATE.md, jalan terus.

## 2. Ekstrak & kunci PARAMS → project.json (konfirmasi sebelum bake)
1. Taruh semua masukan di `~/eng/projects/<slug>/in/`.
2. `python3 tools/pdf_extract.py <proj> in/*.pdf` → lembar `assets/dwg/N.webp`, galeri `assets/gal/d1–d8`, `sheets.json`, `extract.json` (profil WF/CNP, elevasi, Ø, teks per halaman). DXF: `tools/dxf_scan.py` (DWG butuh `dwg2dxf`; tidak ada → minta Bam Save As DXF).
3. Model 3D: isi `"model"` lalu `tools/model_import.py` (GLB/GLTF/OBJ/STL/PLY/DAE/3DM/IFC; FBX butuh Blender; SKP/RVT ekspor dulu ke GLB/IFC). Kategori dari nama layer/node/material lalu bentuk.
4. Tulis `project.json` mengikuti `references/project-schema.md`. Angka HANYA dari gambar/ekstrak; yang tidak ada → tanya ABC atau tulis default berlabel "(asumsi)" di STATE.md. Jangan mengarang profil/elevasi.
5. Tampilkan ringkasan PARAMS (bentang × panjang, as, tinggi kolom, kemiringan, profil, pondasi, pintu, opsi) → tunggu konfirmasi (kecuali AUTO).

## 3. Jalankan
`./run.sh projects/<slug>` (atau per tahap: `ekstrak bake web galeri film hero rilis`). Keluaran di `out/<slug>/`: `dist/` (web), `Film_<slug>_1080p.mp4`, `cek_web.jpg`, `deploy/`.
- Cek tiap tahap dengan gambar (look.py / contact sheet frame film) sebelum lanjut; tahapan kecil, laporan Hasil/Status/Berikutnya.
- Film: `WORKERS=2`, render bisa dilanjutkan (frame yang ada dilewati). Waktu kasar (2 core, tanpa GPU): bake < 1 mnt, web 1 mnt, galeri 3 mnt, film ±100 mnt di DPR 2 (`DPR=1` ±45 mnt untuk draf).

## 4. Rilis
- Artifact: publish folder `out/<slug>/deploy` (index.html + assets). Sebut "dibuat/diperbarui", bukan "published".
- Vercel: push isi `deploy/` ke branch orphan `<slug>` di `bambssquad/bam-studio` (repo baru tidak bisa dibuat: 403), commit HANYA `bambssquad <137799776+bambssquad@users.noreply.github.com>`, tanpa co-author Claude, `git -c push.negotiate=true push`. Lalu `create_project` (nama = slug) + `create_deployment` gitSource {github, org bambssquad, repo bam-studio, ref <slug>, sha}. Cek hash app.js live = lokal.
- Kirim film lewat SendUserFile. Catat di STATE.md + doc proyek.

## Aturan
- Gratis dulu; generasi berbayar hanya dengan biaya disebut dan persetujuan.
- Revisi = ubah hanya yang diminta (satu field project.json atau satu modul), bangun ulang tahap terkait saja.
- Kunci: satuan meter, origin sudut depan-kiri tapak, +x kanan, +z ke belakang (menjauhi jalan), y atas.
- Selalu verifikasi visual (frame/screenshot) sebelum melapor; 0 pageerror.
- Detail: `references/alur.md` (pipeline & file), `references/film.md` (lagu, ketukan, shot), `references/pelajaran.md` (jebakan yang sudah ketemu).
