# cek_shot.py port tag [shots.js] [nama,nama] : frame awal & akhir tiap shot
import sys,glob,base64,os,time
from playwright.sync_api import sync_playwright
port,tag=sys.argv[1:3]; W='/home/claude/eng/out/pabrik-inscom-mojowiryo/film/'; F=sys.argv[3] if len(sys.argv)>3 else 'shots.js'; ONLY=sys.argv[4].split(',') if len(sys.argv)>4 else None; port_=F=='shots_p.js'; vw,vh=(360,640) if port_ else (960,408)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':vw,'height':vh}); pg.set_default_timeout(400000); pg.on('pageerror',lambda e:print('PE',str(e)[:300],flush=True)); pg.goto(f'http://127.0.0.1:{port}/index.html?shot=1&q='+os.environ.get('Q','med')); pg.wait_for_function('window.READY===1||window.__err',timeout=240000)
    pg.add_script_tag(path=W+F); pg.evaluate('KIG.needE()'); pg.evaluate("()=>{KIG.pause(1);KIG.post.samples=0;KIG.setDpr(1)}")
    for i,(n,d) in enumerate(pg.evaluate("SHOTS.map(s=>[s.n,s.d])")):
        if (ONLY and n not in ONLY) or n.startswith('renov'): continue
        N=round(d*24); t=time.time(); pg.evaluate("i=>FILM.open(i)",i)
        for j,f in enumerate([0,(N-1)//2*2]):
            s=pg.evaluate("([f,N])=>{const K=KIG;K.post.snap=3;FILM.frame(f,N,1/24);K.step(.25);FILM.frame(f,N,1/24);K.R3.shadowMap.autoUpdate=true;K.frame(.1);K.post.snap=2;K.frame(.1);return K.R3.domElement.toDataURL('image/jpeg',.9)}",[f,N]); open(f'/home/claude/eng/shots/{tag}_{i:02d}{n}_{j}.jpg','wb').write(base64.b64decode(s.split(',')[1]))
        print(n,round(time.time()-t,1),flush=True)
    b.close()
