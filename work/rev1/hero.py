import glob,sys,json
from playwright.sync_api import sync_playwright
W,H,D=1600,900,1.6
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=D); pg.set_default_timeout(900000); pg.on('pageerror',lambda e:print('PE',str(e)[:300]))
    pg.goto('http://127.0.0.1:8150/index.html?v=3d&shot=1&q=high'); pg.wait_for_function('window.READY||window.__err'); pg.evaluate("()=>{KIG.pause(1);KIG.setDpr&&KIG.setDpr(1.6)}")
    for n,cam,t,f in json.loads(sys.argv[1]):
        pg.evaluate("()=>KIG.setHour(15.5)"); pg.evaluate("p=>KIG.rig.setPose(p[0],p[1],p[2])",[cam,t,f]); pg.evaluate("()=>{for(let i=0;i<6;i++){KIG.step(.04);KIG.frame(.04)}}"); pg.screenshot(path=f'/home/claude/gam/ref/{n}.jpg',type='jpeg',quality=93); print(n,flush=True)
    b.close()
