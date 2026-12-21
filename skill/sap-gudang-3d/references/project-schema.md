# project.json

Satuan meter. Origin = sudut depan-kiri tapak (pagar depan di z = 0), +x ke kanan, +z ke belakang menjauhi jalan, y ke atas. Contoh lengkap: `projects/contoh/project.json` (18 × 36 m) dan `projects/kig/project.json` (mode legacy).

```jsonc
{
  "mode": "generik",                       // "legacy-kig" hanya untuk KIG
  "meta": {
    "slug": "gudang-xyz",                  // nama folder out/, branch Vercel, nama proyek Vercel
    "nama": "Gudang XYZ", "pemilik": "PT …", "alamat": "Jl. …, Gresik", "lokasi": "Kawasan Industri …",
    "kota": "Gresik",                      // teks "posisi matahari dihitung untuk …"
    "kop": "PT Selaras Adhi Perkasa", "lat": -7.15, "lon": 112.6, "theta": 0,   // theta = putaran utara (derajat)
    "judul": "…", "ringkasan": "…"         // opsional: teks hero landing
  },
  "site": { "w": 40, "d": 70, "gate": { "x0": 15, "x1": 25 }, "fenceH": 2.6, "pagar": true, "pos": true, "penutup": "paving" },
  "gudang": {
    "x0": 10, "x1": 31,                    // dinding kiri/kanan (bentang = x1 − x0)
    "ridgeX": 20.5,                        // opsional, default tengah
    "slope": 0.25,                         // atau "slopeDeg": 14
    "colTop": 10.0,                        // elevasi ujung kolom
    "eaveOver": 1.0, "gableOver": 1.0,     // overstek atap samping / muka
    "axes": [ { "n": "A", "z": 15 }, { "n": "B", "z": 21 }, … ],   // as melintang; {"opt":"D"} = perpanjangan opsi
    "profil": { "kolom": "WF 300", "kolomD": 0.3, "kolomB": 0.15, "kuda": "WF 250", "kudaD": 0.25, "kudaB": 0.125,
                "gording": "CNP 125", "gordingJarak": 1.2, "leger": "CNP 125", "tali": "Ø16", "trek": "Ø12" },
    "pondasi": { "plat": [2, 2, 0.4], "level": -1.0, "strauss": { "n": 2, "d": 0.3, "bawah": -5.4 },
                 "pedestal": [0.45, 0.3], "pedTop": 1.0, "sloof": [0.25, 0.4] },        // tanpa strauss → hapus kuncinya
    "lantai": { "tebal": 0.15 },
    "dinding": { "tinggi": 6.0, "tebal": 0.15, "sisi": { "depan": true, "belakang": true, "kiri": true, "kanan": true }, "eksisting": [] },
    "pintu": [ { "sisi": "depan", "x0": 18, "x1": 24, "h": 5 } ],
    "sosoran": { "y": 7.5, "len": 5 },     // kanopi gantung di muka (hapus bila tidak ada)
    "belakang": "nyambung"                  // opsional: tembok belakang bisa dibuka (gudang di belakangnya)
  },
  "opsi": [ { "k": "P", "n": "Versi potongan", "ket": "…" }, { "k": "D", "n": "Versi denah", "ket": "…" } ],   // opsional; kunci P/D
  "dak": [ { "nama": "Dak mezzanine", "x0": 20, "x1": 30, "z0": 40, "z1": 60, "y": 4, "grid": 6 } ],          // opsional
  "eksisting": {                            // opsional: kondisi awal yang dibongkar (0–13 dtk)
    "judul": "Area eksisting", "ket": "…", "sumber": ["Foto lapangan"],
    "objek": [ { "tipe": "tangki", "nama": "Tangki 500 m³", "x": 22, "z": 30, "r": 4, "h": 11 },
               { "tipe": "bangunan", "nama": "Gudang lama", "x0": 12, "x1": 20, "z0": 20, "z1": 40, "h": 6, "dinding": true },
               { "tipe": "slab", "nama": "Slab lama", "x0": 10, "x1": 30, "z0": 18, "z1": 50 },
               { "tipe": "dinding", "nama": "Pagar lama", "ax": 0, "az": 10, "bx": 40, "bz": 10, "h": 2.5 },
               { "tipe": "isi", "nama": "Palet dan drum", "x": 25, "z": 16, "n": 12 } ] },
  "konteks": { "jalan": { "z": -8, "w": 8 },
               "gudang": [ { "nama": "Gudang tetangga", "x0": 45, "x1": 70, "z0": 10, "z1": 60, "h": 8 } ],
               "bangunan": [ { "nama": "Kantor", "x0": 2, "x1": 8, "z0": 4, "z1": 10, "h": 3.4 } ] },
  "model": { "file": "in/model.glb", "mode": "ganti", "unit": "m", "zUp": false, "offset": [0, 0, 0], "rotY": 0, "autoGround": true },
  "lembar": { "aa": 7, "bb": 8, "dn": 3 }    // diisi otomatis dari sheets.json
}
```

Turunan otomatis (project.js): bubungan = colTop + slope × setengah bentang + tinggi kuda; cladding di atas dinding; lampu, tur, pin, potongan, callout, teks tahap dan film semuanya dari angka di atas.

Peta dari gambar:
- Bentang/panjang/as: denah kolom (garis as + dimensi). Elevasi: potongan (± angka). Profil: label WF/CNP di rencana kolom/atap. Pondasi: rencana pondasi + detail. Pintu: tampak depan. Tapak/pagar/gerbang: layout plan.
- `extract.json.hint` mengumpulkan kandidat profil/elevasi/Ø; `dxf_scan.json` memberi teks as, dimensi tersering, satuan.
