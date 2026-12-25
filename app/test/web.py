# python3 test/web.py <prefix> <w> <h> <dpr> <touch 0/1> <langkah.json> [hash]   uji halaman seperti pengguna
import json,sys,threading,http.server,glob,time,os
from playwright.sync_api import sync_playwright
D='/root/allaun/app/dist'
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=D,**k)
    def log_message(s,*a): pass
pre,W,HH,dpr,tc,steps=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),json.load(open(sys.argv[6])); hs=sys.argv[7] if len(sys.argv)>7 else ''
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); CH=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']); cx=b.new_context(viewport={'width':W,'height':HH},device_scale_factor=dpr,has_touch=bool(tc),is_mobile=bool(tc)); pg=cx.new_page(); n=[0]
    pg.on('console',lambda m:(n.__setitem__(0,n[0]+1),print('LOG',m.type,m.text[:300],m.location.get('url','')[-60:]))[1] if m.type=='error' and n[0]<20 else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:900])); pg.goto(f'http://127.0.0.1:{sv.server_port}/{hs}')
    for s in steps:
        t=time.time()
        if 'tunggu' in s: pg.wait_for_timeout(s['tunggu'])
        if 'sampai' in s: pg.wait_for_function(s['sampai'],timeout=s.get('batas',400000))
        if 'js' in s: r=pg.evaluate('async()=>{'+s['js']+'}'); print('js',json.dumps(r)[:900]) if r is not None else None
        if 'klik' in s: pg.locator(s['klik']).first.click(timeout=60000)
        if 'n' in s: pg.screenshot(path=f'/root/allaun/cek/{pre}_{s["n"]}.jpg',type='jpeg',quality=86,timeout=180000); print(s['n'],round(time.time()-t,1),'s')
    b.close()
