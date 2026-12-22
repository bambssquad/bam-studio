import sys,glob,json,time
from playwright.sync_api import sync_playwright
port=sys.argv[1]; tag=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    log=[]
    def page(w,h,mob):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=mob,is_mobile=mob); pg=c.new_page(); pg.set_default_timeout(300000); pg.on('pageerror',lambda e:log.append('PE '+str(e)[:400]))
        pg.goto(f'http://127.0.0.1:{port}/index.html?v=3d&shot=1&q=low'); pg.wait_for_function('window.READY||window.__err'); pg.evaluate("()=>{KIG.pause(1);KIG.ui.start&&KIG.ui.start()}"); return pg
    def st(pg,n,k=3): pg.evaluate("k=>{for(let i=0;i<k;i++){KIG.step(.3);KIG.frame(.05)}}",k); pg.screenshot(path=f'/home/claude/eng/shots/{tag}_{n}.jpg',type='jpeg',quality=82)
    pg=page(1280,720,False); st(pg,'d0'); pg.click('#rr [data-k=unit]'); st(pg,'d1'); pg.click('.um [data-u=B7]'); st(pg,'d2',9); pg.click('#ut'); st(pg,'d3',9); pg.click('#u1'); st(pg,'d4',4); print('mode',pg.evaluate("[KIG.S.mode,KIG.rig.pos.toArray(),KIG.S.vis.atap]"))
    # jalan maju 12 m di dalam, lalu keluar pintu A3
    r=pg.evaluate("()=>{const K=KIG,o=[];K.setMode('fp',[46.7,8,Math.PI]);K.rig.keys={KeyW:1};for(let i=0;i<60;i++){K.step(.1)}o.push(K.rig.pos.toArray().map(v=>+v.toFixed(1)));K.setMode('fp',[95,12,Math.PI]);K.rig.keys={KeyW:1};for(let i=0;i<60;i++)K.step(.1);o.push(K.rig.pos.toArray().map(v=>+v.toFixed(1)));K.setMode('fp',[-20,8,Math.PI/2]);K.rig.keys={KeyW:1};for(let i=0;i<40;i++)K.step(.1);o.push(K.rig.pos.toArray().map(v=>+v.toFixed(1)));K.rig.keys={};return o}"); print('jalan',r)
    pg.evaluate("KIG.setMode('orbit')"); pg.click('#rr [data-k=build]'); st(pg,'d5',2); pg.click('#cbx'); pg.click('#rr [data-k=spec]'); st(pg,'d6',2); pg.context.close()
    pg=page(390,844,True); st(pg,'m0'); pg.tap('#rr [data-k=unit]'); st(pg,'m1'); pg.tap('.um [data-u=A8]'); st(pg,'m2',9); print(log); b.close()
