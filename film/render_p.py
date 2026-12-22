# render film per frame, bisa dilanjutkan: python3 render.py <a> <b> (bagian shot), lewati frame yang sudah ada
import sys,os,base64,time
from playwright.sync_api import sync_playwright
ORD=sys.argv[1].split(',') if len(sys.argv)>1 else None; FPS=24
os.makedirs('fr',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=(__import__('os').environ.get('CHROME') or (sorted(__import__('glob').glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))+[None])[-1]),args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':540,'height':960}); pg.on('pageerror',lambda e:print('PE',str(e)[:300],flush=True)); pg.goto(f"http://127.0.0.1:{os.environ.get('PORT','8130')}/index.html?shot=1&q=high"); pg.wait_for_function('window.READY===1',timeout=600000)
    pg.add_script_tag(path=os.path.abspath('shots_p.js')); pg.evaluate("()=>{const K=KIG;K.post.f.uGd&&(K.post.f.uGd.value=0);K.post.samples=0;K.post.w=0;K.setDpr(1.34);const s=K.sky.sun.shadow;s.mapSize.set(2048,2048);s.map&&s.map.dispose();s.map=null;const c=document.createElement('canvas');c.width=720;c.height=1280;window.CX=c.getContext('2d');CX.imageSmoothingQuality='high'}")
    SH=pg.evaluate("SHOTS.map(s=>[s.n,s.d])")
    for i,(n,d) in enumerate(SH):
        if ORD and n not in ORD: continue
        N=round(d*FPS); todo=[f for f in range(N) if not os.path.exists(f'fr/{n}_{f:04d}.jpg')]
        if not todo: continue
        pg.evaluate("i=>FILM.open(i)",i); t=time.time(); f0=todo[0]
        # lanjut dari tengah: jalankan waktu tanpa render
        pg.evaluate("([a,N])=>{const K=KIG;for(let f=0;f<a;f++)FILM.frame(f,N,1/24);for(let i=0;i<3;i++){K.R3.shadowMap.autoUpdate=true;K.frame(1/24)}}",[f0,N])
        for f in range(f0,N):
            s=pg.evaluate("([f,N])=>{const K=KIG;FILM.frame(f,N,1/24);K.R3.shadowMap.autoUpdate=f%3===0;K.frame(1/24);CX.drawImage(K.R3.domElement,0,0,720,1280);return CX.canvas.toDataURL('image/jpeg',.93)}",[f,N])
            raw=base64.b64decode(s.split(',')[1])
            if len(raw)<30000: print('HITAM',n,f,flush=True); os._exit(3)
            tmp=f'fr/.{n}_{f:04d}'; open(tmp,'wb').write(raw); os.replace(tmp,f'fr/{n}_{f:04d}.jpg')
            if f%12==0: print(n,f,N,round((time.time()-t)/(f-f0+1),2),flush=True)
print('SELESAI',flush=True)
