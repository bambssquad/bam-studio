"""ARS-01 Situasi: siteplan 1:500, intensitas, legenda, potongan tapak 1:200. Geometri R4b terkunci (tapak_cache.py -> out/tapak.pkl)."""
import os, sys, math, pickle, subprocess, textwrap, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); PK=HERE+'/out/tapak.pkl'
if not os.path.exists(PK): subprocess.run([sys.executable,HERE+'/tapak_cache.py'],check=True)
from gamtek_aks import *
import gamtek_aks as K
from shapely.geometry import Point, MultiLineString
from shapely import affinity
from shapely.ops import unary_union
Z=pickle.load(open(PK,'rb')); P=Z['P']; U=[x for x in Z['units'] if not x.get('arsir')]; J=[x for x in Z['units'] if x.get('arsir')]; SITE=Z['SITE']; LOC=Z['LOC']
north=lambda u: float(np.interp(u,*zip(*Z['north'])))
OX,OY,SC=805.0,199.0,2.0; f=lambda u,v:(OX-SC*u,OY+SC*v)
def pp(g): return affinity.affine_transform(g,[-SC,0,0,SC,OX,OY])          # lokal (u,v) m -> mm kertas
def polys(g,a=.02): return [q for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and q.area>a]
def isi(g,fc,ec=INK,w=.13,z=6,layer='0',ls='-'):
    for q in polys(g): geo(pp(q),fc,ec,w,z,layer,ls)
def arsir(g,ang,sp,w,c,z,layer,off=0):
    """garis arsir sejajar terpotong poligon (mm kertas) sebagai garis vektor."""
    q=pp(g); 
    if q.is_empty: return
    x0,y0,x1,y1=q.bounds; cx,cy=(x0+x1)/2,(y0+y1)/2; R=math.hypot(x1-x0,y1-y0)/2+sp; a=math.radians(ang); d=(math.cos(a),math.sin(a)); n=(-d[1],d[0]); k0=math.floor(-R/sp)
    base=(cx*n[0]+cy*n[1])%sp
    L=MultiLineString([[(cx+n[0]*(k*sp-base+off)-d[0]*R,cy+n[1]*(k*sp-base+off)-d[1]*R),(cx+n[0]*(k*sp-base+off)+d[0]*R,cy+n[1]*(k*sp-base+off)+d[1]*R)] for k in range(k0,-k0+2)]).intersection(q)
    S=[list(l.coords) for l in getattr(L,'geoms',[L]) if l.geom_type=='LineString' and l.length>.2]
    lc=LineCollection(S,colors=c,linewidths=w*MM,zorder=z); D.ax.add_collection(lc); lc.set_gid(layer)
def bata(g,b,h,w,c,z,layer): # pola paving bata
    q=pp(g); x0,y0,x1,y1=q.bounds; S=[]
    for j,y in enumerate(np.arange(math.floor(y0/h)*h,y1+h,h)):
        S.append([(x0,y),(x1,y)]); S+=[[(x,y),(x,y+h)] for x in np.arange(math.floor(x0/b)*b+(j%2)*b/2,x1,b)]
    L=MultiLineString(S).intersection(q); S=[list(l.coords) for l in getattr(L,'geoms',[L]) if l.geom_type=='LineString' and l.length>.15]
    lc=LineCollection(S,colors=c,linewidths=w*MM,zorder=z); D.ax.add_collection(lc); lc.set_gid(layer)
R_=lambda a,b,c,d: SBOX(min(a,b),min(c,d),max(a,b),max(c,d))
def dimk(p,q,t,fs=T25,side=1,tick=.9,bg=None,off=2.0,layer='DIMENSI',c=INK,ext=None):
    """dimensi pada koordinat kertas; ext = titik asal garis bantu (p0,q0)."""
    u=np.array(q)-np.array(p); L=np.hypot(*u); u=u/L; n=np.array([-u[1],u[0]])*side; ln([p,q],.13,c,layer=layer)
    if ext:
        for a,b in zip(ext,(p,q)):
            d=np.array(b)-np.array(a); l=np.hypot(*d)
            if l>1.5: d=d/l; ln([tuple(np.array(a)+d*1.0),tuple(np.array(b)+d*1.0)],.09,c,layer=layer)
    for w in (p,q): ln([(w[0]-tick*(u[0]+n[0])*.7,w[1]-tick*(u[1]+n[1])*.7),(w[0]+tick*(u[0]+n[0])*.7,w[1]+tick*(u[1]+n[1])*.7)],.35,c,layer=layer)
    g=math.degrees(math.atan2(u[1],u[0])); g=g-180 if g>90.1 else g+180 if g<-89.9 else g
    if t: T((p[0]+q[0])/2+n[0]*off,(p[1]+q[1])/2+n[1]*off,t,fs,'center',rotation=g,rotation_mode='anchor',layer=layer,bg=bg,c=c,z=31)
fd=lambda v,d=2: f'{v:.{d}f}'.replace('.',',')
def nomor(p,n,r=2.75,c=INK): 
    with CADL.layer('SIMBOL'): D.ax.add_patch(Circle(p,r,fc='white',ec=c,lw=.25*MM,zorder=32))
    T(*p,str(n),F(2.4),'center',w='bold',z=33,c=c)
def rujuk(p,q=None,t='DET',l='ARS-07',r=7.0):
    """bulatan rujukan detail (nomor / lembar)."""
    if q: ln([q,p],.18,ORG,z=33,layer='SIMBOL')
    with CADL.layer('SIMBOL'): D.ax.add_patch(Circle(p,r,fc='white',ec=ORG,lw=.35*MM,zorder=34)); ln([(p[0]-r,p[1]),(p[0]+r,p[1])],.18,ORG,z=35,layer='SIMBOL')
    T(p[0],p[1]+2.7,t,F(2.4),'center',w='bold',z=36,c='#b4540a'); T(p[0],p[1]-2.8,l,F(2.2),'center',z=36,c='#b4540a')
def pohon(x,y,r,seed=0):
    rng=np.random.default_rng(seed); a=np.linspace(0,2*math.pi,29); rr=r*(1+.10*np.sin(a*6+seed)+.05*np.sin(a*11+2*seed)); C=[(x+q*math.cos(t),y+q*math.sin(t)) for q,t in zip(rr,a)]
    geo(SP([(p+r*.35,q-r*.3) for p,q in C]),'#c9cdbd','none',0,11.8,'A-BAYANGAN')
    geo(SP(C),'#cfe0b8','#5f7a45',.13,12,'A-POHON'); 
    for t in np.linspace(0,2*math.pi,6)[:-1]+rng.uniform(0,1): ln([(x,y),(x+.6*r*math.cos(t),y+.6*r*math.sin(t))],.09,'#7f9a63',12.1,layer='A-POHON')
def kend(u,v,L,W,ang,jenis='mobil',z=13,col='#ffffff'):
    """kendaraan tampak atas; ang derajat arah hadap di kertas (0 = kanan/timur)."""
    c=f(u,v); l,w=L*SC,W*SC; a=math.radians(ang); tr=lambda P:[(c[0]+x*math.cos(a)-y*math.sin(a),c[1]+x*math.sin(a)+y*math.cos(a)) for x,y in P]
    bx=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    if jenis=='mobil':
        geo(SP(tr(bx(-l/2,l/2,-w/2,w/2))).buffer(-.35).buffer(.35),col,'#555',.13,z,'A-KENDARAAN'); geo(SP(tr(bx(-l*.22,l*.2,-w*.4,w*.4))),'#c9d3da','#777',.07,z+.1,'A-KENDARAAN')
    else:
        geo(SP([(x+.9,y-.7) for x,y in tr(bx(-l/2,l/2,-w/2,w/2))]),'#cfcdc6','none',0,z-.2,'A-BAYANGAN')
        k=12.2*SC; geo(SP(tr(bx(-l/2,-l/2+k,-w/2,w/2))),col,'#333',.18,z,'A-KENDARAAN'); geo(SP(tr(bx(l/2-2.6*SC,l/2,-w/2,w/2))).buffer(-.3).buffer(.3),'#ffffff','#333',.18,z,'A-KENDARAAN')
        ln(tr([(-l/2+k,0),(l/2-2.6*SC,0)]),.35,'#555',z-.1,layer='A-KENDARAAN'); geo(SP(tr(bx(l/2-1.0*SC,l/2-.5*SC,-w*.42,w*.42))),'#c9d3da','#777',.07,z+.1,'A-KENDARAAN')
        for q in np.arange(1.2,12,1.2): ln(tr([(-l/2+q*SC,-w/2),(-l/2+q*SC,w/2)]),.05,'#777',z+.1,layer='A-KENDARAAN')
def panah(p,q,w=.25,c=INK,ls='-',h=2.0,z=22,layer='SIM-ALUR'):
    a=math.atan2(q[1]-p[1],q[0]-p[0]); ln([p,(q[0]-h*.8*math.cos(a),q[1]-h*.8*math.sin(a))],w,c,z,ls,layer)
    with CADL.layer(layer): D.ax.add_patch(MPoly([q,(q[0]-h*math.cos(a-.33),q[1]-h*math.sin(a-.33)),(q[0]-h*math.cos(a+.33),q[1]-h*math.sin(a+.33))],fc=c,ec='none',zorder=z+.1))
WN=dict(trk='#f3f0e9',kry='#eceae5',ped='#f8f4ea',mot='#e9e9ec',gb='#e3ebd4',rmp='#dbe8c8',air='#cfe2f1',jln='#e6e6e4')
mix=lambda a,b,t: '#%02x%02x%02x'%tuple(int(round((1-t)*int(a[i:i+2],16)+t*int(b[i:i+2],16))) for i in (1,3,5))
ZK={u['k']:u for u in KX['unit']}
# =====================================================================
def tapak():
    VB,VT=-11.0,150.5
    # ---- luar persil: jalan raya, bahu, saluran/kali, jembatan
    isi(R_(Z['XJ'],Z['XS'],VB,VT),WN['jln'],INK,.18,5,'A-JALAN'); ln([f(Z['CLX'],VB+1),f(Z['CLX'],VT-1)],.18,'#888',5.2,(0,(14,4,3,4)),'A-JALAN')
    isi(R_(Z['XS'],-2.7,VB,VT),'#efece3','#888',.09,5.1,'A-JALAN'); sal=R_(-2.7,0,VB,VT); isi(sal,WN['air'],'#6f93b3',.13,5.1,'A-SALURAN'); arsir(sal,90,1.35,.07,'#8fb2cf',5.15,'A-SALURAN')
    # ---- dasar tapak
    isi(SITE,'#ffffff',INK,0,5.5,'A-TAPAK'); isi(Z['green'].buffer(0),WN['rmp'],'#8fa676',.09,6,'A-HIJAU'); isi(Z['GSB_GREEN'].difference(Z['built']),WN['rmp'],'#8fa676',.09,6,'A-HIJAU')
    trk=Z['RIGID'].difference(Z['built']); isi(trk,WN['trk'],'#b9b4a6',.09,6.1,'A-PAVING-TRUK'); 
    for q in polys(trk,1): bata(q,6.0,3.0,.05,'#d9d4c6',6.15,'A-PAVING-TRUK')
    kry=Z['ASPAL'].difference(Z['built']); isi(kry,WN['kry'],'#a5a29a',.13,6.2,'A-PAVING-KARYAWAN')
    for q in polys(kry,1): bata(q,3.2,1.6,.05,'#d3d0c8',6.25,'A-PAVING-KARYAWAN')
    isi(Z['WALK'].difference(Z['built']),WN['ped'],'#a5a29a',.09,6.3,'A-PEDESTRIAN'); isi(Z['PED'],WN['ped'],'#b3ac9b',.09,6.3,'A-PEDESTRIAN'); arsir(Z['PED'],45,1.3,.05,'#cdc5b1',6.35,'A-PEDESTRIAN')
    isi(Z['SAL_K'],WN['air'],'#6f93b3',.09,6.4,'A-SALURAN'); isi(Z['PAVM'],WN['gb'],'#7f8f6b',.13,6.4,'A-PARKIR'); isi(Z['PAVMO'],WN['mot'],'#888',.13,6.4,'A-PARKIR')
    for g in Z['MS_KERB']: isi(g,WN['rmp'],'#5f7a45',.13,6.6,'A-HIJAU')
    # ---- jejak manuver truk & damkar (tipis)
    for k,c,ls in (('A masuk','#b08a5a',(0,(6,2.5))),('A keluar','#b08a5a',(0,(2,2))),('damkar','#b86a62',(0,(4,2,1,2)))):
        for q in polys(Z['SWEPT'][k].buffer(.5).buffer(-.5).simplify(.14),1): geo(pp(q),'none',c,.13,7.2,'SIM-DAMKAR' if k=='damkar' else 'SIM-TRUK',ls)
    # ---- saluran jalan akses
    isi(Z['SALJ'],WN['air'],'#6f93b3',.13,7.5,'A-SALURAN'); arsir(Z['SALJ'],90,1.6,.09,'#6f93b3',7.55,'A-SALURAN')
    # ---- jeda api
    for x in J:
        k=(x['blok'],x['no']); g=R_(x['u0'],x['u1'],x['v0'],x['v1']); isi(g,WN['rmp'],'#8fa676',.09,7,'A-HIJAU')
        for q in Z['fire'][k]:
            q=q.intersection(g); isi(q,WN['gb'],'#6f8355',.18,7.1,'A-DAMKAR',(0,(6,2.5))); arsir(q,0,2.4,.05,'#b5c49f',7.15,'A-DAMKAR'); arsir(q,90,2.4,.05,'#b5c49f',7.15,'A-DAMKAR')
        for q in Z['sal'][k][0]: isi(q,WN['air'],'#6f93b3',.13,7.6,'A-SALURAN')
        inf=Z['sal'][k][1]
        if inf: isi(inf['pad'],'#ffffff',BLU,.25,7.8,'A-SUMUR')
    # ---- bangunan penunjang
    kecil=[Z[k] for k in ('pos','gardu','musholla','toilet','tumum','wcn','mess','util_gwt','util_ipal','genset','tpsb3')]
    for q,h in [(q,1.3) for q in kecil]+[(Z['kantor'],3.2)]+[(R_(x['u0'],x['u1'],x['v0'],x['v1']),2.6) for x in U]:
        geo(affinity.translate(pp(q),h*.95,-h*.8),(.42,.40,.36,.30),'none',0,8.4,'A-BAYANGAN')
    for q in kecil: isi(q,'#ffffff',INK,.35,9,'A-BANGUNAN'); arsir(q.buffer(-.35),45,1.5,.05,'#c4c2bc',9.05,'A-BANGUNAN')
    # kantor: denah atap datar + parapet + penutup tangga (lihat web 3D: 3 lantai)
    q=Z['kantor']; isi(q,'#ffffff',INK,.5,9,'A-BANGUNAN'); isi(q.buffer(-.4,join_style='mitre'),'#f4f4f2','#777',.13,9.05,'A-BANGUNAN'); b=q.bounds; c=q.buffer(-.4,join_style='mitre')
    um,vm=(b[0]+b[2])/2,(b[1]+b[3])/2
    for a_ in ((b[0]+.4,b[1]+.4),(b[2]-.4,b[1]+.4)): ln([f(*a_),f(um,b[1]+10.4)],.09,'#999',9.1,layer='A-BANGUNAN')
    for a_ in ((b[0]+.4,b[3]-.4),(b[2]-.4,b[3]-.4)): ln([f(*a_),f(um,b[3]-10.4)],.09,'#999',9.1,layer='A-BANGUNAN')
    ln([f(um,b[1]+10.4),f(um,b[3]-10.4)],.09,'#999',9.1,layer='A-BANGUNAN')
    # ---- gudang: denah atap
    for x in U:
        k=f"{x['blok']}{x['no']}"; u0,u1,v0,v1=x['u0'],x['u1'],x['v0'],x['v1']; um=(u0+u1)/2; vm=(v0+v1)/2; col=ZN[ZK[k]['zona']][0]; gd=ZK[k]['zona']=='GD'; a_=mix(col,'#ffffff',.40 if gd else .72); b_=mix(col,'#ffffff',.10 if gd else .52)
        isi(R_(um,u1,v0,v1),a_,'none',0,9,'A-GUDANG'); isi(R_(u0,um,v0,v1),b_,'none',0,9,'A-GUDANG')
        kn=R_(um-10.2,um+10.2,vm-11.5,vm+11.5); arsir(R_(u0,u1,v0,v1).difference(kn),0,2.0,.06,'#9b9b99',9.1,'A-ATAP')
        for q in (lambda l:getattr(l,'geoms',[l]))(LineString([(um,v0),(um,v1)]).difference(kn)): ln([f(*w) for w in q.coords],.18,INK,9.3,(0,(12,2.5,2,2.5)),'A-NOK')
        for uu in (u0+.45,u1-.45): ln([f(uu,v0),f(uu,v1)],.13,'#6f93b3',9.25,layer='A-TALANG')
        geo(pp(R_(u0,u1,v0,v1)),'none',INK,.35,9.5,'A-GUDANG')
        s=1 if x['blok']=='A' else -1; vd=v1 if s==1 else v0; isi(R_(um-4,um+4,vd,vd+s*1.2),'#ffffff',INK,.18,9.6,'A-KANOPI'); ln([f(um-2.5,vd),f(um+2.5,vd)],1.0,INK,9.7,layer='A-PINTU')
        for sg in (-1,1): panah(f(um+sg*1.5,vd-s*7),f(um+sg*8.5,vd-s*7),.13,'#555',h=1.7,z=9.8,layer='A-ATAP')
        nm=ZK[k]['f'].replace('Barang jadi proyek (PJU & tiang)','Barang jadi proyek, PJU & tiang').replace('Lini repacking 1, lampu & PJU','Lini repacking 1: lampu & PJU').replace('Lini repacking 2, aksesoris','Lini repacking 2: aksesoris')
        w=textwrap.wrap(nm,19); y=f(um,vm)[1]+(11.5+4.4*(len(w)-1))/1.35; cx=f(um,vm)[0]
        T(cx,y,k,F(6.2),'center',w='bold',z=30,layer='A-TEKS'); y-=8.2
        for l_ in w: T(cx,y,l_,F(2.7),'center',z=30); y-=4.6
        y-=.6; T(cx,y,f"{u1-u0:.0f} × {v1-v0:.0f} m",F(2.7),'center',z=30); y-=4.7; T(cx,y,f"{rb((u1-u0)*(v1-v0))} m²",F(2.7),'center',w='bold',z=30)
    for bl in 'AB':
        q=sorted([x for x in U if x['blok']==bl],key=lambda x:x['u0'])
        for a_,b_ in zip(q[:-1],q[1:]):
            if abs(a_['u1']-b_['u0'])<.01: ln([f(a_['u1'],a_['v0']),f(a_['u1'],min(a_['v1'],b_['v1']))],1.0,INK,9.9,layer='A-FIREWALL')
    # ---- pagar, batas, GSB
    isi(Z['PAGAR'],INK,INK,.09,10,'A-PAGAR'); geo(pp(SITE).exterior,'none',INK,.35,10.2,'A-BATAS',(0,(16,2.5,2,2.5)))
    ln([f(P['GSB'],-3),f(P['GSB'],143.5)],.25,'#b4540a',20,(0,(9,2,1.5,2,1.5,2)),'A-GSB')
    # ---- jembatan & gerbang
    isi(Z['JEMB'],'#f7f5f0',INK,.35,10.5,'A-JEMBATAN'); arsir(Z['JEMB'],0,1.8,.05,'#c9c5b9',10.55,'A-JEMBATAN')
    for v in (Z['JB0'],Z['JB1']): ln([f(Z['XS']+1,v),f(0,v)],.7,INK,10.6,layer='A-JEMBATAN')
    g=Z['GD']; ln([f(g,Z['G0']),f(g,Z['GS'])],.5,INK,10.8,(0,(4,1.2)),'A-GERBANG'); ln([f(g+.35,Z['RAIL0']),f(g+.35,Z['GS'])],.13,INK,10.8,layer='A-GERBANG'); ln([f(g,Z['SWV0']),f(g+1.08,Z['SWV0'])],.35,INK,10.8,layer='A-GERBANG')
    # ---- marka & lajur
    for g in (Z['ML_ROAD'],Z['MS_LANE']): geo(pp(g),'none','#8a8a8a',.13,7.9,'A-MARKA',(0,(5,2.5)))
    zb=Z['MS_ZEBRA'].bounds
    for v in np.arange(zb[1]+.3,zb[3]-.5,1.4): isi(R_(zb[0],zb[2],v,v+.7),'#ffffff','#777',.09,7.95,'A-MARKA')
    for q in Z['STALLS']: geo(pp(q),'none','#7f8f6b',.13,7,'A-PARKIR')
    for uL in Z['TRUK_L']: geo(pp(R_(uL-1.75,uL+1.75,*Z['TRUK_V'])),'none','#777',.13,7.9,'A-PARKIR')
    # ---- kendaraan
    W_=['#ffffff','#dfe3e8','#c3cad2','#f4e3df']
    for i,q in enumerate(Z['STALLS']):
        if i in (3,13): continue
        b=q.bounds; ns=(b[2]-b[0])<(b[3]-b[1]); kend((b[0]+b[2])/2,(b[1]+b[3])/2,4.5,1.8,90 if ns else 180,'mobil',col=W_[i*7%4])
    for g,S in Z['MOTOR']:
        for q in S: geo(pp(q),'#c2c6cc','#808080',.05,8,'A-KENDARAAN')
    for i,uL in enumerate(Z['TRUK_L']): kend(uL,sum(Z['TRUK_V'])/2,16.5,2.5,90,'truk',col=('#c9dbe8','#e8d9c4','#d6dfd0')[i]); T(*f(uL,Z['TRUK_V'][0]-1.6),f'T{i+1}',F(2.2),'center',z=30)
    kend(118,72.6,16.5,2.5,180,'truk',col='#c9dbe8'); kend(262,79.4,16.5,2.5,0,'truk',col='#e8d9c4')
    # ---- hidran, PJU, sumur, pohon
    for u,v in Z['HYD']:
        c=f(u,v); D.ax.add_patch(Circle(c,2.0,fc='white',ec=RED,lw=.25*MM,zorder=24)); T(*c,'H',F(2.2),'center',w='bold',z=25,c=RED)
    for u,v in Z['PJU']:
        c=f(u,v); s=-1 if v<76 else 1; geo(SBOX(c[0]-1.7,c[1]+(.7 if s<0 else -2.0),c[0]+1.7,c[1]+(2.0 if s<0 else -.7)),'#e8f1f8',INK,.13,12.5,'A-PJU'); D.ax.add_patch(Circle(c,.7,fc=INK,ec='none',zorder=12.6))
    c=f(*Z['sumur']); D.ax.add_patch(Circle(c,1.7,fc='white',ec=BLU,lw=.35*MM,zorder=24)); D.ax.add_patch(Circle(c,.6,fc=BLU,ec='none',zorder=24.1))
    gr=[q for q in polys(Z['green'].buffer(-1.75),2)+polys(Z['GSB_GREEN'].difference(Z['built']).buffer(-1.75),2)]; TT=[]; rng=np.random.default_rng(8); av=unary_union([Point(*q).buffer(2.2) for q in Z['HYD']+Z['PJU']])
    for q in gr:
        x0,y0,x1,y1=q.bounds; n=int(q.area/9)+2
        for _ in range(n*30):
            u,v=rng.uniform(x0,x1),rng.uniform(y0,y1); r=rng.uniform(1.25,1.75)
            if q.contains(Point(u,v)) and not av.contains(Point(u,v)) and all(math.hypot(u-a,v-b)>5.5 for a,b,_ in TT): TT.append((u,v,r))
    for i,(u,v,r) in enumerate(TT): pohon(*f(u,v),r*SC,i)
    # ---- arus lalu lintas
    for u in (60,140,190,215,300): panah(f(u,72.6),f(u+9,72.6),.35,INK,h=2.6)
    for u in (78,140,205,285,322): panah(f(u,79.4),f(u-9,79.4),.35,INK,h=2.6)
    panah(f(-9.2,73.0),f(9,73.0),.35,INK,h=2.6); panah(f(9,79.0),f(-9.2,79.0),.35,INK,h=2.6)
    return len(TT)
def label_tapak():
    B=lambda u,v,t,mm=2.4,rot=0,w='normal',bg='white',c=INK: T(*f(u,v),t,F(mm),'center',rotation=rot,w=w,z=31,bg=bg,c=c,linespacing=1.12)
    T(*f(238,76),'JALAN AKSES PABRIK 16,00 m',F(3.5),'center',w='bold',z=31,bg=WN['trk']); B(179,76,'paving K-450 t 10, lebar 14,40 + U-ditch 2 × 0,80',2.4,bg=WN['trk'])
    b=Z['kantor'].bounds; um,vm=(b[0]+b[2])/2,(b[1]+b[3])/2; B(um,vm+3.2,'KANTOR',4.0,w='bold',bg='#f4f4f2'); B(um,vm-1.4,'3 lantai',2.6,bg='#f4f4f2'); B(um,vm-4.4,'20 × 30 m',2.6,bg='#f4f4f2')
    B(26.4,61.5,'APRON TRUK',3.5,w='bold',bg=WN['trk']); B(14.5,57.9,'PARKIR 3 TRUK',2.2,bg=WN['trk'])
    B((Z['AI'][0]+Z['AI'][1])/2,119,'LORONG 6,00, PARKIR 12 MOBIL',2.3,90,bg=WN['kry']); B((Z['KU0']+Z['KU1'])/2-1.5,102.4,'PARKIR 8 MOBIL',2.3,bg=WN['kry']); B((Z['KU0']+Z['KU1'])/2-2.6,99.6,'DROP-OFF 6,00',2.3,bg=WN['kry'])
    m=[len(s) for _,s in Z['MOTOR']]; B((Z['MOT_A'][0]+Z['MOT_A'][1])/2,113,f'PARKIR ±{m[0]+m[1]} MOTOR',2.2,90,bg=WN['kry']); B(20.6,90.75,f'±{sum(m[2:6])} MOTOR',2.2,bg=WN['kry'])
    a=[q.bounds for q in Z['MS_AIS']]; a.sort(key=lambda q:q[1]); a=a[len(a)//2]; B((a[0]+a[2])/2,(a[1]+a[3])/2,f'PARKIR ±{sum(m[6:])} MOTOR',2.4,bg=WN['kry']) if len(m)>6 else None
    B(35.2,86.7,'KELUAR',2.2,bg=WN['trk']); B(8.6,94.6,'MASUK',2.2,bg=WN['kry']) 
    for k,t,mm,r in (('tumum','KANTIN\n15 × 6,5',2.4,0),('musholla','MUSHOLLA\n10 × 6,5',2.3,0),('toilet','WC & WUDHU\n6,5 × 11',2.2,90),('mess','MESS 5 KAMAR',2.2,90)):
        c=Z[k].centroid; B(c.x,c.y,t,mm,r,w='bold' if k in('tumum','musholla') else 'normal')
    # nomor keterangan
    c=lambda k:(Z[k].centroid.x,Z[k].centroid.y); g=Z['GD']
    for n,q in ((1,c('pos')),(2,(g+3.2,83.2)),(3,(-1.45,69.6)),(4,c('gardu')),(5,c('genset')),(6,c('util_gwt')),(7,(35.0,14.0)),(8,c('ipal_ug')),(9,c('wcn')),(10,c('util_ipal')),(11,c('tpsb3')),(12,(39.0,64.0)),(13,(Z['FU'],50))): nomor(f(*q),n)
    for q in ('gwt_ug','ipal_ug'): geo(pp(Z[q]),'none',INK,.18,21,'A-BAWAH-TANAH',(0,(3,1.8)))
    # jeda api
    for x in J:
        uc=(x['u0']+x['u1'])/2; s=-1 if x['blok']=='A' else 1; vs=x['v1'] if s<0 else x['v0']; B(uc-1.9,vs+s*15.6,'JEDA API 10,00 m',2.7,90,w='bold',bg=WN['gb']); B(uc+1.8,vs+s*15.6,'damkar 8,00, maks. 46',2.2,90,bg=WN['gb'])
        y=vs+s*5.0; dimk(f(x['u1'],y),f(x['u1']-1,y),'',T25); dimk(f(x['u1']-1,y),f(x['u0']+1,y),'8,00',F(2.3),bg=WN['gb'],off=0); dimk(f(x['u0']+1,y),f(x['u0'],y),'',T25)
        ve=vs+s*46; B(uc,ve+s*3.4,'PUTAR\nBALIK',2.2,bg=WN['gb'])
    # sumur
    q=f(*Z['sumur']); p=(q[0]+9.5,q[1]-34); ln([q,(q[0]+5.5,q[1]-24.5)],.25,BLU,z=33,layer='LEADER'); 
    T(q[0]-1+6.5,q[1]-31,'SUMUR BOR (eksisting)\n133,00 dari batas barat\n119,40 dari batas utara',F(2.3),'left',c=BLU,z=33,bg='white',linespacing=1.15,w='bold')
    for (u,v),t,ut in (((42.2374,144.5),'sisa strip 1,58',52.0),((269.2374,180.5),'sisa strip 1,44',279.5)):
        q=f(u,v); w=f(ut,v-3.0); ln([q,(w[0]+11.8,w[1])],.18,RED,z=32,layer='LEADER'); D.ax.add_patch(Circle(q,.8,fc=RED,ec='white',lw=.13*MM,zorder=33)); T(*w,t,F(2.3),'center',c=RED,z=32,bg='white')
    # peil
    for u,v,t,s in ((20.5,66.2,'+53,075',1),(-6.6,20,'+52,575',1),(128,60.6,'±0,00 = +53,075',1)):
        x,y=f(u,v); geo(SP([(x-1.5,y+2.2),(x+1.5,y+2.2),(x,y)]),INK if t[0]=='±' else 'white',INK,.18,31,'SIMBOL-ELEVASI'); T(x+2.3,y+1.4,t,F(2.4),z=31,bg='white' if u>0 else WN['jln']) if u>0 else T(x,y-3.6,t,F(2.2),'center',z=31,bg=WN['jln'])
    T(*f(-6.6,118),'JALAN RAYA',F(3.5),'center',rotation=90,w='bold',z=31,bg=WN['jln']); T(*f(-1.35,42),'SALURAN / KALI 2,70 m',F(2.2),'center',rotation=90,z=31,bg=WN['air'])
    T(*f(P['GSB'],21.5),'GSB 12,00 m',F(2.4),'center',rotation=90,z=31,bg=WN['rmp'] if False else WN['trk'],c='#b4540a',w='bold')
    T(*f(255,.65),'strip keliling 2,50 m: pagar tembok, U-ditch 40×40, pedestrian',F(2.2),'center',z=31,bg=WN['ped'])
    # ruang hijau: luas sisa
    # ---- batas: titik + panjang sisi
    N=['P1','P2','P3','P4','P5','P6']; dl=[(-4.6,-4.4),(5.2,-4.4),(5.0,4.6),(-5.0,-4.6),(5.0,4.4),(-4.4,4.4)]
    for n,q,(dx,dy) in zip(N,LOC,dl):
        x,y=f(*q); geo(SBOX(x-1.3,y-1.3,x+1.3,y+1.3),'white',INK,.35,26,'A-BATAS'); T(x+dx,y+dy,n,F(2.8),'center',w='bold',z=33,bg='white' if n in('P2','P3','P4') else None)
    L_=['349,181','142,370','264,457','16,338','74,532','187,989']
    for i,t in enumerate(L_):
        a=np.array(f(*LOC[i])); b=np.array(f(*LOC[(i+1)%6])); u=(b-a)/np.hypot(*(b-a)); n=np.array([u[1],-u[0]]);
        if SITE.contains(Point((OX-(a+b)[0]/2-n[0])/SC,((a+b)[1]/2+n[1]-OY)/SC)): n=-n
        off={0:19.0,1:9.0,2:4.6,3:5.0,4:4.6,5:6.5}[i]; p,q=a+n*off,b+n*off
        if i==0: continue
        if i==5:
            m=np.array(f(*LOC[5]))*.62+np.array(f(*LOC[0]))*.38+n*3.4; T(*m,t+' m',F(2.8),'center',rotation=math.degrees(math.atan2(-u[1],-u[0])),rotation_mode='anchor',layer='DIMENSI',z=31); continue
        dimk(tuple(p),tuple(q),'' if i==1 else t+(' m' if i!=3 else ''),F(2.8),side=1 if np.dot(np.array([-u[1],u[0]]),n)>0 else -1,ext=(tuple(a),tuple(b)),off=2.3 if i!=1 else 0,bg=None)
        if i==1: T(p[0]+.02*(q-p)[0],f(0,52)[1],t+' m',F(2.8),'center',rotation=90,bg=WN['jln'],z=31,layer='DIMENSI')
    # ---- rantai ukuran selatan
    y1,y2,y3=OY-15.6,OY-20.8,OY-25.9; us=[0,P['GSB']]+sorted(set(round(x[k],4) for x in Z['units'] if x['blok']=='A' for k in ('u0','u1')))+[LOC[0][0]]
    for a,b in zip(us[:-1],us[1:]): dimk(f(b,0)[0:1]+(y1,),f(a,0)[0:1]+(y1,),fd(b-a),T25,ext=((f(b,0)[0],OY-1),(f(a,0)[0],OY-1)))
    gr=[0,P['U0'],134.2374,144.2374,213.2374,223.2374,338.2374,LOC[0][0]]; tt=['zona depan','A1–A4','jeda','A5–A7','jeda','A8–A12','']
    for a,b,t in zip(gr[:-1],gr[1:],tt): dimk((f(b,0)[0],y2),(f(a,0)[0],y2),(f'{t}  ' if t and t!='jeda' else '')+fd(b-a),T25)
    dimk((f(LOC[0][0],0)[0],y3),(f(0,0)[0],y3),'batas selatan 349,181 m',F(2.8))
    # ---- rantai ukuran barat (vertikal)
    x=101.8; vs=[0,2.5,68.5,84.5,180.5,187.79]
    for a,b in zip(vs[:-1],vs[1:]): dimk((x,f(0,a)[1]),(x,f(0,b)[1]),fd(b-a) if b-a>3 else '',T25,ext=((f(west(a),0)[0],f(0,a)[1]),(f(west(b),0)[0],f(0,b)[1])))
    T(x-2.0,f(0,1.25)[1],'2,50',F(2.3),'right',layer='DIMENSI')
def west(v): 
    a,b=LOC[0],LOC[5]; return a[0]+(b[0]-a[0])*(v-a[1])/(b[1]-a[1])
def data_tapak():
    X,Y=26,571.5
    # ---- kolom kiri
    K.SHEET_='ARS-01'; judul(X,Y,'1','SITUASI TAPAK','SKALA 1 : 500',lembar='ARS-01')
    utara(X+9,Y-22,7.0); skala_grafis(X+27,Y-27,2.0,20,5); 
    y=Y-41; x1=X+70; kepala(X,y,'LEGENDA',x1); y-=8.2; pt=6.15
    LG=[('atap gudang, warna = zona fungsi','atap'),('atap datar beton','datar'),('paving K-450 t 10: truk','trk'),('paving K-350 t 8: karyawan','kry'),('paving K-300 t 6: pejalan kaki','ped'),('grass block: damkar & parkir mobil','gb'),('rumput / taman','rmp'),('saluran (U-ditch), kali','air'),
        ('batas lahan','batas'),('pagar tembok','pagar'),('garis sempadan 12,00 m','gsb'),('firewall bata + parapet 1,00 m','fw'),('pintu geser 5,00 + kanopi','pintu'),('arah lalu lintas','arah'),('jejak trailer 40′ / damkar','jejak'),('hidran halaman; lampu PJU surya','hyd'),('pohon peneduh (ilustrasi)','pohon')]
    for i,(t,k) in enumerate(LG):
        a,b=X,X+12; yy=y-i*pt; S=SBOX(a,yy-1.9,b,yy+1.9); m=yy
        if k=='atap':
            geo(SBOX(a,yy-1.9,a+6,yy+1.9),mix(ZN['IN'][0],'#ffffff',.72),'none',0,20); geo(SBOX(a+6,yy-1.9,b,yy+1.9),mix(ZN['RP'][0],'#ffffff',.52),'none',0,20); [ln([(a,q),(b,q)],.06,'#999',21) for q in (yy-.9,yy,yy+.9)]; geo(S,'none',INK,.25,22)
        elif k=='datar': geo(S,'white',INK,.25,20); [ln([(a+q,yy-1.9),(a+q+3.8,yy+1.9)],.07,'#aaa',21) for q in np.arange(0,8.3,1.5)]
        elif k in WN:
            geo(S,WN[k],INK,.18,20)
            if k in ('trk','kry'):
                h=1.9 if k=='trk' else .95
                for j,q in enumerate(np.arange(yy-1.9,yy+1.9,h)): ln([(a,q),(b,q)],.06,'#bdb7a7',21); [ln([(z,q),(z,min(q+h,yy+1.9))],.06,'#bdb7a7',21) for z in np.arange(a+(j%2)*h,b,2*h)]
            if k=='ped': [ln([(a+q,yy-1.9),(a+q+3.8,yy+1.9)],.06,'#c5bca6',21) for q in np.arange(0,8.3,1.3)]
            if k=='gb': [ln([(a+q,yy-1.9),(a+q,yy+1.9)],.06,'#a5b58d',21) for q in np.arange(1.2,12,1.2)]; [ln([(a,q),(b,q)],.06,'#a5b58d',21) for q in (yy-.6,yy+.6)]
            if k=='air': [ln([(a+q,yy-1.9),(a+q,yy+1.9)],.09,'#6f93b3',21) for q in np.arange(1.3,12,1.3)]
        elif k=='batas': ln([(a,m),(b,m)],.35,INK,20,(0,(16,2.5,2,2.5)))
        elif k=='pagar': ln([(a,m),(b,m)],.6,INK,20)
        elif k=='gsb': ln([(a,m),(b,m)],.25,'#b4540a',20,(0,(9,2,1.5,2,1.5,2)))
        elif k=='fw': ln([(a,m),(b,m)],1.1,INK,20)
        elif k=='pintu': geo(SBOX(a+2,m,a+10,m+1.6),'white',INK,.18,20); ln([(a+3.5,m),(a+8.5,m)],1.0,INK,21)
        elif k=='arah': panah((a,m),(b,m),.35,INK,h=2.6)
        elif k=='jejak': ln([(a,m+.8),(b,m+.8)],.13,'#b08a5a',20,(0,(6,2.5))); ln([(a,m-.8),(b,m-.8)],.13,'#b86a62',20,(0,(4,2,1,2)))
        elif k=='hyd': D.ax.add_patch(Circle((a+2.6,m),2.0,fc='white',ec=RED,lw=.25*MM,zorder=21)); T(a+2.6,m,'H',F(2.2),'center',w='bold',c=RED,z=22); geo(SBOX(a+7.3,m+.5,a+10.7,m+1.8),'#e8f1f8',INK,.13,21); D.ax.add_patch(Circle((a+9,m-.6),.7,fc=INK,ec='none',zorder=21))
        elif k=='pohon': pohon(a+6,m,2.3,3)
        teks(a+15,m,t,2.4)
    y=y-len(LG)*pt-4.6; kepala(X,y,'KETERANGAN',x1); y-=8.0
    KT=['pos jaga 2 ruang 3,88 × 8,57','pintu geser 11,08 + swing motor 1,08','jembatan 18,66 (20,66 di tepi jalan)','gardu PLN + LVMDP 5 × 4','genset 6 × 4','ruang pompa 4 × 3','GWT hidran 8 × 6, bawah tanah','IPAL 5 × 7, bawah tanah','WC utara 4 × 7','TPS 4 × 3','TPS B3 5 × 4','lajur motor 2,50 + zebra','pagar pembatas, 2,00 dari gudang']
    for i,t in enumerate(KT): nomor((X+2.8,y-i*6.15),i+1); teks(X+8,y-i*6.15,t,2.4)
    y=y-len(KT)*6.15-4.6; kepala(X,y,'TITIK BATAS, UTM 49S',x1); y-=7.6
    for q,t,h in ((X,'titik','left'),(X+35,'E (m)','right'),(x1,'N (m)','right')): teks(q,y,t,2.4,c='#666',ha=h)
    for i,(E,N_) in enumerate(Z['UTM']): 
        yy=y-5.4*(i+1); ln([(X,yy+2.7),(x1,yy+2.7)],.09,'#aaa'); teks(X,yy,f'P{i+1}'+('*' if i in (3,4) else ''),2.5,'bold'); teks(X+35,yy,rb(float(E),3),2.5,ha='right'); teks(x1,yy,rb(float(N_),3),2.5,ha='right')
    teks(X,y-5.4*7-.4,'* dihitung dari gambar ukur',2.2,c='#666')
    y=y-5.4*7-9.5; kepala(X,y,'ZONA FUNGSI',x1); y-=8.0; gz={}
    for u in KX['unit']: gz.setdefault(u['zona'],[]).append(u['k'])
    for i,k in enumerate(('IN','QC','RM','RP','PK','FG','OUT','RMA','GD')):
        yy=y-i*6.0; geo(SBOX(X,yy-1.7,X+3.5,yy+1.7),mix(ZN[k][0],'#ffffff',.40 if k=='GD' else .72),'none',0,20); geo(SBOX(X+3.5,yy-1.7,X+7,yy+1.7),mix(ZN[k][0],'#ffffff',.10 if k=='GD' else .52),'none',0,20); geo(SBOX(X,yy-1.7,X+7,yy+1.7),'none',INK,.18,21); teks(X+9.5,yy,{'RP':'Lini repacking','FG':'Barang jadi, proyek','PK':'Kemasan, laser','OUT':'Dispatch','IN':'Receiving','QC':'QC lab','RMA':'Retur, RMA'}.get(k,ZN[k][1]),2.4); teks(x1,yy,', '.join(gz[k]) if len(gz[k])<5 else 'B3, B4, B6–B9, B11',2.4,ha='right')
    # ---- atas: catatan
    X=296; kepala(X,574.5,'CATATAN',X+174); y=566.4
    for i,t in enumerate(['Batas dan luas mengikuti gambar ukur (UTM 49S). ±0,00 = lantai gudang = +53,075, as jalan raya +52,575.','GSB 12,00 m = asumsi, mengikuti KRK. Kantin, musholla, WC dan pos berada di dalam GSB: konfirmasi KRK.',
        'Jeda api 10,00 m tiap 3–5 unit: saluran 1,00 + jalur damkar 8,00 + saluran 1,00.','Proteksi: firewall + parapet 1,00 m, sprinkler, hidran halaman, GWT hidran.','Jalan pabrik buntu: truk dan damkar berputar di apron depan; damkar juga di ujung jeda api.',
        'Detail gerbang, pos, perkerasan dan saluran belok sumur: ARS-07. Jembatan: STR-05.',
        'B1 dan B10 masuk strip keliling 2,50 di sudut timur laut: sisa 1,58 m dan 1,44 m ke batas.']):
        teks(X,y-i*4.75,str(i+1),2.4,'bold',c=RED if i==6 else INK); teks(X+5,y-i*4.75,t,2.4,c=RED if i==6 else INK)
    # ---- atas: KDH komponen
    a=Z; pb=max(a['A_PAV']-a['A_GB'],0); lain=max(a['A_SITE']-a['A_BLD']-a['A_PAV']-a['A_GRN'],0); X=478; W=158; kepala(X,574.5,'KOMPONEN LAHAN & KDH',X+W); y=566.5
    seg=[('Bangunan',a['A_BLD'],'#4a4a4a',0),('Paving',pb,'#b9b5aa',0),('Grass block',a['A_GB'],'#c9d9b2',.6),('Rumput',a['A_GRN'],'#8fb873',1.),('Saluran, pagar',lain,'#dfe7ee',0)]; x=X
    for n,v,c,k in seg: w=W*v/a['A_SITE']; geo(SBOX(x,y-6.5,x+w,y-.8),c,'white',.25,20); (T(x+w/2,y-3.7,f"{rb(v/a['A_SITE']*100,1)} %",F(2.4),'center',c='white' if n=='Bangunan' else INK,w='bold') if w>14 else None); x+=w
    y-=10.6
    for q,t,h in ((X+6,'komponen','left'),(X+78,'luas m²','right'),(X+108,'bobot','right'),(X+W,'hijau m²','right')): teks(q,y,t,2.4,c='#666',ha=h)
    for n,v,c,k in seg:
        y-=4.9; ln([(X,y+2.45),(X+W,y+2.45)],.09,'#bbb'); geo(SBOX(X,y-1.3,X+3.4,y+1.3),c,INK,.13,20); teks(X+6,y,n,2.5); teks(X+78,y,rb(v),2.5,ha='right'); teks(X+108,y,'× '+rb(k,1),2.5,ha='right'); teks(X+W,y,rb(v*k),2.5,ha='right')
    y-=5.2; ln([(X,y+2.6),(X+W,y+2.6)],.35); teks(X,y,'KDH efektif',2.6,'bold'); teks(X+W,y,f"{rb(a['KDH']*a['A_SITE'])} m² = {rb(a['KDH']*100,1)} %",2.6,'bold',ha='right')
    k10=(a['A_GRN']+a['A_GB']+pb); y-=4.9; teks(X,y,f"Skenario bobot paving 0,5: {rb((a['A_GRN']+.6*a['A_GB']+.5*pb)/a['A_SITE']*100,1)} %. Semua bobot 1,0: {rb(k10)} m² = {rb(k10/a['A_SITE']*100,1)} % (perlu persetujuan dinas).",2.3,c='#444')
    # ---- atas: intensitas
    X=650; W=176; kepala(X,574.5,'INTENSITAS',X+W); y=565.2
    R=[('Luas lahan',f"{rb(a['A_SITE'])} m²",'',''),('24 gudang',f"{rb(a['A_GUD'])} m²",'',''),('KDB',f"{rb(a['A_BLD'])} m² = {rb(a['KDB']*100,1)} %",f"maks. 60 % = {rb(.6*a['A_SITE'])} m²",f"TIDAK SESUAI, +{rb(a['A_BLD']-.6*a['A_SITE'])} m²"),('KDH',f"{rb(a['KDH']*a['A_SITE'])} m² = {rb(a['KDH']*100,1)} %",f"min. 20 % = {rb(.2*a['A_SITE'])} m²",f"TIDAK SESUAI, −{rb(.2*a['A_SITE']-a['KDH']*a['A_SITE'])} m²"),('KLB',rb(a['KLB'],2),'maks. 7','sesuai')]
    for i,(p,q,r,s) in enumerate(R):
        h=7.0 if not r else 11.2; ln([(X,y+3.2),(X+W,y+3.2)],.13,'#888') if i else None; big=3.4
        teks(X,y,p,2.8,'bold'); teks(X+34,y,q,big,'bold')
        if r: teks(X+34,y-5.0,r,2.5,c='#555'); teks(X+W,y-5.0 if False else y,s,2.9,'bold' if s!='sesuai' else 'normal',c=RED if s!='sesuai' else INK,ha='right')
        y-=h
    teks(X,y+.4,'Bobot KDH: Permen ATR/BPN 14/2022. Angka final mengikuti KKPR/KRK dan',2.3,c='#444'); teks(X,y-3.6,'Dinas PUPR Kab. Mojokerto.',2.3,c='#444')
# =====================================================================  POTONGAN TAPAK 1:200
def orang(x,y,h=8.5,seed=0,c='#555'):
    s=h/1.7; D.ax.add_patch(Circle((x,y+1.58*s),.12*s,fc=c,ec='none',zorder=26)); geo(SP([(x-.22*s,y+1.4*s),(x+.22*s,y+1.4*s),(x+.17*s,y+.8*s),(x+.15*s,y),(x+.03*s,y),(x,y+.7*s),(x-.03*s,y),(x-.15*s,y),(x-.17*s,y+.8*s)]),c,'none',0,26,'A-ORANG')
def potongan():
    ui=99.7374; SX,Z0,q=38.0,96.0,5.0; vN=north(ui); X=lambda v: SX+v*q; Y=lambda z: Z0+z*q; bx=lambda a,b,c,d,**k: geo(SBOX(X(a),Y(c),X(b),Y(d)),**k); A0,A1,B0,B1=2.5,68.5,84.5,144.5
    ln([(22,171.3),(829,171.3)],.35,layer='PANEL')
    # tanah: tapak urug + sawah tetangga −1,05
    zA=-1.05; tn=SP([(X(-2.6),Y(zA)),(X(0),Y(zA)),(X(0),Y(-.35)),(X(.35),Y(-.35)),(X(.35),Y(-.15)),(X(A0),Y(-.15)),(X(A0),Y(-.15)),(X(A1),Y(-.15)),(X(A1),Y(-.2)),(X(B0),Y(-.2)),(X(B0),Y(-.15)),(X(vN),Y(-.15)),(X(vN),Y(-.35)),(X(vN),Y(zA)),(X(vN+2.6),Y(zA)),(X(vN+2.6),Y(-1.9)),(X(-2.6),Y(-1.9))])
    geo(tn,'#e9dcc6','none',0,6,'A-TANAH'); x0,y0,x1,y1=tn.bounds; S=[]
    for k in np.arange(x0-10,x1,5.2):
        for d in (0,.7,1.4): S.append([(k+d,y0),(k+d+9,y0+9)])
    L=MultiLineString(S).intersection(tn.buffer(-.2)); lc=LineCollection([list(l.coords) for l in L.geoms if l.geom_type=='LineString'],colors='#b89f77',linewidths=.09*MM,zorder=6.2); D.ax.add_collection(lc); lc.set_gid('HATCH-TANAH')
    ln([(X(-2.6),Y(zA)),(X(0),Y(zA))],.5,z=12); ln([(X(vN),Y(zA)),(X(vN+2.6),Y(zA))],.5,z=12)
    # latar: gudang (dinding firewall, kolom, kuda-kuda)
    for a,b,nm,fn in ((A0,A1,'GUDANG A3','bahan impor'),(B0,B1,'GUDANG B3','barang jadi')):
        bx(a,b,0,E_EAVE,fc='#f8efdb',ec='none',w=0,z=7,layer='A-FIREWALL'); S=[[(X(a),Y(z)),(X(b),Y(z))] for z in np.arange(.6,7.5,.6)]; lc=LineCollection(S,colors='#e0cfa6',linewidths=.07*MM,zorder=7.1); D.ax.add_collection(lc); lc.set_gid('A-FIREWALL')
        bx(a,b,E_EAVE,E_RIDGE+.26,fc='#f3f5f7',ec='none',w=0,z=7,layer='A-ATAP')
        for x_ in gord_x()+[0.0]: z=E_EAVE+SLOPE*max(x_,0)+.13; ln([(X(a-.6),Y(z)),(X(b+.6),Y(z))],.09,'#c9a59c',7.3,layer='S-GORDING')
        n=int(round((b-a)/6)); 
        for i in range(n+1):
            v=a+i*6; bx(v-.09,v+.09,1.5,E_EAVE,fc='#eebfb6',ec=STL,w=.09,z=7.6,layer='S-KOLOM'); bx(v-.2,v+.2,0,1.5,fc='#e4e2dc',ec='#8a8a8a',w=.09,z=7.6,layer='S-PEDESTAL'); bx(v-.09,v+.09,E_EAVE,E_RIDGE-.13,fc='#f6dfda',ec='#cf9d93',w=.09,z=7.4,layer='S-KUDA')
            geo(SBOX(X(v)-.7,Y(E_RIDGE)-.75,X(v)+.7,Y(E_RIDGE)+.75),STL,STL,.09,14,'S-KUDA')
        # rak & palet (ilustrasi isi)
        s0,s1=(a+7,b-13) if a==A0 else (a+13,b-7)
        for v in np.arange(s0,s1-2.6,2.75):
            for z in (0,1.6,3.2,4.8):
                for d in (.12,1.42):
                    if (int(v*7+z*5+d*3)%7)!=3: bx(v+d,v+d+1.15,z+.12,z+1.25,fc=('#dfe5ea','#efe6d6','#e4eadc')[int(v*3+z*2+d)%3],ec='#a9adb0',w=.07,z=8.2,layer='A-ISI')
                if z: bx(v,v+2.75,z,z+.12,fc='#c9d3da',ec='#8d979e',w=.07,z=8.3,layer='A-ISI')
            for w in (v,v+2.75): ln([(X(w),Y(0)),(X(w),Y(6.4))],.13,'#8d979e',8.4,layer='A-ISI')
        # lantai, sloof, atap, dinding ujung terpotong
        bx(a+.1,b-.1,-.15,0,fc='#d9d7d1',ec=INK,w=.35,z=13,layer='S-LANTAI')
        for v in (a,b): bx(v-.1,v+.1,-.4,0,fc='#cfccc4',ec=INK,w=.35,z=13.1,layer='S-SLOOF')
        ln([(X(a-.6),Y(E_RIDGE+.27)),(X(b+.6),Y(E_RIDGE+.27))],.7,INK,14.5,layer='A-ATAP')
        out,inn=(a,b) if a==A0 else (b,a); s=-1 if a==A0 else 1
        bx(out+s*.23,out+s*.13,0,3,fc='#ead9ad',ec=INK,w=.35,z=13.5,layer='A-DINDING'); ln([(X(out+s*.27),Y(2.9)),(X(out+s*.27),Y(E_RIDGE+.2))],.5,INK,13.5,layer='A-DINDING')
        ln([(X(inn-s*.27),Y(6.0)),(X(inn-s*.27),Y(E_RIDGE+.2))],.5,INK,13.5,layer='A-DINDING'); bx(inn-s*.27,inn-s*1.47,6.3,6.5,fc='#8f99a1',ec=INK,w=.25,z=13.6,layer='A-KANOPI'); ln([(X(inn-s*.3),Y(0)),(X(inn-s*.3),Y(6))],.25,'#6c7880',12.5,(0,(4,2)),'A-PINTU')
        m=(a+b)/2+(4 if a==A0 else -4); T(X((s0+s1)/2),Y(8.9),nm,F(4.0),'center',w='bold',z=30,bg='#f3f5f7'); T(X((s0+s1)/2),Y(7.75),fn+', isi ilustrasi',F(2.4),'center',z=30,bg='#f3f5f7')
        orang(X(inn+s*4.5),Y(0)); orang(X(inn+s*5.4),Y(0),8.2)
        # forklift
        v=inn+s*8.5; d=-s; bx(v-1.0,v+1.0,.25,1.1,fc='#f0c987',ec=INK,w=.18,z=20,layer='A-ISI'); geo(SP([(X(v-.6),Y(1.1)),(X(v-.5),Y(2.1)),(X(v+.5),Y(2.1)),(X(v+.6),Y(1.1))]),'white',INK,.18,20,'A-ISI')
        for w in (-.65,.65): D.ax.add_patch(Circle((X(v+w),Y(.27)),1.35,fc='#444',ec='none',zorder=20.5))
        w=v+s*1.15; ln([(X(w),Y(.1)),(X(w),Y(2.4))],.35,z=20); bx(w,w+s*1.1,.45,.55,fc=INK,ec='none',w=0,z=20,layer='A-ISI'); bx(w+s*.1,w+s*1.2,.55,1.6,fc='#efe6d6',ec='#777',w=.13,z=20,layer='A-ISI')
    # jalan akses: U-ditch 60×60, paving 10 + pasir 5 + base 25 + sirtu 20, crown 2 %
    w=.80; e=lambda v,o=0: -.20+.02*(min(v-A1,B0-v)-w)-o; a,b,c=A1+w,(A1+B0)/2,B0-w
    for t0,t1,col in ((0,.10,'#c9c4b6'),(.10,.15,'#f0e2bd'),(.15,.40,'#d8d3c8'),(.40,.60,'#e3d6bd')): geo(SP([(X(a),Y(e(a,t0))),(X(b),Y(e(b,t0))),(X(c),Y(e(c,t0))),(X(c),Y(e(c,t1))),(X(b),Y(e(b,t1))),(X(a),Y(e(a,t1)))]),col,'#777',.09,13,'A-PERKERASAN')
    ln([(X(a),Y(e(a))),(X(b),Y(e(b))),(X(c),Y(e(c)))],.7,INK,14,layer='A-PERKERASAN')
    for v in (A1,B0-w): 
        geo(SP([(X(v),Y(-.95)),(X(v+w),Y(-.95)),(X(v+w),Y(-.2)),(X(v+w-.1),Y(-.2)),(X(v+w-.1),Y(-.85)),(X(v+.1),Y(-.85)),(X(v+.1),Y(-.2)),(X(v),Y(-.2))]),'#cfccc4',INK,.35,14,'S-UDITCH'); bx(v+.1,v+w-.1,-.85,-.55,fc=WN['air'],ec='none',w=0,z=13.9,layer='A-AIR'); ln([(X(v+.1),Y(-.22)),(X(v+w-.1),Y(-.22))],.5,z=14.2)
    # truk kontainer: belakang (masuk ke barat) & depan (keluar ke timur)
    for v,dep in ((A1+4.1,False),(B0-5.1,True)):
        z=e(v)
        if not dep: bx(v-1.22,v+1.22,z+1.25,z+3.85,fc='#c9dbe8',ec=INK,w=.35,z=21,layer='A-KENDARAAN'); ln([(X(v),Y(z+1.25)),(X(v),Y(z+3.85))],.18,z=21.1); [ln([(X(v+k),Y(z+1.4)),(X(v+k),Y(z+3.7))],.13,'#555',21.1) for k in (-.75,-.35,.35,.75)]; bx(v-1.2,v+1.2,z+.95,z+1.25,fc='#777',ec=INK,w=.13,z=21,layer='A-KENDARAAN')
        else:
            bx(v-1.22,v+1.22,z+1.3,z+3.9,fc='#e8d9c4',ec=INK,w=.35,z=20.8,layer='A-KENDARAAN'); geo(SBOX(X(v-1.2),Y(z+.45),X(v+1.2),Y(z+3.3)).buffer(-.8).buffer(.8),'white',INK,.35,21,'A-KENDARAAN'); bx(v-1.02,v+1.02,z+1.75,z+2.7,fc='#c9d3da',ec=INK,w=.18,z=21.1,layer='A-KENDARAAN'); [ln([(X(v-.8),Y(z+k)),(X(v+.8),Y(z+k))],.18,'#555',21.1) for k in (.95,1.15,1.35)]
        for k in (-1.2,.75): bx(v+k,v+k+.45,z,z+.95,fc='#3c3c3c',ec=INK,w=.13,z=20.5,layer='A-KENDARAAN')
    for v,h in ((A1+7.6,8.6),(A1+8.4,8.2),(B0-1.9,8.5)): orang(X(v),Y(e(v)),h)
    for v,s in ((A1+1.4,1),(B0-1.4,-1)): ln([(X(v),Y(e(v))),(X(v),Y(7.0))],.25,'#777',8.9,layer='A-PJU'); ln([(X(v),Y(6.8)),(X(v+s*1.5),Y(7.0))],.25,'#777',8.9,layer='A-PJU'); ln([(X(v-.7),Y(7.1)),(X(v+.7),Y(7.5))],.5,BLU,19,layer='A-PJU')
    # strip & pagar
    for v,s in ((0,1),(vN,-1)):
        bx(v,v+s*.15,-.35,-.15+2.40,fc='#e2d3ac',ec=INK,w=.35,z=14,layer='A-PAGAR'); geo(SP([(X(v),Y(-1.85)),(X(v+s*.8),Y(-1.85)),(X(v+s*.35),Y(-.35)),(X(v),Y(-.35))]),'#d5d2ca',INK,.25,13,'A-TALUD')
        geo(SP([(X(v+s*a_),Y(b_)) for a_,b_ in ((.35,-.75),(.9,-.75),(.9,-.15),(.82,-.15),(.82,-.67),(.43,-.67),(.43,-.15),(.35,-.15))]),'#cfccc4',INK,.25,14,'S-UDITCH'); ln([(X(v+s*.9),Y(-.15)),(X(v+s*2.5),Y(-.15))],.5,z=14)
    ln([(X(B1+.25),Y(-.15)),(X(vN-2.5),Y(-.15))],.35,'#5f7a45',14); 
    for v,h in ((B1+2.3,4.6),(-1.6,3.6),(vN+1.5,4.2)):
        z=-.15 if B1<v<vN else zA; ln([(X(v),Y(z)),(X(v),Y(z+h*.55))],.35,'#7b6a4f',9); a_=np.linspace(0,2*math.pi,33); geo(SP([(X(v)+(1+.12*math.sin(5*t+v))*h*1.55*math.cos(t),Y(z+h*.72)+(1+.1*math.sin(7*t))*h*1.5*math.sin(t)) for t in a_]),'#dbe8c8','#7f9a63',.13,9.2,'A-POHON')
    # ukuran
    yb=Y(-1.9)-5.5; V=[0,2.5,A1,B0,B1,vN-2.5,vN]; tx=['2,50','66,00','16,00 jalan akses','60,00',fd(vN-2.5-B1),'2,50']
    for a,b,t in zip(V[:-1],V[1:],tx): dimk((X(a),yb),(X(b),yb),t,T25,ext=((X(a),Y(-1.9)),(X(b),Y(-1.9))))
    dimk((X(0),yb-6.6),(X(vN),yb-6.6),f'{fd(vN)} (batas selatan ke batas utara pada as A3–B3)',T25)
    for a,b,t,dx in ((A1,A1+w,'0,80',-4.6),(A1+w,B0-w,'14,40 paving, miring 2 % ke saluran',0),(B0-w,B0,'0,80',4.6)): 
        p,r=(X(a),Y(8.75)),(X(b),Y(8.75)); dimk(p,r,t if not dx else '',F(2.3)); (T((p[0]+r[0])/2+dx-(0),p[1]+2.0,t,F(2.3),'center',layer='DIMENSI') if dx else None)
    # elevasi
    for z,t in ((E_RIDGE,'+10,83 bubungan'),(E_EAVE,'+7,50'),(E_BATA,'+3,00'),(0,'±0,00')):
        x=X(B1)+5; D.ax
    xe=X(vN)+8.5
    for z,t in ((E_RIDGE,'+10,83'),(E_EAVE,'+7,50'),(E_BATA,'+3,00'),(0,'±0,00')):
        y=Y(z); ln([(xe-1,y),(xe+17,y)],.13,z=22,layer='SIMBOL-ELEVASI'); geo(SP([(xe+.3,y+1.9),(xe+3.1,y+1.9),(xe+1.7,y)]),'white',INK,.18,22,'SIMBOL-ELEVASI'); T(xe+4.2,y+2.0,t,T25,z=22,layer='SIMBOL-ELEVASI')
    # keterangan
    H=164.5; LB=[(9,(.1,1.7),'pagar tembok h 2,40 (asumsi)'),(26,(26,E_RIDGE+.3),'atap galvalume 0,40 pada gording CNP 125'),(55,(56.5,E_EAVE-.5),'firewall A3 | A4 di belakang, kolom WF 250 @6,00'),(A1+6.2,(A1+1.6,7.35),'lampu PJU surya (tinggi asumsi)'),(B0+3.2,(B0-1.0,6.45),'pintu geser + kanopi +6,30'),(B0+24,(B0+24,E_RIDGE+.3),'kuda-kuda WF 250, bubungan +10,83'),(B0+44,(B0+43,4.4),'rak palet (ilustrasi)'),(B1-3.0,(B1+1.2,-.1),'')]
    for v,(pv,pz),t in LB:
        if not t: continue
        x=X(v); ln([(X(pv),Y(pz)),(x,H-2.6)],.15,z=25,layer='LEADER'); D.ax.add_patch(Circle((X(pv),Y(pz)),.6,fc=INK,ec='white',lw=.13*MM,zorder=26)); T(x,H,t,T25,'center',z=27)
    judul(27,63.5,'2','POTONGAN TAPAK A–A, GUDANG A3, JALAN AKSES, GUDANG B3','SKALA 1 : 200, dilihat ke barat. Jalan: tepi −0,20, puncak −0,06; paving 10 + pasir 5 + base 25 + sirtu 20 cm (lihat ARS-07).',lembar='ARS-01')
    skala_grafis(700,61,5.0,20,5)
    # tanda potongan pada siteplan
    for v,s in ((0,-1),(vN,1)):
        x,y=f(ui,v); ln([(x,y+s*1.2),(x,y+s*4.2)],.7,INK,27,layer='SIMBOL-POTONGAN'); c=(x,y+s*7.0)
        D.ax.add_patch(MPoly([(c[0],c[1]+4.7),(c[0],c[1]-4.7),(c[0]-5.4,c[1])],fc=INK,ec='none',zorder=27)); D.ax.add_patch(Circle(c,3.7,fc='white',ec=INK,lw=.25*MM,zorder=28)); T(*c,'A',F(3.2),'center',w='bold',z=29)
def ARS01():
    lembar('SITUASI TAPAK,\nINTENSITAS & POTONGAN','ARS-01','02'); n=tapak(); label_tapak(); data_tapak(); potongan()
    # rujukan ARS-07
    geo(SBOX(*f(9.6,63.5),*f(-3.4,93.0)),'none',ORG,.35,32,'SIMBOL',(0,(6,3))); rujuk((f(-6.6,0)[0]-1.5+1.5,f(0,99.5)[1]),(f(-3.4,0)[0],f(0,93.0)[1])); 
    q=f(*Z['sumur']); D.ax.add_patch(Circle(q,8.0,fill=False,ec=ORG,lw=.35*MM,ls=(0,(6,3)),zorder=32)); rujuk((f(218.24,0)[0],f(0,28.2)[1]),(q[0]-3.6,q[1]-7.1))
    rujuk((f(153.2,0)[0],f(0,76.5)[1]))
    print('pohon',n)
if __name__=='__main__': ARS01(); simpan('ARS-01','ARS-01 SITUASI')
