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
        if s.brk and e<s.brk[1]: e=e+(s.brk[0]-s.brk[1])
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
    brkmark(v,xp-0.45,xp+0.45,v.brk[0]); brkmark(v,xp-0.45,xp+0.45,v.brk[1]+0.0001)
    # bantalan elastomer + plat landas
    xb=xp; rect(v,xb-0.10,xb+0.10,E_CAP,E_GB-0.016,fc='#555',ec=INK,lw=PEN['hh'],z=6.5)
    return xp

