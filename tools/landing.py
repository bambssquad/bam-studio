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
# interior: render path tracing (opsional) -> bagian sebelum footer
IT = os.path.join(pd, 'interior.json')
if os.path.exists(IT):
    I = json.load(open(IT)); ada = [q for q in I['gambar'] if os.path.exists(os.path.join(pd, 'assets/gal', q[0]))]
    if ada:
        fg = ''.join(f'<figure><img loading="lazy" src="assets/gal/{E(a)}" alt="{E(b)}" width="1440" height="810"><figcaption>{E(b)}</figcaption></figure>' for a, b in ada)
        css = '<style>#dalam{padding:clamp(56px,9vw,120px) clamp(18px,5vw,72px) clamp(20px,4vw,48px)}#dalam h2{margin:0;font-weight:400;font-size:clamp(28px,5vw,56px);font-stretch:108%;line-height:1.05;letter-spacing:-.01em}#dalam>p{max-width:56ch;margin:14px 0 28px;opacity:.72;font-size:15px;line-height:1.55}.dg{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(10px,1.4vw,20px)}.dg figure{margin:0}.dg figure:first-child{grid-column:1/-1}.dg img{display:block;width:100%;height:auto;border-radius:6px}.dg figcaption{margin-top:8px;font-size:13px;opacity:.72}#dalam .btn{margin-top:28px}@media(max-width:640px){.dg{grid-template-columns:1fr}}</style>'
        s = s.replace('<footer>', f'{css}<section id="dalam"><h2>{E(I["judul"])}</h2><p>{E(I["teks"])}</p><div class="dg">{fg}</div><button class="btn p" data-3d onclick="window.__masuk=1">Pilih ruang, lalu masuk</button></section>\n<footer>', 1)
# foto 360: petak kecil per titik, dibuka tanpa memuat model 3D
PT = os.path.join(pd, 'assets/pano/titik.json')
if os.path.exists(PT):
    T = [t for t in json.load(open(PT)) if os.path.exists(os.path.join(pd, 'assets/pano', t['k'] + '_t.webp'))]
    if T:
        gr = {}; [gr.setdefault(t['g'], []).append(t) for t in T]
        isi = ''.join(f'<h3>{E(g)}</h3><div class="pg">' + ''.join(f'<button data-360="{t["k"]}"><img loading="lazy" src="assets/pano/{t["k"]}_t.webp" alt="" width="640" height="400"><span>{E(t["n"])}</span></button>' for t in L) + '</div>' for g, L in gr.items())
        css = '<style>#foto{padding:clamp(56px,9vw,120px) clamp(18px,5vw,72px) 0}#foto h2{margin:0;font-weight:400;font-size:clamp(28px,5vw,56px);font-stretch:108%;line-height:1.05;letter-spacing:-.01em}#foto>p{max-width:56ch;margin:14px 0 8px;opacity:.72;font-size:15px;line-height:1.55}#foto h3{margin:28px 0 12px;font-weight:500;font-size:15px}.pg{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:clamp(10px,1.2vw,18px)}.pg button{appearance:none;border:0;background:none;color:inherit;font:inherit;padding:0;text-align:left;cursor:pointer}.pg img{display:block;width:100%;height:auto;border-radius:6px;transition:opacity .2s}.pg button:hover img{opacity:.86}.pg button:focus-visible{outline:2px solid currentColor;outline-offset:4px;border-radius:6px}.pg span{display:block;margin-top:8px;font-size:13px;line-height:18px;opacity:.8}@media(max-width:640px){.pg{grid-template-columns:repeat(2,minmax(0,1fr))}}</style>'
        s = s.replace('<button class="ln" data-go="#gal">Galeri</button>', '<button class="ln" data-go="#gal">Galeri</button><button class="ln" data-go="#foto">Foto 360</button>', 1)
        s = s.replace('<section id="dalam">' if '<section id="dalam">' in s else '<footer>', f'{css}<section id="foto"><h2>Foto 360</h2><p>{len(T)} titik dari gerbang sampai ujung belakang lahan, dirender dengan mesin yang sama seperti film. Ketuk satu titik, lalu seret untuk melihat sekeliling.</p>{isi}</section>\n' + ('<section id="dalam">' if '<section id="dalam">' in s else '<footer>'), 1)
open(f, 'w', encoding='utf-8').write(s); print('landing: ok', nama)
