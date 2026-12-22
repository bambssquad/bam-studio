import sys,glob,json
from playwright.sync_api import sync_playwright
port,q=sys.argv[1:3]; N=sys.argv[3].split('|')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':640,'height':360}); pg.set_default_timeout(400000); pg.on('pageerror',lambda e:print('PE',str(e)[:300])); pg.goto(f'http://127.0.0.1:{port}/index.html?v=3d&shot=1&q={q}'); pg.wait_for_function('window.READY||window.__err'); pg.evaluate("()=>{KIG.pause(1);document.querySelector('#ui').style.display='none'}")
    for i,n in enumerate(N):
        nm,_,md=n.partition('@'); r=pg.evaluate("([n,m])=>{const K=KIG,at=m==='tp'?K.rumah.titik3(n):m?JSON.parse(m):K.rumah.titik(n);if(!at)return 'TIDAK ADA TITIK';K.setMode('orbit');K.setMode(m==='tp'?'tp':'fp',at);for(let i=0;i<8;i++)K.step(.06);K.post.snap=2;for(let i=0;i<3;i++){K.step(.05);K.frame(.05)}return at.map(v=>+v.toFixed(1)).join()}",[nm,md]); print(i,n,r); pg.screenshot(path=f'/home/claude/eng/shots/r{i:02d}.jpg',type='jpeg',quality=80)
    b.close()
