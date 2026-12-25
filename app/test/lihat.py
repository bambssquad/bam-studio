import sys,json,base64,subprocess,os,glob
from playwright.sync_api import sync_playwright
# pemakaian: lihat.py <keluaran prefix> '<json daftar shot>'
CH=os.environ.get('CHROME') or sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
def main(pre,shots,entry='test/clay.js'):
    subprocess.run(['npx','esbuild',entry,'--bundle','--format=esm','--outfile=/tmp/clay/app.js','--log-level=warning'],check=True)
    open('/tmp/clay/index.html','w').write('<!doctype html><body style="margin:0"><script type="module" src="app.js"></script>')
    import http.server,threading,functools
    h=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/tmp/clay'); h.log_message=lambda *a:None
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s,*a,**k): super().__init__(*a,directory='/tmp/clay',**k)
        def log_message(s,*a): pass
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CH,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(); pg.on('console',lambda m:print('LOG',m.text[:300])); pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        pg.goto(f'http://127.0.0.1:{sv.server_port}/'); pg.wait_for_function('window.OK',timeout=120000); print(json.dumps(pg.evaluate('INFO')))
        for s in shots:
            d=pg.evaluate('s=>shot(s)',s); open(f"{pre}{s['n']}.jpg",'wb').write(base64.b64decode(d.split(',')[1]))
        b.close()
if __name__=='__main__':
    os.makedirs('/tmp/clay',exist_ok=True); main(sys.argv[1],json.loads(open(sys.argv[2]).read()) if os.path.exists(sys.argv[2]) else json.loads(sys.argv[2]),*(sys.argv[3:4]))
