import glob,time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for nm,W,H,tc in (('d',1280,760,False),('m',390,780,True)):
        c=b.new_context(viewport={'width':W,'height':H},has_touch=tc,is_mobile=tc); pg=c.new_page(); pg.set_default_timeout(120000); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda q:er.append(q.text[:200]) if q.type=='error' else None)
        pg.goto('http://127.0.0.1:8150/index.html'); time.sleep(6); pg.evaluate("()=>document.querySelector('#foto').scrollIntoView()"); time.sleep(3); pg.screenshot(path=f'/tmp/ld_{nm}0.png'); pg.evaluate("()=>document.querySelector('[data-360=jalan_belakang]').click()"); time.sleep(6); pg.screenshot(path=f'/tmp/ld_{nm}1.png')
        pg.mouse.move(W*.5,H*.4); pg.mouse.down(); pg.mouse.move(W*.2,H*.42,steps=6); pg.mouse.up(); time.sleep(2.5); pg.screenshot(path=f'/tmp/ld_{nm}2.png'); pg.evaluate("()=>document.querySelector('.pnb [data-a=x]').click()"); time.sleep(3); print(nm,pg.evaluate("[getComputedStyle(document.querySelector('#p360')).display,location.hash,document.body.style.overflow]"),er[:4]); c.close()
    b.close()
