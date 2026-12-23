import glob,time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1280,'height':760}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:200])); pg.goto('http://127.0.0.1:8161/index.html'); time.sleep(9); pg.screenshot(path='/tmp/nv0.png'); pg.evaluate("document.querySelector('[data-go=\"#foto\"]').click()"); time.sleep(2.5); print(pg.evaluate("document.querySelector('#foto').getBoundingClientRect().top"))
    pg.evaluate("document.querySelector('#bFilm').click()"); time.sleep(4); pg.screenshot(path='/tmp/nv1.png'); print(pg.evaluate("[...document.querySelectorAll('video')].map(v=>[v.currentSrc.slice(-24),v.duration,v.currentTime,v.videoWidth])"),er); b.close()
