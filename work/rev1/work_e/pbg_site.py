# Siteplan PBG — versi clean (tanpa bayangan/pohon/rumput), LOD 400, A1 1:500
import sys, math, datetime
sys.path.insert(0,'/home/claude/work_e')
_src=open('/home/claude/work_e/make.py').read(); _src=_src[:_src.index('# ======================= PDF')]
exec(_src)
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Rectangle, Circle, Arc
from matplotlib.backends.backend_pdf import PdfPages
from shapely.geometry import Polygon as SPoly, Point as SPt, box as sbox
import style as S
PEN=S.PEN; INK='#000'; G1_='#bdbdbd'; G2_='#9a9a9a'; G3_='#d6d6d6'
MM=72/25.4
A1=(841/25.4,594/25.4); SC=500.0; K=1000/SC          # 1 m = 2 mm
fig=plt.figure(figsize=A1)
pax=fig.add_axes([0,0,1,1]); pax.set_xlim(0,841); pax.set_ylim(0,594); pax.axis('off')
# ---------- area gambar ----------
XMIN,XMAX=-349.0,11.0; YMIN,YMAX=-26.0,200.0          # koordinat plot (x=-u, y=v), meter
X0mm,Y0mm=13.0,70.0
ax=fig.add_axes([X0mm/841,Y0mm/594,(XMAX-XMIN)*K/841,(YMAX-YMIN)*K/594]); ax.set_xlim(XMIN,XMAX); ax.set_ylim(YMIN,YMAX); ax.set_aspect('equal'); ax.axis('off')
def PP(g): return [l2p(x,y) for x,y in g.exterior.coords]
def gl(g): return [x for x in getattr(g,'geoms',[g]) if x.geom_type=='Polygon' and x.area>0.05]
def SH(x): return S.holed(x,lambda a,b:l2p(a,b)) if len(x.interiors) else PP(x)
def poly(g,lw=PEN['s'],fc='none',ec=INK,z=5,ls='solid'):
    for x in gl(g):
        for ring in [x.exterior]+list(x.interiors):
            ax.add_patch(MPoly([l2p(a,b) for a,b in ring.coords],closed=True,fc=fc if ring is x.exterior else 'none',ec=ec,lw=lw,zorder=z,ls=ls))
def hatch(g,ang,sp,c=G1_,z=2,lw=PEN['hh']):
    for x in gl(g): S.lines(ax,SH(x),ang,sp,lw=lw,c=c,z=z)
def dots(g,sp,c=G2_,s=0.35,z=2,seed=1):
    for x in gl(g): S.stipple(ax,SH(x),sp=sp,s=s,seed=seed,z=z,c=c)
def T(xy,t,fs=5.2,ha='center',va='center',rot=0,w='normal',z=9,bg=True,c=INK):
    ax.text(*xy,t,fontsize=fs,ha=ha,va=va,rotation=rot,weight=w,zorder=z,color=c,linespacing=1.25,
            bbox=dict(fc='white',ec='none',pad=0.25) if bg else None)
def dim(p0,p1,t,off=0.0,fs=4.6,z=8):
    a=np.array(l2p(*p0),float); b=np.array(l2p(*p1),float); d=b-a; L=np.linalg.norm(d)
    if L<1e-6: return
    n=np.array([-d[1],d[0]])/L; a2=a+n*off; b2=b+n*off
    ax.plot(*zip(a2,b2),c=INK,lw=PEN['hh'],zorder=z)
    for q,q0 in ((a2,a),(b2,b)):
        if off: ax.plot(*zip(q0+n*np.sign(off)*0.8,q+n*np.sign(off)*0.8),c=INK,lw=PEN['hh'],zorder=z)
        u_=d/L; tk=(u_+n)*0.7; ax.plot([q[0]-tk[0],q[0]+tk[0]],[q[1]-tk[1],q[1]+tk[1]],c=INK,lw=PEN['s'],zorder=z)
    ang=math.degrees(math.atan2(d[1],d[0])); ang=ang-180 if ang>90 else (ang+180 if ang<=-90 else ang)
    m=(a2+b2)/2+n*0.9*(1 if off>=0 else -1)
    ax.text(*m,t,fontsize=fs,ha='center',va='center',rotation=ang,zorder=z+0.5,bbox=dict(fc='white',ec='none',pad=0.12))
def f2(x): return f'{x:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
def lev(u,v,t,fs=4.6):
    x,y=l2p(u,v); ax.add_patch(MPoly([(x,y),(x-0.9,y+1.5),(x+0.9,y+1.5)],closed=True,fc='white',ec=INK,lw=PEN['s'],zorder=9))
    ax.plot([x-1.4,x+5.5],[y,y],c=INK,lw=PEN['hh'],zorder=9); ax.text(x+1.3,y+0.3,t,fontsize=fs,va='bottom',zorder=9.1)

# ---------- konteks luar ----------
for g,ls in ((CTX['jalan'],'solid'),):
    gg=g.intersection(sbox(-11,-30,0,215)); poly(gg,lw=PEN['s'],z=3); dots(gg,0.9,c=G1_,s=0.25,z=2)
sal=CTX['sal'].intersection(sbox(-3,-30,0,215)); poly(sal,lw=PEN['hh'],ec=G2_,z=3); S.water(ax,PP(sal),sp=1.6,z=2,c=G3_)
ax.plot(*zip(l2p(CLX,-26),l2p(CLX,215)),c=G2_,lw=PEN['hh'],ls=(0,(12,3,2,3)),zorder=3)
T(l2p(CLX,175),'JALAN RAYA  (as jalan CL +52,575)',fs=5.6,rot=90); T(l2p(-1.35,120),'saluran',fs=4.2,rot=90,c='#666')
poly(JEMB,lw=PEN['m'],fc='white',z=5); hatch(JEMB,0,0.6,c=G1_,z=5.1)
for vv in (JB0,JB1): ax.plot(*zip(l2p(XS+FR,vv),l2p(0,vv)),c=INK,lw=PEN['b'],zorder=5.2)
T(l2p(-1.5,VC),'JEMBATAN\nPLAT BETON',fs=3.6,rot=90)
# ---------- batas persil, strip, GSB ----------
ax.add_patch(MPoly(PP(SITE),closed=True,fill=False,ec=INK,lw=PEN['xx'],ls=(0,(14,2,2,2,2,2)),zorder=7))
for x in gl(PAGAR): ax.add_patch(MPoly(PP(x),closed=True,fc=INK,ec=INK,lw=PEN['hh'],zorder=7.2))
poly(SAL_K,lw=PEN['hh'],ec=G2_,z=4); poly(PED,lw=PEN['hh'],ec=G2_,z=4); hatch(PED,0,1.0,c=G3_,z=3); hatch(PED,90,1.0,c=G3_,z=3)
gsb_line=[l2p(P['GSB'],-2),l2p(P['GSB'],205)]
ax.plot(*zip(*gsb_line),c=INK,lw=PEN['s'],ls=(0,(18,3,2,3)),zorder=6.5)
T(l2p(P['GSB']+1.2,40),'GARIS SEMPADAN BANGUNAN (GSB) 12,00 m',fs=4.4,rot=90)
# ---------- RTH ----------
dots(green,2.2,c='#c4c4c4',s=0.5,z=1.5,seed=3)
# ---------- perkerasan ----------
pav_r=RIGID.difference(built); dots(pav_r,1.1,c=G1_,s=0.3,z=2,seed=5); poly(pav_r.intersection(INNER).buffer(0),lw=PEN['hh'],ec=G2_,z=2.5)
asp=ASPAL.difference(built); dots(asp,0.5,c=G2_,s=0.22,z=2,seed=6); poly(asp,lw=PEN['hh'],ec=G2_,z=2.5)
for g in gl(PAVM): hatch(g,0,0.5,c=G3_,z=2); hatch(g,90,1.0,c=G3_,z=2)
for g in gl(PAVMO): hatch(g,45,0.7,c=G3_,z=2)
poly(PEDW,lw=PEN['hh'],ec=G2_,z=2.5); hatch(PEDW,0,0.8,c=G3_,z=2); hatch(PEDW,90,0.8,c=G3_,z=2)
poly(GATE_APRON,lw=PEN['hh'],ec=G2_,z=2.5)
# saluran jalan pabrik
for g in gl(SALJ): poly(g,lw=PEN['hh'],ec=G2_,z=4); hatch(g,90,0.6,c=G3_,z=3.9)
ax.plot(*zip(l2p(P['GATE_D'],VC),l2p(other['hh'][0],VC)),c=G2_,lw=PEN['hh'],ls=(0,(6,4)),zorder=4)
# ---------- jeda api ----------
for x in units:
    if not x.get('arsir'): continue
    g=R(x['u0'],x['u1'],x['v0'],x['v1']); hatch(g,45,0.9,c=G3_,z=2.2); hatch(g,-45,0.9,c=G3_,z=2.2)
    for fl in fire_lane(x): poly(fl,lw=PEN['s'],ls=(0,(5,2)),z=5)
    uc=(x['u0']+x['u1'])/2; vc=(x['v0']+x['v1'])/2
    T(l2p(uc,vc),f"JEDA API {x['u1']-x['u0']:.0f} m\nGRASS BLOCK (RTH)\njalur damkar 6 m + T",fs=4.0,rot=90)
# ---------- gudang ----------
for x in units:
    if x.get('arsir'): continue
    g=R(x['u0'],x['u1'],x['v0'],x['v1']); lab=f"{x['blok']}{x['no']}"
    hatch(g,0,1.0,c='#cfcfcf',z=2.6)
    ax.add_patch(MPoly(PP(g),closed=True,fill=False,ec=INK,lw=PEN['b'],zorder=6))
    uc=(x['u0']+x['u1'])/2
    ax.plot(*zip(l2p(uc,x['v0']),l2p(uc,x['v1'])),c=INK,lw=PEN['hh'],ls=(0,(14,3,2,3)),zorder=6)       # bubungan
    vd=x['v1'] if x['blok']=='A' else x['v0']; vb=x['v0'] if x['blok']=='A' else x['v1']; sg=1 if x['blok']=='A' else -1
    # kolom @6 m + umpak, kolom angin
    nb=int(round((x['v1']-x['v0'])/6))
    for k in range(nb+1):
        vv=x['v0']+6*k
        for uu in (x['u0'],x['u1']):
            px,py=l2p(uu,vv); ax.add_patch(Rectangle((px-0.3,py-0.3),0.6,0.6,fc=INK,ec='none',zorder=6.5))
    for uu in (x['u0']+6,x['u1']-6):
        for vv in (x['v0'],x['v1']):
            px,py=l2p(uu,vv); ax.add_patch(Rectangle((px-0.3,py-0.3),0.6,0.6,fc=INK,ec='none',zorder=6.5))
    # pintu geser 11 m + kanopi 4 m + pintu darurat
    ax.plot(*zip(l2p(x['u0']+6,vd),l2p(x['u1']-6,vd)),c='white',lw=PEN['b']*1.6,zorder=6.6,solid_capstyle='butt')
    ax.plot(*zip(l2p(x['u0']+6,vd+sg*0.35),l2p(x['u1']-6,vd+sg*0.35)),c=INK,lw=PEN['s'],zorder=6.7)
    ax.add_patch(MPoly(PP(R(x['u0']+4,x['u1']-4,vd,vd+sg*4)),closed=True,fill=False,ec=INK,lw=PEN['hh'],ls=(0,(4,2)),zorder=6.7))
    ax.plot(*zip(l2p(uc-0.5,vb),l2p(uc+0.5,vb)),c='white',lw=PEN['b']*1.6,zorder=6.6,solid_capstyle='butt')
    # label
    bx,by=l2p(uc,vd-sg*6.5); ax.add_patch(Circle((bx,by),2.6,fc='white',ec=INK,lw=PEN['s'],zorder=9)); ax.text(bx,by,lab,fontsize=5.6,weight='bold',ha='center',va='center',zorder=9.1)
    L_=x['v1']-x['v0']
    T(l2p(uc,(x['v0']+x['v1'])/2),f"{FUNC.get(lab,'GUDANG')}\n23,00 × {f2(L_)}  =  {f2(23*L_)[:-3]} m²\nportal WF @ 6,00 m  •  1 lantai\n±0,00 = +53,075",fs=4.3,rot=90)
# firewall (batas antar unit bersebelahan)
for bl in 'AB':
    us=[x for x in units if x['blok']==bl and not x.get('arsir')]
    for a,b in zip(us[:-1],us[1:]):
        if abs(a['u1']-b['u0'])<1e-6:
            v1=min(a['v1'],b['v1']) if bl=='B' else a['v1']
            ax.plot(*zip(l2p(a['u1'],a['v0']),l2p(a['u1'],v1)),c=INK,lw=PEN['xx']*1.3,zorder=6.8,solid_capstyle='butt')
# ---------- bangunan penunjang ----------
small=[(kantor,'KANTOR 3 LANTAI\n12,00 × 15,00\nlantai +0,15  •  KLB 540 m²'),(mess,'MESS KARYAWAN\n2 LANTAI\n8,00 × 24,00'),(musholla,'MUSHOLLA\n6,00 × 8,00'),
       (toilet,'WC + WUDHU 6 × 4'),(tumum,'WC 6 × 3'),(pos,'POS JAGA\n5 × 5'),(gardu,'GARDU PLN\n+ LVMDP\n4 × 10'),(genset,'GENSET\n6 × 8'),
       (util_gwt,'R. POMPA'),(util_ipal,'TPS'),(tpsb3,'TPS B3')]
for g,lab in small:
    ax.add_patch(MPoly(PP(g),closed=True,fc='white',ec=INK,lw=PEN['b'],zorder=6)); hatch(g,45,0.8,c='#c8c8c8',z=6.05)
    c=g.centroid; b=g.bounds; tall=(b[3]-b[1])>(b[2]-b[0])*1.4
    T(l2p(c.x,c.y),lab,fs=3.8 if (b[2]-b[0])*(b[3]-b[1])<40 else 4.4,rot=90 if tall else 0,z=9)
for g,lab in ((gwt_ug,'GWT HIDRAN\n(bawah tanah)'),(ipal_ug,'IPAL BIOTECH\n(bawah tanah)')):
    ax.add_patch(MPoly(PP(g),closed=True,fill=False,ec=INK,lw=PEN['s'],ls=(0,(3,2)),zorder=6)); c=g.centroid; T(l2p(c.x,c.y),lab,fs=3.6)
# parkir
nm=0
for g in gl(PAVMO):
    poly(g,lw=PEN['hh'],z=5); b_=g.bounds
    for uu in np.arange(b_[0],b_[2]+0.01,0.75): ax.plot(*zip(l2p(uu,b_[1]),l2p(uu,b_[3])),c=G2_,lw=PEN['hh'],zorder=5)
    nr=max(1,round((b_[3]-b_[1])/2.0)); nm+=int((b_[2]-b_[0])/0.75+1e-6)*nr
    if nr>1: ax.plot(*zip(l2p(b_[0],(b_[1]+b_[3])/2),l2p(b_[2],(b_[1]+b_[3])/2)),c=INK,lw=PEN['hh'],zorder=5)
nc=0
for g in gl(PAVM):
    poly(g,lw=PEN['s'],z=5); b_=g.bounds
    if b_[2]-b_[0]>b_[3]-b_[1]:
        for uu in np.arange(b_[0],b_[2]+0.01,2.5): ax.plot(*zip(l2p(uu,b_[1]),l2p(uu,b_[3])),c=INK,lw=PEN['hh'],zorder=5)
        nc+=int((b_[2]-b_[0])/2.5+1e-6)
    else:
        for vv in np.arange(b_[1],b_[3]+0.01,2.5): ax.plot(*zip(l2p(b_[0],vv),l2p(b_[2],vv)),c=INK,lw=PEN['hh'],zorder=5)
        nc+=int((b_[3]-b_[1])/2.5+1e-6)
mo=other['motor']; pk=other['parkir']
T(l2p((mo[0]+mo[1])/2,(mo[2]+mo[3])/2),f'PARKIR MOTOR ±{nm} unit\n(stall 0,75 × 2,00)',fs=4.0,rot=90)
T(l2p((pk[0]+pk[1])/2,(pk[2]+pk[3])/2),f'PARKIR MOBIL  2,50 × 5,00',fs=4.0,rot=90)
T(l2p(20,137.5),f'PARKIR MOBIL — total {nc} slot',fs=4.0)
T(l2p(14,105),'JALUR KARYAWAN 6,00 (2 arah)',fs=4.0,rot=90)
T(l2p(20,132),'lorong parkir 6,00',fs=3.6)
T(l2p(32,100),'jalur damkar 6,00',fs=3.6,rot=90)
# ---------- gerbang ----------
ax.plot(*zip(l2p(GD,G0),l2p(GD,GS)),c=INK,lw=PEN['s'],ls=(0,(3,1.5)),zorder=7.4)
ax.plot(*zip(l2p(GD+0.6,G0),l2p(GD+0.6,G0-P['GATE_SL'])),c=INK,lw=PEN['hh'],ls=(0,(1.5,1)),zorder=7.4)
for q in [(GD,G0),(GD,GS),(GD,G1),(GD,CK0),(GD,CK1),(0,CK0),(0,CK1)]:
    px,py=l2p(*q); ax.add_patch(Rectangle((px-0.3,py-0.3),0.6,0.6,fc=INK,zorder=7.5))
ax.add_patch(Arc(l2p(GD,G1),2*P['GATE_SW'],2*P['GATE_SW'],theta1=180,theta2=270,lw=PEN['hh'],zorder=7.4))
T(l2p(GD/2,VC+3.5),'CERUK / AREA TUNGGU\n10,00 × 16,00',fs=3.8)
T(l2p(GD+2.6,VC-1.5),'PINTU GESER 11,00\n+ SWING 1,20',fs=3.4,rot=90)
# ---------- jalan pabrik + hammerhead ----------
T(l2p(150,VC),'JALAN AKSES PABRIK 16,00 m — rigid beton K-350 t=25 cm + U-ditch 60×60 kiri-kanan  •  −0,50 (+52,575)',fs=5.0)
hh=other['hh']
for g in gl(HH.difference(R(hh[0]-0.01,hh[1]+0.01,P['V_R0'],P['V_R1']))): poly(g,lw=PEN['m'],z=5.5)
T(l2p((hh[0]+hh[1])/2,(hh[2]+P['V_R0'])/2),'HAMMERHEAD\n40 × 8',fs=3.8,rot=90)
# ---------- hidran & PJU ----------
HYD=[(uu,P['V_R0']-1.2) for uu in (60,140,220,300)]+[(uu,P['V_R1']+1.2) for uu in (100,180,260)]+[(30,60),(30,84)]
for (uu,vv) in HYD:
    px,py=l2p(uu,vv); ax.add_patch(Circle((px,py),1.2,fc='white',ec=INK,lw=PEN['s'],zorder=8)); ax.text(px,py,'H',fontsize=3.6,ha='center',va='center',zorder=8.1)
bnds=sorted(set([x['u0'] for x in units if not x.get('arsir')]))
for uu in bnds[::2]:
    for vv in (P['V_R0']+1.0,P['V_R1']-1.0):
        px,py=l2p(uu,vv); ax.add_patch(Circle((px,py),0.55,fc=INK,zorder=8))
# ---------- elevasi ----------
lev(20,66,'−0,50 (+52,575)'); lev(60,40,'±0,00 = +53,075')
lev(26,30,'−0,40 (+52,675)')
# ---------- dimensi ----------
uA=[x for x in units if x['blok']=='A']; uB=[x for x in units if x['blok']=='B']
dim((0,-6),(P['GSB'],-6),'12,00',off=0); dim((P['GSB'],-6),(P['U0'],-6),f2(P['U0']-P['GSB']))
for x in uA: dim((x['u0'],-6),(x['u1'],-6),f2(x['u1']-x['u0']))
dim((uA[-1]['u1'],-6),(hh[0],-6),f2(hh[0]-uA[-1]['u1']),fs=3.6); dim((hh[0],-6),(hh[1],-6),'8,00',fs=3.6)
dim((0,-14),(uA[-1]['u1'],-14),'GUDANG BLOK A: '+f2(uA[-1]['u1']-0)+' dari pagar depan',fs=4.6)
for x in uB:
    yv=max(x['v1'] for x in uB)+14
for x in uB: dim((x['u0'],x['v1']+3),(x['u1'],x['v1']+3),f2(x['u1']-x['u0']),fs=4.0)
UD=P['U0']-2.5
chain=[(0,P['V_SB0'],'2,50'),(P['V_SB0'],P['V_SB1'],'60,00'),(P['V_R0'],P['V_R1'],'16,00'),(P['V_NB0'],uB[0]['v1'],f2(uB[0]['v1']-uB[0]['v0']))]
for a,b,t in chain: dim((UD,a),(UD,b),t)
for x in uB: dim((x['u0']+3,x['v0']),(x['u0']+3,x['v1']),f2(x['v1']-x['v0']),fs=4.0)
dim((0,CK0-2),(GD,CK0-2),'10,00',fs=3.8); dim((-4.5,JB0),(-4.5,JB1),'16,00',fs=3.8); dim((XS,CK1+6),(0,CK1+6),'3,00',fs=3.6)
k_=other['kantor']; dim((k_[1],k_[2]-2),(P['U0'],k_[2]-2),'6,00',fs=3.8); dim((k_[0],k_[3]+1.2),(k_[1],k_[3]+1.2),'12,00',fs=3.8)
dim((k_[0]-1.2,k_[2]),(k_[0]-1.2,k_[3]),'15,00',fs=3.8)
ms=other['mess']; dim((ms[0],ms[2]-2),(ms[1],ms[2]-2),'8,00',fs=3.8); dim((0,ms[2]+4),(ms[0],ms[2]+4),'12,00',fs=3.8)
mu=other['musholla']; dim((mu[0]-1.2,mu[2]),(mu[0]-1.2,mu[3]),'8,00',fs=3.6)
# panjang sisi persil (dari koordinat UTM)
LOCs=list(SITE.exterior.coords)[:-1]
for i,(a,b) in enumerate(zip(LOCs,LOCs[1:]+LOCs[:1])):
    E0,N0=l2u(*a); E1_,N1=l2u(*b); L=math.hypot(E1_-E0,N1-N0)
    if L<3: continue
    m=((a[0]+b[0])/2,(a[1]+b[1])/2); c=SITE.centroid; d=np.array(m)-np.array([c.x,c.y]); d=d/np.linalg.norm(d)
    off_=7 if abs(d[0])>0.9 and m[0]<50 else 4
    px,py=l2p(m[0]+d[0]*off_,m[1]+d[1]*off_)
    dx,dy=np.subtract(l2p(*b),l2p(*a)); ang=math.degrees(math.atan2(dy,dx)); ang=ang-180 if ang>90 else (ang+180 if ang<=-90 else ang)
    ax.text(px,py,f2(L)+' m',fontsize=5.4,weight='bold',ha='center',va='center',rotation=ang,zorder=9)
# titik batas
PTS=[(i+1,a) for i,a in enumerate(LOCs)]
for i,a in PTS:
    px,py=l2p(*a); ax.add_patch(Circle((px,py),0.9,fc='white',ec=INK,lw=PEN['m'],zorder=9.5))
    c=SITE.centroid; d=np.array(a)-np.array([c.x,c.y]); d=d/np.linalg.norm(d); qx,qy=l2p(a[0]+d[0]*3.5,a[1]+d[1]*3.5)
    ax.text(qx,qy,f'P{i}',fontsize=5.4,weight='bold',ha='center',va='center',zorder=9.6)
# potongan / keterangan
T(l2p(200,-20),'STRIP KELILING 2,50 m: pagar tembok h 2,40 + saluran U-ditch 40×40 + pedestrian paving (detail ARS-03)',fs=4.2,bg=False)
# ---------- utara + skala (di area kosong) ----------
nu=float(np.array([0,1])@ux); nv_=float(np.array([0,1])@vy); nd=np.array([-nu,nv_]); nd/=np.linalg.norm(nd)
cx,cy=l2p(110,182)
ax.add_patch(Circle((cx,cy),7,fill=False,ec=INK,lw=PEN['s'],zorder=9))
ax.add_patch(MPoly([(cx+nd[0]*7,cy+nd[1]*7),(cx-nd[1]*2.2,cy+nd[0]*2.2),(cx-nd[0]*4,cy-nd[1]*4)],closed=True,fc=INK,zorder=9.1))
ax.add_patch(MPoly([(cx+nd[0]*7,cy+nd[1]*7),(cx+nd[1]*2.2,cy-nd[0]*2.2),(cx-nd[0]*4,cy-nd[1]*4)],closed=True,fc='white',ec=INK,lw=PEN['s'],zorder=9.1))
ax.text(cx+nd[0]*10,cy+nd[1]*10,'U',fontsize=8,weight='bold',ha='center',va='center',zorder=9)
sx,sy=l2p(30,176)
for i,(a,b) in enumerate(((0,10),(10,20),(20,30),(30,40),(40,50))):
    ax.add_patch(Rectangle((sx-b,sy),b-a,1.2,fc=INK if i%2==0 else 'white',ec=INK,lw=PEN['hh'],zorder=9))
for t in (0,10,20,30,40,50): ax.text(sx-t,sy-1.5,str(t),fontsize=4.2,ha='center',va='top',zorder=9)
ax.text(sx-25,sy+3,'SKALA 1 : 500  (meter)',fontsize=5,ha='center',zorder=9)

# ======================= KOP KANAN (standar PBG) =======================
KX0,KX1=736.0,831.0
pax.add_patch(Rectangle((10,10),821,574,fill=False,ec=INK,lw=1.2))
pax.add_patch(Rectangle((KX0,10),KX1-KX0,574,fill=False,ec=INK,lw=0.9))
pax.add_patch(Rectangle((12,12),KX0-14,570,fill=False,ec=INK,lw=0.35))
y=[584]
def sec(h,title=None):
    y0=y[0]-h; pax.plot([KX0,KX1],[y0,y0],c=INK,lw=0.6)
    if title: pax.text(KX0+2,y[0]-2.5,title,fontsize=5.2,color='#555',va='top')
    y[0]=y0; return y0
# logo & perencana
y0=sec(34); S.logo(pax,KX0+4,y0+16,52)
pax.text(KX0+4,y0+11,'PT SELARAS ADHI PERKASA',fontsize=8,weight='bold'); pax.text(KX0+4,y0+5,'Konsultan Perencana — Sipil • Struktur Baja • Arsitektur • ME',fontsize=4.6,color='#333')
y0=sec(24,'PROYEK'); pax.text(KX0+4,y0+12,'PEMBANGUNAN GUDANG &\nREPACKING INScom®',fontsize=8.2,weight='bold',va='center',linespacing=1.3)
y0=sec(20,'PEMILIK / PEMOHON'); pax.text(KX0+4,y0+8,'INScom®  (PT … — nama badan hukum\nmengikuti akta / NIB)',fontsize=6.2,weight='bold',va='center',linespacing=1.3)
y0=sec(24,'LOKASI'); pax.text(KX0+4,y0+11,'Desa Mojowiryo, Kec. Kemlagi,\nKab. Mojokerto, Jawa Timur\nUTM 49S  E 649.896  N 9.179.800 (titik SE)',fontsize=5.8,va='center',linespacing=1.35)
# data tapak
y0=sec(62,'DATA TAPAK & INTENSITAS (Perda Kab. Mojokerto 9/2012)')
rows=[('Luas lahan (ukur)',f'{f2(A_SITE)} m²'),('Luas lantai dasar (KDB)',f'{f2(A_BLD)} m²'),('KDB  (maks 60%)',f'{KDB*100:.1f} %'),
      ('Luas lantai total (KLB)',f'{f2(KLB*A_SITE)} m²'),('KLB  (maks 7,0)',f'{KLB:.2f}'),('RTH / KDH  (min 20%)',f'{KDH*100:.1f} %'),
      ('Perkerasan',f'{f2(A_PAV)} m²'),('GSB jalan',f'12,00 m'),('Jumlah lantai','gudang 1 • kantor 3 • mess 2'),('Tinggi maks','bubungan gudang +10,56')]
for i,(a,b) in enumerate(rows):
    yy=y0+55-i*5.2; pax.text(KX0+3,yy,a,fontsize=5.4,va='center'); pax.text(KX1-3,yy,b,fontsize=5.4,va='center',ha='right',weight='bold')
    pax.plot([KX0+2,KX1-2],[yy-2.6,yy-2.6],c='#ccc',lw=0.3)
# legenda
y0=sec(92,'LEGENDA')
def lg(i,kind,t):
    col=i%2; row=i//2; x=KX0+3+col*46; yy=y0+84-row*7.2
    r=[(x,yy-2),(x+8,yy-2),(x+8,yy+2),(x,yy+2)]
    if kind=='batas': pax.plot([x,x+8],[yy,yy],c=INK,lw=PEN['xx'],ls=(0,(6,1,1,1,1,1)))
    elif kind=='gsb': pax.plot([x,x+8],[yy,yy],c=INK,lw=PEN['s'],ls=(0,(8,2,1,2)))
    elif kind=='pagar': pax.add_patch(Rectangle((x,yy-0.4),8,0.8,fc=INK))
    elif kind=='fw': pax.plot([x,x+8],[yy,yy],c=INK,lw=PEN['xx']*1.3)
    elif kind=='kol': pax.add_patch(Rectangle((x+3.5,yy-0.6),1.2,1.2,fc=INK))
    elif kind=='kan': pax.add_patch(Rectangle((x,yy-2),8,4,fill=False,ec=INK,lw=PEN['hh'],ls=(0,(3,1.5))))
    elif kind=='H': pax.add_patch(Circle((x+4,yy),2,fc='white',ec=INK,lw=PEN['s'])); pax.text(x+4,yy,'H',fontsize=4,ha='center',va='center')
    elif kind=='pju': pax.add_patch(Circle((x+4,yy),1,fc=INK))
    else:
        pax.add_patch(MPoly(r,closed=True,fc='white',ec=INK,lw=PEN['hh']))
        if kind=='atap': S.lines(pax,r,0,1.0,c='#bbb')
        if kind=='beton': S.stipple(pax,r,sp=0.9,s=0.35,c=G1_)
        if kind=='aspal': S.stipple(pax,r,sp=0.45,s=0.25,c=G2_)
        if kind=='pav': S.lines(pax,r,0,0.6,c='#bbb'); S.lines(pax,r,90,1.2,c='#bbb')
        if kind=='gb': S.lines(pax,r,45,1.0,c='#bbb'); S.lines(pax,r,-45,1.0,c='#bbb')
        if kind=='rth': S.stipple(pax,r,sp=1.6,s=0.5,c='#bbb')
        if kind=='bang': S.lines(pax,r,45,0.9,c='#bbb')
        if kind=='sal': S.water(pax,r,sp=1.4,c='#bbb')
    pax.text(x+10,yy,t,fontsize=4.8,va='center')
for i,(k,t) in enumerate([('batas','Batas persil (ukur)'),('gsb','Garis sempadan bangunan'),('pagar','Pagar tembok h 2,40'),('fw','Firewall bata + parapet'),
                          ('kol','Kolom WF / umpak @6 m'),('kan','Kanopi loading 4 m'),('atap','Atap seng gudang'),('bang','Bangunan penunjang'),
                          ('beton','Rigid beton K-350'),('aspal','Aspal jalur karyawan'),('pav','Paving parkir/pedestrian'),('gb','Grass block jeda api'),
                          ('rth','RTH / taman'),('sal','Saluran'),('H','Hidran halaman'),('pju','PJU tenaga surya')]):
    lg(i,k,t)
# catatan
y0=sec(66,'CATATAN')
pax.text(KX0+3,y0+60,('1. Ukuran dalam meter; elevasi relatif peil ±0,00 = +53,075\n   (CL jalan raya +52,575 + 0,50).\n'
                      '2. Batas & luas dari gambar ukur lahan (UTM WGS84 49S).\n'
                      '3. GSB 12 m, KDB/KLB/KDH sesuai Perda 9/2012 — final ikut KKPR/KRK.\n'
                      '4. Jarak antar massa & akses damkar: Permen PU 26/PRT/M/2008\n   (jeda api 12 m tiap 4 unit, jalur damkar 6 m, hammerhead 40×8).\n'
                      '5. Gudang: portal baja WF bentang 23 m @6 m, firewall antar unit,\n   sprinkler + hidran + GWT.\n'
                      '6. Pos jaga di GSB & jembatan di atas saluran: perlu persetujuan\n   KRK / izin pemanfaatan saluran.\n'
                      '7. Drainase: U-ditch keliling & jalan → outlet saluran depan;\n   sumur resapan / kolam retensi ikut perhitungan drainase.'),
         fontsize=4.7,va='top',linespacing=1.4)
# koordinat
y0=sec(40,'KOORDINAT TITIK BATAS (UTM 49S)')
pax.text(KX0+4,y0+33,'TITIK',fontsize=4.8,weight='bold'); pax.text(KX0+30,y0+33,'X / EASTING',fontsize=4.8,weight='bold'); pax.text(KX0+62,y0+33,'Y / NORTHING',fontsize=4.8,weight='bold')
for i,a in PTS:
    E,N=l2u(*a); yy=y0+33-i*4.6
    pax.text(KX0+4,yy,f'P{i}',fontsize=4.8); pax.text(KX0+30,yy,f'{E:,.3f}'.replace(',','.'),fontsize=4.8); pax.text(KX0+62,yy,f'{N:,.3f}'.replace(',','.'),fontsize=4.8)
# revisi
y0=sec(22,'REVISI')
for i,(r,d,t) in enumerate([('0','03-12-2026','Untuk pengajuan PBG (draft)'),('-','',''),('-','','')]):
    yy=y0+14-i*4.6; pax.text(KX0+4,yy,r,fontsize=4.8); pax.text(KX0+12,yy,d,fontsize=4.8); pax.text(KX0+36,yy,t,fontsize=4.8)
# tanda tangan
y0=sec(40,'PENGESAHAN')
for i,t in enumerate(['PEMOHON','PERENCANA\n(PJ / SKK Arsitek)','DIPERIKSA\n(DPUPR / TPA)']):
    x=KX0+2+i*31; pax.text(x+14.5,y0+33,t,fontsize=4.4,ha='center',va='top',linespacing=1.2); pax.plot([x+3,x+26],[y0+7,y0+7],c=INK,lw=0.4)
    pax.text(x+14.5,y0+4,'( ………………… )',fontsize=4.2,ha='center')
    if i: pax.plot([x,x],[y0,y0+40],c=INK,lw=0.4)
# judul
y0=sec(y[0]-10)
pax.text(KX0+3,y0+y[0]-y0+26 if False else 70,'',fontsize=1)
pax.text(KX0+3,y0+(y[0]-y0) if False else 58,'JUDUL GAMBAR',fontsize=5.2,color='#555')
pax.text(KX0+3,50,'RENCANA TAPAK\n(SITEPLAN) — LOD 400',fontsize=9.5,weight='bold',va='center',linespacing=1.3)
pax.plot([KX0,KX1],[38,38],c=INK,lw=0.6)
for i,(a,b) in enumerate([('SKALA','1 : 500'),('KERTAS','A1'),('NO. GAMBAR','ARS-01'),('LEMBAR','01')]):
    x=KX0+i*23.75; pax.text(x+2,35,a,fontsize=4.4,color='#555',va='top'); pax.text(x+2,22,b,fontsize=8.5 if i==2 else 7.5,weight='bold',va='center')
    if i: pax.plot([x,x],[10,38],c=INK,lw=0.5)
OUT_='/home/claude/work_e/out'
with PdfPages(f'{OUT_}/Siteplan PBG Mojowiryo A1 LOD400.pdf') as pdf: pdf.savefig(fig)
fig.savefig(f'{OUT_}/siteplan_pbg_preview.png',dpi=60)
print('ok', nm, nc)
