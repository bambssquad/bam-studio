# jalan.py port [shots] : uji masuk semua bangunan + naik tangga sampai atap (fp dan tp), sebagai pejalan sungguhan (keys + tabrakan)
import sys,glob,json
from playwright.sync_api import sync_playwright
port=sys.argv[1]; SH='/home/claude/eng/shots/j_'
JS="""()=>{const K=KIG,o={};const R=K.rig,W=K.world;K.pause(1);
 const step=(n)=>{for(let i=0;i<n;i++){W.tick();K.step(.05)}};
 const ikut=(md,at,wp,lari)=>{K.setMode('orbit');K.setMode(md,at);R.keys={};step(2);const log=[];for(const [x,z,nm] of wp){let ok=0,mac=0,px=R.pos.x,pz=R.pos.z;for(let i=0;i<260;i++){const dx=x-R.pos.x,dz=z-R.pos.z;if(Math.hypot(dx,dz)<.35){ok=1;break}R.yaw=Math.atan2(-dx,-dz);R.keys={KeyW:1,ShiftLeft:lari?1:0};step(1);if(i%20==19){if(Math.hypot(R.pos.x-px,R.pos.z-pz)<.15)mac++;px=R.pos.x;pz=R.pos.z;if(mac>3)break}}const r=K.rumah.ruangKini;log.push([nm||'',ok?'ok':'MACET',R.pos.x.toFixed(1),R.pos.y.toFixed(2),R.pos.z.toFixed(1),r?r[1].nama:'-'].join(' '));if(!ok)break}R.keys={};return log};
 const X=108.24,Z=-56.5,L=(u,v,n)=>[X+u,Z+v,n];
 const naik=[L(14.26,29.3,'pintu utama'),L(14.2,28.2,'lobi'),L(10.6,28.55),L(9.1,28.5,'kaki tangga'),L(9.1,22.7,'lantai 2'),L(9.05,21,'koridor 2'),L(8.5,14.9),L(10.6,14.9,'kantor terbuka'),L(8.5,14.9),L(8.5,11.65),L(6.9,11.65,'tangga inti'),L(5.86,11.4),L(5.86,7.75,'bordes'),L(4.5,7.75),L(4.5,11.5,'lantai 3'),L(6.9,11.65),L(8.5,11.65,'koridor 3'),L(8.5,21.2),L(6.6,21.2,'direktur'),L(8.5,21.2),L(8.5,11.65),L(6.9,11.65),L(5.86,11.4),L(5.86,7.75),L(4.5,7.75),L(4.5,11.6,'atap'),L(8.2,11.6,'dak atap')];
 o.naik_fp=ikut('fp',[122.5,-24.6,0],naik,0); o.naik_tp=ikut('tp',[122.5,-24.6,0],naik,1);
 o.lt1=ikut('fp',[122.5,-24.6,0],[L(14.26,28,'lobi'),L(10.6,25.2),L(9.1,24.2),L(9,21.2,'koridor 1'),L(6.8,21.15,'rapat tamu'),L(8.5,21.15),L(8.5,18),L(11,18,'operasional'),L(8.5,18),L(8.5,13.8),L(6.6,13.85,'HRD'),L(8.5,13.85),L(8.6,9.65),L(10.5,9.65,'kendali'),L(8.6,9.65),L(8.6,6.5),L(10.6,6.5,'pantri'),L(8.6,6.5),L(8.5,4.95),L(6.4,4.95,'wastafel'),L(4.6,3.7),L(3.2,3.7,'toilet pria')],0);
 for(const b of K.PJ.konteks.bangunan){ if(/^Kantor/.test(b.nama)) continue; let at,wp; if(/^Pos/.test(b.nama)){at=[b.x0-1.6,b.z0+4.65,-Math.PI/2];wp=[[b.x0+.9,b.z0+4.65,'masuk']]}else{const sd=['s','w','e','n'].find(k=>b.bukaan[k].some(q=>q[0]==='d')),d=b.bukaan[sd].find(q=>q[0]==='d'),m=d[1]+d[2]/2;if(sd==='s'){at=[b.x0+m,b.z1+1.4,0];wp=[[b.x0+m,b.z1-1.0,'masuk']]}else if(sd==='w'){at=[b.x0-1.6,b.z0+m,-Math.PI/2];wp=[[b.x0+.6,b.z0+m,'masuk']]}else if(sd==='n'){at=[b.x0+m,b.z0-1.6,Math.PI];wp=[[b.x0+m,b.z0+1,'masuk']]}else{at=[b.x1+1.6,b.z0+m,Math.PI/2];wp=[[b.x1-1,b.z0+m,'masuk']]}}o[b.nama]=ikut('fp',at,wp,0); }
 // tembok menahan? dorong dari tengah lobi ke 8 arah
 o.tembok=[0,1,2,3,4,5,6,7].map(i=>{K.setMode('orbit');K.setMode('fp',[X+3,Z+17,i*Math.PI/4,.3]);R.keys={KeyW:1,ShiftLeft:1};step(60);const p=R.pos;return [(p.x-X).toFixed(1),p.y.toFixed(1),(p.z-Z).toFixed(1)].join('/')}); R.keys={};
 return o}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1],args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':640,'height':360}); pg.set_default_timeout(400000); log=[]; pg.on('pageerror',lambda e:log.append('PE '+str(e)[:500])); pg.on('console',lambda m: log.append(m.text[:200]) if m.type=='error' or 'interior' in m.text or 'propi' in m.text else None)
    pg.goto(f'http://127.0.0.1:{port}/index.html?v=3d&shot=1&q=low'); pg.wait_for_function('window.READY||window.__err'); r=pg.evaluate(JS)
    for k,v in r.items(): bad=[x for x in v if 'MACET' in x]; print(k,'->','LOLOS' if not bad else 'GAGAL', '|', '; '.join(v if (bad or len(v)<9) else [v[-1]]))
    print(log[:8]); b.close()
