#!/usr/bin/env python3
"""PDF gambar kerja → lembar webp (viewer + galeri) + teks + petunjuk angka untuk PROJECT.json.
pemakaian: pdf_extract.py <folder proyek> <file.pdf> [file2.pdf ...]
keluaran: assets/dwg/N.webp, assets/gal/d1..d8.webp, sheets.json, extract.json (teks per halaman + angka kandidat)"""
import sys, os, re, json, subprocess, tempfile
from PIL import Image, ImageOps
pd = sys.argv[1]; pdfs = sys.argv[2:]; A = os.path.join(pd, 'assets'); os.makedirs(A + '/dwg', exist_ok=True); os.makedirs(A + '/gal', exist_ok=True)
SLOT = [('Layout plan', 'Tapak dari udara', r'layout|site ?plan|situasi|rencana tapak|block plan'), ('Rencana pondasi', 'Pondasi dan sloof', r'pondasi|foundation|footing|sloof'),
        ('Rencana kolom', 'Rangka baja', r'kolom|column|rangka|struktur|portal'), ('Rencana atap', 'Gording dilihat dari lantai', r'atap|roof|gording|purlin'),
        ('Tampak depan', 'Muka gudang', r'tampak (depan|muka|utara|selatan)|front elev'), ('Tampak samping', 'Dinding samping', r'tampak (samping|kiri|kanan|timur|barat)|side elev'),
        ('Potongan A-A', 'Bentang melintang', r'potongan\s*a|section\s*a|pot\.?\s*a'), ('Potongan B-B', 'Memanjang', r'potongan\s*b|section\s*b|pot\.?\s*b')]
pages = []; tmp = tempfile.mkdtemp()
for pdf in pdfs:
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout)[1])
    for i in range(1, n + 1):
        txt = subprocess.run(['pdftotext', '-layout', '-f', str(i), '-l', str(i), pdf, '-'], capture_output=True, text=True).stdout
        pre = f'{tmp}/p{len(pages)}'; subprocess.run(['pdftocairo', '-png', '-r', '120', '-f', str(i), '-l', str(i), '-singlefile', pdf, pre], check=True)
        pages.append({'pdf': os.path.basename(pdf), 'page': i, 'txt': txt, 'png': pre + '.png'})
def trim(im):
    g = ImageOps.invert(im.convert('L')); bb = g.point(lambda v: 255 if v > 24 else 0).getbbox(); return im.crop(bb) if bb else im
sheets = []
for k, p in enumerate(pages, 1):
    im = trim(Image.open(p['png']).convert('RGB')); s = 2200 / max(im.size); im2 = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS) if s < 1 else im
    im2.save(f'{A}/dwg/{k}.webp', quality=82); low = p['txt'].lower(); title = next((t for t, _, rx in SLOT if re.search(rx, low)), None)
    sheets.append({'k': k, 'pdf': p['pdf'], 'page': p['page'], 'title': title, 'w': im2.width, 'h': im2.height})
# galeri: satu lembar per slot (urutan SLOT), sisanya diisi lembar yang belum terpakai
used, gal = set(), []
for t, r, rx in SLOT:
    c = next((s for s in sheets if s['title'] == t and s['k'] not in used), None) or next((s for s in sheets if re.search(rx, pages[s['k'] - 1]['txt'].lower()) and s['k'] not in used), None)
    if c: used.add(c['k']); gal.append((t, r, c))
for s in sheets:
    if len(gal) >= 8: break
    if s['k'] not in used: used.add(s['k']); gal.append((f"Lembar {s['k']}", 'Gambar kerja', s))
items = []
for i, (t, r, s) in enumerate(gal[:8], 1):
    im = Image.open(f"{A}/dwg/{s['k']}.webp"); sc = 1200 / im.height; im.resize((round(im.width * sc), 1200), Image.LANCZOS).save(f'{A}/gal/d{i}.webp', quality=80)
    items.append({'d': t, 'r': r, 'a': round(im.width / im.height, 4), 'k': i, 'sheet': s['k']})
T = {g[0]: g[2]['k'] for g in gal}
for t_, r_, s_ in gal: s_['title'] = t_ if not t_.startswith('Lembar') else s_['title']
T = {g[0]: g[2]['k'] for g in gal}; lemb = {'aa': T.get('Potongan A-A'), 'bb': T.get('Potongan B-B'), 'dn': T.get('Rencana kolom') or T.get('Layout plan')}
json.dump({'sheets': sheets, 'gal': items, 'lembar': lemb}, open(os.path.join(pd, 'sheets.json'), 'w'), indent=1)
# angka kandidat untuk PROJECT.json (dibaca Claude, ditanyakan ke Bam bila ragu)
alltxt = '\n'.join(p['txt'] for p in pages)
def uniq(rx, fl=re.I): return sorted(set(m.strip() for m in re.findall(rx, alltxt, fl)))[:40]
hint = {'profil': uniq(r'\b(?:WF|H|IWF|CNP|C|UNP|L|LIP)\s?\d{2,3}(?:\s?[x×]\s?\d{2,3}){0,3}'), 'elevasi': uniq(r'[+±−-]\s?\d{1,2}[.,]\d{2,3}'), 'diameter': uniq(r'[Ø∅]\s?\d{1,3}'), 'mutu': uniq(r'\bK[-\s]?\d{3}\b|f.?c\s?\d{2}'),
        'bentang': uniq(r'\b\d{1,3}[.,]\d{3}\b'), 'judul': [t for t in uniq(r'(?:proyek|pekerjaan|project)\s*[:\-]?\s*([^\n]{4,80})')], 'pemilik': uniq(r'(?:pemilik|owner)\s*[:\-]?\s*([^\n]{3,60})'), 'lokasi': uniq(r'(?:lokasi|alamat|location)\s*[:\-]?\s*([^\n]{4,90})')}
json.dump({'hint': hint, 'pages': [{'k': s['k'], 'title': s['title'], 'txt': pages[s['k'] - 1]['txt'][:4000]} for s in sheets]}, open(os.path.join(pd, 'extract.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({'lembar': len(sheets), 'galeri': [(i['k'], i['d'], i['sheet']) for i in items], 'sec': lemb}, ensure_ascii=False))
