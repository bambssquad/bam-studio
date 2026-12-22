"""Rev-75: tapak web 3D ikut LAYOUT lembar 1 (make.py) + konteks OSM nyata.
Bingkai mesin: x = UREF - u, z = ZREF - v (u ke barat, v ke utara; z=0 tepi utara jalan akses pabrik).
Keluaran: project.json (site.zona/massa, konteks.gudang/bangunan, meta lat/lon/theta) + osm.json (konteks luar)."""
import os, sys, json, math, random
import numpy as np
os.environ.update(SHIFT6='1', VERSI='TUKAR,K2030', SUMUR_JEDA='1', EAST_ATTACH='1', JEDA='10', MAT='paving', TXTCHK='0')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib; matplotlib.use('Agg')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import make as M
import geom as G
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union
from shapely.geometry.base import BaseGeometry
from pyproj import Transformer

PD = '/root/eng/projects/mojowiryo'
units = M.units
A14 = [x for x in units if x['blok'] == 'A' and not x['arsir'] and x['no'] <= 4]
UREF = max(x['u1'] for x in A14) + 12.24          # A4 di x 12,24 ; A1 di x 104,24 (sama dgn GLB)
ZREF = G.P['V_R1']                                # 84,5 : z=0 tepi utara jalan akses
def E(u, v): return (round(UREF - u, 2), round(ZREF - v, 2))
def ring(c): return [list(E(*p)) for p in list(c)[:-1]]
def polys(g):
    g = g.buffer(0)
    gs = [g] if isinstance(g, Polygon) else [p for p in getattr(g, 'geoms', []) if isinstance(p, Polygon)]
    out = []
    for p in gs:
        p = p.simplify(0.02)
        if p.is_empty or p.area < 0.05: continue
        out.append({'o': ring(p.exterior.coords), 'h': [ring(i.coords) for i in p.interiors if Polygon(i).area > 0.05]})
    return out
def U(*gs): return unary_union([g for g in gs if isinstance(g, BaseGeometry) and not g.is_empty])

# ---------- zona permukaan (disjoint) ----------
other = M.other if hasattr(M, 'other') else G.build()[1]
foot = U(*[box(x['u0'], x['v0'], x['u1'], x['v1']) for x in units if not x['arsir']])
small = U(M.kantor, M.pos, M.gardu, M.genset, M.musholla, M.toilet, M.tumum, M.wcn, M.mess, M.tpsb3, M.util_ipal, M.util_gwt)
SAL = U(M.SALJ, M.SAL_K, M.SAL_JEDA).intersection(M.SITE)
CONC = U(M.RIGID, M.jalan_pabrik, M.GATE_APRON, M.CDS, M.SERVIS, M.SERVIS_T).intersection(M.SITE).difference(SAL)
ASP = U(M.ASPAL).intersection(M.SITE).difference(U(SAL, CONC))
PAV = U(M.PAVM, M.PAVMO, M.PEDW, M.WALK, M.LOBBY, M.SELASAR, M.MS_LANE, M.ML_ROAD, M.MS_ZEBRA).intersection(M.SITE).difference(U(SAL, CONC, ASP))
GB = U(M.GB).intersection(M.SITE).difference(U(SAL, CONC, ASP, PAV))
HARD = U(SAL, CONC, ASP, PAV, GB, M.PAGAR)
FLOOR = foot.difference(U(*[box(x['u0'], x['v0'], x['u1'], x['v1']) for x in A14]))
GRASS = M.SITE.difference(U(HARD, foot, small))
CTX = M.CTX
zona = []
for mat, g, y, nm in (('grass', GRASS, -.05, 'Rumput / taman'), ('paving', PAV, -.02, 'Paving (pedestrian, parkir, motor)'), ('grassBlock', GB, -.025, 'Grass block (parkir, jalur damkar jeda)'),
                      ('asphalt', ASP, -.02, 'Aspal jalur karyawan'), ('concrete', CONC, -.015, 'Rigid beton K-350 (jalan akses, apron)'),
                      ('floor', FLOOR, .01, 'Lantai gudang (blok lain, massa)'), ('asphalt', CTX['jalan'], -.06, 'Jalan raya (luar tapak)'), ('soil', CTX['bahu'], -.07, 'Bahu jalan')):
    ps = polys(g)
    if ps: zona.append({'mat': mat, 'y': y, 'n': nm, 'p': ps})
massa = [{'mat': 'plasterW', 'y0': -.1, 'y1': 2.6, 'n': 'Pagar tembok keliling h 2,60', 'p': polys(M.PAGAR)},
         {'mat': 'concrete', 'y0': -.45, 'y1': .02, 'n': f"Jembatan beton lebar {G.P['JEMB_W']:.2f}".replace('.', ','), 'p': polys(CTX['jemb'])}]

# ---------- bangunan dari layout ----------
FUNC = G.FUNC
gud = []
for x in units:
    if x['arsir'] or x in A14: continue
    x0, z0 = E(x['u1'], x['v1']); x1, z1 = E(x['u0'], x['v0'])
    k = f"{x['blok']}{x['no']}"
    gud.append({'nama': f"Gudang {k}" + (f" — {FUNC[k].title()}" if k in FUNC else ''), 'x0': x0, 'x1': x1, 'z0': z0, 'z1': z1, 'h': 7.5, 'baru': True,
                'status': f"rencana · {x['L']:.0f} × {x['W']:.0f} m".replace('.', ','), 'pintu': 'z0' if x['blok'] == 'A' else 'z1'})
def hut(nm, g, h, fas=True, door='s'):
    a, b, c, d = g.bounds; x0, z0 = E(c, d); x1, z1 = E(a, b)
    fl = max(1, round(h / 3.8)); fh = h / fl; ops = {}
    for sd, L in (('n', x1 - x0), ('s', x1 - x0), ('w', z1 - z0), ('e', z1 - z0)):
        o = []; nw = max(1, int((L - 1.2) / 3.0)); st = L / nw
        for f in range(fl):
            for i in range(nw):
                c0 = i * st + st / 2
                if f == 0 and sd == door and i == nw // 2: o.append(['d', round(c0 - .55, 2), 1.1 if L < 12 else 2.2, 0, 2.2]); continue
                if L < 3.5 and f == 0 and sd != door: continue
                ww = min(1.8, st - .8); o.append(['w', round(c0 - ww / 2, 2), round(ww, 2), round(f * fh + .9, 2), round(f * fh + min(2.4, fh - .5), 2)])
        ops[sd] = o
    return {'nama': nm, 'x0': x0, 'x1': x1, 'z0': z0, 'z1': z1, 'h': h, 'fas': fas, 'bukaan': ops}
bang = [hut('Kantor 3 lantai 20 × 30', M.kantor, 11.4), hut('Pos jaga 2 ruang', M.pos, 3.2), hut('Gardu PLN + LVMDP', M.gardu, 3.0), hut('Genset', M.genset, 3.0),
        hut('Musholla', M.musholla, 4.2), hut('WC + tempat wudhu', M.toilet, 3.2), hut('Kantin', M.tumum, 3.4), hut('WC utara', M.wcn, 3.0), hut('Mess 5 kamar', M.mess, 3.2),
        hut('TPS B3', M.tpsb3, 2.6), hut('TPS', M.util_ipal, 2.6), hut('Ruang pompa', M.util_gwt, 2.8)]
# Rev-79: pintu yang menghadap tembok tetangga (jarak 0,5-1 m) dipindah supaya bisa dimasuki (konsep)
for _b in bang:
    k = _b['bukaan']
    if _b['nama'].startswith('WC +'): k['s'] = [['w', 2.35, 1.8, .9, 2.4]]; k['w'] = [['w', .93, 1.8, .9, 2.4], ['w', 4.6, 1.8, .9, 2.4], ['d', 6.75, 1.1, 0, 2.2], ['w', 8.27, 1.8, .9, 2.4]]
    if _b['nama'].startswith('Mess'): k['s'] = []; w = [q for q in k['w'] if q[0] == 'w']; k['w'] = w[:3] + [['d', 10.7, 1.05, 0, 2.2]] + w[3:]
    if _b['nama'] == 'TPS': k.update(n=[['d', 1.45, 1.1, 0, 2.2]], s=[], e=[], w=[])

# ---------- lokasi & orientasi ----------
T = Transformer.from_crs('EPSG:32749', 'EPSG:4326', always_xy=True); Ti = Transformer.from_crs('EPSG:4326', 'EPSG:32749', always_xy=True)
cu, cv = M.SITE.centroid.x, M.SITE.centroid.y
lon, lat = T.transform(*G.l2u(cu, cv))
theta = math.degrees(math.atan2(G.vy[0], G.vy[1]))     # sudut utara-lokal (v) terhadap utara grid UTM

# ---------- konteks OSM ----------
osm = json.load(open(f'{PD}/osm/map.json'))['elements']
nd = {e['id']: (e['lon'], e['lat']) for e in osm if e['type'] == 'node'}
DU = float(os.environ.get('OSM_DU', '7.5'))   # koreksi geser OSM: as jalan raya OSM u=-14,1 -> as layout CLX -6,6
def LL(lo, la):
    u, v = G.u2l(*Ti.transform(lo, la)); return (u + DU, v)
keep = M.SITE.buffer(4)
out = {'buildings': [], 'roads': [], 'water': [], 'woods': [], 'trees': [], 'fields': [], 'labels': []}
RW = {'trunk': 9, 'primary': 8, 'secondary': 7, 'tertiary': 6.5, 'unclassified': 6, 'residential': 4.5, 'service': 3.5, 'track': 3}
RT = {'unclassified': 'main', 'tertiary': 'main', 'secondary': 'main', 'primary': 'main'}
occ = [keep, M.SITE.buffer(12)]; roadsL = []
for e in osm:
    if e['type'] != 'way': continue
    tg = e.get('tags', {}); pts = [LL(*nd[i]) for i in e['nodes'] if i in nd]
    if len(pts) < 2: continue
    if 'highway' in tg and tg['highway'] in RW:
        ln = LineString(pts).difference(M.SITE.buffer(2))
        for g in getattr(ln, 'geoms', [ln]):
            if g.length < 3: continue
            w = RW[tg['highway']]; roadsL.append(g.buffer(w / 2 + 1.5))
            out['roads'].append({'l': [list(E(*c)) for c in g.coords], 'w': w, 't': RT.get(tg['highway'], 'service'), 'median': False, 'src': 'osm', 'n': tg.get('name', '')})
    elif 'waterway' in tg:
        w = {'river': 12, 'canal': 6, 'stream': 3.0, 'drain': 1.6, 'ditch': 1.4}.get(tg['waterway'], 2)
        g = LineString(pts).buffer(w / 2, cap_style=2)
        for p in polys(g.difference(M.SITE)): out['water'].append(p['o'])
        roadsL.append(LineString(pts).buffer(w / 2 + 2))
    elif 'building' in tg and len(pts) >= 4:
        p = Polygon(pts)
        if p.intersects(keep): continue
        occ.append(p.buffer(2)); out['buildings'].append({'p': ring(p.exterior.coords), 'h': 3.4, 'r': 0, 'roof': 'hip', 'n': 1, 't': 'house', 'c': 'tile', 'src': 'osm'})
# sungai layout (tepi timur, dari lembar 1)
for p in polys(CTX['sal']): out['water'].append(p['o'])
roadsL.append(CTX['sal'].buffer(2)); roadsL.append(CTX['jalan'].buffer(2))
# rumah turunan: sepanjang jalan residential OSM (rumah tidak dipetakan di OSM untuk desa ini)
rnd = random.Random(75); OCC = U(*occ, *roadsL)
for r in out['roads']:
    if r['src'] != 'osm' or r['t'] == 'main' and r['w'] > 6: pass
    L = LineString([(UREF - x, ZREF - z) for x, z in r['l']])
    s = 6.0
    while s < L.length - 6:
        a = L.interpolate(s); b = L.interpolate(min(L.length, s + 1)); dx, dy = b.x - a.x, b.y - a.y; l = math.hypot(dx, dy) or 1; tx, ty = dx / l, dy / l; nx, ny = -ty, tx
        for sg in (1, -1):
            if rnd.random() < .28: continue
            w, d = rnd.uniform(7, 10), rnd.uniform(9, 13); off = r['w'] / 2 + 2.5 + d / 2
            cx, cy = a.x + nx * sg * off, a.y + ny * sg * off
            q = Polygon([(cx + tx * w / 2 * i + nx * d / 2 * j, cy + ty * w / 2 * i + ny * d / 2 * j) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
            if q.intersects(OCC): continue
            OCC = OCC.union(q.buffer(1.5))
            out['buildings'].append({'p': ring(list(q.exterior.coords)), 'h': rnd.choice([3.2, 3.4, 3.6, 6.2]), 'r': 0, 'axis': [round(-tx, 3), round(-ty, 3)], 'roof': rnd.choice(['gable', 'hip']), 'n': 1, 't': 'house', 'c': rnd.choice(['tile', 'tile', 'grey', 'red']), 'src': 'osm-jalan'})
            if rnd.random() < .6:
                tp = (cx + nx * sg * (d / 2 + 3), cy + ny * sg * (d / 2 + 3))
                if not Point(tp).within(OCC): out['trees'].append([*E(*tp), round(rnd.uniform(.6, 1.0), 2)])
        s += rnd.uniform(11, 16)
# pohon di sawah/kebun sekitar (jarang), hindari tapak & jalan
mnx, mny, mxx, mxy = -250, -250, 600, 450
for _ in range(900):
    p = (rnd.uniform(mnx, mxx), rnd.uniform(mny, mxy))
    if not Point(p).within(OCC) and rnd.random() < .5: out['trees'].append([*E(*p), round(rnd.uniform(.6, 1.1), 2)])
json.dump(out, open(f'{PD}/osm.json', 'w'))

# ---------- Rev-76: detail realistis ----------
def geoms(g): return [x for x in getattr(g, 'geoms', [g]) if isinstance(x, Polygon) and not x.is_empty]
# alas tanah di bawah seluruh tapak (tanah global dilubangi di tapak supaya saluran bisa dalam)
zona.insert(0, {'mat': 'soil', 'y': -.9, 'n': 'Tanah dasar', 'p': polys(M.SITE.buffer(.3))})
# marka parkir mobil (cat putih 0,10) + marka slot motor
mk = []
for g in M._STALLS:
    for a, b in zip(list(g.exterior.coords)[:-1], list(g.exterior.coords)[1:]): mk.append(LineString([a, b]).buffer(.05, cap_style=2))
for g0 in M.MOT_ROWS:
    for g in geoms(g0.difference(M.SPLAY.buffer(.5)) if g0.area > 0 else g0):
        b_ = g.bounds; ns_ = (b_[2] - b_[0]) < (b_[3] - b_[1]); L_ = (b_[3] - b_[1]) if ns_ else (b_[2] - b_[0])
        for i_ in range(int(L_ / .75 + 1e-6) + 1):
            c_ = (b_[1] if ns_ else b_[0]) + i_ * .75
            mk.append((LineString([(b_[0], c_), (b_[0] + 1.2, c_)]) if ns_ else LineString([(c_, b_[1]), (c_, b_[1] + 1.2)])).buffer(.04, cap_style=2))
zona.append({'mat': 'mark', 'y': -.005, 'n': 'Marka parkir (cat putih)', 'p': polys(U(*mk))})
gbl = []
for pg in geoms(GB):
    a, b, c, d = pg.bounds
    for uu in np.arange(a, c, .5):
        q = box(uu, b, uu + .09, d).intersection(pg)
        if not q.is_empty: gbl.append(q)
    for vv in np.arange(b, d, .5):
        q = box(a, vv, c, vv + .09).intersection(pg)
        if not q.is_empty: gbl.append(q)
gp = []
for q in gbl: gp += polys(q)
zona.append({'mat': 'concrete', 'y': -.018, 'n': 'Grass block beton (rangka)', 'p': gp})
# kendaraan parkir (okupansi ±85 %)
rnd2 = random.Random(76); mobil = []; motor = []
for g in M._STALLS:
    if rnd2.random() > .86: continue
    a, b, c, d = g.bounds; x, z = E((a + c) / 2, (b + d) / 2); along_v = (c - a) < (d - b)
    mobil.append([x, 0, z, round(math.pi if along_v else math.pi / 2 * (1 if rnd2.random() < .5 else -1), 3), 1, rnd2.choice([0xf2f2ef, 0xf2f2ef, 0xf2f2ef, 0xb9bcc0, 0xb9bcc0, 0x1c1d1f, 0x1c1d1f, 0x6b6e72, 0x7a1a1a, 0x23406a])])
for g0 in M.MOT_ROWS:
    for g in geoms(g0.difference(M.SPLAY.buffer(.5)) if g0.area > 0 else g0):
        b_ = g.bounds; ns_ = (b_[2] - b_[0]) < (b_[3] - b_[1]); L_ = (b_[3] - b_[1]) if ns_ else (b_[2] - b_[0])
        for i_ in range(int(L_ / .75 + 1e-6)):
            if rnd2.random() > .8: continue
            c_ = (b_[1] if ns_ else b_[0]) + (i_ + .5) * .75
            u_, v_ = ((b_[0] + b_[2]) / 2, c_) if ns_ else (c_, (b_[1] + b_[3]) / 2)
            if not g.buffer(.01).contains(Point(u_, v_)): continue
            x, z = E(u_, v_); motor.append([x, 0, z, round((math.pi / 2 if ns_ else 0) + (math.pi if rnd2.random() < .5 else 0) + rnd2.uniform(-.08, .08), 3), 1, rnd2.choice([0xb3201e, 0x151617, 0x151617, 0x1f3f8a, 0xe8e8e8, 0x6b6e72, 0xb3201e])])
# saluran 3D: U-ditch beton, dinding 0,12, dasar + air; jalan akses ditutup grill galvanis
sal = []
for src, d, air, kisi, nm in ((M.SALJ, .6, False, True, 'Saluran U-ditch jalan akses + grill galvanis'), (M.SAL_K, .5, True, False, 'Saluran keliling (U-ditch terbuka)'),
                              (M.SAL_JEDA, .5, True, False, 'Saluran jeda api 1,00 (U-ditch terbuka)')):
    g = src.intersection(M.SITE).buffer(0)
    inner = g.buffer(-.12, join_style=2); lip = g.difference(inner)
    ks = []
    if kisi:
        for q in geoms(inner):
            a, b, c, dd = q.bounds; x0, z0 = E(c, dd); x1, z1 = E(a, b); ks.append([x0, z0, x1, z1])
    sal.append({'n': nm, 'd': d, 'air': air, 'lip': polys(lip), 'in': polys(inner), 'kisi': ks})
# kanstin beton 12×25 di batas rumput ↔ perkerasan
edge = GRASS.boundary.intersection(U(PAV, GB, ASP, CONC).boundary)
kan = U(*[ln.buffer(.06, cap_style=2) for ln in getattr(edge, 'geoms', [edge]) if hasattr(ln, 'length') and ln.length > .3])
if not kan.is_empty: massa.append({'mat': 'concrete', 'y0': -.1, 'y1': .1, 'n': 'Kanstin beton 12 × 25', 'p': polys(kan)})
# hidran pilar di mulut tiap jeda api (2 per jeda)
hy = []
for x_ in units:
    if not x_['arsir']: continue
    uc = (x_['u0'] + x_['u1']) / 2; vv = x_['v1'] - 1.6 if x_['blok'] == 'A' else x_['v0'] + 1.6
    for du in (-3.2, 3.2): hy.append(box(uc + du - .15, vv - .15, uc + du + .15, vv + .15))
massa.append({'mat': 'machY', 'y0': 0, 'y1': .95, 'n': 'Hidran pilar jeda api', 'p': polys(U(*hy))})
# vegetasi tapak: rumput tuft, perdu tepi taman/pagar, pohon peneduh di taman lebar
veg = []
gr_in = GRASS.buffer(-.35)
def samp(g, n, r):
    a, b, c, d = g.bounds; out_ = []; tries = 0
    while len(out_) < n and tries < n * 30:
        tries += 1; p_ = Point(r.uniform(a, c), r.uniform(b, d))
        if p_.within(g): out_.append(p_)
    return out_
for pg in geoms(gr_in):
    for p_ in samp(pg, int(pg.area / 1.6), rnd2): veg.append(['grass_tuft', *E(p_.x, p_.y), round(rnd2.uniform(.7, 1.2), 2), -.05])
for pg in geoms(GRASS.buffer(-2.2)):
    if pg.area < 25: continue
    ln = pg.exterior; s_ = 0.0
    while s_ < ln.length:
        p_ = ln.interpolate(s_); veg.append([rnd2.choice(['shrub_a', 'shrub_b', 'fern', 'broadleaf']), *E(p_.x, p_.y), round(rnd2.uniform(.55, .8), 2), -.05]); s_ += rnd2.uniform(1.6, 2.6)
for pg in geoms(GRASS.buffer(-3.0)):
    if pg.area < 30: continue
    a, b, c, d = pg.bounds; uu = a + 2
    while uu < c:
        vv = b + 2
        while vv < d:
            if Point(uu, vv).within(pg): veg.append([rnd2.choice(['tree_b', 'tree_flower', 'tree_a']), *E(uu, vv), round(rnd2.uniform(.55, .75), 2), -.05])
            vv += 9
        uu += 9
out['veg'] = veg; out['hole'] = ring(M.SITE.exterior.coords)
json.dump(out, open(f'{PD}/osm.json', 'w'))

# ---------- project.json ----------
PJ = json.load(open(f'{PD}/project.json'))
PJ['meta'].update(lat=round(lat, 6), lon=round(lon, 6), theta=round(theta, 2), utm='49S E 649.896 N 9.179.800 (sudut tenggara lahan)')
S = PJ['site']; S.update(w=round(UREF, 2), d=round(ZREF, 2), halaman=False, pagar=False, pos=False, tanaman=False, zona=zona, massa=massa, saluran=sal, parkir={'mobil': mobil, 'motor': motor},
                         sumber='Layout lembar 1 (siteplan 1:500, Rev-66) — batas lahan data ukur 55.583 m²')
S['gate'] = {'x0': round(UREF - 4.0 - 14, 2), 'x1': round(UREF - 4.0 - 2, 2)}
g = PJ['gudang']
ax = sorted(g['axes'], key=lambda a: a['z']); z0 = ax[0]['z']; dz = 16.0 - z0
for a in g['axes']: a['z'] = round(a['z'] + dz, 3)
for p in g.get('pintu', []): pass
PJ['model']['offset'] = [0, 0, 16.0]
PJ['konteks'] = {'jalan': {'z': -1.0, 'w': 2.0}, 'gudang': gud, 'bangunan': bang}
json.dump(PJ, open(f'{PD}/project.json', 'w'), ensure_ascii=False, indent=1)
print('UREF', round(UREF, 3), 'ZREF', ZREF, 'lat', round(lat, 6), 'lon', round(lon, 6), 'theta', round(theta, 2), 'dz', dz)
print('zona', [(z['mat'], len(z['p'])) for z in zona], 'massa', [len(m['p']) for m in massa])
print('gudang', len(gud), 'bangunan', len(bang), 'osm', {k: len(v) for k, v in out.items()})
print('mobil', len(mobil), 'motor', len(motor), 'veg', len(veg), 'saluran', [len(x['in']) for x in sal], 'kisi', sum(len(x['kisi']) for x in sal))
print('json KB', round(os.path.getsize(f'{PD}/project.json') / 1024), round(os.path.getsize(f'{PD}/osm.json') / 1024))
