# Render satu build: tampilan akhir + beberapa jam timeline + log error. pemakaian: look.py port tag [t1,t2..] [pose-json]
import sys, json
from playwright.sync_api import sync_playwright
port, tag = sys.argv[1], sys.argv[2]; TS = [float(x) for x in (sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else '').split(',') if x]; pose = json.loads(sys.argv[4]) if len(sys.argv) > 4 else None
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=(__import__('os').environ.get('CHROME') or (sorted(__import__('glob').glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))+[None])[-1]), args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    c = b.new_context(viewport={'width': 960, 'height': 540}, device_scale_factor=1); pg = c.new_page(); log = []
    pg.on('pageerror', lambda e: log.append('PE ' + str(e)[:600])); pg.on('console', lambda m: log.append(m.type + ' ' + m.text[:300]) if m.type in ('error', 'warning') else None)
    pg.goto(f'http://127.0.0.1:{port}/index.html?v=3d&shot=1&q=med'); pg.wait_for_function('window.READY||window.__err', timeout=300000); pg.wait_for_timeout(300)
    pg.evaluate("()=>KIG.pause(1)")
    if pose: pg.evaluate("p=>KIG.rig.setPose(p[0],p[1],p[2])", pose)
    def snap(n):
        pg.evaluate("()=>{for(let i=0;i<6;i++){KIG.step(.05);KIG.frame(.05)}}"); pg.screenshot(path=f'/root/eng/shots/{tag}_{n}.jpg', type='jpeg', quality=80)
    snap('end')
    for t in TS:
        pg.evaluate("t=>KIG.setStage(KIG.seq.clockToStage(t))", t); snap(f'{t:04.1f}'); print(t, pg.evaluate("t=>KIG.seq.phaseAt(t)[1]", t), flush=True)
    print(log[:10], flush=True)
