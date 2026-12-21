#!/usr/bin/env python3
"""Buat ctx/context.json untuk proyek: jalan depan, gudang tetangga dari konteks, rumah & pohon sintetis di sekitar.
Bila ada osm.json (hasil Overpass, dikonversi ke koordinat lokal) di folder proyek, isinya dipakai lebih dulu.
pemakaian: context.py <folder proyek>"""
import json, sys, os, random
pd = sys.argv[1]; PJ = json.load(open(os.path.join(pd, 'project.json')))
S = PJ.get('site', {}); W, D = S.get('w', 40), S.get('d', 60); K = PJ.get('konteks', {}); R = K.get('jalan', {'z': -8, 'w': 8})
rnd = random.Random(PJ.get('meta', {}).get('slug', 'x'))
out = {'buildings': [], 'roads': [], 'water': [], 'woods': [], 'trees': [], 'fields': [], 'labels': [], 'veg': [], 'hole': None, 'attribution': 'sintetis (tanpa OSM)'}
osm = os.path.join(pd, 'osm.json')
if os.path.exists(osm):
    o = json.load(open(osm)); out.update({k: o[k] for k in o if k in out}); out['attribution'] = '© OpenStreetMap contributors'
else:
    out['roads'].append({'l': [[-600, R['z']], [W + 600, R['z']]], 'w': R['w'], 't': 'main', 'median': False})
    for x in (-60, W + 70):
        out['roads'].append({'l': [[x, R['z']], [x, D + 260]], 'w': 6, 't': 'service', 'median': False})
    occ = [(-14, W + 14, -2, D + 12), (-30, W + 30, R['z'] - R['w'] / 2 - 70, R['z'] + R['w'] / 2)] + [(g['x0'], g['x1'], g['z0'], g['z1']) for g in K.get('gudang', [])]
    def free(x0, x1, z0, z1, m=3):
        return all(x1 + m < a or x0 - m > b or z1 + m < c or z0 - m > d for a, b, c, d in occ) and not (z0 < R['z'] + R['w'] / 2 + 3 and z1 > R['z'] - R['w'] / 2 - 3)
    # gudang industri besar sepanjang jalan
    x = -300
    while x < W + 300:
        w, d = rnd.uniform(24, 48), rnd.uniform(30, 70)
        for z0 in (R['z'] + R['w'] / 2 + 6, R['z'] - R['w'] / 2 - 6 - d):
            if free(x, x + w, z0, z0 + d) and rnd.random() < .8:
                h = rnd.choice([7, 8, 9, 10]); occ.append((x, x + w, z0, z0 + d))
                out['buildings'].append({'p': [[x, z0], [x + w, z0], [x + w, z0 + d], [x, z0 + d]], 'h': h, 'r': h + 2.5, 'axis': [0, 1], 'roof': 'gable', 'n': rnd.choice([1, 1, 2]), 't': 'shed', 'c': rnd.choice(['dark', 'grey', 'blue', 'grey']), 'src': 'syn'})
        x += w + rnd.uniform(6, 14)
    # permukiman di kejauhan
    for _ in range(420):
        cx, cz = rnd.uniform(-420, W + 420), rnd.uniform(-380, D + 360)
        if abs(cz - R['z']) < 40 and -200 < cx < W + 200: continue
        w, d = rnd.uniform(7, 12), rnd.uniform(8, 14)
        if not free(cx, cx + w, cz, cz + d, 2): continue
        occ.append((cx, cx + w, cz, cz + d))
        out['buildings'].append({'p': [[cx, cz], [cx + w, cz], [cx + w, cz + d], [cx, cz + d]], 'h': rnd.choice([3.2, 3.4, 6.2]), 'r': 0, 'axis': [1, 0], 'roof': rnd.choice(['gable', 'hip']), 'n': 1, 't': 'house', 'c': rnd.choice(['tile', 'tile', 'grey', 'red']), 'src': 'syn'})
    for _ in range(520):
        x, z = rnd.uniform(-300, W + 300), rnd.uniform(-260, D + 260)
        if free(x, x + 1, z, z + 1, 2): out['trees'].append([round(x, 1), round(z, 1), round(rnd.uniform(.6, 1.1), 2)])
os.makedirs(os.path.join(pd, 'assets/ctx'), exist_ok=True); json.dump(out, open(os.path.join(pd, 'assets/ctx/context.json'), 'w'))
print('context', len(out['buildings']), 'bangunan', len(out['roads']), 'jalan', len(out['trees']), 'pohon')
