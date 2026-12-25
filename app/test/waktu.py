# rentang waktu bangun tiap kategori
import json,sys,threading,http.server,glob
from playwright.sync_api import sync_playwright
D='/root/allaun/app/dist'
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=D,**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); CH=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':320,'height':200}); pg.goto(f'http://127.0.0.1:{sv.server_port}/?shot=1&q=low&nogi=1'); pg.wait_for_function('window.READY',timeout=280000)
    r=pg.evaluate('''()=>{const A=window.AP,R={}; const L=[]; A.scene.traverse(m=>{ if(m.isMesh&&m.userData.cat&&m.geometry.attributes.aAnim) L.push(m); }); for(const m of L){ const a=m.geometry.attributes.aAnim,c=m.userData.cat; const q=R[c]||=[9,-9]; for(let i=0;i<a.count;i++){ const t=a.getX(i),k=a.getY(i),kr=Math.floor(k+.001),d=kr===3?0:(k-kr)/.49; q[0]=Math.min(q[0],t); q[1]=Math.max(q[1],t+Math.max(0,d)); } } return R; }''')
    for k,v in sorted(r.items(),key=lambda x:x[1][0]): print(f'{k:12s} {v[0]:.3f} {v[1]:.3f}')
    b.close()
