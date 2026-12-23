# pano_uji.py : uji alur foto 360 di web (desktop + hp)
import glob,sys,time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for nm,W,H,tc in (('d',1100,620,False),('m',390,760,True)):
        c=b.new_context(viewport={'width':W,'height':H},has_touch=tc,is_mobile=tc); pg=c.new_page(); pg.set_default_timeout(300000); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda q:er.append(q.text[:200]) if q.type=='error' else None)
        pg.goto('http://127.0.0.1:8150/index.html?v=3d&shot=1&q=low'); pg.wait_for_function('window.READY||window.__err'); pg.evaluate("()=>{KIG.pause(1);document.querySelector('#ui').classList.remove('off');KIG.ui.refresh();for(let i=0;i<3;i++)KIG.step(.05);KIG.frame(.05)}"); time.sleep(.5); pg.screenshot(path=f'/tmp/pn_{nm}0.png')
        T="n=>{for(let i=0;i<n;i++){KIG.pano.tick(.05);} if(!KIG.pano.full)KIG.step(.05); KIG.frame(.05)}"
        pg.evaluate("()=>document.querySelector('.ib[data-k=pano]').click()"); time.sleep(1); pg.screenshot(path=f'/tmp/pn_{nm}1.png'); pg.evaluate("()=>document.querySelector('[data-p=lobi]').click()"); time.sleep(2.5); pg.evaluate(T,8); pg.screenshot(path=f'/tmp/pn_{nm}2.png'); pg.evaluate(T,30); time.sleep(.6); pg.evaluate(T,2); pg.screenshot(path=f'/tmp/pn_{nm}3.png'); print(nm,'on',pg.evaluate("[KIG.pano.on,KIG.pano.full,location.hash]"))
        pg.evaluate("()=>document.querySelector('.pn .hs').click()"); time.sleep(2); pg.evaluate(T,9); pg.screenshot(path=f'/tmp/pn_{nm}4.png'); pg.evaluate(T,30); time.sleep(.6); pg.evaluate(T,2); pg.screenshot(path=f'/tmp/pn_{nm}5.png'); pg.evaluate("()=>document.querySelector('.pnb [data-a=x]').click()"); pg.evaluate(T,30); time.sleep(.5); pg.evaluate("()=>{for(let i=0;i<4;i++)KIG.step(.05);KIG.frame(.05)}"); pg.screenshot(path=f'/tmp/pn_{nm}6.png'); print(pg.evaluate("[KIG.pano.on,KIG.S.mode,KIG.rig.pos.x,KIG.rig.pos.y,KIG.rig.pos.z]"),'err',er[:4]); c.close()
    b.close()
