import json,glob,threading,http.server,os,base64,struct,sys
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/tmp/fbx',**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start()
CH=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]; R='/root/allaun/raw/rbx/'; F=os.listdir(R)
AV=[('Female_Adult_06',3000),('Female_Child_02',2600),('Female_Adult_05',2800),('Female_Adult_08',2800),('Female_Adult_14',2800),('Male_Adult_10',3000),('Male_Adult_17',2800),('Male_Adult_15',2800),('Male_Adult_14',2800),('Male_Adult_06',2800),('Male_Adult_01',2800),('Male_Child_01',2600),('Gardener_Male_01',2800),('Chef_Female_01',2800)]
KL=[(g+'_'+k,g+'_'+a,n,sg) for g in 'fm' for k,a,n,sg in (('jalan','walk_neutral_01',20,0),('santai','walk_stroll_01',24,0),('diam','idle_neutral_01',24,5),('diam2','idle_neutral_03',24,5),('lihat','idle_look_around_01',28,0),('bicara','gestic_talk_neutral_01',40,6),('bicara2','gestic_talk_relaxed_01',40,6),('duduk','sit_table_idle_neutral_01',24,5),('duduk2','sit_table_gestic_thoughtful',32,6),('jongkok','crouch_gestic',28,5),('ponsel','cell_phone_textmessage',20,4.5),('lari','run_neutral',16,0))]
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH); pg=b.new_page(); pg.on('pageerror',lambda e:print('ERR',str(e)[:500])); pg.on('console',lambda m:print('LOG',m.text[:200]) if m.type=='error' else None); pg.goto(f'http://127.0.0.1:{sv.server_port}/'); pg.wait_for_function('window.OK')
    info=[]
    for k,a,n,sg in KL:
        f=[x for x in F if x.startswith('Animations__') and x.endswith('__'+a+'.max.fbx')]
        if not f: print('klip hilang',a); continue
        r=pg.evaluate('a=>klip(...a)',[k,'rbx/'+f[0],n,sg]); info.append(r)
    os.makedirs('/root/allaun/app/assets/orang',exist_ok=True); kl=pg.evaluate('hasilKlip()'); json.dump({'klip':kl,'info':{r['nama']:{'v':round(abs(r['pn'][2])/100/(r['dur']*.95),3) if r['nama'].split('_')[1] in ('jalan','santai','lari') else 0,'dur':r['dur']} for r in info}},open('/root/allaun/app/assets/orang/klip.json','w'),separators=(',',':'))
    for a,t in AV:
        fx=[x for x in F if x.endswith('__'+a+'.fbx')][0]; tx=lambda s:next((  'rbx/'+x for x in F if f'__{a}__Textures__' in x and s in x),None)
        r=pg.evaluate('a=>avatar(...a)',['rbx/'+fx,{'body':tx('body_color'),'head':tx('head_color'),'opacity':tx('opacity_color')},t,('f' if 'Female' in a else 'm')+'_diam']); im=base64.b64decode(r.pop('img').split(',')[1]); D=[base64.b64decode(r.pop(k)) for k in 'pnuiwxy']; h={'M':r['M'],'tri':r['tri'],'lo':r['lo'],'sz':r['sz'],'rk':[{'p':q['p'],'t':[round(v,4) for v in q['t']],'q':[round(v,5) for v in q['q']]} for q in r['rk']],'len':[len(d) for d in D]}; js=json.dumps(h,separators=(',',':')).encode(); js+=b' '*((4-len(js)%4)%4); body=b''.join(d+b'\0'*((4-len(d)%4)%4) for d in D); n=a.lower().replace('_adult','').replace('female','f').replace('male','m'); open(f'/root/allaun/app/assets/orang/{n}.bin','wb').write(struct.pack('<I',len(js))+js+body); open(f'/root/allaun/app/assets/orang/{n}.webp','wb').write(im); print(a,n,r['M'],r['tri'],r['tri2'],'err',round(r['er'],4),'tinggi',round(r['h'],1),len(body)//1024,'KB',len(im)//1024,'KB')
    b.close()
