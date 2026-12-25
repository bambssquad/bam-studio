# python3 test/foto.py <prefix> <shots.json> [w h] [query]  -> /root/allaun/cek/<prefix>_<n>.jpg
import json,sys,threading,http.server,glob,time,os
from playwright.sync_api import sync_playwright
D=os.environ.get('DIST','/root/allaun/app/dist')
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=D,**k)
    def log_message(s,*a): pass
pre,shots=sys.argv[1],json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else json.loads(sys.argv[2]); W=int(sys.argv[3]) if len(sys.argv)>3 else 1280; HH=int(sys.argv[4]) if len(sys.argv)>4 else 720; q=sys.argv[5] if len(sys.argv)>5 else 'q=high'
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); CH=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]; os.makedirs('/root/allaun/cek',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':W,'height':HH}); n=[0]
    def log(m):
        if m.type in('error','warning') and n[0]<25: n[0]+=1; print('LOG',m.type,m.text[:1500])
    pg.on('console',log); pg.on('pageerror',lambda e:print('ERR',str(e)[:1200])); t=time.time(); pg.goto(f'http://127.0.0.1:{sv.server_port}/?shot=1&{q}')
    try: pg.wait_for_function('window.READY',timeout=280000)
    except Exception as e: print('GAGAL SIAP',str(e)[:200]); pg.screenshot(path=f'/root/allaun/cek/{pre}_gagal.png'); sys.exit(1)
    print('siap',round(time.time()-t,1),'s')
    for s in shots:
        t=time.time(); r=pg.evaluate('''async (s)=>{ const A=window.AP; if(s.js) await eval('(async()=>{'+s.js+'})()'); if(s.gaya) A.setGaya(s.gaya,true); if(s.jam!=null) A.setJam(s.jam); if(s.p){ A.rig.mode!=='orbit'&&A.setMode('orbit'); const c=A.cam; A.S.beku=1; c.position.set(...s.p); c.fov=s.fov||40; c.near=s.near||.15; c.updateProjectionMatrix(); c.lookAt(...s.t); c.updateMatrixWorld(); } A.post.snap=3; A.veg&&A.veg.update(A.cam.position,true); const n=s.n2||10; for(let i=0;i<n;i++){ A.step(i?0.0001:.016); if(s.p){ const c=A.cam; c.position.set(...s.p); c.lookAt(...s.t); } A.frame(i<4?1:.016); await new Promise(r=>setTimeout(r,0)); } return [A.R3.info.render.calls,A.R3.info.render.triangles]; }''',s)
        pg.locator('#gl').screenshot(path=f'/root/allaun/cek/{pre}_{s["n"]}.jpg',type='jpeg',quality=90) if not s.get('ui') else pg.screenshot(path=f'/root/allaun/cek/{pre}_{s["n"]}.jpg',type='jpeg',quality=90); print(s['n'],r,round(time.time()-t,1),'s')
    b.close()
