import json,glob,threading,http.server
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/tmp/fbx',**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start()
CH=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH); pg=b.new_page(); pg.on('pageerror',lambda e:print('ERR',e)); pg.goto(f'http://127.0.0.1:{sv.server_port}/'); pg.wait_for_function('window.OK')
    import os
    for f in ('Avatars__Adults__Female_Adult_06__Export__Female_Adult_06.fbx','Avatars__Children__Male_Child_01__Export__Male_Child_01.fbx','Animations__all_animations_max_motextr_static__f_walk_neutral_01.max.fbx','Animals__Bird_Goose_White_01__Export__Bird_Goose_White_01.fbx'):
        if os.path.exists('/root/allaun/raw/rbx/'+f): r=pg.evaluate('u=>info(u)','rbx/'+f); print(f); print(json.dumps(r)[:2600])
        else: print('tidak ada',f)
    b.close()
