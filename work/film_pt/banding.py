# banding.py keluar.jpg jam "js uniform" [adegan,...] : web vs film di kamera yang sama + persentil
import sys,json,glob,cv2,numpy as np,time
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/home/claude/work_film'); from adegan import A
out,jam,js=sys.argv[1:4]; D={a[0]:a for a in A}; N=sys.argv[4].split(',') if len(sys.argv)>4 else ['01_udara','02_gerbang','03_luar','04_jalan']; W,H=640,360
def m(x): g=cv2.cvtColor(x,cv2.COLOR_BGR2GRAY); p=np.percentile(g,(1,10,50,90,99)); s=x.max(2).astype(float)-x.min(2); b,gg,r=x.reshape(-1,3).mean(0); return ' '.join('%3.0f'%v for v in p)+' sat %2.0f rgb %3.0f %3.0f %3.0f'%(s.mean(),r,gg,b)
F={n:cv2.resize(cv2.imread(f'/home/claude/film_r/g4/INScom_4K_{n}.jpg'),(W,H),interpolation=cv2.INTER_AREA) for n in N}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':W,'height':H}); er=[]; pg.set_default_timeout(300000); pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda q:er.append(q.text[:300]) if q.type=='error' else None)
    pg.goto('http://127.0.0.1:8150/index.html?v=3d&shot=1&q=med'); pg.wait_for_function('window.READY||window.__err',timeout=300000); pg.evaluate('()=>KIG.pause(1)'); pg.add_style_tag(content='body>*:not(canvas):not(#c){visibility:hidden!important}canvas{visibility:visible!important}'); R=[]
    V=[v for v in js.split('||')]
    for n in N:
        a=D[n]; c,t=(a[5] if a[8]=='a' else a[6]); h=a[3] if jam=='film' else float(jam); pg.evaluate("p=>{KIG.rig.setPose(p[0],p[1],p[2]);KIG.setHour(p[3])}",[c,t,a[4]*.9 if 0 else a[4],h]); row=[F[n]]; print(n,'film',m(F[n]))
        for v in V:
            v and pg.evaluate('()=>{const f=KIG.post.f,K=KIG,U=KIG.U;'+v+'}'); pg.evaluate("()=>{for(let i=0;i<5;i++){KIG.step(.05);KIG.frame(.05)}}"); im=cv2.imdecode(np.frombuffer(pg.screenshot(type='png'),np.uint8),1); print(n,'web ',m(im),v[:60]); row.append(im)
        R.append(np.hstack(row))
    b.close(); print('error',er[:3])
cv2.imwrite(out,np.vstack(R),[1,88])
