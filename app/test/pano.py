# python3 test/pano.py [nama ...]  -> media/pano/<nama>_<sisi>.jpg lalu assets_luar/pano/<nama>.webp
import json,sys,threading,http.server,glob,time,os,base64,math
from playwright.sync_api import sync_playwright
D=os.environ.get('DIST','/root/allaun/beku2'); O='/root/allaun/media/pano'; os.makedirs(O,exist_ok=True); PX=1100; T=1.08
SP={'plaza':dict(m=0,jam=16.6),'pasar':dict(m=1,jam=10),'walk':dict(m=2,jam=9.4),'galeri':dict(m=6,jam=15.4),'food':dict(m=7,jam=15.6),'malam':dict(m=4,jam=18.75,x=30,z=33,yy=.2)}
if os.path.exists('/tmp/pano_geser.json'):
    for k,v in json.load(open('/tmp/pano_geser.json')).items(): SP[k].update(v)
class HH(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=D,**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),HH); threading.Thread(target=sv.serve_forever,daemon=True).start(); CH=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
Q=os.environ.get('Q','med'); N=int(os.environ.get('N','7')); nm=[a for a in sys.argv[1:]] or list(SP)
JS='''async (s)=>{ const A=AP,c=A.cam,P=A.post,hf=h=>{ const e=(h>>10)&31,f=h&1023,g=h&32768?-1:1; return e?g*Math.pow(2,e-15)*(1+f/1024):g*Math.pow(2,-14)*(f/1024); };
 if(s.mulai){ A.S.beku=1; A.rig.enabled=false; A.setJam(s.jam); const m=A.D.MASUK[s.m].at,x=s.x??m[0],z=s.z??m[1]; window.__p=[x,s.yy??A.dunia.ground(x,z)+(s.y??1.62),z,-m[2]*180/Math.PI]; for(let i=0;i<14;i++) A.step(.1); for(const o of A.warga.org) if(!o.hero) o.sembunyi=Math.hypot(o.x-x,o.z-z)<(s.jauh||2.6); const L=[]; for(const f of [[0,0,-1],[1,0,0],[0,0,1],[-1,0,0]]){ kam(f,[0,1,0]); P.snap=3; for(let i=0;i<3;i++){ A.step(0); kam(f,[0,1,0]); A.frame(1); } const b=new Uint16Array(4); A.R3.readRenderTargetPixels(P.e0,0,0,1,1,b); L.push(Math.exp(hf(b[0]))); } const av=Math.exp(L.reduce((q,v)=>q+Math.log(v),0)/4); window.__k=Math.min(P.f.uHi.value,Math.max(P.f.uLo.value,P.f.uMid.value/av)); return {p:window.__p,av:L,k:window.__k,lo:P.f.uLo.value,hi:P.f.uHi.value}; }
 function kam(f,u){ const p=window.__p; c.position.set(p[0],p[1],p[2]); c.up.set(...u); c.fov=2*Math.atan(s.T)*180/Math.PI; c.aspect=1; c.near=.06; c.far=7000; c.updateProjectionMatrix(); c.lookAt(p[0]+f[0],p[1]+f[1],p[2]+f[2]); c.updateMatrixWorld(); }
 kam(s.f,s.u); P.snap=3; A.veg&&A.veg.last.set(1e9,0,0); let u; for(let i=0;i<s.n;i++){ A.step(0); kam(s.f,s.u); P.f.uLo.value=P.f.uHi.value=window.__k; P.f.uLoc.value=0; P.f.uVig.value=0; P.f.uGr.value=0; P.f.uBl.value=.025; A.frame(i<4?1:.016); if(i===s.n-1) u=document.getElementById('gl').toDataURL('image/jpeg',.96); await new Promise(r=>setTimeout(r,0)); } return u; }'''
F={'n':([0,0,-1],[0,1,0]),'e':([1,0,0],[0,1,0]),'s':([0,0,1],[0,1,0]),'w':([-1,0,0],[0,1,0]),'u':([0,1,0],[0,0,1]),'d':([0,-1,0],[0,0,-1])}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':PX,'height':PX}); pg.on('pageerror',lambda e:print('ERR',str(e)[:600],flush=True)); pg.goto(f'http://127.0.0.1:{sv.server_port}/?shot=1&q={Q}'); pg.wait_for_function('window.READY',timeout=900000); print('siap',flush=True)
    for k in nm:
        t=time.time(); r=pg.evaluate(JS,dict(SP[k],mulai=1,T=T)); print(k,json.dumps(r),flush=True)
        for s,(f,u) in F.items():
            d=pg.evaluate(JS,dict(f=f,u=u,T=T,n=N)); open(f'{O}/{k}_{s}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        print(k,round(time.time()-t),'dtk',flush=True)
    b.close()
