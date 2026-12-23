# intip.py poses.json out.jpg [w h kolom] : lembar kontak cepat dari web untuk memilih kamera
import sys,json,glob,base64,cv2,numpy as np,time
from playwright.sync_api import sync_playwright
P=json.load(open(sys.argv[1])); W,H,C=(int(x) for x in (sys.argv[3:6]+['640','360','4'][len(sys.argv[3:6]):])); t0=time.time()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':W,'height':H}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:200]))
    pg.goto('http://127.0.0.1:8150/index.html?v=3d&shot=1&q=med'); pg.wait_for_function('window.READY||window.__err',timeout=300000); pg.evaluate('()=>KIG.pause(1)'); pg.add_style_tag(content='body>*:not(canvas):not(#c){visibility:hidden!important}canvas{visibility:visible!important}'); print('siap %.0fs'%(time.time()-t0)); R=[]
    for q in P:
        n,c,t,f=q[:4]; pg.evaluate("p=>KIG.rig.setPose(p[0],p[1],p[2])",[c,t,f]); len(q)>4 and pg.evaluate(q[4]); pg.evaluate("()=>{for(let i=0;i<3;i++)KIG.step(.05);KIG.frame(.05)}"); im=cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=85),np.uint8),1); cv2.putText(im,n,(10,28),0,.8,(0,0,0),4); cv2.putText(im,n,(10,28),0,.8,(255,255,255),2); R.append(im)
    b.close(); print('error',er[:3],'%.0fs'%(time.time()-t0))
while len(R)%C: R.append(R[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(R[i:i+C]) for i in range(0,len(R),C)]),[1,85])
