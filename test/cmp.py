# Bandingkan render dua build (port A vs B) pada beberapa jam timeline + tampilan akhir. pemakaian: cmp.py portA portB tag [t1,t2,..]
import sys
from playwright.sync_api import sync_playwright
A, Bp, tag = sys.argv[1], sys.argv[2], sys.argv[3]; TS = [float(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '5,30,60,85').split(',')]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=(__import__('os').environ.get('CHROME') or (sorted(__import__('glob').glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))+[None])[-1]), args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for port in [A, Bp]:
        c = b.new_context(viewport={'width': 960, 'height': 540}, device_scale_factor=1); pg = c.new_page(); log = []
        pg.on('pageerror', lambda e: log.append('PE ' + str(e)[:400])); pg.on('console', lambda m: log.append(m.text[:200]) if m.type == 'error' else None)
        pg.goto(f'http://127.0.0.1:{port}/index.html?v=3d&shot=1&q=med'); pg.wait_for_function('window.READY', timeout=300000); pg.wait_for_timeout(500)
        pg.evaluate("()=>{KIG.pause(1)}")
        def snap(n):
            pg.evaluate("()=>{for(let i=0;i<6;i++){KIG.step(.05);KIG.frame(.05)}}"); pg.screenshot(path=f'/root/eng/shots/{tag}_{port}_{n}.jpg', type='jpeg', quality=80)
        pg.evaluate("()=>{KIG.rig.setPose([118,62,-84],[26,3,34],38)}"); snap('end')
        for t in TS:
            pg.evaluate("t=>{KIG.setStage(KIG.seq.clockToStage(t))}", t); snap(f'{t:04.1f}')
        print(port, log[:5], flush=True); c.close()
