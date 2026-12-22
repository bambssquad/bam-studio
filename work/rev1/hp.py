# hp.py port : alur nyata di HP (tanpa shot): muat, lewati landing, buka panel Masuk bangunan, masuk ruang, jalan pakai tuas
import sys,glob,time
from playwright.sync_api import sync_playwright
port=sys.argv[1]; S='/home/claude/eng/shots/hp_'; log=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,device_scale_factor=1); pg=c.new_page(); pg.set_default_timeout(300000); pg.on('pageerror',lambda e:log.append('PE '+str(e)[:400])); pg.on('response',lambda r:r.status>=400 and log.append(f'{r.status} {r.url}')); pg.on('console',lambda m: 'interior' in m.text and log.append(m.text[:200]))
    t=time.time(); pg.goto(f'http://127.0.0.1:{port}/index.html?v=3d&q=low'); pg.wait_for_function('window.KIG'); print('KIG',round(time.time()-t)); pg.wait_for_timeout(1500)
    pg.evaluate("()=>{const q=document.querySelector('#ld button,.ld button,[data-go],#go');q&&q.click()}"); 
    pg.wait_for_function('window.KIG.full',timeout=300000); print('penuh',round(time.time()-t)); pg.evaluate("()=>{KIG.pause(1)}"); st=lambda k=3,d=.2: pg.evaluate("([k,d])=>{for(let i=0;i<k;i++){KIG.step(d);KIG.frame(.05)}}",[k,d])
    print('interior dimuat sebelum diminta?',pg.evaluate("()=>!!(KIG.rumah)")); st(); pg.evaluate("()=>document.querySelector('#ui').classList.remove('off')"); pg.evaluate("()=>document.querySelector('#rr [data-k=masuk]').click()"); pg.wait_for_timeout(500); pg.screenshot(path=S+'panel.jpg',type='jpeg',quality=80)
    pg.evaluate("()=>document.querySelector('[data-r=\"Kantor terbuka\"]').click()"); t=time.time(); pg.wait_for_function("()=>KIG.S.mode==='fp'",timeout=300000); print('masuk setelah',round(time.time()-t,1),'dtk'); st(6,.1); pg.screenshot(path=S+'fp.jpg',type='jpeg',quality=80)
    pg.evaluate("()=>{KIG.rig.joy.y=-1;for(let i=0;i<30;i++)KIG.step(.05);KIG.rig.joy.y=0}"); st(2); print('pos',pg.evaluate("()=>KIG.rig.pos.toArray().map(v=>+v.toFixed(2))"), pg.evaluate("()=>document.querySelector('#sub').textContent"))
    pg.evaluate("()=>document.querySelector('#rr [data-k=masuk]').click()"); pg.wait_for_timeout(300); pg.evaluate("()=>document.querySelector('[data-m=tp]').click()"); pg.evaluate("()=>document.querySelector('[data-r=\"Lobi & resepsionis\"]').click()"); pg.wait_for_timeout(600); st(8,.1); print(pg.evaluate("()=>[KIG.S.mode,document.querySelector('#sub').textContent]")); pg.screenshot(path=S+'tp.jpg',type='jpeg',quality=80)
    i=pg.evaluate("()=>{const q=KIG.R3.info;return [q.render.calls,q.render.triangles,q.memory.geometries,q.memory.textures]}"); print('draw',i); print(log); b.close()
