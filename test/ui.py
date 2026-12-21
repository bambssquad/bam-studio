# Uji panel UI (tanpa shot=1): buka tiap tombol kanan, tur, potongan; catat error. pemakaian: ui.py port tag
import sys, os, glob
from playwright.sync_api import sync_playwright
port, tag = sys.argv[1], sys.argv[2]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=(os.environ.get('CHROME') or (sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome')) + [None])[-1]), args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    c = b.new_context(viewport={'width': 1100, 'height': 640}); pg = c.new_page(); log = []
    pg.on('pageerror', lambda e: log.append('PE ' + str(e)[:300]))
    pg.goto(f'http://127.0.0.1:{port}/index.html?v=3d&q=low'); pg.wait_for_function("window.KIG&&document.getElementById('load').hidden", timeout=300000); pg.wait_for_timeout(1500)
    ks = pg.evaluate("[...document.querySelectorAll('#rr [data-k]')].map(b=>b.dataset.k)"); print('panel', ks)
    for k in ks:
        pg.evaluate(f"document.querySelector('#rr [data-k={k}]').click()"); pg.wait_for_timeout(1800); pg.screenshot(path=f'/root/eng/shots/{tag}_ui_{k}.jpg', type='jpeg', quality=70)
        pg.evaluate("document.querySelector('#card .x')?.click()"); pg.wait_for_timeout(400)
    pg.evaluate("document.querySelector('#bTour').click()"); pg.wait_for_timeout(5000); pg.screenshot(path=f'/root/eng/shots/{tag}_ui_tour.jpg', type='jpeg', quality=70)
    print('pin', pg.evaluate("[...document.querySelectorAll('#pins *')].map(e=>e.textContent).filter(Boolean).slice(0,12)"))
    print(log[:8])
