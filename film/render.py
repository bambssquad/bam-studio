# render film per frame, bisa dilanjutkan: python3 render.py <a> <b> (bagian shot), lewati frame yang sudah ada
import sys,os,base64,time,json
from playwright.sync_api import sync_playwright
ORD=sys.argv[1].split(',') if len(sys.argv)>1 else None; FPS=24; RA=int(sys.argv[2]) if len(sys.argv)>2 else 0; RB=int(sys.argv[3]) if len(sys.argv)>3 else 10**6
os.makedirs('fr',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=(__import__('os').environ.get('CHROME') or (sorted(__import__('glob').glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))+[None])[-1]),args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1280,'height':544}); pg.on('pageerror',lambda e:print('PE',str(e)[:300],flush=True)); pg.goto(f"http://127.0.0.1:{os.environ.get('PORT','8130')}/index.html?shot=1&q=high"); pg.wait_for_function('window.READY===1',timeout=600000)
    pg.add_script_tag(path=os.path.abspath('shots.js')); pg.evaluate(f"window.__DPR={os.environ.get('DPR','2')};window.__SHD={os.environ.get('SHD','3')}"); pg.evaluate('KIG.needE()'); pg.evaluate("()=>{const K=KIG;K.post.f.uGd&&(K.post.f.uGd.value=0);K.post.samples=0;K.post.w=0;K.setDpr(+(window.__DPR||2));const s=K.sky.sun.shadow;s.mapSize.set(2048,2048);s.map&&s.map.dispose();s.map=null;const c=document.createElement('canvas');c.width=1920;c.height=816;window.CX=c.getContext('2d');CX.imageSmoothingQuality='high'}")
    SH=pg.evaluate("SHOTS.map(s=>[s.n,s.d,s.fr0||0])")
    CLS={'spek2':[[q['c'],*q['p']] for q in json.load(open('spek2.json'))['cl']]}; STEP=int(os.environ.get('STEP','1'))
    for i,(n,d,fr0) in enumerate(SH):
        if ORD and n not in ORD: continue
        N=round(d*FPS); todo=[f for f in range(max(fr0,RA),min(N,RB),STEP) if not os.path.exists(f'fr/{n}_{f:04d}.jpg')]
        if not todo: continue
        pg.evaluate("i=>FILM.open(i)",i); t=time.time(); f0=todo[0]
        AN=json.load(open(f'fr/{n}_an{RA}.json')) if os.path.exists(f'fr/{n}_an{RA}.json') else {}
        # lanjut dari tengah: jalankan waktu tanpa render
        pg.evaluate("([a,N])=>{const K=KIG;for(let f=0;f<a;f++)FILM.frame(f,N,1/24);for(let i=0;i<3;i++){K.R3.shadowMap.autoUpdate=true;K.frame(1/24)}}",[f0,N])
        for f in todo:
            s=pg.evaluate("([f,N])=>{const K=KIG;FILM.frame(f,N,1/24);K.R3.shadowMap.autoUpdate=f%(window.__SHD||3)===0;K.frame(1/24);CX.drawImage(K.R3.domElement,0,0,1920,816);return CX.canvas.toDataURL('image/jpeg',.93)}",[f,N])
            raw=base64.b64decode(s.split(',')[1])
            if len(raw)<int(os.environ.get('MINB','70000')): print('HITAM',n,f,flush=True); os._exit(3)
            tmp=f'fr/.{n}_{f:04d}'; open(tmp,'wb').write(raw); os.replace(tmp,f'fr/{n}_{f:04d}.jpg')
            if n.startswith('cb'): AN[str(f)]=pg.evaluate("""()=>{const K=KIG,a=K.con.act,W=innerWidth,H=innerHeight;const t=K.seq.stageToClock(K.S.stage),ph=K.seq.phaseAt(t);let o=[null,0,0,0];if(a){const v=a.p.clone().project(K.cam);o=[a.cat,+((v.x+1)/2*W*1.5).toFixed(1),+((1-v.y)/2*H*1.5).toFixed(1),v.z<1?1:0]}return [...o,ph[1],ph[2],+t.toFixed(2)]}"""); json.dump(AN,open(f'fr/{n}_an{RA}.json','w'))
            if n in CLS: AN[str(f)]=pg.evaluate("""(A)=>{const K=KIG,W=innerWidth,H=innerHeight;return A.map(([c,x,y,z])=>{const v=K.cam.position.clone().set(x,y,z).project(K.cam);const sx=(v.x+1)/2*W,sy=(1-v.y)/2*H;let vis=0;if(v.z<1&&Math.abs(v.x)<.95&&Math.abs(v.y)<.92){const h=K.pick(sx,sy);vis=h&&h.it&&h.it.cat===c?1:0}return [+(sx*1.5).toFixed(1),+(sy*1.5).toFixed(1),vis]})}""",CLS[n]); json.dump(AN,open(f'fr/{n}_an{RA}.json','w'))
            if f%12==0: print(n,f,N,round((time.time()-t)/(f-f0+1),2),flush=True)
print('SELESAI',flush=True)
