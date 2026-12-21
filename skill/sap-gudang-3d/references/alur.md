# Alur & file mesin (~/eng)

```
run.sh                      orkestrator: ekstrak → bake → web → galeri → film → hero → rilis
app/
  build.sh <proj> txt       salin project.json (+sheets.json) → src/_project.json, mkkit.mjs, pack aset, esbuild → dist/
  bake.sh <proj>            GI volume (gi_export.mjs → tools/gibake) per opsi: P, D (bila ada as opt), O (atap terbuka), E (eksisting)
  mkkit.mjs                 src/kit.js: legacy-kig → building/site/eks/dak.js asli; generik → src/gen/*
  pack.mjs                  aset generik app/assets + aset proyek <proj>/assets (ctx, gi, dwg, gal, vid, imp)
  src/project.js            PJ, P (turunan), F (tapak gudang), KX/KZ/KP/KC (peta bingkai KIG → proyek), LEGACY, fmt/pm
  src/gen/portal.js         generator portal baja: strauss, pondasi, pedestal, kolom, sloof, lantai, kuda + haunch, leger,
                            gording, trekstang, tali angin, atap + nok + talang, dinding + bukaan, cladding + girt, pintu, sosoran
  src/gen/site.js           pagar, gerbang, pos jaga, paving, saluran, gudang/bangunan sekitar (konteks)
  src/gen/eks.js            eksisting + bongkar (tangki, bangunan, slab, dinding, isi) atau persiapan lahan; alat berat
  src/gen/dak.js            dak mezzanine dari config
  src/gen/import.js         model 3D impor → bagian ber-kategori + waktu bangun
  src/genscene.js           tabrakan jalan kaki, potongan, pintu, perabot (rak, palet, forklift, truk, NPC), tanaman, lampu, maket
  src/uitext.js             teks UI, pin, tur, kamera untuk proyek generik
  src/seq.js                timeline 90 dtk (WIN per kategori), PHASES (teks tahap dari config)
  src/con.js                aktor pembangunan (2 crane IK, bor, excavator, mixer, flatbed, scissor lift, perancah, pekerja, las)
  src/callout.js            callout spek (CLD dari config)
film/
  mkshots.mjs <wd>          shots.js, shots_p.js, spek2.json, proj.json dari shot acuan KIG yang dipetakan ke tapak
  render.py / render_p.py   frame 1920×816 / 720×1280 (PORT, DPR, STEP, MINB env), bisa dilanjutkan
  song_analyze.py           lagu → P (detik/ketukan), P0, d (ketukan drop), kemiripan bar
  comp.py → snd2.py         susun frame + caption + callout + musik/SFX → film_1080.mp4
tools/
  pdf_extract.py  dxf_scan.py  model_import.py  context.py  gal.py  hero.sh  landing.py  gibake.c
test/look.py <port> <tag> [t,...]   render cek + log error;  test/cmp.py  banding dua build
projects/kig (legacy)  projects/contoh (18 × 36 m generik)
```

Cek cepat:
- `python3 test/look.py 8150 cek 5,30,60,85` → shots/cek_*.jpg + phase per waktu + error log (404 galeri/hero wajar sebelum tahap galeri/hero).
- Kamera manual: `test/look.py 8150 cek '' '[[x,y,z],[tx,ty,tz],fov]'`.
- Konsol app: `window.KIG` (setStage, seq.clockToStage, rig.setPose, setSection, F, CATS, reg).

Revisi terarah:
- Angka bangunan → edit project.json → `run.sh <proj> bake web` (film ulang hanya bila diminta: `film hero`).
- Teks UI/landing → uitext.js / landing.py / project.json meta.
- Kamera film → mkshots.mjs (MODE per shot: K seragam, I dalam, D muka pintu, F halaman, G jalan/gerbang).
