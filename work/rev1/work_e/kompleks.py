"""Rev-77: 24 gudang detail penuh. Tulis blok `kompleks` + gudang fokus A1 + gerbang + logo/huruf ke project.json (dari make.py/geom.py)."""
import os, sys, io, json, contextlib
os.environ.update(SHIFT6='1', VERSI='TUKAR,K2030', SUMUR_JEDA='1', EAST_ATTACH='1', JEDA='10', MAT='paving', TXTCHK='0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib; matplotlib.use('Agg')
with contextlib.redirect_stdout(io.StringIO()):
    import make as M
import geom as G
from gparams import SLOPE, E_EAVE, E_RIDGE, DOOR
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
PD = os.path.expanduser('~/eng/projects/mojowiryo')
UREF = max(x['u1'] for x in M.units if x['blok'] == 'A' and not x['arsir'] and x['no'] <= 4) + 12.24; ZREF = G.P['V_R1']
E = lambda u, v: (round(UREF - u, 2), round(ZREF - v, 2))
NM = {'QC LAB & UJI FUNGSI': 'QC lab & uji fungsi', 'LINI REPACKING 1 — LAMPU & PJU': 'Lini repacking 1, lampu & PJU', 'LINI REPACKING 2 — AKSESORIS': 'Lini repacking 2, aksesoris', 'RETUR / RMA & SERVIS GARANSI': 'Retur, RMA & servis garansi', 'BARANG JADI PROYEK (PJU/TIANG)': 'Barang jadi proyek (PJU & tiang)', 'E-COMMERCE FULFILLMENT': 'E-commerce fulfillment', 'DISPATCH & STAGING': 'Dispatch & staging', 'RECEIVING & INSPEKSI MASUK': 'Receiving & inspeksi masuk', 'LASER MARKING & PRINTING': 'Laser marking & printing', 'GUDANG KEMASAN & LABEL': 'Gudang kemasan & label'}
U = []
for x in M.units:
    if x['arsir']: continue
    x0, z0 = E(x['u1'], x['v1']); x1, z1 = E(x['u0'], x['v0']); k = f"{x['blok']}{x['no']}"; f = G.FUNC.get(k, '')
    U.append({'k': k, 'f': NM.get(f, f.capitalize()) or 'Gudang cadangan', 'zona': G.ZONE.get(k, 'GD'), 'x0': x0, 'x1': x1, 'z0': z0, 'z1': z1, 'd': 1 if x['blok'] == 'A' else -1})
grp = []
for bl in 'AB':
    us = sorted([u for u in U if u['k'][0] == bl], key=lambda u: -u['x1'])
    for u in us:
        if grp and grp[-1]['bl'] == bl and abs(grp[-1]['x0'] - u['x1']) < .06: grp[-1]['u'].append(u['k']); grp[-1]['x0'] = u['x0']
        else: grp.append({'bl': bl, 'u': [u['k']], 'x0': u['x0'], 'x1': u['x1']})
# gelombang pembangunan (detik timeline 13..81 fokus): blok dekat gerbang dulu, lalu ke barat
WAVE = {'A1': (13.6, 82), 'B1': (16.5, 83), 'A5': (19.5, 84), 'B5': (22.5, 85), 'A8': (25.5, 86), 'B9': (28.5, 87)}
for g in grp:
    g['k'] = g['u'][0] + '–' + g['u'][-1]; g['s'], g['e'] = WAVE[g['u'][0]]; g.pop('bl')
    for k in g['u']: next(u for u in U if u['k'] == k)['g'] = g['k']
# PJU tenaga surya INScom (posisi layout) dan parkir truk
pju = []
bn = sorted(set([x['u0'] for x in M.units if not x.get('arsir')] + [x['u1'] for x in M.units]))
for uu in bn[::2]:
    if uu < M.CDS_U - 16: pju += [[*E(uu, G.P['V_R0'] + 1.4), 1], [*E(uu, G.P['V_R1'] - 1.4), -1]]
import numpy as np
for vv in list(np.arange(12, 58, 11)) + [110.5, 122, 134]:
    from shapely.geometry import Point
    if not M.built.buffer(1.2).contains(Point(.9, vv)) and not M.PAVMO.buffer(.6).contains(Point(.9, vv)): pju.append([*E(.9, vv), 0])
truk = [[*E(u, (M.TRUK_V[0] + M.TRUK_V[1]) / 2)] for u in M.TRUK_L]
cx, cz = E(4.0, 0)
def rings(ps, tol):
    """poligon even-odd dari cincin → [{o,h}] disederhanakan."""
    g = Polygon()
    for r in sorted((Polygon(p).buffer(0) for p in ps if len(p) > 2), key=lambda a: -a.area): g = g.symmetric_difference(r)
    out = []
    for p in getattr(g.simplify(tol), 'geoms', [g.simplify(tol)]):
        if p.area < 1e-5: continue
        rd = lambda c: [[round(a, 4), round(b, 4)] for a, b in list(c)[:-1]]
        out.append({'o': rd(p.exterior.coords), 'h': [rd(i.coords) for i in p.interiors if Polygon(i).area > 1e-5]})
    return out
lg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo', 'inscom_paths.json')))
logo = {'a': round(lg['aspect'], 4), 'b': rings(lg['paths']['blue'], .0012), 'o': rings(lg['paths']['orange'], .0012)}
f = TTFont(os.path.expanduser('~/eng/film/ar_m.ttf')); gs = f.getGlyphSet(); cm = f.getBestCmap(); cap = f['OS/2'].sCapHeight or 700
def glyph(ch):
    pen = DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(pen); R, cur = [], []
    for op, a in pen.value:
        if op == 'moveTo': cur = [a[0]]
        elif op == 'lineTo': cur.append(a[0])
        elif op == 'qCurveTo':
            pts = list(a); p0 = cur[-1]
            for i, c in enumerate(pts[:-1]):
                e = pts[-1] if i == len(pts) - 2 else ((c[0] + pts[i + 1][0]) / 2, (c[1] + pts[i + 1][1]) / 2)
                for t in (.25, .5, .75, 1): cur.append(tuple((1 - t) ** 2 * p0[k] + 2 * t * (1 - t) * c[k] + t * t * e[k] for k in (0, 1)))
                p0 = e
        elif op == 'curveTo':
            p0 = cur[-1]; c1, c2, e = a
            for t in (.2, .4, .6, .8, 1): cur.append(tuple((1 - t) ** 3 * p0[k] + 3 * t * (1 - t) ** 2 * c1[k] + 3 * t * t * (1 - t) * c2[k] + t ** 3 * e[k] for k in (0, 1)))
        elif op in ('closePath', 'endPath') and len(cur) > 2: R.append([(x / cap, y / cap) for x, y in cur])
    return {'w': round(gs[cm[ord(ch)]].width / cap, 4), 'p': rings(R, .004)}
huruf = {c: glyph(c) for c in 'AB0123456789POSINcomKTR'}

pj = json.load(open(f'{PD}/project.json'))
a1 = next(u for u in U if u['k'] == 'A1')
g = pj['gudang']; g.update(x0=a1['x0'], x1=a1['x1'], slope=round(SLOPE, 5), ridgeExtra=.13, bubungan=E_RIDGE, atap='Galvalume 0,40 mm', talang={'kiri': 'lembah'})
for k in ('nBentang', 'bentang'): g.pop(k, None)
g['axes'] = [{'n': 'ABCDEFGHIJKL'[i], 'z': round(a1['z0'] + 6 * i, 2)} for i in range(12)]
c = (a1['x0'] + a1['x1']) / 2; g['pintu'] = [{'sisi': 'depan', 'x0': round(c - 2.5, 2), 'x1': round(c + 2.5, 2), 'h': 6.0, 'buka': 'dua'}]
g['dinding']['sisi'] = {'depan': True, 'belakang': True, 'kiri': False, 'kanan': True}
if 'model' in pj: pj.pop('model')
pj['konteks']['gudang'] = []
S = pj['site']; S['zona'] = [z for z in S['zona'] if not z['n'].startswith('Lantai gudang')]
S['gate'] = {'x0': 128.48, 'x1': 140.48}
S['gerbang'] = {'x': cx, 'z0': 3.25, 'z1': 14.33, 'swing': [1.67, 2.75], 'h': 2.4}
pj['kompleks'] = {'fokus': 'A1', 'firewall': True, 'parapet': 1.0, 'unit': U, 'grup': grp, 'pju': pju, 'truk': truk, 'logo': logo, 'huruf': huruf}
pj['meta'].update(nama='Pabrik INScom Mojowiryo', ringkasan='24 gudang baja bentang 23 m (A1–A12, B1–B12), kolom & kuda-kuda WF 250, atap galvalume, dinding bata ringan + seng, firewall antar unit, pintu geser 5 × 6 m.', ringkas='24 gudang, 38.364 m²', ukuran='24 gudang, 38.364 m²')
json.dump(pj, open(f'{PD}/project.json', 'w'), ensure_ascii=False, indent=1)
print('unit', len(U), 'luas', round(sum((u['x1'] - u['x0']) * (u['z1'] - u['z0']) for u in U)), [(q['k'], q['s'], q['e']) for q in grp]); print('pju', len(pju), 'truk', truk, 'gerbang', S['gerbang']); print('KB', os.path.getsize(f'{PD}/project.json') // 1024, 'logo pts', sum(len(p['o']) for k in 'bo' for p in logo[k]))
