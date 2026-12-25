# denah penempatan: tabrakan, orang, karya, perabot -> /tmp/denah.png + daftar masalah
import json,threading,http.server,glob
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/root/allaun/app/dist',**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); CH=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':320,'height':200}); pg.on('pageerror',lambda e:print('ERR',str(e)[:600])); pg.goto(f'http://127.0.0.1:{sv.server_port}/?shot=1&q=high'); pg.wait_for_function('window.READY',timeout=280000)
    r=pg.evaluate('''()=>{ const A=AP; return {box:A.dunia.semua.map(b=>[b.x0,b.z0,b.x1,b.z1,b.y0]),org:A.warga.org.map(o=>[o.x,o.z,o.r,o.n,o.k,!!o.jalur,!!o.perahu,!!o.hero]),jl:[...new Set(A.warga.org.map(o=>o.jalur).filter(Boolean))].map(j=>j.p),kar:A.I.karya.map(k=>[k.x,k.z,k.n[0],k.n[1],k.w,k.nm]),zona:A.dunia.zona.map(z=>[z.n,z.p]),dek:A.dunia.dek,jb:A.dunia.jb,pasar:A.dunia.pasar,masuk:A.D.MASUK.map(m=>[m.n,m.at]),lamp:A.lampuR.map(l=>l.p),
      tabrak:A.warga.org.filter(o=>!o.jalur&&!o.perahu&&!o.hero&&!/duduk/.test(o.k)).filter(o=>{ const q={x:o.x,y:1,z:o.z}; return A.dunia.hit(q,.16)||!A.dunia.injak(o.x,o.z); }).map(o=>[+o.x.toFixed(1),+o.z.toFixed(1),o.n,o.k]),
      jt:[...new Set(A.warga.org.map(o=>o.jalur).filter(Boolean))].map(j=>{ let n=0,L=[]; for(let d=0;d<j.T;d+=.25){ const [x,z]=j.di(d); if(A.dunia.hit({x,y:1,z},.12)||!A.dunia.injak(x,z)){ n++; if(L.length<4) L.push([+x.toFixed(1),+z.toFixed(1)]); } } return [n,+j.T.toFixed(0),L]; }),
      ms:A.D.MASUK.map(m=>[m.n,A.dunia.hit({x:m.at[0],y:1,z:m.at[1]},.25),A.dunia.injak(m.at[0],m.at[1])]) }; }''')
    b.close()
json.dump(r,open('/tmp/denah.json','w')); S=11; X0,Z0,X1,Z1=-95,-48,92,80; im=Image.new('RGB',(int((X1-X0)*S),int((Z1-Z0)*S)),(120,160,185)); d=ImageDraw.Draw(im); T=lambda x,z:((x-X0)*S,(z-Z0)*S)
col={'plaza':(225,222,215),'jalur':(205,195,175),'aspal':(120,120,122),'parkir':(120,120,122),'hijau':(170,195,130),'dok':(210,208,204)}
for n,q in r['zona']: d.polygon([T(*c) for c in q],fill=col[n])
for q,c in ((r['pasar'],(240,236,228)),(r['dek'],(232,232,235)),(r['jb'],(220,214,205))): d.polygon([T(*c2) for c2 in q],fill=c)
for x0,z0,x1,z1,y0 in r['box']: d.rectangle([*T(x0,z0),*T(x1,z1)],fill=(150,110,70) if y0<1 else (215,180,140))
for j in r['jl']: d.line([T(*c) for c in j+[j[0]]],fill=(230,120,20),width=1)
for x,z,n0,n1,w,nm in r['kar']: d.line([T(x-n1*w/2,z+n0*w/2),T(x+n1*w/2,z-n0*w/2)],fill=(200,0,60),width=3); d.line([T(x,z),T(x+n0*.7,z+n1*.7)],fill=(200,0,60))
import math
for x,z,a,n,k,j,ph,h in r['org']:
    if h: continue
    c=(0,90,220) if j else (0,130,60) if not ph else (90,0,120); q=T(x,z); d.ellipse([q[0]-3,q[1]-3,q[0]+3,q[1]+3],fill=c); d.line([q,T(x+math.sin(a)*.7,z+math.cos(a)*.7)],fill=c)
for n,(x,z,a) in r['masuk']: q=T(x,z); d.rectangle([q[0]-4,q[1]-4,q[0]+4,q[1]+4],outline=(255,0,0),width=2); d.line([q,T(x-math.sin(a)*2.2,z-math.cos(a)*2.2)],fill=(255,0,0),width=2)
im.save('/tmp/denah.png'); print('karya',len(r['kar']),'orang',len(r['org'])); print('tabrak',r['tabrak']); print('jalur',r['jt']); print('masuk',r['ms'])
im.crop((int((22-X0)*S),int((-44-Z0)*S),int((86-X0)*S),int((18-Z0)*S))).resize((1408,1364)).save('/tmp/denah_dok.png'); im.crop((int((-56-X0)*S),int((-26-Z0)*S),int((32-X0)*S),int((60-Z0)*S))).resize((1400,1368)).save('/tmp/denah_barat.png')
