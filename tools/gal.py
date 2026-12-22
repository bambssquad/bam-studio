#!/usr/bin/env python3
"""Render galeri r1..r8 (pasangan lembar d1..d8) dari web 3D proyek. pemakaian: gal.py <folder proyek> <port> <folder kerja film (berisi shots.js)> [tinggi=1200]
Pose diambil dari pose galeri KIG lalu dipetakan ke tapak proyek (lewat window.KIGMAP yang dihitung di halaman)."""
import sys, io, os, json, base64
from playwright.sync_api import sync_playwright
from PIL import Image
pd, port, wd = sys.argv[1], sys.argv[2], sys.argv[3]; H = int(sys.argv[4]) if len(sys.argv) > 4 else 1200
SJ = json.load(open(os.path.join(pd, 'sheets.json'))) if os.path.exists(os.path.join(pd, 'sheets.json')) else {'gal': []}
A = {i['k']: i['a'] for i in SJ['gal']}; TITLE = {i['k']: i['d'] for i in SJ['gal']}
# pose acuan (koordinat KIG) per jenis lembar; m = cara peta: K seragam, I dalam gudang, D muka pintu
BASE = {'Layout plan': dict(p=[31, 88, -46], t=[20, 0, 36], f=46, h=9.4, m='K'), 'Rencana pondasi': dict(p=[27.5, 3.2, 18], t=[21.3, -1.9, 33], f=34, h=10.5, sec=['aa', 33.96], m='I'),
  'Rencana kolom': dict(p=[58, 30, -6], t=[29.5, 6.5, 36], f=40, h=15.4, spec=1, m='K'), 'Rencana atap': dict(p=[27.2, 1.7, 25.5], t=[30.2, 9.6, 41], f=66, h=10.6, m='I'),
  'Tampak depan': dict(p=[29.6, 4.4, -15], t=[29.6, 6.8, 22], f=30, h=16.0, hide=1, m='D'), 'Tampak samping': dict(p=[104, 8, 30], t=[30, 6.6, 36.5], f=25, h=9.4, mk=1, m='K', side=1),
  'Potongan A-A': dict(p=[29.5, 5.6, -26], t=[29.5, 4.9, 36], f=25, h=15.2, sec=['aa', 33.96], m='K'), 'Potongan B-B': dict(p=[92, 10, 36], t=[30, 4.2, 36], f=27, h=15.2, sec=['bb', 30.3], m='K')}
ORDER = list(BASE); FO = json.load(open(os.path.join(pd, 'film.json'))).get('gal', {}) if os.path.exists(os.path.join(pd, 'film.json')) else {}
ONLY = [int(x) for x in os.environ.get('GAL', '').split(',') if x]
if json.load(open(os.path.join(pd, 'project.json'))).get('site', {}).get('tanaman') is False: BASE['Tampak depan'].update(f=64, p=[29.6, 2.2, -15], t=[29.6, 5.2, 22])   # halaman = jalan akses (tanpa jalan luar): kamera di jalan, lensa lebar
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=(__import__('os').environ.get('CHROME') or (sorted(__import__('glob').glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))+[None])[-1]), args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 400, 'height': 600}); pg.on('pageerror', lambda e: print('PE', str(e)[:300])); pg.goto(f'http://127.0.0.1:{port}/index.html?shot=1&q=high'); pg.wait_for_function('window.READY===1', timeout=600000); pg.add_script_tag(path=os.path.join(wd, 'shots.js'))
    pg.evaluate("""()=>{const K=KIG;K.post.samples=0;K.post.w=0;const F=K.F,G=K.GEO;window.MAP=(m,a,isT)=>{if(m==='A')return a;const su=Math.max(F.w/21,F.l/30),sy=F.colTop/13;if(m==='I')return[F.cx+(a[0]-29.5)*F.w/21,a[1]*sy,F.cz+(a[2]-37)*F.l/30];if(m==='D'){const d=G.door;return[d+(a[0]-23.25)*Math.min(1,F.w/21),a[2]>22?a[1]*sy:(isT?a[1]*sy:a[1]),a[2]>22?F.z0+(a[2]-22)*F.l/30:Math.max(a[2]*F.z0/22,(K.PJ.site||{}).tanaman===false?.6:-1e9)]}return[F.cx+(a[0]-29.5)*su,isT?a[1]*sy:a[1]*su,F.cz+(a[2]-37)*su]};
      window.SNAP=(s,w,h,ss)=>{const m=s.m;const P=MAP(m,s.p,0),T=MAP(m,s.t,1);if(s.side&&((K.PJ.konteks||{}).gudang||[]).some(o=>o.x0>=F.x1)){P[0]=2*F.cx-P[0];T[0]=2*F.cx-T[0]}SHOTS[0]={n:'x',d:1,h:[s.h],p:[P,P],t:[T,T],f:[s.f,s.f],spec:s.spec,hide:s.hide?[F.x0-16,F.x1+16,-400,F.zf-.5]:null};K.setCtx(s.mk?'maket':'osm');window.innerWidth=w;window.innerHeight=h;K.setDpr(ss);FILM.open(0);K.doorsAPI.man.b=K.doorsAPI.open.b=1;K.S.vis.atap=s.na?0:1;K.applyVis();if(s.sec){const v=s.m==='A'?s.sec[1]:s.sec[0]==='aa'?F.cz+(s.sec[1]-37)*F.l/30:F.cx+(s.sec[1]-29.5)*F.w/21;K.setSection(s.sec[0],v)}FILM.pose(.5);K.veg.force=1;K.step(0);K.veg.update(K.cam.position,true);for(let i=0;i<5;i++){K.step(.12);FILM.pose(.5);K.step(0);K.R3.shadowMap.autoUpdate=true;K.post.snap=2;K.frame(.3)}return K.R3.domElement.toDataURL('image/jpeg',.95)}}""")
    for k in range(1, 9):
        if ONLY and k not in ONLY: continue
        t = TITLE.get(k, ORDER[k - 1]); s = dict(FO[str(k)], m='A') if str(k) in FO else BASE.get(t, BASE[ORDER[(k - 1) % 8]]); a = A.get(k, .7); w = round(H * a)
        im = Image.open(io.BytesIO(base64.b64decode(pg.evaluate("([s,w,h,ss])=>SNAP(s,w,h,ss)", [s, w, H, 1]).split(',')[1])))
        os.makedirs(os.path.join(pd, 'assets/gal'), exist_ok=True); im.resize((w, H), Image.LANCZOS).save(os.path.join(pd, f'assets/gal/r{k}.webp'), quality=80); print(k, t, im.size, flush=True)
