# Allaun Peneleh, situs 3D interaktif (adighanii)

Sumber: PDF portofolio PA 3 (hal. 22 sampai 41). Acuan fitur: Pabrik INScom Mojowiryo.

## Keputusan Bam (terkunci)
- Model 3D: jejak dari PDF.
- Gaya visual: realistis + mode Maket + mode Kolase PA 3.
- Identitas: "adighanii" (pembuka dan kop). NRP dan nama dosen di sampul tidak dipakai di mana pun.
- Cakupan: web lengkap sampai live di Vercel (publik). Film 1080p menyusul setelah web dicek.
- Hal. 34 tidak dimuat (memuat gambar tokoh politik dan karakter film).

## Bingkai koordinat
- x = timur, z = selatan, y = atas, ±0 = plaza. Meter.
- Px denah hal. 26 (lebar 2296) ke meter: ((X-1130)*0.0981295, (Y-620)*0.0981295), dari skala batang di denah.
- Muka air -1,62. Tapak lat -7.2551, lon 112.7378. Matahari dihitung untuk 21 Desember supaya muka jam kena cahaya.

## PARAMS hasil jejak (bukan dimensi tertulis)
- Market Garden 30,9 x 37,5 m, 16 bilah atap, puncak +18,9 m.
- Creative Walk: cincin diameter 15,3 m, layar 13,6 m, puncak +21,1 m.
- Dock Pavilion: 18 dinding lengkung sampai +9 m, rumbia ±8,3 m, patung bunga ±13,2 m.
- Jembatan gantung lebar 3,2 m.
- Kamera kolase hal. 33 dihitung balik: posisi (61.55, 2.14, 69.63), yaw -40.48, pitch 0.27, f 1939.4 px.

## Asumsi (tidak ada di PDF)
Pintu kaca Market Garden, 6 tiang pancang di sungai, lampu, bangku, isi ruang, tinggi bangunan sekitar, bukaan fasad 1,80 m, letak lantai kaca, urutan pembangunan.

## Isi folder app/
- src/main.js (boot, keadaan, kamera, gaya), ui.js (panel, tur, banding), land.js (halaman depan, gambar, foto 360, pemuat), data.js (bagian, tahap, potongan, titik masuk, tur, kamera tahap), geom/*.js (bangunan), mats.js + post.js + sky.js + givol.js (tampilan).
- build.sh (penuh: kemas aset) atau build.sh cepat (kode saja) ke dist/.
- test/: foto.py (render uji), web.py (uji seperti pengguna), denah.py (cek tabrakan), waktu.py (rentang waktu bangun), gi.py (bake cahaya), film.py/film2.py + hero.py (video hero), pano.py + jahit.py (foto 360).
- ?shot=1&q=high|med|low&jam=&gaya= untuk render uji tanpa halaman depan.

## Kredit yang wajib tampil
OpenStreetMap (ODbL), three.js (MIT), Poly Haven dan ambientCG (CC0), Microsoft Rocketbox (MIT), TeX Gyre Heros (GUST), tiga mobil Sketchfab CC BY 4.0 (razor24, farhad.Guli, David_Holiday).

## Rilis
- Sumber: branch `allaun-src`, hasil: branch orphan `allaun-peneleh` di bambssquad/bam-studio. Vercel project `allaun-peneleh`.
- Commit hanya atas nama bambssquad.
- Artifact: PDF dan tombol unduh dilepas (penampil artifact tidak mengizinkan unduhan).

## Status 25 Des 2026
- Live: https://allaun-peneleh.vercel.app (Vercel prj_Wq7Ha1lgICvLzHGoEf7VnxFvVmQp, branch `allaun-peneleh`).
- Artifact: slug 1baf8fb2-d573-4a34-9161-dd2b73238d49.
- Belum dikerjakan: film 1080p (menunggu Bam selesai mengecek web).
- Belum terverifikasi: asal `assets/prop/motorbike.glb` (bawaan mesin KIG).

## Rilis ulang
1. `app/rilis.sh "pesan"` (bangun, salin ke branch `allaun-peneleh`, push).
2. Vercel `create_deployment` gitSource {github, bambssquad, bam-studio, ref allaun-peneleh, sha}, target production.
3. Artifact: publish_files berkas yang berubah saja (tanpa PDF).
