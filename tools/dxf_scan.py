#!/usr/bin/env python3
"""DWG/DXF → ringkasan untuk mengisi PROJECT.json: layer, teks as (A,B,1,2..), garis as, dimensi, blok kolom, batas tapak.
DWG dikonversi dulu dengan dwg2dxf (LibreDWG) bila tersedia. pemakaian: dxf_scan.py <folder proyek> <file.dwg|dxf>"""
import sys, os, re, json, shutil, subprocess, tempfile, collections
import ezdxf
pd, src = sys.argv[1], sys.argv[2]
if src.lower().endswith('.dwg'):
    tool = shutil.which('dwg2dxf') or os.path.expanduser('~/.local/bin/dwg2dxf')
    if not os.path.exists(tool): raise SystemExit('dwg2dxf belum ada: jalankan bootstrap.sh (build LibreDWG) atau kirim DXF')
    out = tempfile.mktemp(suffix='.dxf'); subprocess.run([tool, '-y', '-o', out, src], check=False, capture_output=True); src = out
doc = ezdxf.readfile(src); msp = doc.modelspace(); u = doc.header.get('$INSUNITS', 0); K = {4: .001, 5: .01, 6: 1, 1: .0254, 2: .3048}.get(u, None)
lay = collections.Counter(e.dxf.layer for e in msp); txt = []
for e in msp.query('TEXT MTEXT'):
    t = e.plain_text() if e.dxftype() == 'MTEXT' else e.dxf.text; p = e.dxf.insert
    if t and t.strip(): txt.append((t.strip()[:60], round(p.x, 3), round(p.y, 3), e.dxf.layer))
axis_t = [t for t in txt if re.fullmatch(r"[A-Z]'?|\d{1,2}'?", t[0])]
grid = [e for e in msp.query('LINE') if re.search(r'as|axis|grid|sumbu', e.dxf.layer, re.I)]
dims = collections.Counter()
for d in msp.query('DIMENSION'):
    try: dims[round(d.get_measurement(), 3)] += 1
    except Exception: pass
cols = collections.Counter(i.dxf.name for i in msp.query('INSERT') if re.search(r'kol|col|wf|h-?beam', i.dxf.name + i.dxf.layer, re.I))
ext = [min((t[1] for t in txt), default=0), min((t[2] for t in txt), default=0), max((t[1] for t in txt), default=0), max((t[2] for t in txt), default=0)]
res = {'satuan': {0: 'tidak diset', 1: 'inch', 2: 'feet', 4: 'mm', 5: 'cm', 6: 'm'}.get(u, u), 'faktor_ke_m': K, 'layer_teratas': lay.most_common(25), 'teks_as': axis_t[:60], 'garis_as': len(grid),
       'dimensi_sering': dims.most_common(30), 'blok_kolom': cols.most_common(10), 'teks_contoh': [t for t in txt if re.search(r'WF|CNP|Ø|K-?\d{3}|\+\d', t[0])][:60], 'extent_teks': ext}
json.dump(res, open(os.path.join(pd, 'dxf_scan.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: res[k] for k in ('satuan', 'garis_as', 'blok_kolom')}, ensure_ascii=False), 'teks as:', len(axis_t), 'dimensi:', len(dims))
