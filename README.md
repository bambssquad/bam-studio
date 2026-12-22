# sap-gudang-3d engine

Gambar kerja gudang baja → web 3D interaktif (animasi pembangunan, spek, potongan, jalan), film 1080p, hero, galeri.
Dibangun dari proyek Gudang KIG (PT Selaras Adhi Perkasa).

```
bash tools/bootstrap.sh ~/eng     # sekali per mesin
./run.sh projects/contoh                                   # contoh 18 × 36 m
./run.sh projects/kig web                                  # KIG persis (mode legacy-kig)
```
Skema proyek, alur, film, pelajaran: `skill/sap-gudang-3d/SKILL.md`.
Aset: tekstur & langit CC0 (ambientCG, Poly Haven), karakter Microsoft Rocketbox (MIT), peta © OpenStreetMap contributors.
- Interior yang bisa dimasuki: `app/src/rumah/` (contoh: mojowiryo). Bake `app/bake_int.sh`. Path tracing: `cycles/`.
