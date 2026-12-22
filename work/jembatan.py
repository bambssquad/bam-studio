"""STR-01 DETAIL JEMBATAN — LOD 400 (A1). Basis: CAD JEMBATAN1/2 (Bam) + lembar 4 (Rev-66 SHIFT6/K2030).
Satuan model meter; kertas mm. Semua dimensi struktur ikut CAD; tambahan 'praktik standar' ditandai [STD]."""
import os, ast, json, math, datetime
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon as MPoly, Circle, Arc, PathPatch
from matplotlib.backends.backend_pdf import PdfPages
import style as S
PEN=S.PEN; INK='#111'; RED='#b03030'; BLU='#1f5fa8'; STEEL='#c0392b'
CJ=json.load(open('/home/claude/work/calc_jembatan.json'))
# ---- kop dari make.py (fungsi saja, tanpa menjalankan model) ----
_src=open('/home/claude/work/make.py').read(); _tree=ast.parse(_src)
_g=dict(INK=INK,Rectangle=Rectangle,os=os,datetime=datetime,PROYEK_NAMA='PABRIK INSCOM',PEMILIK_NAMA='INScom',A_SITE=55582.837)
for nd in _tree.body:
    if isinstance(nd,ast.FunctionDef) and nd.name in ('_fit','kop_strip'): exec(compile(ast.Module([nd],[]),'make','exec'),_g)
kop_strip=_g['kop_strip']

W,H=841.0,594.0
fig=plt.figure(figsize=(W/25.4,H/25.4)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off')
X0,Y0,X1,Y1=20,10,831,584; KH=40
ax.add_patch(Rectangle((X0,Y0),X1-X0,Y1-Y0,fill=False,lw=1.6,ec=INK,zorder=20))
kop_strip(ax,X0,Y0,X1-X0,KH,'DETAIL JEMBATAN\nGAMBAR KERJA LOD 400','STR-01','SEPERTI\nTERTERA','02 / 02','A1 (841×594)',f=1.45)

# ================= primitif =================
class V:
    """transformasi model(m)->kertas(mm). brk=(e_atas,e_bawah): potong elevasi di antaranya (garis putus)."""
    def __init__(s,ox,oy,sc,brk=None): s.ox,s.oy,s.sc,s.brk=ox,oy,sc,brk
    def y(s,e):
        if s.brk and e<=s.brk[1]+1e-9: e=e+(s.brk[0]-s.brk[1])-0.45
        return s.oy+e*s.sc
    def p(s,x,e): return (s.ox+x*s.sc, s.y(e))
    def pts(s,P): return [s.p(*q) for q in P]
def poly(P,fc='none',ec=INK,lw=PEN['s'],z=5,ls='-',closed=True):
    pt=MPoly(P,closed=closed,fc=fc,ec=ec,lw=lw,zorder=z,ls=ls,joinstyle='miter'); ax.add_patch(pt); return pt
def rect(v,x0,x1,e0,e1,**kw): return poly(v.pts([(x0,e0),(x1,e0),(x1,e1),(x0,e1)]),**kw)
def line(P,c=INK,lw=PEN['s'],z=6,ls='-'): ax.plot([q[0] for q in P],[q[1] for q in P],c=c,lw=lw,zorder=z,ls=ls,solid_capstyle='butt')
def txt(x,y,t,fs=4.2,ha='center',va='center',z=9,bg=True,**kw):
    return ax.text(x,y,t,fontsize=fs,ha=ha,va=va,zorder=z,bbox=dict(fc='white',ec='none',pad=0.15) if bg else None,**kw)
def clip_to(art,pt): art.set_clip_path(pt)
def h_concrete(P,seed=1,sp=1.6,z=5.2):
    pt=poly(P,fc='white',ec='none',z=z-0.1); rng=np.random.default_rng(seed)
    xs=[q[0] for q in P]; ys=[q[1] for q in P]; n=int((max(xs)-min(xs))*(max(ys)-min(ys))/(sp*sp))+1
    X=rng.uniform(min(xs),max(xs),n); Y=rng.uniform(min(ys),max(ys),n)
    sc_=ax.scatter(X,Y,s=0.25,c='#555',zorder=z,linewidths=0); sc_.set_clip_path(pt)
    for i in range(max(1,n//6)):
        cx,cy=rng.uniform(min(xs),max(xs)),rng.uniform(min(ys),max(ys)); r=sp*0.35; a=rng.uniform(0,6.28)
        tr=MPoly([(cx+r*math.cos(a+k*2.094),cy+r*math.sin(a+k*2.094)) for k in range(3)],closed=True,fill=False,ec='#666',lw=0.25,zorder=z); ax.add_patch(tr); tr.set_clip_path(pt)
    poly(P,ec=INK,lw=PEN['m'],z=z+0.3)
def h_stone(P,seed=3,r=1.4,z=5.2):
    pt=poly(P,fc='#f4f1ea',ec='none',z=z-0.1); rng=np.random.default_rng(seed)
    xs=[q[0] for q in P]; ys=[q[1] for q in P]; y=min(ys)
    while y<max(ys)+r:
        x=min(xs)+rng.uniform(0,r)
        while x<max(xs)+r:
            rr=r*rng.uniform(0.6,1.0); e=matplotlib.patches.Ellipse((x,y),2*rr,1.5*rr,angle=rng.uniform(0,180),fill=False,ec='#555',lw=0.35,zorder=z); ax.add_patch(e); e.set_clip_path(pt)
            x+=2*r*rng.uniform(0.85,1.05)
        y+=1.5*r
    poly(P,ec=INK,lw=PEN['m'],z=z+0.3)
def h_earth(P,z=4.5,sp=1.6):
    pt=poly(P,fc='white',ec='none',z=z-0.1)
    xs=[q[0] for q in P]; ys=[q[1] for q in P]; L_=max(xs)-min(xs)+max(ys)-min(ys)
    for k in np.arange(-L_,L_,sp):
        l_,=ax.plot([min(xs)+k,min(xs)+k+L_],[min(ys),min(ys)+L_],c='#999',lw=0.3,zorder=z); l_.set_clip_path(pt)
def h_water(P,z=4.4):
    pt=poly(P,fc='#e3eef9',ec='none',z=z)
def dim(a,b,t,off=0,fs=4.0,ext=True,z=8,tick=0.9,rot=None):
    (x0,y0),(x1,y1)=a,b; dx,dy=x1-x0,y1-y0; L_=math.hypot(dx,dy); ux,uy=dx/L_,dy/L_; nx,ny=-uy,ux
    A=(x0+nx*off,y0+ny*off); B=(x1+nx*off,y1+ny*off)
    line([A,B],lw=PEN['hh'],z=z)
    if ext and off:
        line([(x0+nx*0.6*math.copysign(1,off),y0+ny*0.6*math.copysign(1,off)),(A[0]+nx*1.0*math.copysign(1,off),A[1]+ny*1.0*math.copysign(1,off))],lw=PEN['hh']*0.8,z=z)
        line([(x1+nx*0.6*math.copysign(1,off),y1+ny*0.6*math.copysign(1,off)),(B[0]+nx*1.0*math.copysign(1,off),B[1]+ny*1.0*math.copysign(1,off))],lw=PEN['hh']*0.8,z=z)
    for q in (A,B): line([(q[0]-tick*(ux+nx)*0.7,q[1]-tick*(uy+ny)*0.7),(q[0]+tick*(ux+nx)*0.7,q[1]+tick*(uy+ny)*0.7)],lw=PEN['s'],z=z)
    ang=math.degrees(math.atan2(dy,dx)) if rot is None else rot
    if ang>90.1 or ang<-89.9: ang+=180
    txt((A[0]+B[0])/2+nx*1.4,(A[1]+B[1])/2+ny*1.4,t,fs=fs,rotation=ang,z=z+0.1,bg=False)
def chain(v,xs,e,t_off=0,fs=3.8,vert=False,fmt='{:.2f}'):
    xs=sorted(xs)
    for a_,b_ in zip(xs[:-1],xs[1:]):
        if vert: dim(v.p(e,a_),v.p(e,b_),fmt.format(b_-a_).replace('.',','),off=t_off,fs=fs)
        else: dim(v.p(a_,e),v.p(b_,e),fmt.format(b_-a_).replace('.',','),off=t_off,fs=fs)
def level(x,y,t,side='r',fs=3.9):
    s=1.4; poly([(x,y),(x-s,y+s*1.4),(x+s,y+s*1.4)],fc=INK,ec=INK,lw=0.3,z=9)
    line([(x-s*1.6,y),(x+(14 if side=='r' else -14),y)],lw=PEN['hh'],z=9)
    txt(x+(2.2 if side=='r' else -2.2),y+2.6,t,fs=fs,ha='left' if side=='r' else 'right',z=9.1,bg=False)
def lead(p,q,t,fs=3.7,ha='left',c=INK):
    ax.annotate(t,xy=p,xytext=q,fontsize=fs,ha=ha,va='center',color=c,zorder=9.5,
                arrowprops=dict(arrowstyle='-',lw=PEN['hh'],color=c,shrinkA=0.5,shrinkB=0.3),bbox=dict(fc='white',ec='none',pad=0.12))
    ax.add_patch(Circle(p,0.35,fc=c,ec=c,zorder=9.6))
def ptitle(x,y,code,t,sc,fs=8.5):
    ax.add_patch(Circle((x+5,y),5,fill=False,ec=INK,lw=PEN['s'],zorder=21)); ax.text(x+5,y,code,fontsize=fs,ha='center',va='center',weight='bold',zorder=21)
    ax.text(x+13,y+1.6,t,fontsize=fs,weight='bold',va='center',zorder=21); ax.plot([x+13,x+13+len(t)*fs*0.235],[y-1.4,y-1.4],c=INK,lw=PEN['s'],zorder=21)
    ax.text(x+13,y-4.6,f'SKALA {sc}',fontsize=fs*0.68,va='center',zorder=21)
def brkmark(v,x0,x1,e):
    """garis potong (zig-zag) di elevasi e pada rentang x."""
    y=v.y(e); xa,xb=v.p(x0,e)[0],v.p(x1,e)[0]; xm=(xa+xb)/2
    line([(xa,y),(xm-1.5,y),(xm-0.6,y+2.0),(xm+0.6,y-2.0),(xm+1.5,y),(xb,y)],lw=PEN['s'],z=9)
def wf_sec(cx,ytop,sc,d=0.4,bf=0.2,tw=0.008,tf=0.013,fc=INK,z=7):
    """penampang WF (gambar potong)."""
    h,b,w,f=d*sc,bf*sc,max(tw*sc,0.35),max(tf*sc,0.45)
    P=[(cx-b/2,ytop),(cx+b/2,ytop),(cx+b/2,ytop-f),(cx+w/2,ytop-f),(cx+w/2,ytop-h+f),(cx+b/2,ytop-h+f),(cx+b/2,ytop-h),
       (cx-b/2,ytop-h),(cx-b/2,ytop-h+f),(cx-w/2,ytop-h+f),(cx-w/2,ytop-f),(cx-b/2,ytop-f)]
    return poly(P,fc=fc,ec=INK,lw=PEN['hh'],z=z)

# ================= geometri (CAD) =================
JWd=18.66; FRr=1.0; Lb=5.00; CLR=4.00; RIV=2.70
XW=-1.15; XE=XW+Lb                         # muka luar abutmen barat/timur (x = timur positif; 0 = tepi barat sungai = garis pagar batas)
TOPW=0.50; PILE=lambda xo,sg: xo+sg*0.25    # dudukan 0,50; as tiang & kolom 0,25 dari muka luar
E_DK,E_GT,E_GB,E_CAP,E_BK,E_FT,E_FB,E_PB=0.40,0.0,-0.40,-0.45,-0.85,-2.50,-2.90,-10.90
GIR=[-9.0+2.0*i for i in range(10)]        # as gelagar (CAD 9 x 2,00)
ABL=18.00                                  # panjang abutmen/pondasi plat (CAD 1,50 x 0,40 x 18,00)
POSTX=[XW+0.10+i*(Lb-0.20)/3 for i in range(4)]   # tiang railing 4 bh tiap sisi
E_BED,E_WTR=-2.00,-1.20                    # asumsi dasar & muka air sungai (cek lapangan)

def abut_sec(v,xo,sg,seed):
    """abutmen dalam potongan memanjang (A-A). xo = muka luar, sg=+1 (barat, ke timur) / -1 (timur)."""
    xp=PILE(xo,sg)
    # pondasi plat 1,50 x 0,40
    h_concrete(v.pts([(xp-0.75,E_FB),(xp+0.75,E_FB),(xp+0.75,E_FT),(xp-0.75,E_FT)]),seed=seed)
    # pasangan batu kali trapesium (atas 0,50 / bawah 1,10)
    xin_t=xo+sg*TOPW; P=[(xo-sg*0.30,E_FT),(xo+sg*0.80,E_FT),(xin_t,E_BK),(xo,E_BK)]
    h_stone(v.pts(P),seed=seed+5,r=v.sc*0.09)
    # kolom beton 25x25 dalam batu kali [CAD] + tulangan
    rect(v,xp-0.125,xp+0.125,E_FT,E_BK,fc='white',ec=INK,lw=PEN['s'],z=5.6)
    for dx in (-0.08,0.08): line([v.p(xp+dx,E_FT-0.30),v.p(xp+dx,E_BK+0.05)],c=STEEL,lw=PEN['s'],z=5.7)
    # balok kepala 50x40 [STD] + dinding kepala t=25 [STD]
    h_concrete(v.pts([(xo,E_BK),(xin_t,E_BK),(xin_t,E_CAP),(xo,E_CAP)]),seed=seed+7,sp=1.2)
    xbw0,xbw1=(xo,xo+sg*0.25)
    h_concrete(v.pts([(xbw0,E_CAP),(xbw1,E_CAP),(xbw1,E_DK-0.0),(xbw0,E_DK-0.0)]),seed=seed+9,sp=1.2)
    # tiang strauss Ø30, 8 m (dipotong)
    for (e0,e1) in ((E_FB+0.10,v.brk[0]),(v.brk[1],E_PB)):
        rect(v,xp-0.15,xp+0.15,e1,e0,fc='white',ec=INK,lw=PEN['s'],z=5.4)
        for dx in (-0.09,0.09): line([v.p(xp+dx,e1+0.05),v.p(xp+dx,e0)],c=STEEL,lw=PEN['hh'],z=5.5)
    poly([v.p(xp-0.15,E_PB),v.p(xp+0.15,E_PB),v.p(xp,E_PB-0.25)],fc='white',ec=INK,lw=PEN['s'],z=5.5)
    brkmark(v,xp-0.45,xp+0.45,v.brk[0]); brkmark(v,xp-0.45,xp+0.45,v.brk[1])
    # bantalan elastomer + plat landas
    xb=xp; rect(v,xb-0.10,xb+0.10,E_CAP,E_GB-0.016,fc='#555',ec=INK,lw=PEN['hh'],z=6.5)
    return xp

# ================= A. TAMPAK ATAS 1:100 =================
def plan_base(v,struct=False):
    # jalan raya (timur) + bahu, sungai, pagar batas, jalan akses
    poly(v.pts([(RIV+0.30,-12.2),(6.4,-12.2),(6.4,12.2),(RIV+0.30,12.2)]),fc='#efefef',ec='none',z=2)
    line([v.p(RIV+0.30,-12.2),v.p(RIV+0.30,12.2)],lw=PEN['s'],z=3)
    txt(*v.p(5.0,-5.5),'JALAN RAYA',fs=4.4,rotation=90,z=3.5)
    h_water(v.pts([(0,-12.2),(RIV,-12.2),(RIV,12.2),(0,12.2)]))
    for yy in (-11.3,11.3): txt(*v.p(RIV/2,yy),'SUNGAI\n2,70',fs=3.3,z=4.6,bg=False,color=BLU)
    poly(v.pts([(-5.4,-10.33),(0,-10.33),(0,10.33),(-5.4,10.33)]),fc='#f3f3f3',ec='none',z=2)
    for sg in (-1,1):
        rect(v,-0.12,0,sg*10.33,sg*12.2,fc='#8a8a8a',ec=INK,lw=PEN['hh'],z=4.8)
    txt(*v.p(-0.9,11.4),'pagar batas',fs=3.0,z=5)
    line([v.p(-4.0,-12.0),v.p(-4.0,12.0)],c='#777',lw=PEN['hh'],ls=(0,(8,2,1.5,2)),z=3); txt(*v.p(-4.0,-11.6),'as gerbang',fs=3.0,z=5)
    txt(*v.p(-2.6,0),'JALAN AKSES PABRIK (paving)',fs=3.6,rotation=90,z=3.5)
def deck_outline(v,dashed=False):
    # lantai 18,66 + lengkung R1 di ujung timur (20,66 di tepi jalan raya)
    th=np.linspace(0,math.pi/2,12)
    N=[(XE-FRr+FRr*math.sin(t),JWd/2+FRr-FRr*math.cos(t)) for t in th]   # dari (XE-1, 9.33) ke (XE, 10.33)
    S_=[(x,-y) for x,y in N][::-1]
    P=[(XW,-JWd/2)]+[(XE-FRr,-JWd/2)]+S_[::-1][::-1][::-1]
    P=[(XW,-JWd/2),(XE-FRr,-JWd/2)]+[(x,-y) for x,y in N]+[(XE,JWd/2+FRr)][:0]+[(x,y) for x,y in N[::-1]]+[(XW,JWd/2)]
    return poly(v.pts(P),fc='white' if not dashed else 'none',ec=INK,lw=PEN['m'] if not dashed else PEN['hh'],ls='-' if not dashed else (0,(4,2)),z=6)
def cutmark(v,p0,p1,lab,side):
    line([v.p(*p0),v.p(*p1)],c=INK,lw=PEN['s'],ls=(0,(10,2,2,2)),z=8)
    for q in (p0,p1):
        c=v.p(*q); ax.add_patch(Circle(c,2.6,fc='white',ec=INK,lw=PEN['s'],zorder=8.5)); ax.text(*c,lab,fontsize=4.2,ha='center',va='center',weight='bold',zorder=8.6)
import textwrap
FL,FD,FN=4.2,3.7,4.2            # font label / dim / catatan
def labels_col(items,xcol,ytop,ybot,fs=FL,wrap=38,ha='left'):
    """items: list of (titik_kertas, teks); leader ke kolom label dengan slot rata."""
    n=len(items); ys=np.linspace(ytop,ybot,n) if n>1 else [ytop]
    order=sorted(range(n),key=lambda i:-items[i][0][1])
    for slot,i in zip(ys,order):
        p,t=items[i]; t='\n'.join(textwrap.wrap(t,wrap))
        lead(p,(xcol,slot),t,fs=fs,ha=ha)

# ================= 1. TAMPAK ATAS 1:100 =================
vA=V(25+5.6*10,440,10.0)
plan_base(vA); deck_outline(vA)
for sg in (-1,1):
    yy=sg*(JWd/2-0.10); line([vA.p(XW+0.05,yy),vA.p(XE-FRr,yy)],lw=PEN['m'],z=7)
    for xp in POSTX[:-1]+[XE-FRr]: ax.add_patch(Circle(vA.p(xp,yy),0.45,fc=INK,ec=INK,zorder=7.1))
for xx in (XW,XE): line([vA.p(xx,-JWd/2),vA.p(xx,JWd/2)],lw=PEN['s'],z=7)
txt(*vA.p(1.35,2.5),'LANTAI JEMBATAN\nbeton t = 40 cm\nmuka +0,40',fs=FL,z=7.5)
cutmark(vA,(-5.2,GIR[6]),(6.2,GIR[6]),'A','u'); cutmark(vA,(1.35,-11.9),(1.35,11.9),'B','r')
chain(vA,[XW,0.0,RIV,XE],-12.0,t_off=-3,fs=FD); dim(vA.p(XW,-12.0),vA.p(XE,-12.0),'5,00',off=-8,fs=FD)
dim(vA.p(XE+0.8,-JWd/2),vA.p(XE+0.8,JWd/2),'18,66',off=3,fs=FD); dim(vA.p(XE+1.7,-JWd/2-FRr),vA.p(XE+1.7,JWd/2+FRr),'20,66 di tepi jalan raya',off=3.5,fs=FD)
for sg in (-1,1): txt(*vA.p(XE-0.25,sg*(JWd/2+1.75)),'R1',fs=FD,z=8)
nx_,ny_=vA.p(6.0,9.3); ax.annotate('',xy=(nx_,ny_+7),xytext=(nx_,ny_),arrowprops=dict(arrowstyle='-|>',lw=PEN['s'],color=INK),zorder=9); txt(nx_,ny_+9.5,'U',fs=5.5,weight='bold',bg=False)
labels_col([(vA.p(XW+0.6,JWd/2-0.10),'railing pipa Ø3" 3 baris h 1,20'),(vA.p(-0.06,10.8),'pagar tembok batas (berimpit tepi sungai)')],vA.p(-5.4,0)[0],vA.p(0,7.5)[1],vA.p(0,4.0)[1],wrap=22,fs=4.0)
ptitle(26,300,'1','TAMPAK ATAS JEMBATAN','1 : 100')

# ================= 2. DENAH STRUKTUR 1:100 =================
vB=V(155+5.6*10,440,10.0)
plan_base(vB); deck_outline(vB,dashed=True)
for xo,sg,sd in ((XW,1,11),(XE,-1,21)):
    xp=PILE(xo,sg)
    rect(vB,xp-0.75,xp+0.75,-ABL/2,ABL/2,fc='none',ec=INK,lw=PEN['hh'],ls=(0,(3,1.5)),z=5)
    P=[(min(xo,xo+sg*TOPW),-ABL/2),(max(xo,xo+sg*TOPW),-ABL/2),(max(xo,xo+sg*TOPW),ABL/2),(min(xo,xo+sg*TOPW),ABL/2)]
    h_concrete(vB.pts(P),seed=sd,sp=1.0)
    for yy in GIR:
        ax.add_patch(Circle(vB.p(xp,yy),1.5,fill=False,ec=INK,lw=PEN['s'],zorder=6.2))
for yy in GIR: rect(vB,XW+0.05,XE-0.05,yy-0.10,yy+0.10,fc=STEEL,ec=INK,lw=PEN['hh'],z=6.6)
for xx in (PILE(XW,1),(XW+XE)/2,PILE(XE,-1)):
    for a_,b_ in zip(GIR[:-1],GIR[1:]): line([vB.p(xx,a_+0.10),vB.p(xx,b_-0.10)],c=STEEL,lw=PEN['s'],z=6.5,ls=(0,(3,1.2)))
chain(vB,GIR,XE+0.8,t_off=3,fs=3.0,vert=True)
chain(vB,[XW,PILE(XW,1),PILE(XE,-1),XE],-12.0,t_off=-3,fs=FD); dim(vB.p(XW,-12.0),vB.p(XE,-12.0),'5,00',off=-8,fs=FD)
cutmark(vB,(-5.2,GIR[6]),(6.2,GIR[6]),'A','u'); cutmark(vB,(1.35,-11.9),(1.35,11.9),'B','r')
labels_col([(vB.p(XW+0.7,GIR[8]),'WF 400×200×8×13, 10 bh @2,00, L 4,90'),(vB.p(PILE(XW,1),GIR[1]),'strauss Ø30 H 8 m, 10 bh / abutmen'),
            (vB.p((XW+XE)/2,(GIR[3]+GIR[4])/2),'diafragma C150 [STD] di tumpuan + tengah'),(vB.p(XW+0.25,-5.0),'balok kepala 50×40'),
            (vB.p(PILE(XW,1)-0.7,-7.0),'pondasi plat 1,50×0,40×18,00 (putus-putus)')],vB.p(-5.4,0)[0],vB.p(0,8.0)[1],vB.p(0,-9.5)[1],wrap=20,fs=4.0)
ptitle(156,300,'2','DENAH STRUKTUR JEMBATAN','1 : 100')

# ================= 3. POTONGAN A-A 1:50 =================
vC=V(388+3.0*20,530,20.0,brk=(-3.6,-10.3))
EB=E_DK-0.30
h_earth(vC.pts([(-3.0,E_FB-0.5),(XW-0.30,E_FB-0.5),(XW-0.30,EB),(-3.0,EB)]))
h_earth(vC.pts([(XE+0.30,E_FB-0.5),(6.0,E_FB-0.5),(6.0,EB),(XE+0.30,EB)]))
bank=[(XW+TOPW+0.05,E_BK),(0.0,E_BED+0.2),(0.25,E_BED),(RIV-0.25,E_BED),(RIV,E_BED+0.2),(XE-TOPW-0.05,E_BK)]
h_earth(vC.pts([(XW+0.80,E_FB-0.5),(XW+0.80,E_FT)]+bank+[(XE-0.80,E_FT),(XE-0.80,E_FB-0.5)]))
h_water(vC.pts([(0.12,E_WTR),(RIV-0.12,E_WTR),(RIV-0.25,E_BED),(0.25,E_BED)]),z=4.7)
line([vC.p(0.1,E_WTR),vC.p(RIV-0.1,E_WTR)],c=BLU,lw=PEN['s'],z=4.8)
txt(*vC.p(RIV/2,E_WTR+0.22),'m.a. normal (asumsi)',fs=3.1,color=BLU,bg=False)
txt(*vC.p(RIV/2,E_BED-0.30),'dasar sungai ±-2,00 (asumsi) • lebar 2,70',fs=3.1,bg=False)
for xo,sg,sd in ((XW,1,31),(XE,-1,41)): abut_sec(vC,xo,sg,sd)
for xo,sg in ((XW,1),(XE,-1)):
    xa,xb=(xo-3.0,xo) if sg==1 else (xo,xo+3.0)
    h_concrete(vC.pts([(xa,E_DK-0.30),(xb,E_DK-0.30),(xb,E_DK-0.10),(xa,E_DK-0.10)]),seed=50+sg,sp=1.0)
    rect(vC,xa,xb,E_DK-0.10,E_DK,fc='#d9d9d9',ec=INK,lw=PEN['hh'],z=5.3)
h_concrete(vC.pts([(XW+0.27,E_GT),(XE-0.27,E_GT),(XE-0.27,E_DK),(XW+0.27,E_DK)]),seed=61,sp=1.4)
for e in (E_GT+0.05,E_DK-0.05): line([vC.p(XW+0.32,e),vC.p(XE-0.32,e)],c=STEEL,lw=PEN['s'],z=5.8)
for xx in np.arange(XW+0.40,XE-0.30,0.15):
    for e in (E_GT+0.07,E_DK-0.07): ax.add_patch(Circle(vC.p(xx,e),0.35,fc=STEEL,ec='none',zorder=5.9))
rect(vC,XW+0.05,XE-0.05,E_GB,E_GT,fc='#f6d5d0',ec=STEEL,lw=PEN['s'],z=6.0)
for e in (E_GT-0.013,E_GB+0.013): line([vC.p(XW+0.05,e),vC.p(XE-0.05,e)],c=STEEL,lw=PEN['hh'],z=6.05)
for xb in (PILE(XW,1),PILE(XE,-1),(XW+XE)/2): rect(vC,xb-0.005,xb+0.005,E_GB+0.013,E_GT-0.013,fc=STEEL,ec=STEEL,lw=0.2,z=6.1)
for xx in np.arange(XW+0.20,XE-0.15,0.20): line([vC.p(xx,E_GT),vC.p(xx,E_GT+0.10)],c=STEEL,lw=PEN['s'],z=6.1)
for xx in (XW+0.25,XE-0.25): line([vC.p(xx+0.01,E_GT),vC.p(xx+0.01,E_DK)],c=INK,lw=PEN['m'],z=6.2)
for xp in POSTX:
    rect(vC,xp-0.038,xp+0.038,E_DK,E_DK+1.20,fc='white',ec=INK,lw=PEN['hh'],z=5.1); rect(vC,xp-0.10,xp+0.10,E_DK,E_DK+0.01,fc=INK,ec=INK,lw=0.2,z=5.15)
for e in (E_DK+0.40,E_DK+0.80,E_DK+1.20): rect(vC,XW+0.10,XE-0.10,e-0.038,e+0.038,fc='white',ec=INK,lw=PEN['hh'],z=5.05)
for e,t in ((E_DK+1.20,'+1,60'),(E_DK,'+0,40'),(E_GT,'±0,00'),(E_GB,'-0,40'),(E_BK,'-0,85'),(E_FT,'-2,50'),(E_FB,'-2,90'),(E_PB,'-10,90')):
    level(vC.p(6.05,e)[0],vC.y(e),t,fs=3.4)
chain(vC,[E_DK+1.20,E_DK,E_GT,E_GB,E_BK,E_FT,E_FB],5.55,t_off=0,fs=3.0,vert=True)
dim(vC.p(5.55,E_FB),vC.p(5.55,E_PB),'8,00 (tiang)',off=0,fs=3.0)
chain(vC,[XW,XW+TOPW,XE-TOPW,XE],E_PB-0.55,fs=FD)
dim(vC.p(PILE(XW,1),E_PB-1.05),vC.p(PILE(XE,-1),E_PB-1.05),'4,50 tumpuan c/c',off=0,fs=FD)
dim(vC.p(XW,E_PB-1.55),vC.p(XE,E_PB-1.55),'5,00',off=0,fs=FD)
labels_col([(vC.p(XW+0.9,E_DK+1.20),'railing pipa Ø3" (76,3×3,2) 3 baris h 1,20 galvanis'),
            (vC.p(-1.9,E_DK-0.20),'pelat injak 3,00×0,20 [STD] + perkerasan'),
            (vC.p(XW+1.2,E_DK-0.10),'lantai beton fc\' 25 t 40, D16-150 ganda 2 arah'),
            (vC.p(XW+1.6,E_GB+0.20),'WF 400×200×8×13 komposit, stud Ø19 2 baris @200'),
            (vC.p(XW+0.27,E_DK-0.2),'siar muai 30 mm (detail 10)'),
            (vC.p(XW+0.15,E_CAP-0.15),'balok kepala 50×40 + dinding kepala t 25 [STD]'),
            (vC.p(XW+0.25,-1.6),'pas. batu kali 1pc:4ps + kolom 25×25 4D16 di tiap gelagar'),
            (vC.p(XW+0.65,-1.30),'suling-suling PVC Ø2" @1,00'),
            (vC.p(XW-0.4,E_FT-0.2),'pondasi plat 1,50×0,40×18,00'),
            (vC.p(PILE(XW,1),-3.2),'strauss Ø30 H 8 m, 6D12 + spiral Ø10')],303,566,446,wrap=30,fs=4.0)
ptitle(388,402,'3','POTONGAN A-A (memanjang)','1 : 50')

# ================= 4. POTONGAN B-B 1:100 =================
vD=V(28+10.9*10,262,10.0,brk=(-3.6,-10.3))
h_earth(vD.pts([(-10.8,E_FB-0.5),(10.8,E_FB-0.5),(10.8,E_BED),(-10.8,E_BED)]),sp=1.4)
h_water(vD.pts([(-10.8,E_BED),(10.8,E_BED),(10.8,E_WTR),(-10.8,E_WTR)]),z=4.45)
rect(vD,-ABL/2,ABL/2,E_FT,E_BK,fc='#f4f1ea',ec='#777',lw=PEN['hh'],z=4.6,ls=(0,(3,1.5)))
rect(vD,-ABL/2,ABL/2,E_FB,E_FT,fc='none',ec='#777',lw=PEN['hh'],z=4.6,ls=(0,(3,1.5)))
for yy in GIR:
    for (e0,e1) in ((E_FB,vD.brk[0]),(vD.brk[1],E_PB)): rect(vD,yy-0.15,yy+0.15,e1,e0,fc='none',ec='#777',lw=PEN['hh'],ls=(0,(3,1.5)),z=4.65)
brkmark(vD,-10.8,10.8,vD.brk[0]); brkmark(vD,-10.8,10.8,vD.brk[1])
h_concrete(vD.pts([(-JWd/2,E_GT),(JWd/2,E_GT),(JWd/2,E_DK),(-JWd/2,E_DK)]),seed=71,sp=1.2)
for yy in GIR: wf_sec(vD.p(yy,0)[0],vD.y(E_GT),vD.sc,fc=STEEL)
for a_,b_ in zip(GIR[:-1],GIR[1:]): rect(vD,a_+0.10,b_-0.10,-0.30,-0.15,fc='none',ec=STEEL,lw=PEN['hh'],z=6.8)
for sg in (-1,1):
    yy=sg*(JWd/2-0.10); rect(vD,yy-0.038,yy+0.038,E_DK,E_DK+1.20,fc=INK,ec=INK,lw=0.2,z=7)
    for e in (E_DK+0.40,E_DK+0.80,E_DK+1.20): ax.add_patch(Circle(vD.p(yy,e),0.38,fc='white',ec=INK,lw=PEN['hh'],zorder=7.1))
for e,t in ((E_DK+1.20,'+1,60'),(E_DK,'+0,40'),(E_GB,'-0,40'),(E_FT,'-2,50'),(E_FB,'-2,90'),(E_PB,'-10,90')): level(vD.p(10.95,e)[0],vD.y(e),t,fs=3.2)
chain(vD,[-JWd/2]+GIR+[JWd/2],E_PB-0.6,fs=2.9)
dim(vD.p(-JWd/2,E_PB-1.3),vD.p(JWd/2,E_PB-1.3),'18,66 (lebar lantai)',off=0,fs=FD)
labels_col([(vD.p(GIR[1],-0.22),'diafragma C150×65×20×3,2 [STD]'),(vD.p(-4.0,-1.6),'muka abutmen (tampak, di belakang)')],vD.p(-10.7,0)[0],vD.y(1.3),vD.y(-1.1),wrap=40,fs=4.0)
ptitle(26,196,'4','POTONGAN B-B (melintang tengah bentang)','1 : 100')

# ================= 5. DETAIL RAILING 1:20 =================
vG=V(30+0.12*50,104,50.0)
h_concrete(vG.pts([(-0.10,-0.20),(2.0,-0.20),(2.0,0),(-0.10,0)]),seed=95,sp=1.4)
for xp in (0.0,1.633):
    rect(vG,xp-0.038,xp+0.038,0.01,1.20,fc='white',ec=INK,lw=PEN['s'],z=6); rect(vG,xp-0.10,xp+0.10,0.0,0.01,fc=INK,ec=INK,lw=0.2,z=6.1)
    for dx in (-0.07,0.07): line([vG.p(xp+dx,0.02),vG.p(xp+dx,-0.18)],c=INK,lw=PEN['s'],ls=(0,(2,1)),z=6.2)
for e in (0.40,0.80,1.20): rect(vG,-0.05,1.98,e-0.038,e+0.038,fc='white',ec=INK,lw=PEN['s'],z=5.9)
chain(vG,[0.0,0.40,0.80,1.20],2.10,fs=3.0,vert=True); dim(vG.p(0,-0.32),vG.p(1.633,-0.32),'±1,63 (4 tiang / sisi)',off=0,fs=3.0)
lead(vG.p(0.5,1.238),(vG.p(0.15,1.45)[0],vG.p(0.15,1.45)[1]),'tiang & 3 pipa Ø3" (76,3×3,2) galvanis + cat',fs=3.3)
lead(vG.p(0.08,0.005),(vG.p(0.62,-0.48)[0],vG.p(0.62,-0.48)[1]),'base plate 200×200×10 + 4 angkur M16 L300',fs=3.3)
ptitle(26,66,'5','DETAIL RAILING','1 : 20')

# ================= 6. DETAIL STRAUSS & PONDASI PLAT 1:20 =================
vH=V(205,305,50.0,brk=(-3.3,-10.5))
h_earth(vH.pts([(-0.95,vH.brk[0]+0.05),(0.95,vH.brk[0]+0.05),(0.95,E_FT+0.25),(-0.95,E_FT+0.25)]),sp=1.6)
h_earth(vH.pts([(-0.6,E_PB-0.15),(0.6,E_PB-0.15),(0.6,vH.brk[1]-0.05),(-0.6,vH.brk[1]-0.05)]),sp=1.6)
h_concrete(vH.pts([(-0.75,E_FB),(0.75,E_FB),(0.75,E_FT),(-0.75,E_FT)]),seed=97,sp=1.6)
for e in (E_FB+0.07,E_FT-0.05): line([vH.p(-0.70,e),vH.p(0.70,e)],c=STEEL,lw=PEN['s'],z=6.3)
for xx in np.arange(-0.675,0.7,0.15): ax.add_patch(Circle(vH.p(xx,E_FB+0.085),0.5,fc=STEEL,ec='none',zorder=6.4))
for (e0,e1) in ((E_FB+0.10,vH.brk[0]),(vH.brk[1],E_PB)):
    rect(vH,-0.15,0.15,e1,e0,fc='white',ec=INK,lw=PEN['s'],z=5.6)
    for dx in (-0.09,0.09): line([vH.p(dx,e1+0.05),vH.p(dx,e0)],c=STEEL,lw=PEN['s'],z=5.7)
for dx in (-0.09,0.09): line([vH.p(dx,E_FB+0.10),vH.p(dx,E_FT-0.06)],c=STEEL,lw=PEN['s'],z=6.45)
for e in np.arange(E_FB-0.075,vH.brk[0],-0.075): line([vH.p(-0.11,e),vH.p(0.11,e-0.02)],c=STEEL,lw=PEN['hh'],z=5.75)
poly([vH.p(-0.15,E_PB),vH.p(0.15,E_PB),vH.p(0,E_PB-0.25)],fc='white',ec=INK,lw=PEN['s'],z=5.6)
brkmark(vH,-0.4,0.4,vH.brk[0]); brkmark(vH,-0.4,0.4,vH.brk[1])
dim(vH.p(-0.75,E_FT+0.12),vH.p(0.75,E_FT+0.12),'1,50',off=0,fs=3.0); dim(vH.p(-0.85,E_FB),vH.p(-0.85,E_FT),'0,40',off=0,fs=3.0)
labels_col([(vH.p(0.4,E_FB+0.085),'D16-150 bawah 2 arah, D13-200 atas'),(vH.p(0.09,E_FT-0.15),'stek 6D12 masuk plat ≥ 50 cm'),
            (vH.p(0.10,-3.2),'spiral Ø10-75 (1 m atas), Ø10-150 sisanya'),(vH.p(0.0,-10.5),'ujung -10,90 (H 8 m), beton fc\' 20')],vH.p(1.05,0)[0],vH.y(E_FT+0.1),vH.y(-10.6),wrap=24,fs=4.0)
cx,cy=(272,92); r=0.15*100
ax.add_patch(Circle((cx,cy),r,fc='white',ec=INK,lw=PEN['s'],zorder=6)); ax.add_patch(Circle((cx,cy),r-5,fill=False,ec=STEEL,lw=PEN['s'],zorder=6.1))
for k in range(6): ax.add_patch(Circle((cx+(r-6.2)*math.cos(k*math.pi/3),cy+(r-6.2)*math.sin(k*math.pi/3)),0.65,fc=STEEL,ec='none',zorder=6.2))
txt(cx,cy-r-3.5,'potongan tiang 1:10\n6D12, spiral Ø10, selimut 50',fs=3.0,bg=False)
ptitle(150,66,'6','DETAIL STRAUSS & PONDASI PLAT','1 : 20')

# ================= 7. DETAIL TUMPUAN 1:10 =================
vE=V(618+0.30*100,532,100.0)
h_concrete(vE.pts([(-0.30,E_CAP),(0.50,E_CAP),(0.50,E_BK-0.10),(-0.30,E_BK-0.10)]),seed=81,sp=3.0)
line([vE.p(-0.30,E_BK-0.10),vE.p(0.50,E_BK-0.10)],lw=PEN['s'],ls=(0,(6,2)),z=6)
h_concrete(vE.pts([(-0.30,E_CAP),(-0.05,E_CAP),(-0.05,E_DK),(-0.30,E_DK)]),seed=82,sp=3.0)
h_concrete(vE.pts([(-0.02,E_GT),(0.52,E_GT),(0.52,E_DK),(-0.02,E_DK)]),seed=83,sp=3.0)
line([vE.p(-0.035,E_GT),vE.p(-0.035,E_DK)],lw=PEN['hh'],z=7); poly(vE.pts([(-0.05,E_DK-0.03),(-0.02,E_DK-0.03),(-0.02,E_DK),(-0.05,E_DK)]),fc='#333',ec=INK,lw=0.2,z=7.1)
for e in (E_GT+0.05,E_DK-0.05): line([vE.p(0.02,e),vE.p(0.52,e)],c=STEEL,lw=PEN['m'],z=6.4)
for xx in np.arange(0.06,0.52,0.15):
    for e in (E_GT+0.072,E_DK-0.072): ax.add_patch(Circle(vE.p(xx,e),0.8,fc=STEEL,ec='none',zorder=6.5))
xg0=0.04; rect(vE,xg0,0.52,E_GB,E_GT,fc='#f6d5d0',ec=STEEL,lw=PEN['s'],z=6.0)
for e in (E_GT-0.013,E_GB+0.013): line([vE.p(xg0,e),vE.p(0.52,e)],c=STEEL,lw=PEN['s'],z=6.05)
xb=0.25; rect(vE,xb-0.005,xb+0.005,E_GB+0.013,E_GT-0.013,fc=STEEL,ec=STEEL,lw=0.2,z=6.1)
for xx in (0.12,0.32,0.52):
    rect(vE,xx-0.0095,xx+0.0095,E_GT,E_GT+0.10,fc='white',ec=STEEL,lw=PEN['hh'],z=6.2); rect(vE,xx-0.016,xx+0.016,E_GT+0.09,E_GT+0.10,fc=STEEL,ec=STEEL,lw=0.2,z=6.25)
rect(vE,xb-0.15,xb+0.15,E_GB-0.016,E_GB,fc='#777',ec=INK,lw=PEN['hh'],z=6.6)
rect(vE,xb-0.10,xb+0.10,E_GB-0.048,E_GB-0.016,fc='#333',ec=INK,lw=PEN['hh'],z=6.6)
for k in range(1,4): line([vE.p(xb-0.10,E_GB-0.016-0.008*k),vE.p(xb+0.10,E_GB-0.016-0.008*k)],c='white',lw=0.25,z=6.65)
rect(vE,xb-0.15,xb+0.15,E_CAP,E_GB-0.048,fc='#bbb',ec=INK,lw=PEN['hh'],z=6.55)
for dx in (-0.12,0.12):
    line([vE.p(xb+dx,E_GB+0.02),vE.p(xb+dx,E_CAP-0.38)],c=INK,lw=PEN['m'],z=6.7)
    line([vE.p(xb+dx-0.03,E_CAP-0.38),vE.p(xb+dx+0.03,E_CAP-0.38)],c=INK,lw=PEN['m'],z=6.7)
    rect(vE,xb+dx-0.02,xb+dx+0.02,E_GB,E_GB+0.012,fc=INK,ec=INK,lw=0.2,z=6.75)
for e in (E_CAP-0.05,E_BK-0.05):
    for xx in (-0.24,0.0,0.22,0.44): ax.add_patch(Circle(vE.p(xx,e),0.9,fc=STEEL,ec='none',zorder=6.3))
poly(vE.pts([(-0.25,E_CAP-0.05),(0.45,E_CAP-0.05),(0.45,E_BK-0.05),(-0.25,E_BK-0.05)]),ec=STEEL,lw=PEN['s'],z=6.3)
txt(*vE.p(0.10,E_BK-0.17),'pas. batu kali (bawah)',fs=3.1,bg=False)
labels_col([(vE.p(0.32,E_GT+0.06),'stud Ø19-100, 2 baris @200 (22 bh per ½ bentang)'),(vE.p(0.30,E_DK-0.05),'D16-150 atas & bawah, selimut 40'),
            (vE.p(-0.035,E_DK-0.015),'siar muai 30: filler + sealant poliuretan'),(vE.p(-0.17,E_CAP+0.40),'dinding kepala t 25, D13-200'),
            (vE.p(xb,E_GB+0.2),'pengaku tumpuan PL 10 kiri-kanan, las 6'),(vE.p(xb+0.13,E_GB-0.008),'plat landas 300×250×16, las sudut 6'),
            (vE.p(xb,E_GB-0.032),'elastomer berlapis 300×200×32 (SNI 3967)'),(vE.p(xb,E_CAP-0.02),'grout non-susut 30 mm'),
            (vE.p(xb+0.12,E_CAP-0.25),'angkur 2 M20 L400; sisi bebas lubang slot 25×60'),(vE.p(0.40,E_BK+0.10),'balok kepala 50×40: 8D16, sengkang Ø10-150')],
           710,574,446,wrap=30,fs=4.0)
chain(vE,[-0.30,-0.05,xb-0.15,xb+0.15,0.50],E_BK-0.24,fs=3.0)
ptitle(612,414,'7','DETAIL TUMPUAN GELAGAR','1 : 10')

# ================= 8. PENAMPANG KOMPOSIT 1:10 =================
vF=V(305+0.62*100,345,100.0)
h_concrete(vF.pts([(-0.60,E_GT),(0.60,E_GT),(0.60,E_DK),(-0.60,E_DK)]),seed=91,sp=3.0)
for xx in (-0.60,0.60): line([vF.p(xx,E_GT-0.02),vF.p(xx,E_DK+0.02)],lw=PEN['s'],ls=(0,(4,2)),z=6.3)
for e in (E_GT+0.05,E_DK-0.05): line([vF.p(-0.58,e),vF.p(0.58,e)],c=STEEL,lw=PEN['m'],z=6.4)
for xx in np.arange(-0.525,0.6,0.15):
    for e in (E_GT+0.072,E_DK-0.072): ax.add_patch(Circle(vF.p(xx,e),0.8,fc=STEEL,ec='none',zorder=6.5))
wf_sec(vF.p(0,0)[0],vF.y(E_GT),vF.sc,fc='#f2c4bd')
for dx in (-0.05,0.05):
    rect(vF,dx-0.0095,dx+0.0095,E_GT,E_GT+0.10,fc='white',ec=STEEL,lw=PEN['hh'],z=6.6); rect(vF,dx-0.016,dx+0.016,E_GT+0.09,E_GT+0.10,fc=STEEL,ec=STEEL,lw=0.2,z=6.65)
dim(vF.p(-0.10,E_GB-0.05),vF.p(0.10,E_GB-0.05),'200',off=0,fs=3.0); dim(vF.p(-0.22,E_GB),vF.p(-0.22,E_GT),'400',off=0,fs=3.0)
dim(vF.p(-0.66,E_GT),vF.p(-0.66,E_DK),'400',off=0,fs=3.0)
labels_col([(vF.p(0.05,E_GT+0.07),'stud Ø19-100 2 baris (jarak 100) @200'),(vF.p(0.40,E_DK-0.072),'D16-150 atas, dua arah'),(vF.p(0.40,E_GT+0.072),'D16-150 bawah, dua arah'),
            (vF.p(0.004,-0.20),'WF 400×200×8×13 BJ37 (tw 8, tf 13)'),(vF.p(0.09,E_GB+0.006),'b eff = 1,125 m (L/4); gelagar @2,00')],440,392,318,wrap=30,fs=4.0)
ptitle(305,300,'8','PENAMPANG KOMPOSIT','1 : 10')

# ================= 9. TAMPAK ATAS BANTALAN 1:10 =================
vI=V(650,360,100.0)
rect(vI,-0.15,0.15,-0.125,0.125,fc='#ddd',ec=INK,lw=PEN['s'],z=6)                              # plat landas
rect(vI,-0.10,0.10,-0.15,0.15,fc='none',ec=INK,lw=PEN['hh'],ls=(0,(3,1.5)),z=6.2)              # elastomer (bawah)
rect(vI,-0.10,0.10,-0.25,0.25,fc='none',ec=STEEL,lw=PEN['s'],z=6.1)                             # sayap bawah WF
for dy in (-0.004,0.004): line([vI.p(-0.10,dy),vI.p(0.10,dy)],c=STEEL,lw=PEN['hh'],z=6.15)
for dx in (-0.12,0.12):
    poly([vI.p(dx-0.0125,-0.03),vI.p(dx+0.0125,-0.03),vI.p(dx+0.0125,0.03),vI.p(dx-0.0125,0.03)],fc='white',ec=INK,lw=PEN['hh'],z=6.3)
    ax.add_patch(Circle(vI.p(dx,0),0.9,fc=INK,ec=INK,zorder=6.4))
dim(vI.p(-0.15,-0.16),vI.p(0.15,-0.16),'300',off=0,fs=3.0); dim(vI.p(0.19,-0.125),vI.p(0.19,0.125),'250',off=0,fs=3.0)
labels_col([(vI.p(0.12,0.03),'lubang slot 25×60 (sisi bebas/timur); bulat Ø24 (sisi jepit/barat)'),(vI.p(-0.05,0.14),'elastomer 300×200 (garis putus)'),
            (vI.p(0.08,0.24),'sayap bawah WF 200')],710,392,330,wrap=30,fs=4.0)
ptitle(612,316,'9','TAMPAK ATAS BANTALAN','1 : 10')

# ================= 10. DETAIL SIAR MUAI 1:5 =================
vJ=V(660,240,200.0)
h_concrete(vJ.pts([(-0.20,0.0),(-0.015,0.0),(-0.015,0.20),(-0.20,0.20)]),seed=101,sp=3.0)
h_concrete(vJ.pts([(0.015,0.0),(0.20,0.0),(0.20,0.20),(0.015,0.20)]),seed=102,sp=3.0)
for sg in (-1,1):
    x0_=sg*0.015; poly(vJ.pts([(x0_,0.20),(x0_+sg*0.10,0.20),(x0_+sg*0.10,0.19),(x0_+sg*0.01,0.19),(x0_+sg*0.01,0.10),(x0_,0.10)]),fc=INK,ec=INK,lw=0.2,z=6.5)
    line([vJ.p(x0_+sg*0.06,0.19),vJ.p(x0_+sg*0.06,0.11)],c=INK,lw=PEN['s'],z=6.4)
rect(vJ,-0.015,0.015,0.02,0.18,fc='#e8e8e8',ec=INK,lw=PEN['hh'],z=6.3); rect(vJ,-0.015,0.015,0.18,0.20,fc='#333',ec=INK,lw=PEN['hh'],z=6.35)
dim(vJ.p(-0.015,0.24),vJ.p(0.015,0.24),'30',off=0,fs=3.0)
labels_col([(vJ.p(0.0,0.19),'sealant poliuretan 20 mm'),(vJ.p(0.0,0.08),'filler busa/karet kompresibel'),(vJ.p(0.07,0.195),'siku L100×100×10 + angkur stud Ø13-300')],710,262,222,wrap=30,fs=4.0)
ptitle(612,206,'10','DETAIL SIAR MUAI','1 : 5')

# ================= tabel (tengah bawah) =================
def table(x,y,title,rows,cw,fs=3.8,rh=4.7):
    ax.text(x,y,title,fontsize=4.6,weight='bold',va='top',zorder=10); y-=6.0
    for i,r_ in enumerate(rows):
        xx=x
        for j,c_ in enumerate(r_): ax.text(xx+0.6,y,c_,fontsize=fs,va='top',weight='bold' if i==0 else 'normal',zorder=10); xx+=cw[j]
        y-=rh
        if i==0: ax.plot([x,x+sum(cw)],[y+1.0,y+1.0],c=INK,lw=PEN['hh'],zorder=10)
    return y
y1_=table(305,290,'JADWAL MATERIAL (perkiraan)',[('Item','Spesifikasi','Jumlah'),
    ('Gelagar','WF 400×200×8×13 BJ37, L 4,90','10 bh ≈ 3.234 kg'),('Stud','Ø19×100 las busur','440 bh'),('Diafragma [STD]','C150×65×20×3,2','27 bh'),
    ('Bantalan','elastomer 300×200×32 + PL 300×250×16','20 set'),('Angkur','M20 L400 galvanis','40 bh'),
    ('Lantai','beton fc\' 25 t 40 (18,66×5,00)','37,3 m³'),('Tulangan lantai','D16-150 ganda dua arah','≈ 4,7 t'),
    ('Kepala abutmen','balok + dinding, fc\' 25','2 × 6,6 m³'),('Pondasi plat','1,50×0,40×18,00, fc\' 25','21,6 m³'),
    ('Pas. batu kali','1pc : 4ps','≈ 47,5 m³'),('Strauss','Ø30 H 8 m, fc\' 20, 6D12','20 titik / 160 m\''),
    ('Railing','pipa Ø3" galvanis','30 m\' + 8 tiang'),('Pelat injak [STD]','3,00×0,20×18,66','2 bh')],[30,70,40])
y2_=table(450,290,'CEK STRUKTUR PENDAHULUAN',[('Item (SNI 1725 / 1729)','Hasil'),
    ('Bentang tumpuan / jarak gelagar',f'{CJ["L"]:.2f} / {CJ["s"]:.2f} m'.replace('.',',')),
    ('Beban mati pelat / gelagar',f'{CJ["qDL"]} kN/m'.replace('.',',')),('Roda truk T rencana',f'{CJ["P_w"]} kN (DF, FBD 30%)'.replace('.',',')),
    ('Mu / Vu',f'{CJ["Mu"]:.0f} kNm / {CJ["Vu"]:.0f} kN'),
    ('WF400 NON-komposit',f'φMn {CJ["phiMn_nc"]:.0f} → rasio {CJ["r_nc"]} ✗'.replace('.',',')),
    ('WF400 KOMPOSIT',f'φMn {CJ["phiMn_c"]:.0f} → rasio {CJ["r_c"]} ✓'.replace('.',',')),
    ('Geser',f'φVn {CJ["phiVn"]:.0f} → rasio {CJ["r_v"]} ✓'.replace('.',',')),
    ('Lendutan hidup',f'{CJ["dLL"]} < L/800 = {CJ["dlim"]} mm ✓'.replace('.',',')),
    ('Stud perlu ½ bentang',f'{CJ["Nst"]} bh → pasang 22'),
    ('Beban tiang (kasar)',f'± {CJ["Npile"]/10:.0f} t/tiang → sondir'.replace('.',','))],[70,82])
ax.text(447,y2_-1.0,'→ gelagar WAJIB komposit (stud). Angka pendahuluan:\n    verifikasi oleh ahli struktur bersertifikat.',fontsize=3.4,color=RED,va='top',weight='bold',zorder=10)
# key plan
from shapely.geometry import Polygon as _SP
LOCk=[(349.18,0.0),(0.0,0.0),(0.13,142.37),(263.57,165.6),(266.33,181.71),(340.61,187.79)]
kx0,ky0,ks=310+349.18*0.30,92,0.30
kp=lambda u,v:(kx0-u*ks,ky0+v*ks)
poly([kp(u,v) for u,v in LOCk],fc='#f3f3f3',ec=INK,lw=PEN['s'],z=5)
poly([kp(0,68.5),kp(349,68.5),kp(349,84.5),kp(0,84.5)],fc='#d9d9d9',ec='none',z=5.1)
poly([kp(1.15,76.5-10.33),kp(-3.85,76.5-10.33),kp(-3.85,76.5+10.33),kp(1.15,76.5+10.33)],fc=RED,ec=RED,lw=0.3,z=5.3)
line([kp(-3.0,-5),kp(-3.0,195)],lw=PEN['s'],z=5); txt(*kp(-9,95),'JALAN RAYA',fs=3.0,rotation=90,bg=False)
txt(*kp(175,76.5),'jalan akses pabrik',fs=3.0,bg=False)
ax.annotate('lokasi jembatan',xy=kp(-1.3,76.5),xytext=(kp(-1.3,76.5)[0]+12,kp(-1.3,76.5)[1]+20),fontsize=3.4,color=RED,weight='bold',zorder=9,arrowprops=dict(arrowstyle='-|>',lw=PEN['s'],color=RED,mutation_scale=4))
ptitle(305,80,'11','KEY PLAN (lembar 4, siteplan)','± 1 : 3.300')

# ================= catatan + legenda (kanan bawah) =================
yc=192; ax.text(612,yc,'CATATAN & SPESIFIKASI',fontsize=4.6,weight='bold',va='top',zorder=10); yc-=6
notes=['Dimensi struktur ikut CAD JEMBATAN1/2; [STD] = tambahan praktik standar (perlu persetujuan perencana struktur).',
       'Bentang 5,00 m sengaja > lebar sungai 2,70 m: abutmen kiri-kanan berdiri di luar alur air (cadangan).',
       'Abutmen timur masuk bahu / tepi jalan raya ±0,85 m → izin & koordinasi dinas PU / pemilik jalan.',
       'Elevasi relatif: ±0,00 = muka atas gelagar; muka lantai +0,40 = muka jalan masuk (siteplan).',
       'Dasar & muka air sungai asumsi: wajib ukur penampang sungai + sondir sebelum pelaksanaan.',
       'Beton lantai/kepala/pondasi fc\' 25, strauss fc\' 20; tulangan BJTS 420 (D) & BJTP 280 (Ø).',
       'Baja BJ37 (ASTM A36), baut A325, las E70xx; sandblast Sa 2½ + zinc primer 75 µm + top coat.',
       'Railing galvanis celup panas; tiang ujung cat kuning-hitam (penanda lebar 20,66 m).',
       'Urugan belakang abutmen sirtu dipadatkan lapis 20 cm (≥ 95% MDD) sebelum pelat injak dicor.',
       'Siar muai 30 mm di kedua ujung lantai; bantalan sisi timur bebas (slot), sisi barat jepit.']
for n_ in notes:
    for j,l_ in enumerate(textwrap.wrap(n_,135)):
        ax.text(612+(0 if j==0 else 2.6),yc,('• ' if j==0 else '')+l_,fontsize=4.3,va='top',zorder=10); yc-=5.6
yl=yc-3; ax.text(612,yl,'LEGENDA',fontsize=4.6,weight='bold',va='top',zorder=10); yl-=8
lg=[('conc','beton'),('stone','pas. batu kali'),('earth','tanah / urugan'),('water','air sungai'),('steel','baja / tulangan')]
for i,(k_,t_) in enumerate(lg):
    x_=612+(i%3)*72; yy_=yl-(i//3)*8; P=[(x_,yy_),(x_+9,yy_),(x_+9,yy_+5),(x_,yy_+5)]
    if k_=='conc': h_concrete(P,seed=5,sp=1.2,z=10)
    elif k_=='stone': h_stone(P,seed=6,r=1.2,z=10)
    elif k_=='earth': h_earth(P,z=10,sp=1.2); poly(P,ec=INK,lw=PEN['hh'],z=10.2)
    elif k_=='water': h_water(P,z=10); poly(P,ec=INK,lw=PEN['hh'],z=10.2)
    else: poly(P,fc=STEEL,ec=INK,lw=PEN['hh'],z=10)
    ax.text(x_+11,yy_+2.5,t_,fontsize=3.5,va='center',zorder=10)

out=os.environ.get('OUTJ','/home/claude/work/out/STR-01 Detail Jembatan LOD400.pdf')
if os.environ.get('TXTCHK','1')=='1':
    import textcheck as TC
    ov=TC.overlaps(fig); print(f'TEXT-OVERLAP STR-01: {len(ov)}')
    for ar,a_,b_ in ov[:60]: print(f'  {ar:6.2f} @({a_[0]:.0f},{a_[1]:.0f}) [{a_[4]}] x [{b_[4]}]')
fig.savefig(out); fig.savefig('/tmp/str01.png',dpi=70); print('OK',out)
