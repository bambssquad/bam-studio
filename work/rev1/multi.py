# multi.py port tag poses.json [q] : banyak pose dalam satu muatan halaman
import sys, json, glob, time
from playwright.sync_api import sync_playwright
port, tag, pf = sys.argv[1:4]; q = sys.argv[4] if len(sys.argv)>4 else 'med'
import os; SD=os.environ.get('SHOT_DIR','/home/claude/eng/shots'); P = json.load(open(pf))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1], args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c = b.new_context(viewport={'width':1280,'height':720}); pg = c.new_page(); pg.set_default_timeout(300000); log=[]
    pg.on('pageerror', lambda e: log.append('PE '+str(e)[:600])); pg.on('console', lambda m: log.append(m.type+' '+m.text[:300]) if m.type in('error','warning') else None)
    t=time.time(); pg.goto(f'http://127.0.0.1:{port}/index.html?v=3d&shot=1&q={q}'); pg.wait_for_function('window.READY||window.__err', timeout=400000); print('ready',round(time.time()-t,1)); pg.wait_for_timeout(300)
    pg.evaluate("()=>KIG.pause(1)")
    for n,cam,tgt,fov,*ex in P:
        pg.evaluate("p=>KIG.rig.setPose(p[0],p[1],p[2])", [cam,tgt,fov])
        if ex: pg.evaluate(ex[0])
        t=time.time(); pg.evaluate("()=>{for(let i=0;i<4;i++){KIG.step(.05);KIG.frame(.05)}}")
        pg.screenshot(path=f'{SD}/{tag}_{n}.jpg', type='jpeg', quality=82); print(n, round(time.time()-t,1), pg.evaluate("()=>{const r=KIG.renderer||KIG.R;return r&&r.info?JSON.stringify({c:r.info.render.calls,t:r.info.render.triangles}):''}"), flush=True)
    print(log[:10]); b.close()
