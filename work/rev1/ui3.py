import sys,glob,json
from playwright.sync_api import sync_playwright
S='/home/claude/eng/shots/w_'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    log=[]
    def hook(pg): pg.set_default_timeout(200000); pg.on('pageerror',lambda e:log.append('PE '+str(e)[:400])); pg.on('response',lambda r: r.status>=400 and log.append(f'{r.status} {r.url}'))
    for w,h,m,n in ((1280,720,False,'ld'),(390,844,True,'lm')):   # halaman depan
        c=b.new_context(viewport={'width':w,'height':h},has_touch=m,is_mobile=m); pg=c.new_page(); hook(pg); pg.goto('http://127.0.0.1:8150/index.html'); pg.wait_for_timeout(1500); pg.screenshot(path=S+n+'i.jpg',type='jpeg'); pg.wait_for_timeout(11000); pg.screenshot(path=S+n+'0.jpg',type='jpeg'); pg.evaluate("document.querySelector('#gal,#gs,.gal')?.scrollIntoView()"); pg.wait_for_timeout(5000); pg.screenshot(path=S+n+'g.jpg',type='jpeg'); print(n,pg.evaluate("[document.title,document.documentElement.scrollHeight,document.documentElement.scrollWidth,innerWidth]"))
        c.close()
    def page(w,h,mob,q='low'):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=mob,is_mobile=mob); pg=c.new_page(); hook(pg); pg.goto(f'http://127.0.0.1:8150/index.html?v=3d&shot=1&q={q}'); pg.wait_for_function('window.READY||window.__err'); pg.evaluate("()=>{KIG.pause(1);KIG.ui.start&&KIG.ui.start()}"); return pg
    def st(pg,n,k=3,dt=.3): pg.evaluate("([k,d])=>{for(let i=0;i<k;i++){KIG.step(d);KIG.frame(.05)}}",[k,dt]); pg.screenshot(path=S+n+'.jpg',type='jpeg',quality=82)
    pg=page(1280,720,False); st(pg,'d0',8)
    ks=pg.evaluate("[...document.querySelectorAll('#rr [data-k]')].map(e=>e.dataset.k)"); print(ks)
    for k in ks:
        try: pg.click(f'#rr [data-k={k}]',timeout=8000); st(pg,'d_'+k,2)
        except Exception as e: print('gagal',k,str(e)[:150])
        x=pg.query_selector('#sheet.on .x');
        if x: print('pdf',pg.evaluate("[...document.querySelectorAll('#sheet a.pdf')].map(a=>[a.textContent,a.href,a.getBoundingClientRect().right])")); pg.click('#sheet .tb [data-i="7"]'); pg.wait_for_timeout(2500); pg.screenshot(path=S+'d_sheet7.jpg',type='jpeg'); x.click(); pg.wait_for_timeout(300)
    print(json.dumps(pg.evaluate("""()=>{const K=KIG,o={};const jalan=(p,n)=>{K.setMode('orbit');K.setMode('fp',p);K.rig.keys={KeyW:1};const q=[];for(let i=0;i<n;i++){K.step(.1);if(i%15==14)q.push(K.rig.pos.toArray().map(v=>+v.toFixed(1)))}K.rig.keys={};return q};
      o.A1=jalan([92.7,8,Math.PI],90);o.B7=jalan([-55.26,10,0],90);o.bata=jalan([98.5,8,Math.PI],60);K.setMode('orbit');return o}""")))
    for i in range(0,8): pass
    pg.evaluate("()=>{document.querySelector('#sheet').classList.remove('on');KIG.ui.close&&KIG.ui.close();KIG.ui.startTour()}"); 
    for i in range(16): pg.evaluate("()=>{for(let i=0;i<5;i++)KIG.step(.8);KIG.frame(.05)}"); i%2==0 and pg.screenshot(path=S+f'tur{i//2}.jpg',type='jpeg',quality=70)
    pg.context.close()
    pg=page(390,844,True); st(pg,'m0',8)
    for k in ks:
        try: pg.tap(f'#rr [data-k={k}]',timeout=8000); st(pg,'m_'+k,2)
        except Exception as e: print('m gagal',k,str(e)[:120])
        x=pg.query_selector('#sheet.on .x'); x and x.tap()
    print(log); b.close()
