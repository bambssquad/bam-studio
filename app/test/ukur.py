import json,sys,threading,http.server,glob
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/root/allaun/app/dist',**k)
    def log_message(s,*a): pass
q=sys.argv[1] if len(sys.argv)>1 else 'q=high'; sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); CH=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':320,'height':200}); pg.on('pageerror',lambda e:print('ERR',str(e)[:600])); pg.goto(f'http://127.0.0.1:{sv.server_port}/?shot=1&{q}'); pg.wait_for_function('window.READY',timeout=280000)
    r=pg.evaluate('''()=>{ const A=window.AP,o={},add=(k,t,c)=>{ const q=o[k]||=[0,0]; q[0]+=t; q[1]+=c; }; const nm=(m)=>{ let p=m; while(p){ if(p===A.G.neu) return 'bangunan'; if(p===A.veg.root) return 'pohon'; if(p===A.props.root) return 'perabot:'+m.name; if(p===A.warga.root) return 'orang'; if(p===A.G.kota) return 'kota:'+m.name; if(p===A.I.root) return 'sayur'; if(p===A.G.isi) return 'isi'; p=p.parent; } return 'lain'; }; A.scene.traverseVisible(m=>{ if(!m.isMesh) return; const g=m.geometry,t=(g.index?g.index.count:g.attributes.position.count)/3*(m.isInstancedMesh?m.count:1); add(nm(m),t,1); if(nm(m)==='pohon') add('pohon:'+m.material.name,t,1); }); return Object.entries(o).sort((a,b)=>b[1][0]-a[1][0]).slice(0,34).map(([k,v])=>k+' '+Math.round(v[0]/1000)+'k x'+v[1]); }''')
    print('\n'.join(r)); print(pg.evaluate("()=>{const W=AP.warga; return [W.org.length, Object.values(W.av).map(a=>a.n+':'+a.L.length+':'+a.ka?.count).join(' ')]}"))
    b.close()
