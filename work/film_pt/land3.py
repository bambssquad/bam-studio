import glob,time,cv2,numpy as np
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for nm,W,H,tc,f in (('d',1280,760,False,.5),('m',390,780,True,.62)):
        c=b.new_context(viewport={'width':W,'height':H},has_touch=tc,is_mobile=tc); pg=c.new_page(); er=[]; bad=[]; pg.on('pageerror',lambda e:er.append(str(e)[:200])); pg.on('response',lambda r:bad.append((r.status,r.url[-50:])) if r.status>=400 else None)
        pg.goto('http://127.0.0.1:8161/index.html'); time.sleep(5); S="[...document.querySelectorAll('*')].filter(e=>e.scrollHeight>e.clientHeight*1.5&&/auto|scroll/.test(getComputedStyle(e).overflowY)).sort((a,b)=>b.scrollHeight-a.scrollHeight)[0]"; h=pg.evaluate(S+".scrollHeight"); I=[]; y=0
        while y<h: pg.evaluate(S+f".scrollTo(0,{y})"); time.sleep(1.1); pg.screenshot(path='/tmp/s.png'); I.append(cv2.resize(cv2.imread('/tmp/s.png'),None,fx=f,fy=f,interpolation=cv2.INTER_AREA)); y+=H
        print(nm,h,len(I),er,bad); k=4 if nm=='d' else 8
        while len(I)%k: I.append(I[-1]*0)
        cv2.imwrite(f'/tmp/l3{nm}.jpg',np.vstack([np.hstack(I[q:q+k]) for q in range(0,len(I),k)]),[1,85]); c.close()
    b.close()
