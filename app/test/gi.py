# ekspor adegan -> gibake -> assets/gi/{h,l}.{json,bin}
import json,sys,threading,http.server,glob,base64,os,subprocess,struct,gzip,time
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='/root/allaun/app/dist',**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); CH=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
BOX={'min':[-64,-2.3,-44],'size':[140,26.1,108]}
JS='''(B)=>{ const A=AP,f=[],fl=[],lo=[B.min[0]-45,B.min[1]-3,B.min[2]-45],hi=[B.min[0]+B.size[0]+45,60,B.min[2]+B.size[2]+45]; let n=0; const V=new A.cam.position.constructor(),W=V.clone(),X=V.clone();
 const tri=(a,b,c,al,fg)=>{ const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],vx=c[0]-a[0],vy=c[1]-a[1],vz=c[2]-a[2]; if(Math.hypot(uy*vz-uz*vy,uz*vx-ux*vz,ux*vy-uy*vx)/2<6e-4) return; for(let k=0;k<3;k++){ if(Math.max(a[k],b[k],c[k])<lo[k]||Math.min(a[k],b[k],c[k])>hi[k]) return; } f.push(...a,...b,...c,al[0]*.9,al[1]*.9,al[2]*.9,0,0,0); fl.push(fg); n++; };
 const SK=new Set(['marka','kabel','lampuT','buku','kotakC','tanah','kain']); const mesh=(m,al,fg)=>{ m.updateWorldMatrix(true,false); const p=m.geometry.attributes.position,ix=m.geometry.index.array,e=m.matrixWorld.elements; const g=(i)=>{ const x=p.getX(i),y=p.getY(i),z=p.getZ(i); return [e[0]*x+e[4]*y+e[8]*z+e[12],e[1]*x+e[5]*y+e[9]*z+e[13],e[2]*x+e[6]*y+e[10]*z+e[14]]; }; for(let i=0;i<ix.length;i+=3) tri(g(ix[i]),g(ix[i+1]),g(ix[i+2]),al,fg); };
 for(const m of A.meshes){ const nm=m.userData.mat.name; if(SK.has(nm)||nm.startsWith('gbr_')) continue; const k=m.userData.mat.userData.k,c=k.uTint?k.uTint.value:m.userData.mat.color; const al=nm==='layar'?[.08,.08,.09]:nm==='tanah'?[.15,.1,.06]:[c.r,c.g,c.b]; mesh(m,al,/kaca|upvc/.test(nm)?1:/^(slab|kerikil|aspal|rumput|lantaiD)$/.test(nm)?4:0); }
 A.G.kota.traverse(m=>{ if(!m.isMesh) return; if(m.name==='rumah') mesh(m,[.42,.38,.33],0); else if(m.name==='tanggul'||m.name==='jembatan') mesh(m,[.2,.19,.16],0); else if(m.name==='air') mesh(m,[.05,.055,.04],4); });
 const y=-.125,q=(x0,z0,x1,z1)=>{ tri([x0,y,z0],[x0,y,z1],[x1,y,z1],[.2,.18,.14],4); tri([x0,y,z0],[x1,y,z1],[x1,y,z0],[.2,.18,.14],4); }; for(let x=lo[0];x<hi[0];x+=6) for(let z=lo[2];z<hi[2];z+=6) if(!A.dunia.zona.some(()=>0)&&!window.DL(x+3,z+3)) q(x,z,x+6,z+6);
 const t=(1+Math.sqrt(5))/2,vv=[[-1,t,0],[1,t,0],[-1,-t,0],[1,-t,0],[0,-1,t],[0,1,t],[0,-1,-t],[0,1,-t],[t,0,-1],[t,0,1],[-t,0,-1],[-t,0,1]].map(v=>v.map(q=>q/1.902)),F=[[0,11,5],[0,5,1],[0,1,7],[0,7,10],[0,10,11],[1,5,9],[5,11,4],[11,10,2],[10,7,6],[7,1,8],[3,9,4],[3,4,2],[3,2,6],[3,6,8],[3,8,9],[4,9,5],[2,4,11],[6,2,10],[8,6,7],[9,8,1]];
 for(const it of A.veg.items){ if(!/^tree/.test(it.type)) continue; const R=3.4*it.s,cy=6.0*it.s; for(const [a,b,c] of F) tri(...[a,b,c].map(i=>[it.x+vv[i][0]*R,cy+vv[i][1]*R*.85,it.z+vv[i][2]*R]),[.09,.12,.045],2); }
 const buf=new ArrayBuffer(n*64),dv=new DataView(buf); for(let i=0;i<n;i++){ for(let k=0;k<15;k++) dv.setFloat32(i*64+k*4,f[i*15+k],true); dv.setUint32(i*64+60,fl[i],true); } window.GB=new Uint8Array(buf); return {n,lamps:window.LR,site:window.LS}; }'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':320,'height':200}); pg.on('pageerror',lambda e:print('ERR',str(e)[:600])); pg.goto(f'http://127.0.0.1:{sv.server_port}/?shot=1&q=high&nogi=1'); pg.wait_for_function('window.READY',timeout=280000)
    pg.evaluate("()=>{ window.DL=(x,z)=>AP.lubang(x,z); window.LR=AP.lampuR; window.LS=AP.lampuT; }"); r=pg.evaluate(JS,BOX); n=r['n']; print('segitiga',n,'lampu',len(r['lamps']),len(r['site'])); D=b''
    for o in range(0,n*64,6000000): D+=base64.b64decode(pg.evaluate("(a)=>{ const u=GB.subarray(a[0],a[1]); let s=''; for(let i=0;i<u.length;i+=32768) s+=String.fromCharCode(...u.subarray(i,i+32768)); return btoa(s); }",[o,min(n*64,o+6000000)]))
    suns=pg.evaluate("()=>[5.6,6.6,8.2,11.4,14.6,16.4,17.4].map(h=>{ const d=AP.arahMatahari(h); return {dir:[d.x,d.y,d.z]}; })"); b.close()
W='/tmp/gi'; os.makedirs(W,exist_ok=True); open(W+'/scene.bin','wb').write(b'KIG1'+struct.pack('<I',n)+D); lamps=r['lamps']+[{'p':[x,4.05,z],'c':[13,10.8,7.4],'spot':[0,-1,0,.42,.2]} for x,z in r['site']]
# pendar layar jam
c=[7.8,14.3,1.2]; lamps+=[{'p':[c[0]+.35,c[1]-1.2,c[2]+4.2],'c':[16,16,17]}]
os.makedirs('/root/allaun/app/assets/gi',exist_ok=True)
for k,dim,rays in (('h',[104,20,80],128),('l',[70,14,54],128)):
    if len(sys.argv)>1 and k not in sys.argv[1]: continue
    json.dump({'min':BOX['min'],'size':BOX['size'],'dim':dim,'rays':rays,'bounces':3,'half':True,'denoise':4,'threads':2,'indoorMul':2,'lampCut':.012,'lampR':26,'suns':suns,'lamps':lamps,'ground':{'y':-.12,'albedo':[.2,.18,.14]}},open(W+'/cfg.json','w')); t=time.time(); o=W+'/'+k; os.makedirs(o,exist_ok=True); q=subprocess.run(['/root/eng/tools/gibake',W+'/scene.bin',W+'/cfg.json',o],capture_output=True,text=True); print(q.stdout[-600:],q.stderr[-400:]); print(k,round(time.time()-t),'s',os.listdir(o)); bn=open(o+'/gi.bin','rb').read(); bn=bn if bn[:2]==b'\x1f\x8b' else gzip.compress(bn,9); open(f'/root/allaun/app/assets/gi/{k}.bin','wb').write(bn); open(f'/root/allaun/app/assets/gi/{k}.json','w').write(open(o+'/gi.json').read()); print(len(bn)//1024,'KB')
