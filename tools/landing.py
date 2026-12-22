#!/usr/bin/env python3
"""Isi teks halaman depan (index.html di dist) dari PROJECT.json + sheets.json. Mode legacy-kig dilewati.
pemakaian: landing.py <folder proyek> <dist>"""
import sys, os, json, re, html
pd, dist = sys.argv[1], sys.argv[2]; PJ = json.load(open(os.path.join(pd, 'project.json')))
if PJ.get('mode') == 'legacy-kig': print('landing: legacy, tidak diubah'); raise SystemExit
M = PJ.get('meta', {}); g = PJ['gudang']; ax = sorted(a['z'] for a in g['axes'] if not a.get('opt')); W, L = g['x1'] - g['x0'], ax[-1] - ax[0]
nb = lambda v: f"{v:g}".replace('.', ',')
nama = M.get('nama', 'Gudang'); pem = M.get('pemilik', ''); lok = M.get('lokasi') or M.get('alamat', ''); kop = M.get('kop', 'PT Selaras Adhi Perkasa')
sos = g.get('sosoran'); E = html.escape
h1 = M.get('judul') or f"Gudang baru {nb(W)}&nbsp;×&nbsp;{nb(L)}&nbsp;m" + (f" di {E(lok)}" if lok else '')
p1 = M.get('ringkasan') or ("Rangka baja bentang bebas" + (f" untuk {E(pem)}" if pem else '') + (f", dengan sosoran {nb(W)}&nbsp;×&nbsp;{nb(sos.get('len', 5))}&nbsp;m di mukanya." if sos else '.'))
f = os.path.join(dist, 'index.html'); s = open(f, encoding='utf-8').read()
def sub(a, b):
    global s
    if a not in s: print('landing: tidak ketemu', a[:50]); return
    s = s.replace(a, b)
sub('<title>Gudang KIG Interaktif</title>', f'<title>{E(nama)} Interaktif</title>')
s = re.sub(r'(<meta name="claude:search" content=")[^"]*(")', lambda m: m[1] + E(f"Halaman proyek {nama} {nb(W)} x {nb(L)} m{(' di ' + lok) if lok else ''}: hero video, galeri render dan gambar kerja, film, dan model 3D interaktif.") + m[2], s)
sub('<h1 id="ttl">Gudang KIG</h1>', f'<h1 id="ttl">{E(nama)}</h1>')
sub('<p id="sub">PT Sanwe Indo Perkasa, Kawasan Industri Gresik</p>', f'<p id="sub">{E(", ".join(x for x in [pem, lok] if x))}</p>')
s = re.sub(r'<h1>Gudang baru 21&nbsp;×&nbsp;30&nbsp;m di Kawasan Industri Gresik</h1>', f'<h1>{h1}</h1>', s)
s = re.sub(r'<p>Rangka baja bentang bebas untuk PT Sanwe Indo Perkasa, dengan sosoran 21&nbsp;×&nbsp;5&nbsp;m di mukanya\.</p>', f'<p>{p1}</p>', s)
sub('alt="Gudang baru di Kawasan Industri Gresik dilihat dari udara, sore hari"', f'alt="{E(nama)} dilihat dari udara"')
s = s.replace('Selaras Adhi Perkasa, 2026', f"{E(kop.replace('PT ', ''))}, 2026").replace('Selaras Adhi Perkasa ©2026', f"{E(kop.replace('PT ', ''))} ©2026")
SJ = os.path.join(pd, 'sheets.json')
if os.path.exists(SJ):
    items = [[i['d'], i['r'], i['a'], i.get('sheet')] for i in json.load(open(SJ))['gal']]
    s = s.replace('</head>', f'<script>window.GAL_ITEMS={json.dumps(items, ensure_ascii=False)}</script></head>', 1)
PF = os.path.join(pd, 'assets/dwg/set.pdf')   # set gambar PDF (opsional) → tombol unduh di penampil lembar
if os.path.exists(PF):
    n = len(json.load(open(SJ))['sheets']); mb = os.path.getsize(PF) / 1e6
    sub('8 lembar gambar<br>skala 1:100', f'{n} lembar gambar<br>kertas A1')
    sub('<div id="sheet"><img alt=""><h4></h4>', f'<div id="sheet"><img alt=""><h4></h4><a class="chip pdf" href="assets/dwg/set.pdf" download="Gambar kerja {E(nama)}.pdf">Unduh PDF<span class="pj">({n} lembar, {mb:.0f} MB)</span></a><script>/claude/.test(location.hostname)&&document.querySelector("#sheet a.pdf").remove()</script>')   # penampil artifact tidak mengizinkan unduhan
open(f, 'w', encoding='utf-8').write(s); print('landing: ok', nama)
