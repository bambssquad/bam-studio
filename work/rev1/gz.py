import glob
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1280,'height':720}); L=[]; pg.on('pageerror',lambda e:L.append(str(e)[:200])); pg.on('response',lambda r: r.status>=400 and L.append(r.url)); pg.goto('http://127.0.0.1:8150/index.html'); pg.wait_for_timeout(16000)
    pg.evaluate("document.querySelector('#gal').scrollIntoView()"); pg.wait_for_timeout(9000)
    print(pg.evaluate("window.GAL_ITEMS.map(i=>[i[0],i[3]])"))
    pg.click('#gtab button >> nth=1'); pg.wait_for_timeout(3500); pg.click('#bNext'); pg.wait_for_timeout(3500); print(pg.evaluate("[GAL.cur,GAL.side,document.querySelector('#gal').innerText.slice(-120)]")); pg.screenshot(path='/home/claude/eng/shots/gz0.jpg',type='jpeg')
    pg.click('#bZoom'); pg.wait_for_timeout(4000); print(pg.evaluate("[document.querySelector('#zoom p').textContent,document.querySelector('#zoom img').src]")); pg.screenshot(path='/home/claude/eng/shots/gz1.jpg',type='jpeg')
    pg.keyboard.press('Escape'); pg.evaluate("document.querySelector('#hero').scrollIntoView()"); pg.click('#bFilm'); pg.wait_for_timeout(9000); print(pg.evaluate("(()=>{const v=document.querySelector('#filmv video');return [v.currentTime,v.duration,v.videoWidth]})()")); pg.screenshot(path='/home/claude/eng/shots/gz2.jpg',type='jpeg'); print(L); b.close()
