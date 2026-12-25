# python3 test/film.py <l|p>  -> frame hero (3D saja), kamera sama dengan kolase hal. 33
import json,sys,threading,http.server,glob,time,os,base64
from playwright.sync_api import sync_playwright
K=sys.argv[1]; ST=int(os.environ.get('ST','1')); W,H=(1280,720) if K=='l' else (576,1024); O=f'/root/allaun/media/hero_{K}'; os.makedirs(O,exist_ok=True)
class HH(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/root/allaun/beku',**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),HH); threading.Thread(target=sv.serve_forever,daemon=True).start(); CH=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
FPS=24; N=240; A0=int(1.7*FPS)
import math
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
def pas(i):
    z=1+.05*.5*(1-math.cos(2*math.pi*i/N)); s0=(1280/2296 if K=='l' else .70)*1.012; s=s0*z; cx,cy=1224,843; X,Y=(cx*1280/2296,300) if K=='l' else (300,400); return {'s':s,'L':X-(cx-0)*s,'T':Y-(cy-192)*s}
jam=lambda i:16.3+2.45*ss(4.6,7.3,i/FPS)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':W,'height':H}); pg.on('pageerror',lambda e:print('ERR',str(e)[:600],flush=True)); pg.goto(f'http://127.0.0.1:{sv.server_port}/?shot=1&q=high'); pg.wait_for_function('window.READY',timeout=900000)
    ada=[int(os.path.basename(f)[:4]) for f in glob.glob(O+'/*.jpg')]; i0=max(ada)+ST if ada else A0; print('mulai',i0,flush=True)
    pg.evaluate("a=>{ const A=AP; A.setBanding('k33',a.pas); A.setJam(a.jam,true); for(let i=0;i<a.lewati;i++) A.step(1/24); }",{'pas':pas(i0),'jam':jam(i0),'lewati':max(0,i0-A0)}); 
    for k in range(9): pg.evaluate("a=>{ const A=AP; A.kamBanding(A.D.BANDING.k33,a); A.post.snap=2; A.step(.0001); A.frame(.5); }",pas(i0))
    t0=time.time()
    for i in range(i0,N+2,ST):
        u=pg.evaluate("a=>{ const A=AP; if(Math.abs(a.jam-A.S.jam)>1e-4) A.setJam(a.jam,true); A.kamBanding(A.D.BANDING.k33,a.pas); A.step(a.st/24); A.kamBanding(A.D.BANDING.k33,a.pas); A.frame(a.st/24); return document.getElementById('gl').toDataURL('image/jpeg',.95); }",{'jam':jam(i),'pas':pas(i),'st':ST}); open(f'{O}/{i:04d}.jpg','wb').write(base64.b64decode(u.split(',')[1]))
        if (i-i0)%12==0: print(i,round((time.time()-t0)/(i-i0+1),1),'dtk/frame',flush=True)
    b.close()
