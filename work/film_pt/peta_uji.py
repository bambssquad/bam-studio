import glob,time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':1100,'height':620}); pg=c.new_page(); pg.set_default_timeout(300000); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:300]))
    pg.goto('http://127.0.0.1:8150/index.html?v=3d&shot=1&q=low'); pg.wait_for_function('window.READY||window.__err'); pg.evaluate("()=>{KIG.pause(1);document.querySelector('#ui').classList.remove('off');KIG.ui.refresh();for(let i=0;i<3;i++)KIG.step(.05);KIG.frame(.05)}")
    T="n=>{for(let i=0;i<n;i++){KIG.pano.tick(.05);} KIG.frame(.05)}"
    pg.evaluate("()=>document.querySelector('.ib[data-k=pano]').click()"); time.sleep(1); pg.evaluate("()=>document.querySelector('[data-p=jalan_tengah]').click()"); time.sleep(3); pg.evaluate(T,30); time.sleep(.6); pg.evaluate(T,2); pg.screenshot(path='/tmp/pt1.png'); print(er)
    pg.evaluate("()=>document.querySelector('.pnb [data-a=x]').click()"); pg.evaluate(T,30); time.sleep(.5); pg.evaluate("()=>{KIG.ui.unit?KIG.ui.unit('B12'):0;for(let i=0;i<4;i++)KIG.step(.05);KIG.frame(.05)}"); pg.evaluate("()=>{const e=document.querySelector('.ib[data-k=unit]');e&&e.click()}"); time.sleep(.6); pg.screenshot(path='/tmp/pt2.png'); print(er); b.close()
