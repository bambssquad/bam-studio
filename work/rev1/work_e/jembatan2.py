"""STR-01 DETAIL JEMBATAN — LOD 400 (A1), tata panel penuh gaya gambar kerja PBG.
Basis: CAD JEMBATAN1/2 (Bam) + lembar 4 (Rev-66: SHIFT6, K2030). Satuan model m, kertas mm."""
import os, ast, json, math, datetime, textwrap
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon as MPoly, Circle, Ellipse, Wedge
import style as S
PEN=S.PEN; INK='#111'; RED='#b03030'; BLU='#1f5fa8'; STEEL='#c0392b'; GRY='#777'
CJ=json.load(open('/home/claude/work_e/calc_jembatan.json'))
SHEET=os.environ.get('SHEET_NO','STR-05')
_src=open('/home/claude/work_e/make.py').read(); _tree=ast.parse(_src)
import cadlayer as CADL
_g=dict(INK=INK,Rectangle=Rectangle,os=os,datetime=datetime,PROYEK_NAMA='PABRIK INSCOM',PEMILIK_NAMA='INScom',A_SITE=55582.837,CADL=CADL)
for nd in _tree.body:
    if isinstance(nd,ast.FunctionDef) and nd.name in ('_fit','kop_strip'): exec(compile(ast.Module([nd],[]),'make','exec'),_g)
kop_strip=_g['kop_strip']

W,H=841.0,594.0
fig=plt.figure(figsize=(W/25.4,H/25.4)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off')
X0,Y0,X1,Y1=20,10,831,584; KH=40
ax.add_patch(Rectangle((X0,Y0),X1-X0,Y1-Y0,fill=False,lw=1.6,ec=INK,zorder=20))
kop_strip(ax,X0,Y0,X1-X0,KH,'DETAIL JEMBATAN\nGAMBAR KERJA LOD 400',SHEET,'SEPERTI\nTERTERA',os.environ.get('LEMBAR_J','13 / 13'),'A1 (841×594)',f=1.45)

# ===================== primitif =====================
FT,FL,FD,FN=8.0,4.3,3.7,4.0          # judul / label / dimensi / catatan (pt)
class V:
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
def txt(x,y,t,fs=FL,ha='center',va='center',z=9,bg=True,**kw):
    return ax.text(x,y,t,fontsize=fs,ha=ha,va=va,zorder=z,bbox=dict(fc='white',ec='none',pad=0.15) if bg else None,**kw)
def _clip(P,fc,z): return poly(P,fc=fc,ec='none',z=z)
def h_concrete(P,seed=1,sp=1.6,z=5.2,edge=True):
    pt=_clip(P,'white',z-0.1); rng=np.random.default_rng(seed)
    xs=[q[0] for q in P]; ys=[q[1] for q in P]; n=int((max(xs)-min(xs))*(max(ys)-min(ys))/(sp*sp))+1
    sc_=ax.scatter(rng.uniform(min(xs),max(xs),n),rng.uniform(min(ys),max(ys),n),s=0.22,c='#555',zorder=z,linewidths=0); sc_.set_clip_path(pt)
    for i in range(max(1,n//6)):
        cx,cy=rng.uniform(min(xs),max(xs)),rng.uniform(min(ys),max(ys)); r=sp*0.33; a=rng.uniform(0,6.28)
        tr=MPoly([(cx+r*math.cos(a+k*2.094),cy+r*math.sin(a+k*2.094)) for k in range(3)],closed=True,fill=False,ec='#666',lw=0.25,zorder=z); ax.add_patch(tr); tr.set_clip_path(pt)
    if edge: poly(P,ec=INK,lw=PEN['m'],z=z+0.3)
def h_stone(P,seed=3,r=1.4,z=5.2):
    pt=_clip(P,'#f4f1ea',z-0.1); rng=np.random.default_rng(seed)
    xs=[q[0] for q in P]; ys=[q[1] for q in P]; y=min(ys)
    while y<max(ys)+r:
        x=min(xs)+rng.uniform(0,r)
        while x<max(xs)+r:
            rr=r*rng.uniform(0.6,1.0); e=Ellipse((x,y),2*rr,1.5*rr,angle=rng.uniform(0,180),fill=False,ec='#555',lw=0.35,zorder=z); ax.add_patch(e); e.set_clip_path(pt)
            x+=2*r*rng.uniform(0.85,1.05)
        y+=1.5*r
    poly(P,ec=INK,lw=PEN['m'],z=z+0.3)
def h_earth(P,z=4.5,sp=2.2):
    """arsir tanah standar: kelompok 3 garis miring."""
    pt=_clip(P,'white',z-0.1); xs=[q[0] for q in P]; ys=[q[1] for q in P]; L_=max(xs)-min(xs)+max(ys)-min(ys)
    for k in np.arange(-L_,L_,sp*2.2):
        for d in (0,0.45,0.9):
            l_,=ax.plot([min(xs)+k+d,min(xs)+k+d+L_],[min(ys),min(ys)+L_],c='#8a8a8a',lw=0.28,zorder=z); l_.set_clip_path(pt)
def h_water(P,z=4.4,sp=1.6):
    """notasi air: dasar biru muda + garis ombak putus."""
    pt=_clip(P,'#e6f0fa',z); xs=[q[0] for q in P]; ys=[q[1] for q in P]
    for j,yy in enumerate(np.arange(min(ys)+sp*0.6,max(ys),sp)):
        xx=np.arange(min(xs),max(xs),0.25); off=(j%2)*1.2
        seg=np.sin((xx+off)*2.2)*0.28+yy
        l_,=ax.plot(xx,seg,c=BLU,lw=0.3,zorder=z+0.05,ls=(0,(3,2))); l_.set_clip_path(pt)
_hc=h_concrete; _hs=h_stone; _he=h_earth; _hw=h_water
def h_concrete(P,seed=1,sp=1.6,z=5.2,edge=True):
    with CADL.layer(CADL.SKIP): _hc(P,seed,sp,z,edge=False)
    CADL.spec_patch(ax,P,dict(layer='HATCH-BETON',pat='AR-CONC',sp=sp*3.2,c='#555',opaque=True),z)
    if edge:
        with CADL.layer(CADL.base()): poly(P,ec=INK,lw=PEN['m'],z=z+0.3)
def h_stone(P,seed=3,r=1.4,z=5.2):
    with CADL.layer(CADL.SKIP): _hs(P,seed,r,z)
    CADL.spec_patch(ax,P,dict(layer='HATCH-BATU',pat='GRAVEL',sp=r*14,c='#555',opaque=True,bg='#f4f1ea'),z)
    with CADL.layer(CADL.base()): poly(P,ec=INK,lw=PEN['m'],z=z+0.3)
def h_earth(P,z=4.5,sp=2.2):
    with CADL.layer(CADL.SKIP): _he(P,z,sp)
    CADL.spec_patch(ax,P,dict(layer='HATCH-TANAH',pat='EARTH',sp=sp*3.0,c='#8a8a8a',opaque=True),z)
def h_water(P,z=4.4,sp=1.6):
    with CADL.layer(CADL.SKIP): _hw(P,z,sp)
    CADL.spec_patch(ax,P,dict(layer='HATCH-AIR',pat='USER',angle=0,sp=sp,c=BLU,opaque=True,bg='#e6f0fa'),z)
def water_sym(x,y,t,w=14,fs=3.5,c=BLU,side='r'):
    """simbol muka air ▽ + 3 garis pendek di bawah (standar)."""
    s=1.3; poly([(x-s,y+s*1.5),(x+s,y+s*1.5),(x,y)],fc='white',ec=c,lw=PEN['s'],z=9.2)
    for k,ww in enumerate((3.2,2.2,1.2)): line([(x-ww,y-1.0-k*0.9),(x+ww,y-1.0-k*0.9)],c=c,lw=PEN['s'],z=9.2)
    txt(x+(2.2 if side=='r' else -2.2),y+2.8,t,fs=fs,ha='left' if side=='r' else 'right',z=9.3,bg=True,color=c)
def dim(a,b,t,off=0,fs=FD,z=8,tick=0.9,ext=True):
    (x0,y0),(x1,y1)=a,b; dx,dy=x1-x0,y1-y0; L_=math.hypot(dx,dy); ux,uy=dx/L_,dy/L_; nx,ny=-uy,ux
    A=(x0+nx*off,y0+ny*off); B=(x1+nx*off,y1+ny*off); line([A,B],lw=PEN['hh'],z=z)
    if ext and abs(off)>0.1:
        sgn=math.copysign(1,off)
        for (px,py),(qx,qy) in (((x0,y0),A),((x1,y1),B)): line([(px+nx*0.8*sgn,py+ny*0.8*sgn),(qx+nx*1.2*sgn,qy+ny*1.2*sgn)],lw=PEN['hh']*0.8,z=z)
    for q in (A,B): line([(q[0]-tick*(ux+nx)*0.7,q[1]-tick*(uy+ny)*0.7),(q[0]+tick*(ux+nx)*0.7,q[1]+tick*(uy+ny)*0.7)],lw=PEN['s'],z=z)
    ang=math.degrees(math.atan2(dy,dx))
    if ang>90.1 or ang<-89.9: ang+=180
    txt((A[0]+B[0])/2+nx*1.4,(A[1]+B[1])/2+ny*1.4,t,fs=fs,rotation=ang,z=z+0.1,bg=False)
def chain(v,xs,e,off=0,fs=FD,vert=False):
    xs=sorted(xs)
    for a_,b_ in zip(xs[:-1],xs[1:]):
        t=f'{b_-a_:.2f}'.replace('.',',')
        if vert: dim(v.p(e,a_),v.p(e,b_),t,off=off,fs=fs)
        else: dim(v.p(a_,e),v.p(b_,e),t,off=off,fs=fs)
def level(x,y,t,fs=3.5,side='r',L=13):
    """tanda elevasi standar: segitiga terbuka di atas garis + nilai."""
    s=1.3; poly([(x-s,y+s*1.6),(x+s,y+s*1.6),(x,y)],fc='white',ec=INK,lw=PEN['s'],z=9)
    line([(x-s*1.8,y),(x+(L if side=='r' else -L),y)],lw=PEN['hh'],z=9)
    txt(x+(2.0 if side=='r' else -2.0),y+2.6,t,fs=fs,ha='left' if side=='r' else 'right',z=9.1,bg=False)
def lead(p,q,t,fs=FL,ha='left',c=INK,arrow=False):
    """leader standar: titik/panah di objek -> garis -> bahu horizontal 3 mm -> teks."""
    sh=3.0 if ha=='left' else -3.0
    line([p,(q[0]-sh,q[1]),q],c=c,lw=PEN['hh'],z=9.4)
    if arrow:
        a=math.atan2(q[1]-p[1],q[0]-sh-p[0]); ax.add_patch(MPoly([p,(p[0]+1.8*math.cos(a+0.3),p[1]+1.8*math.sin(a+0.3)),(p[0]+1.8*math.cos(a-0.3),p[1]+1.8*math.sin(a-0.3))],closed=True,fc=c,ec=c,lw=0.2,zorder=9.6))
    else: ax.add_patch(Circle(p,0.38,fc=c,ec=c,zorder=9.6))
    ax.text(q[0]+(0.8 if ha=='left' else -0.8),q[1],t,fontsize=fs,ha=ha,va='center',color=c,zorder=9.5,linespacing=1.15,bbox=dict(fc='white',ec='none',pad=0.1))
def labels_col(items,xcol,ytop,ybot,fs=FL,wrap=34,ha='left'):
    n=len(items); ys=np.linspace(ytop,ybot,n) if n>1 else [ytop]
    order=sorted(range(n),key=lambda i:-items[i][0][1])
    for slot,i in zip(ys,order): lead(items[i][0],(xcol,slot),'\n'.join(textwrap.wrap(items[i][1],wrap)),fs=fs,ha=ha)
def brkmark(v,x0,x1,e):
    y=v.y(e); xa,xb=v.p(x0,e)[0],v.p(x1,e)[0]; xm=(xa+xb)/2
    line([(xa,y),(xm-1.5,y),(xm-0.6,y+2.0),(xm+0.6,y-2.0),(xm+1.5,y),(xb,y)],lw=PEN['s'],z=9)
def wf_sec(cx,ytop,sc,d=0.4,bf=0.2,tw=0.008,tf=0.013,fc=INK,z=7):
    h,b,w,f=d*sc,bf*sc,max(tw*sc,0.35),max(tf*sc,0.45)
    P=[(cx-b/2,ytop),(cx+b/2,ytop),(cx+b/2,ytop-f),(cx+w/2,ytop-f),(cx+w/2,ytop-h+f),(cx+b/2,ytop-h+f),(cx+b/2,ytop-h),
       (cx-b/2,ytop-h),(cx-b/2,ytop-h+f),(cx-w/2,ytop-h+f),(cx-w/2,ytop-f),(cx-b/2,ytop-f)]
    return poly(P,fc=fc,ec=INK,lw=PEN['hh'],z=z)
def scalebar(x,y,sc_mm_per_m,tot_m,step_m,fs=3.2):
    n=int(round(tot_m/step_m))
    for i in range(n):
        ax.add_patch(Rectangle((x+i*step_m*sc_mm_per_m,y),step_m*sc_mm_per_m,1.2,fc=INK if i%2==0 else 'white',ec=INK,lw=PEN['hh'],zorder=21))
    for i in (0,n): ax.text(x+i*step_m*sc_mm_per_m,y+2.6,(f'{i*step_m:g}'.replace('.',','))+(' m' if i==n else ''),fontsize=fs,ha='center',zorder=21)
def vtitle(x,y,num,t,sc,sc_mm=None,bar=None,fs=FT):
    """judul gambar standar: lingkaran nomor / lembar, judul bergaris, skala + skala grafis."""
    r=5.2; ax.add_patch(Circle((x+r,y),r,fill=False,ec=INK,lw=PEN['m'],zorder=21)); line([(x,y),(x+2*r,y)],lw=PEN['s'],z=21)
    ax.text(x+r,y+2.4,num,fontsize=6.5,ha='center',va='center',weight='bold',zorder=21); ax.text(x+r,y-2.5,SHEET,fontsize=3.3,ha='center',va='center',zorder=21)
    ax.text(x+2*r+2.5,y+1.8,t,fontsize=fs,weight='bold',va='center',zorder=21)
    tw=len(t)*fs*0.205; line([(x+2*r+2.5,y-0.6),(x+2*r+2.5+tw,y-0.6)],lw=PEN['m'],z=21)
    ax.text(x+2*r+2.5,y-3.6,f'SKALA {sc}',fontsize=4.2,va='center',zorder=21)
    if sc_mm and bar: scalebar(x+2*r+2.5+max(tw,30)+6,y-1.0,sc_mm,*bar)
def cutmark(v,p0,p1,lab,direction):
    """tanda potongan standar: garis tebal ujung + gelembung (huruf / lembar) + segitiga arah pandang."""
    a,b=v.p(*p0),v.p(*p1); dx,dy=b[0]-a[0],b[1]-a[1]; L_=math.hypot(dx,dy); ux,uy=dx/L_,dy/L_
    line([a,b],c=INK,lw=PEN['hh'],ls=(0,(12,2,2,2)),z=8)
    for q,s_ in ((a,1),(b,-1)):
        line([q,(q[0]+ux*6*s_,q[1]+uy*6*s_)],lw=PEN['b'],z=8.2)
        c=(q[0]-ux*3.4*s_,q[1]-uy*3.4*s_); ddx,ddy=direction
        ax.add_patch(MPoly([(c[0]+ddx*3.4+uy*2.6,c[1]+ddy*3.4-ux*2.6),(c[0]+ddx*3.4-uy*2.6,c[1]+ddy*3.4+ux*2.6),(c[0]+ddx*6.6,c[1]+ddy*6.6)],closed=True,fc=INK,ec=INK,lw=0.2,zorder=8.4))
        ax.add_patch(Circle(c,3.4,fc='white',ec=INK,lw=PEN['s'],zorder=8.5)); line([(c[0]-3.4,c[1]),(c[0]+3.4,c[1])],lw=PEN['hh'],z=8.55)
        ax.text(c[0],c[1]+1.5,lab,fontsize=4.6,ha='center',va='center',weight='bold',zorder=8.6); ax.text(c[0],c[1]-1.6,SHEET,fontsize=2.4,ha='center',va='center',zorder=8.6)
def panel(x0,y0,x1,y1): ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fill=False,ec=INK,lw=PEN['s'],zorder=19))

# ===================== Rev.1: teks min. 2,2 mm (geometri tidak berubah) =====================
import strkit as K
K.D.ax=ax; K.D.fig=fig; K.D.SHEET=SHEET; TM=K.F25
def txt(x,y,t,fs=0,ha='center',va='center',z=9,bg=True,**kw):
    return ax.text(x,y,t,fontsize=max(fs,TM),ha=ha,va=va,zorder=z,linespacing=1.0,bbox=dict(fc='white',ec='none',pad=0.4) if bg else None,**kw)
def dim(a,b,t,off=0,fs=0,z=8,side=1,out=None,**k): K.dim(a,b,t,off=off,f=TM,z=z,side=side,out=out,tick=1.2,bg=True)
def chain(v,xs,e,off=0,fs=0,vert=False,side=1): K.rantai(v,xs,e,off=off,f=TM,vert=vert,side=side,bg=True)
def level(x,y,t,fs=0,side='r',L=13): K.level(x,y,t,f=TM,side=side,w=L,bg=True)
def lead(p,q,t,fs=0,ha='left',c=INK,arrow=False,w=None): K.lead(p,q,t,f=TM,side='r' if ha=='left' else 'l',c=c,w=w)
def labels_col(items,xcol,ytop,ybot,fs=0,wrap=34,ha='left'): K.labels(items,xcol+0.0,ybot-5,ytop+5,w=wrap,f=TM,side='r' if ha=='left' else 'l',sh=2.5)
def vtitle(x,y,num,t,sc,sc_mm=None,bar=None,fs=None,f=K.F35,xb=None): K.judul(x,y,num,t,sc,sc_mm,bar,f=f,xb=xb)
def water_sym(x,y,t,w=14,fs=0,c=BLU,side='r'):
    s=1.5; poly([(x-s,y+s*1.5),(x+s,y+s*1.5),(x,y)],fc='white',ec=c,lw=PEN['s'],z=9.2)
    for k,ww in enumerate((3.2,2.2,1.2)): line([(x-ww,y-1.0-k*0.9),(x+ww,y-1.0-k*0.9)],c=c,lw=PEN['s'],z=9.2)
    ax.text(x+(2.6 if side=='r' else -2.6),y+2.6,t,fontsize=TM,ha='left' if side=='r' else 'right',va='center',zorder=9.3,color=c)
def cutmark(v,p0,p1,lab,direction):
    a,b=v.p(*p0),v.p(*p1); dx,dy=b[0]-a[0],b[1]-a[1]; L_=math.hypot(dx,dy); ux,uy=dx/L_,dy/L_; r=5.3
    line([a,b],c=INK,lw=PEN['hh'],ls=(0,(12,2,2,2)),z=8)
    for q,s_ in ((a,1),(b,-1)):
        line([q,(q[0]+ux*5*s_,q[1]+uy*5*s_)],lw=PEN['b'],z=8.2); c=(q[0]-ux*r*s_,q[1]-uy*r*s_); ddx,ddy=direction
        ax.add_patch(MPoly([(c[0]+ddx*r+uy*3.4,c[1]+ddy*r-ux*3.4),(c[0]+ddx*r-uy*3.4,c[1]+ddy*r+ux*3.4),(c[0]+ddx*(r+3.2),c[1]+ddy*(r+3.2))],closed=True,fc=INK,ec=INK,lw=0.2,zorder=8.4))
        ax.add_patch(Circle(c,r,fc='white',ec=INK,lw=PEN['s'],zorder=8.5)); line([(c[0]-r,c[1]),(c[0]+r,c[1])],lw=PEN['hh'],z=8.55)
        ax.text(c[0],c[1]+2.3,lab,fontsize=K.F3,ha='center',va='center',weight='bold',zorder=8.6); ax.text(c[0],c[1]-2.0,SHEET,fontsize=K.F22,ha='center',va='center',zorder=8.6)

# ===================== geometri (CAD) =====================
JWd=18.66; FRr=1.0; Lb=5.00; RIV=2.70
XW=-1.15; XE=XW+Lb; TOPW=0.50; PILE=lambda xo,sg: xo+sg*0.25
E_DK,E_GT,E_GB,E_CAP,E_BK,E_FT,E_FB,E_PB=0.40,0.0,-0.40,-0.45,-0.85,-2.50,-2.90,-10.90
GIR=[-9.0+2.0*i for i in range(10)]; ABL=18.00
POSTX=[XW+0.10+i*(Lb-0.20)/3 for i in range(4)]
E_BED,E_MAN,E_MAB=-2.00,-1.20,-0.80          # dasar, muka air normal, muka air banjir (asumsi)

# ===================== grid panel =====================
R1y,R2y,R3y=(312,582),(184,312),(52,184)
for (xa,xb) in ((22,152),(152,282),(282,612),(612,829)): panel(xa,R1y[0],xb,R1y[1])
for (xa,xb) in ((22,312),(312,462),(462,612),(612,829)): panel(xa,R2y[0],xb,R2y[1])
for (xa,xb) in ((22,122),(122,237),(237,332),(332,427),(427,572),(572,692),(692,829)): panel(xa,R3y[0],xb,R3y[1])

def plan_base(v):
    poly(v.pts([(RIV+0.30,-12.3),(6.3,-12.3),(6.3,12.3),(RIV+0.30,12.3)]),fc='#eeeeee',ec='none',z=2)
    line([v.p(RIV+0.30,-12.3),v.p(RIV+0.30,12.3)],lw=PEN['s'],z=3)
    txt(*v.p(5.75,-5.6),'JALAN RAYA',fs=4.2,rotation=90,z=3.5,bg=False)
    h_water(v.pts([(0,-12.3),(RIV,-12.3),(RIV,12.3),(0,12.3)]),sp=1.4)
    poly(v.pts([(-5.5,-12.3),(0,-12.3),(0,12.3),(-5.5,12.3)]),fc='#f5f5f5',ec='none',z=2)
    for sg in (-1,1): rect(v,-0.12,0,sg*10.33,sg*12.3,fc='#888',ec=INK,lw=PEN['hh'],z=4.8)
    line([v.p(-4.0,-12.2),v.p(-4.0,12.2)],c=GRY,lw=PEN['hh'],ls=(0,(10,2,2,2)),z=3)
    txt(*v.p(-3.7,-11.75),'AS GERBANG',fs=3.0,z=5)
    txt(*v.p(-2.05,-1.6),'JALAN AKSES PABRIK',fs=3.8,rotation=90,z=3.5,bg=False)
def deck_outline(v,dashed=False):
    th=np.linspace(0,math.pi/2,12); N=[(XE-FRr+FRr*math.sin(t),JWd/2+FRr-FRr*math.cos(t)) for t in th]
    P=[(XW,-JWd/2),(XE-FRr,-JWd/2)]+[(x,-y) for x,y in N]+[(x,y) for x,y in N[::-1]]+[(XW,JWd/2)]
    return poly(v.pts(P),fc='white' if not dashed else 'none',ec=INK,lw=PEN['b'] if not dashed else PEN['hh'],ls='-' if not dashed else (0,(4,2)),z=6)
def north(x,y):
    ax.add_patch(Circle((x,y),4.0,fill=False,ec=INK,lw=PEN['s'],zorder=9)); poly([(x,y+4.0),(x-1.8,y-2.6),(x,y-1.2)],fc=INK,ec=INK,lw=0.2,z=9.1); poly([(x,y+4.0),(x+1.8,y-2.6),(x,y-1.2)],fc='white',ec=INK,lw=0.3,z=9.1)
    ax.text(x,y+6.6,'U',fontsize=K.F25,ha='center',va='center',weight='bold',zorder=9.2)

# ---------- 1. TAMPAK ATAS 1:100 ----------
vA=V(28+5.5*10,455,10.0)
plan_base(vA); deck_outline(vA)
for sg in (-1,1):
    yy=sg*(JWd/2-0.10); line([vA.p(XW+0.05,yy),vA.p(XE-FRr,yy)],lw=PEN['m'],z=7)
    for xp in POSTX[:-1]+[XE-FRr]: ax.add_patch(Circle(vA.p(xp,yy),0.45,fc=INK,ec=INK,zorder=7.1))
txt(*vA.p(2.65,0.6),'LANTAI\nJEMBATAN\n+0,40',fs=4.0,z=7.5,bg=False)
cutmark(vA,(-4.6,GIR[6]),(5.5,GIR[6]),'A',(0,-1)); cutmark(vA,(1.35,-10.9),(1.35,10.9),'B',(-1,0))
chain(vA,[XW,0.0,RIV,XE],-12.3,off=-3.4,fs=3.3); dim(vA.p(XW,-12.3),vA.p(XE,-12.3),'5,00',off=-7.4,fs=3.5)
dim(vA.p(XE+0.6,-JWd/2),vA.p(XE+0.6,JWd/2),'18,66',off=2.5,side=-1); dim(vA.p(XE+1.4,-JWd/2-FRr),vA.p(XE+1.4,JWd/2+FRr),'20,66 (tepi jalan raya)',off=3,side=-1)
for sg in (-1,1): txt(*vA.p(XE-0.3,sg*(JWd/2+1.75)),'R1',fs=3.3,z=8,bg=False)
north(*vA.p(-3.6,9.6))
labels_col([(vA.p(XW+0.7,JWd/2-0.10),'railing pipa Ø3"'),(vA.p(-0.06,11.2),'pagar tembok batas'),(vA.p(0.5,-11.6),'sungai lebar 2,70 (notasi air)')],vA.p(-1.75,0)[0],vA.p(0,7.4)[1],vA.p(0,-9.0)[1],wrap=33,ha='right')
vtitle(25,319.2,'1','TAMPAK ATAS','1 : 100',f=K.F3)

# ---------- 2. DENAH STRUKTUR 1:100 ----------
vB=V(158+5.5*10,455,10.0)
plan_base(vB); deck_outline(vB,dashed=True)
for xo,sg,sd in ((XW,1,11),(XE,-1,21)):
    xp=PILE(xo,sg)
    rect(vB,xp-0.75,xp+0.75,-ABL/2,ABL/2,fc='none',ec=INK,lw=PEN['hh'],ls=(0,(3,1.5)),z=5)
    h_concrete(vB.pts([(min(xo,xo+sg*TOPW),-ABL/2),(max(xo,xo+sg*TOPW),-ABL/2),(max(xo,xo+sg*TOPW),ABL/2),(min(xo,xo+sg*TOPW),ABL/2)]),seed=sd,sp=1.0)
    for yy in GIR: ax.add_patch(Circle(vB.p(xp,yy),1.5,fill=False,ec=INK,lw=PEN['s'],zorder=6.2))
for yy in GIR: rect(vB,XW+0.05,XE-0.05,yy-0.10,yy+0.10,fc=STEEL,ec=INK,lw=PEN['hh'],z=6.6)
for xx in (PILE(XW,1),(XW+XE)/2,PILE(XE,-1)):
    for a_,b_ in zip(GIR[:-1],GIR[1:]): line([vB.p(xx,a_+0.10),vB.p(xx,b_-0.10)],c=STEEL,lw=PEN['s'],z=6.5,ls=(0,(3,1.2)))
chain(vB,GIR,XE+0.6,off=2.0,vert=True,side=-1)
chain(vB,[XW,PILE(XW,1),PILE(XE,-1),XE],-12.3,off=-3.4,fs=3.3)
cutmark(vB,(-4.6,GIR[6]),(5.5,GIR[6]),'A',(0,-1)); cutmark(vB,(1.35,-10.9),(1.35,10.9),'B',(-1,0))
labels_col([(vB.p(XW+0.7,GIR[8]),'WF 400 @2,00 (10 bh)'),(vB.p(PILE(XW,1),GIR[1]),'strauss Ø30 H 8 m'),
            (vB.p((XW+XE)/2,(GIR[3]+GIR[4])/2),'diafragma C150'),(vB.p(XW+0.25,-5.0),'balok kepala 50×40'),
            (vB.p(PILE(XW,1)-0.7,-7.0),'pondasi plat 1,50×0,40')],vB.p(-2.35,0)[0],vB.p(0,8.6)[1],vB.p(0,-10.2)[1],wrap=30,ha='right')
vtitle(154.5,319.2,'2','DENAH STRUKTUR','1 : 100',f=K.fs(2.75))

# ---------- 3. POTONGAN A-A 1:50 ----------
vC=V(437,522,25.0,brk=(-3.6,-10.3))
EB=E_DK-0.30
h_earth(vC.pts([(-3.0,E_FB-0.5),(XW-0.30,E_FB-0.5),(XW-0.30,EB),(-3.0,EB)]))
h_earth(vC.pts([(XE+0.30,E_FB-0.5),(6.0,E_FB-0.5),(6.0,EB),(XE+0.30,EB)]))
bank=[(XW+TOPW+0.05,E_BK),(0.0,E_BED+0.2),(0.25,E_BED),(RIV-0.25,E_BED),(RIV,E_BED+0.2),(XE-TOPW-0.05,E_BK)]
h_earth(vC.pts([(XW+0.80,E_FB-0.5),(XW+0.80,E_FT)]+bank+[(XE-0.80,E_FT),(XE-0.80,E_FB-0.5)]))
xl=lambda e:np.interp(e,[E_BED,E_BED+0.2,E_BK],[0.25,0.0,XW+TOPW+0.05]); xr=lambda e:np.interp(e,[E_BED,E_BED+0.2,E_BK],[RIV-0.25,RIV,XE-TOPW-0.05])
h_water(vC.pts([(xl(E_MAN),E_MAN),(xr(E_MAN),E_MAN),(RIV-0.25,E_BED),(0.25,E_BED)]),z=4.7,sp=1.4)
line([vC.p(xl(E_MAN),E_MAN),vC.p(xr(E_MAN),E_MAN)],c=BLU,lw=PEN['m'],z=4.8)
line([vC.p(xl(E_MAB),E_MAB),vC.p(xr(E_MAB),E_MAB)],c=BLU,lw=PEN['s'],ls=(0,(4,2)),z=4.8)
water_sym(vC.p(1.80,E_MAN)[0],vC.y(E_MAN),'M.A.N. -1,20 (asumsi)',fs=3.3)
water_sym(vC.p(0.55,E_MAB)[0],vC.y(E_MAB),'M.A.B. -0,80 (asumsi)',fs=3.3)
txt(*vC.p(RIV/2,E_BED-0.32),'DASAR SUNGAI ±-2,00 (asumsi)',fs=3.3,bg=False)
dim(vC.p(0.0,E_BED+0.25),vC.p(RIV,E_BED+0.25),'2,70 lebar sungai',off=0,fs=3.2)
for xo,sg,sd in ((XW,1,31),(XE,-1,41)):
    xp=PILE(xo,sg)
    h_concrete(vC.pts([(xp-0.75,E_FB),(xp+0.75,E_FB),(xp+0.75,E_FT),(xp-0.75,E_FT)]),seed=sd)
    xin_t=xo+sg*TOPW; h_stone(vC.pts([(xo-sg*0.30,E_FT),(xo+sg*0.80,E_FT),(xin_t,E_BK),(xo,E_BK)]),seed=sd+5,r=1.8)
    rect(vC,xp-0.125,xp+0.125,E_FT,E_BK,fc='white',ec=INK,lw=PEN['s'],z=5.6)
    for dx in (-0.08,0.08): line([vC.p(xp+dx,E_FT-0.30),vC.p(xp+dx,E_BK+0.05)],c=STEEL,lw=PEN['s'],z=5.7)
    h_concrete(vC.pts([(xo,E_BK),(xin_t,E_BK),(xin_t,E_CAP),(xo,E_CAP)]),seed=sd+7,sp=1.2)
    h_concrete(vC.pts([(xo,E_CAP),(xo+sg*0.25,E_CAP),(xo+sg*0.25,E_DK),(xo,E_DK)]),seed=sd+9,sp=1.2)
    for (e0,e1) in ((E_FB+0.10,vC.brk[0]),(vC.brk[1],E_PB)):
        rect(vC,xp-0.15,xp+0.15,e1,e0,fc='white',ec=INK,lw=PEN['s'],z=5.4)
        for dx in (-0.09,0.09): line([vC.p(xp+dx,e1+0.05),vC.p(xp+dx,e0)],c=STEEL,lw=PEN['hh'],z=5.5)
    poly([vC.p(xp-0.15,E_PB),vC.p(xp+0.15,E_PB),vC.p(xp,E_PB-0.25)],fc='white',ec=INK,lw=PEN['s'],z=5.5)
    brkmark(vC,xp-0.45,xp+0.45,vC.brk[0]); brkmark(vC,xp-0.45,xp+0.45,vC.brk[1])
    rect(vC,xp-0.10,xp+0.10,E_CAP,E_GB-0.016,fc='#444',ec=INK,lw=PEN['hh'],z=6.5)
    xa,xb=(xo-3.0,xo) if sg==1 else (xo,xo+3.0)
    h_concrete(vC.pts([(xa,E_DK-0.30),(xb,E_DK-0.30),(xb,E_DK-0.10),(xa,E_DK-0.10)]),seed=50+sg,sp=1.0)
    rect(vC,xa,xb,E_DK-0.10,E_DK,fc='#d6d6d6',ec=INK,lw=PEN['hh'],z=5.3)
    for k in range(3):
        ee=-1.25-0.1*k; poly(vC.pts([(xo+sg*0.18,ee),(xo+sg*0.62,ee-0.06),(xo+sg*0.62,ee-0.10),(xo+sg*0.18,ee-0.04)]),fc='white',ec=INK,lw=PEN['hh'],z=5.65) if k==0 else None
h_concrete(vC.pts([(XW+0.27,E_GT),(XE-0.27,E_GT),(XE-0.27,E_DK),(XW+0.27,E_DK)]),seed=61,sp=1.4)
for e in (E_GT+0.05,E_DK-0.05): line([vC.p(XW+0.32,e),vC.p(XE-0.32,e)],c=STEEL,lw=PEN['s'],z=5.8)
for xx in np.arange(XW+0.40,XE-0.30,0.15):
    for e in (E_GT+0.07,E_DK-0.07): ax.add_patch(Circle(vC.p(xx,e),0.35,fc=STEEL,ec='none',zorder=5.9))
rect(vC,XW+0.05,XE-0.05,E_GB,E_GT,fc='#f6d5d0',ec=STEEL,lw=PEN['s'],z=6.0)
for e in (E_GT-0.013,E_GB+0.013): line([vC.p(XW+0.05,e),vC.p(XE-0.05,e)],c=STEEL,lw=PEN['hh'],z=6.05)
for xb_ in (PILE(XW,1),PILE(XE,-1),(XW+XE)/2): rect(vC,xb_-0.005,xb_+0.005,E_GB+0.013,E_GT-0.013,fc=STEEL,ec=STEEL,lw=0.2,z=6.1)
for xx in np.arange(XW+0.20,XE-0.15,0.20): line([vC.p(xx,E_GT),vC.p(xx,E_GT+0.10)],c=STEEL,lw=PEN['s'],z=6.1)
for xx in (XW+0.25,XE-0.25): line([vC.p(xx+0.01,E_GT),vC.p(xx+0.01,E_DK)],c=INK,lw=PEN['m'],z=6.2)
for xp in POSTX:
    rect(vC,xp-0.038,xp+0.038,E_DK,E_DK+1.20,fc='white',ec=INK,lw=PEN['hh'],z=5.1); rect(vC,xp-0.10,xp+0.10,E_DK,E_DK+0.01,fc=INK,ec=INK,lw=0.2,z=5.15)
for e in (E_DK+0.40,E_DK+0.80,E_DK+1.20): rect(vC,XW+0.10,XE-0.10,e-0.038,e+0.038,fc='white',ec=INK,lw=PEN['hh'],z=5.05)
for e,t in ((E_DK+1.20,'+1,60'),(E_DK,'+0,40'),(E_GT,'±0,00'),(E_GB,'-0,40'),(E_BK,'-0,85'),(E_FT,'-2,50'),(E_FB,'-2,90'),(E_PB,'-10,90')):
    level(vC.p(6.05,e)[0],vC.y(e),t,fs=3.4,L=10)
chain(vC,[E_DK+1.20,E_DK,E_GT,E_GB,E_BK,E_FT,E_FB],5.55,fs=3.0,vert=True)
dim(vC.p(5.55,E_FB),vC.p(5.55,E_PB),'8,00 tiang',fs=3.0)
chain(vC,[XW,XW+TOPW,XE-TOPW,XE],E_PB-0.55,fs=3.5)
dim(vC.p(PILE(XW,1),E_PB-1.05),vC.p(PILE(XE,-1),E_PB-1.05),'4,50 tumpuan c/c',fs=3.5)
dim(vC.p(XW,E_PB-1.55),vC.p(XE,E_PB-1.55),'5,00 bentang',fs=3.5)
labels_col([(vC.p(XW+0.9,E_DK+1.20),'railing pipa Ø3" 3 baris, h 1,20'),
            (vC.p(-1.9,E_DK-0.20),'pelat injak 3,00×0,20'),
            (vC.p(XW+1.2,E_DK-0.10),'lantai beton fc\' 25 t 40, D16-150 ganda'),
            (vC.p(XW+1.6,E_GB+0.20),'WF 400×200×8×13 komposit, stud Ø19'),
            (vC.p(XW+0.26,E_DK-0.2),'siar muai 30 mm — lihat det. 7'),
            (vC.p(XW+0.15,E_CAP-0.15),'balok kepala 50×40 + dinding kepala t 25'),
            (vC.p(XW+0.25,-1.6),'pas. batu kali 1pc:4ps + kolom 25×25'),
            (vC.p(XW+0.40,-1.27),'suling-suling PVC Ø2" @1,00 — det. 13'),
            (vC.p(XW-0.4,E_FT-0.2),'pondasi plat 1,50×0,40×18,00'),
            (vC.p(PILE(XW,1),-3.2),'strauss Ø30 H 8 m, 6D12 + spiral Ø10')],329,568,362,wrap=45,ha='right')
vtitle(286,322,'3','POTONGAN A-A (MEMANJANG)','1 : 40',sc_mm=25,bar=(2,0.5),f=K.F4)

# ---------- 4. DETAIL TUMPUAN 1:10 ----------
vE=V(667,524,125.0)
h_concrete(vE.pts([(-0.30,E_CAP),(0.50,E_CAP),(0.50,E_BK-0.10),(-0.30,E_BK-0.10)]),seed=81,sp=3.0)
line([vE.p(-0.30,E_BK-0.10),vE.p(0.50,E_BK-0.10)],lw=PEN['s'],ls=(0,(6,2)),z=6)
h_concrete(vE.pts([(-0.30,E_CAP),(-0.05,E_CAP),(-0.05,E_DK),(-0.30,E_DK)]),seed=82,sp=3.0)
h_concrete(vE.pts([(-0.02,E_GT),(0.52,E_GT),(0.52,E_DK),(-0.02,E_DK)]),seed=83,sp=3.0)
line([vE.p(-0.035,E_GT),vE.p(-0.035,E_DK)],lw=PEN['hh'],z=7); poly(vE.pts([(-0.05,E_DK-0.03),(-0.02,E_DK-0.03),(-0.02,E_DK),(-0.05,E_DK)]),fc='#333',ec=INK,lw=0.2,z=7.1)
for e in (E_GT+0.05,E_DK-0.05): line([vE.p(0.02,e),vE.p(0.52,e)],c=STEEL,lw=PEN['m'],z=6.4)
for xx in np.arange(0.06,0.52,0.15):
    for e in (E_GT+0.072,E_DK-0.072): ax.add_patch(Circle(vE.p(xx,e),0.8,fc=STEEL,ec='none',zorder=6.5))
rect(vE,0.04,0.52,E_GB,E_GT,fc='#f6d5d0',ec=STEEL,lw=PEN['s'],z=6.0)
for e in (E_GT-0.013,E_GB+0.013): line([vE.p(0.04,e),vE.p(0.52,e)],c=STEEL,lw=PEN['s'],z=6.05)
xb=0.25; rect(vE,xb-0.005,xb+0.005,E_GB+0.013,E_GT-0.013,fc=STEEL,ec=STEEL,lw=0.2,z=6.1)
for xx in (0.12,0.32,0.52):
    rect(vE,xx-0.0095,xx+0.0095,E_GT,E_GT+0.10,fc='white',ec=STEEL,lw=PEN['hh'],z=6.2); rect(vE,xx-0.016,xx+0.016,E_GT+0.09,E_GT+0.10,fc=STEEL,ec=STEEL,lw=0.2,z=6.25)
rect(vE,xb-0.15,xb+0.15,E_GB-0.016,E_GB,fc='#777',ec=INK,lw=PEN['hh'],z=6.6)
rect(vE,xb-0.10,xb+0.10,E_GB-0.048,E_GB-0.016,fc='#333',ec=INK,lw=PEN['hh'],z=6.6)
for k in range(1,4): line([vE.p(xb-0.10,E_GB-0.016-0.008*k),vE.p(xb+0.10,E_GB-0.016-0.008*k)],c='white',lw=0.25,z=6.65)
rect(vE,xb-0.15,xb+0.15,E_CAP,E_GB-0.048,fc='#bbb',ec=INK,lw=PEN['hh'],z=6.55)
for dx in (-0.12,0.12):
    line([vE.p(xb+dx,E_GB+0.02),vE.p(xb+dx,E_CAP-0.38)],c=INK,lw=PEN['m'],z=6.7); line([vE.p(xb+dx-0.03,E_CAP-0.38),vE.p(xb+dx+0.03,E_CAP-0.38)],c=INK,lw=PEN['m'],z=6.7)
    rect(vE,xb+dx-0.02,xb+dx+0.02,E_GB,E_GB+0.012,fc=INK,ec=INK,lw=0.2,z=6.75)
for e in (E_CAP-0.05,E_BK-0.05):
    for xx in (-0.24,0.0,0.22,0.44): ax.add_patch(Circle(vE.p(xx,e),0.9,fc=STEEL,ec='none',zorder=6.3))
poly(vE.pts([(-0.25,E_CAP-0.05),(0.45,E_CAP-0.05),(0.45,E_BK-0.05),(-0.25,E_BK-0.05)]),ec=STEEL,lw=PEN['s'],z=6.3)
txt(*vE.p(0.10,E_BK-0.17),'pas. batu kali (bawah)',fs=3.2,bg=False)
labels_col([(vE.p(0.32,E_GT+0.06),'stud Ø19-100, 2 baris @200 (22 bh / ½ bentang)'),(vE.p(0.30,E_DK-0.05),'D16-150 atas & bawah, selimut 40'),
            (vE.p(-0.035,E_DK-0.015),'siar muai 30: filler + sealant poliuretan'),(vE.p(-0.17,E_CAP+0.40),'dinding kepala t 25, D13-200'),
            (vE.p(xb,E_GB+0.2),'pengaku tumpuan PL 10 kiri-kanan, las 6'),(vE.p(xb+0.13,E_GB-0.008),'plat landas 300×250×16, las 6'),
            (vE.p(xb,E_GB-0.032),'elastomer berlapis 300×200×32 (SNI 3967)'),(vE.p(xb,E_CAP-0.02),'grout non-susut 30 mm'),
            (vE.p(xb+0.12,E_CAP-0.25),'angkur 2 M20 L400, sisi bebas lubang slot'),(vE.p(0.40,E_BK+0.10),'balok kepala 50×40: 8D16, Ø10-150')],
           741,574,366,wrap=86,fs=4.1)
chain(vE,[-0.30,-0.05,xb-0.15,xb+0.15,0.50],E_BK-0.24,fs=3.1)
vtitle(616,322,'4','DETAIL TUMPUAN GELAGAR','1 : 8',sc_mm=125,bar=(0.3,0.1),f=K.F4)

# ---------- 5. POTONGAN B-B 1:100 ----------
vD=V(22.5+10.9*12.5,281,12.5,brk=(-3.6,-10.3))
h_earth(vD.pts([(-10.8,E_FB-0.5),(10.8,E_FB-0.5),(10.8,E_BED),(-10.8,E_BED)]),sp=1.8)
h_water(vD.pts([(-10.8,E_BED),(10.8,E_BED),(10.8,E_MAN),(-10.8,E_MAN)]),z=4.45,sp=1.6)
line([vD.p(-10.8,E_MAN),vD.p(10.8,E_MAN)],c=BLU,lw=PEN['s'],z=4.5); water_sym(vD.p(9.2,E_MAN)[0],vD.y(E_MAN),'M.A.N.',fs=3.0)
rect(vD,-ABL/2,ABL/2,E_FT,E_BK,fc='#f4f1ea',ec=GRY,lw=PEN['hh'],z=4.6,ls=(0,(3,1.5)))
rect(vD,-ABL/2,ABL/2,E_FB,E_FT,fc='none',ec=GRY,lw=PEN['hh'],z=4.6,ls=(0,(3,1.5)))
for yy in GIR:
    for (e0,e1) in ((E_FB,vD.brk[0]),(vD.brk[1],E_PB)): rect(vD,yy-0.15,yy+0.15,e1,e0,fc='none',ec=GRY,lw=PEN['hh'],ls=(0,(3,1.5)),z=4.65)
brkmark(vD,-10.8,10.8,vD.brk[0]); brkmark(vD,-10.8,10.8,vD.brk[1])
h_concrete(vD.pts([(-JWd/2,E_GT),(JWd/2,E_GT),(JWd/2,E_DK),(-JWd/2,E_DK)]),seed=71,sp=1.2)
for yy in GIR: wf_sec(vD.p(yy,0)[0],vD.y(E_GT),vD.sc,fc=STEEL)
for a_,b_ in zip(GIR[:-1],GIR[1:]): rect(vD,a_+0.10,b_-0.10,-0.30,-0.15,fc='none',ec=STEEL,lw=PEN['hh'],z=6.8)
for sg in (-1,1):
    yy=sg*(JWd/2-0.10); rect(vD,yy-0.038,yy+0.038,E_DK,E_DK+1.20,fc=INK,ec=INK,lw=0.2,z=7)
    for e in (E_DK+0.40,E_DK+0.80,E_DK+1.20): ax.add_patch(Circle(vD.p(yy,e),0.38,fc='white',ec=INK,lw=PEN['hh'],zorder=7.1))
for e,t in ((E_DK+1.20,'+1,60'),(E_DK,'+0,40'),(E_GB,'-0,40'),(E_FT,'-2,50'),(E_FB,'-2,90'),(E_PB,'-10,90')): level(vD.p(10.95,e)[0],vD.y(e),t,fs=3.4,L=10)
chain(vD,[-JWd/2]+GIR+[JWd/2],E_PB-0.6,fs=3.0)
dim(vD.p(-JWd/2,E_PB-1.25),vD.p(JWd/2,E_PB-1.25),'18,66 lebar lantai',fs=3.5)
lead(vD.p(GIR[2]-0.6,-0.2),vD.p(GIR[2]+0.5,1.05),'diafragma C150×65×20×3,2'); txt(*vD.p(0,-1.65),'muka abutmen (tampak belakang)',bg=False)
vtitle(26,194,'5','POTONGAN B-B (MELINTANG)','1 : 80',sc_mm=12.5,bar=(5,1))

# ---------- 6. PENAMPANG KOMPOSIT 1:10 ----------
vF=V(372,259,125.0)
h_concrete(vF.pts([(-0.40,E_GT),(0.40,E_GT),(0.40,E_DK),(-0.40,E_DK)]),seed=91,sp=3.0)
for xx in (-0.40,0.40): line([vF.p(xx,E_GT-0.02),vF.p(xx,E_DK+0.02)],lw=PEN['s'],ls=(0,(4,2)),z=6.3)
for e in (E_GT+0.05,E_DK-0.05): line([vF.p(-0.38,e),vF.p(0.38,e)],c=STEEL,lw=PEN['m'],z=6.4)
for xx in np.arange(-0.30,0.38,0.15):
    for e in (E_GT+0.072,E_DK-0.072): ax.add_patch(Circle(vF.p(xx,e),0.8,fc=STEEL,ec='none',zorder=6.5))
wf_sec(vF.p(0,0)[0],vF.y(E_GT),vF.sc,fc='#f2c4bd')
for dx in (-0.05,0.05):
    rect(vF,dx-0.0095,dx+0.0095,E_GT,E_GT+0.10,fc='white',ec=STEEL,lw=PEN['hh'],z=6.6); rect(vF,dx-0.016,dx+0.016,E_GT+0.09,E_GT+0.10,fc=STEEL,ec=STEEL,lw=0.2,z=6.65)
dim(vF.p(-0.10,E_GB-0.05),vF.p(0.10,E_GB-0.05),'200',fs=3.0); dim(vF.p(-0.20,E_GB),vF.p(-0.20,E_GT),'400',fs=3.0); dim(vF.p(-0.45,E_GT),vF.p(-0.45,E_DK),'400',fs=3.0)
labels_col([(vF.p(0.05,E_GT+0.07),'stud Ø19-100, 2 baris @200'),(vF.p(0.30,E_DK-0.072),'D16-150 atas 2 arah'),(vF.p(0.30,E_GT+0.072),'D16-150 bawah 2 arah'),
            (vF.p(0.004,-0.20),'WF 400×200×8×13 BJ37'),(vF.p(0.09,E_GB+0.006),'b eff 1,125 m; gelagar @2,00')],427,304,212,wrap=33.5,fs=3.5)
vtitle(316,194,'6','PENAMPANG KOMPOSIT','1 : 8')

# ---------- 7. DETAIL SIAR MUAI 1:5 ----------
vJ=V(527,209,400.0)
h_concrete(vJ.pts([(-0.13,0.0),(-0.015,0.0),(-0.015,0.20),(-0.13,0.20)]),seed=101,sp=3.0)
h_concrete(vJ.pts([(0.015,0.0),(0.13,0.0),(0.13,0.20),(0.015,0.20)]),seed=102,sp=3.0)
for sg in (-1,1):
    x0_=sg*0.015; poly(vJ.pts([(x0_,0.20),(x0_+sg*0.10,0.20),(x0_+sg*0.10,0.19),(x0_+sg*0.01,0.19),(x0_+sg*0.01,0.10),(x0_,0.10)]),fc=INK,ec=INK,lw=0.2,z=6.5)
    line([vJ.p(x0_+sg*0.06,0.19),vJ.p(x0_+sg*0.06,0.11)],c=INK,lw=PEN['s'],z=6.4)
rect(vJ,-0.015,0.015,0.02,0.18,fc='#e8e8e8',ec=INK,lw=PEN['hh'],z=6.3); rect(vJ,-0.015,0.015,0.18,0.20,fc='#333',ec=INK,lw=PEN['hh'],z=6.35)
dim(vJ.p(-0.015,0.24),vJ.p(0.015,0.24),'30',fs=3.0); dim(vJ.p(-0.15,0.0),vJ.p(-0.15,0.20),'200',fs=3.0)
labels_col([(vJ.p(0.0,0.19),'sealant poliuretan 20 mm'),(vJ.p(0.0,0.08),'filler karet kompresibel'),(vJ.p(0.07,0.195),'siku L100×100×10 + stud Ø13-300')],583,300,212,wrap=27.5,fs=3.5)
txt(*vJ.p(-0.075,0.04),'pelat injak',fs=3.4,bg=False); txt(*vJ.p(0.075,0.04),'lantai\njembatan',fs=3.4,bg=False)
vtitle(466,194,'7','DETAIL SIAR MUAI','1 : 2,5')

# ---------- 8. TAMPAK ATAS BANTALAN 1:10 + KONSEP ANGKUR ----------
vI=V(677,256,250.0)
rect(vI,-0.15,0.15,-0.125,0.125,fc='#ddd',ec=INK,lw=PEN['s'],z=6)
rect(vI,-0.10,0.10,-0.15,0.15,fc='none',ec=INK,lw=PEN['hh'],ls=(0,(3,1.5)),z=6.2)
rect(vI,-0.10,0.10,-0.17,0.17,fc='none',ec=STEEL,lw=PEN['s'],z=6.1)
for dy in (-0.004,0.004): line([vI.p(-0.10,dy),vI.p(0.10,dy)],c=STEEL,lw=PEN['hh'],z=6.15)
for dx in (-0.12,0.12):
    poly([vI.p(dx-0.0125,-0.03),vI.p(dx+0.0125,-0.03),vI.p(dx+0.0125,0.03),vI.p(dx-0.0125,0.03)],fc='white',ec=INK,lw=PEN['hh'],z=6.3)
    ax.add_patch(Circle(vI.p(dx,0),0.9,fc=INK,ec=INK,zorder=6.4))
dim(vI.p(-0.15,-0.165),vI.p(0.15,-0.165),'300',fs=3.0); dim(vI.p(-0.20,-0.125),vI.p(-0.20,0.125),'250',fs=3.0); dim(vI.p(-0.12,0.205),vI.p(0.12,0.205),'240 (as angkur)',fs=3.0)
labels_col([(vI.p(0.12,0.03),'lubang slot 25×60 (sisi timur / bebas); Ø24 bulat (sisi barat / jepit)'),(vI.p(-0.05,0.14),'elastomer 300×200 (putus-putus)'),
            (vI.p(0.08,0.16),'sayap bawah WF 200'),(vI.p(0.14,-0.10),'plat landas 300×250×16')],728,304,212,wrap=99,fs=3.9)
vtitle(616,194,'8','TAMPAK ATAS BANTALAN','1 : 4')

# ---------- 9. DETAIL RAILING 1:25 ----------
vG=V(36,104,40.0)
h_concrete(vG.pts([(-0.10,-0.20),(1.92,-0.20),(1.92,0),(-0.10,0)]),seed=95,sp=1.4)
for xp in (0.0,1.633):
    rect(vG,xp-0.038,xp+0.038,0.01,1.20,fc='white',ec=INK,lw=PEN['s'],z=6); rect(vG,xp-0.10,xp+0.10,0.0,0.01,fc=INK,ec=INK,lw=0.2,z=6.1)
    for dx in (-0.07,0.07): line([vG.p(xp+dx,0.02),vG.p(xp+dx,-0.18)],c=INK,lw=PEN['s'],ls=(0,(2,1)),z=6.2)
for e in (0.40,0.80,1.20): rect(vG,-0.05,1.88,e-0.038,e+0.038,fc='white',ec=INK,lw=PEN['s'],z=5.9)
chain(vG,[0.0,0.40,0.80,1.20],1.98,fs=3.1,vert=True); dim(vG.p(0,-0.30),vG.p(1.633,-0.30),'±1,63',fs=3.1)
lead(vG.p(0.5,1.238),vG.p(0.12,1.62),'tiang & 3 pipa Ø3" (76,3×3,2) galvanis',fs=3.5)
lead(vG.p(0.08,0.005),vG.p(0.33,-0.58),'base plate 200×200×10,\n4 M16 L300',fs=3.5)
vtitle(25,62,'9','DETAIL RAILING','1 : 25')

# ---------- 10. DETAIL STRAUSS & PONDASI PLAT 1:20 ----------
vH=V(166,292,50.0,brk=(-3.3,-10.5))
h_earth(vH.pts([(-0.85,vH.brk[0]+0.05),(0.85,vH.brk[0]+0.05),(0.85,E_FT+0.25),(-0.85,E_FT+0.25)]),sp=1.8)
h_earth(vH.pts([(-0.6,E_PB-0.15),(0.6,E_PB-0.15),(0.6,vH.brk[1]-0.05),(-0.6,vH.brk[1]-0.05)]),sp=1.8)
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
dim(vH.p(-0.75,E_FT+0.12),vH.p(0.75,E_FT+0.12),'1,50',fs=3.0); dim(vH.p(-0.85,E_FB),vH.p(-0.85,E_FT),'0,40',fs=3.0)
labels_col([(vH.p(0.4,E_FB+0.085),'D16-150 bawah 2 arah, D13-200 atas'),(vH.p(0.09,E_FT-0.15),'stek 6D12 ≥ 50 cm'),
            (vH.p(0.10,-3.1),'spiral Ø10-75 (1 m atas) / Ø10-150'),(vH.p(0.0,-10.6),'ujung -10,90, beton fc\' 20')],208.5,176,104,wrap=26,fs=3.3)
cx,cy=(217,86); r=15.0
ax.add_patch(Circle((cx,cy),r,fc='white',ec=INK,lw=PEN['s'],zorder=6)); ax.add_patch(Circle((cx,cy),r-5,fill=False,ec=STEEL,lw=PEN['s'],zorder=6.1))
for k in range(6): ax.add_patch(Circle((cx+(r-6.2)*math.cos(k*math.pi/3),cy+(r-6.2)*math.sin(k*math.pi/3)),0.65,fc=STEEL,ec='none',zorder=6.2))
txt(cx,cy,'Ø300\n6D12',fs=3.0,bg=False); txt(cx,cy-r-2.4,'pot. tiang 1 : 10',fs=2.9,bg=False)
vtitle(125,62,'10','STRAUSS & PONDASI','1 : 20')

# ---------- 12. DETAIL SAMBUNGAN DIAFRAGMA 1:8 ----------
vK=V(257,150,125.0)
h_concrete(vK.pts([(-0.13,0.0),(0.27,0.0),(0.27,0.08),(-0.13,0.08)]),seed=111,sp=1.4)
for (e0,e1) in ((-0.013,0.0),(-0.40,-0.387)): rect(vK,-0.10,0.10,e0,e1,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
rect(vK,-0.004,0.004,-0.387,-0.013,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
for xx in (-0.05,0.05): rect(vK,xx-0.0095,xx+0.0095,0.0,0.06,fc='white',ec=STEEL,lw=PEN['hh'],z=6.1)
rect(vK,0.004,0.10,-0.275,-0.125,fc='#d8d8d8',ec=INK,lw=PEN['s'],z=6.2)
rect(vK,0.06,0.26,-0.275,-0.125,fc='white',ec=STEEL,lw=PEN['s'],z=6.3)
for e,ls_ in ((-0.1282,'-'),(-0.2718,'-'),(-0.145,(0,(3,1.5))),(-0.255,(0,(3,1.5)))): line([vK.p(0.06,e),vK.p(0.26,e)],c=STEEL,lw=PEN['hh'],z=6.35,ls=ls_)
for e in (-0.165,-0.235):
    ax.add_patch(Circle(vK.p(0.08,e),1.5,fc='white',ec=INK,lw=PEN['s'],zorder=6.5))
    line([(vK.p(0.08,e)[0]-1.1,vK.y(e)),(vK.p(0.08,e)[0]+1.1,vK.y(e))],lw=PEN['hh'],z=6.6); line([(vK.p(0.08,e)[0],vK.y(e)-1.1),(vK.p(0.08,e)[0],vK.y(e)+1.1)],lw=PEN['hh'],z=6.6)
for e,d in ((-0.13,-1),(-0.27,1)): poly([vK.p(0.004,e),vK.p(0.018,e),vK.p(0.004,e+d*0.014)],fc=INK,ec=INK,lw=0.2,z=6.7)
xb_=vK.p(0.26,0)[0]; line([(xb_,vK.y(-0.11)),(xb_,vK.y(-0.19)),(xb_+1.2,vK.y(-0.195)),(xb_-1.2,vK.y(-0.205)),(xb_,vK.y(-0.21)),(xb_,vK.y(-0.29))],lw=PEN['s'],z=6.8)
dim(vK.p(-0.13,-0.40),vK.p(-0.13,0.0),'400',fs=2.9); dim(vK.p(0.272,-0.275),vK.p(0.272,-0.125),'150',side=-1)
dim(vK.p(0.115,-0.235),vK.p(0.115,-0.165),'70',fs=2.7); dim(vK.p(-0.10,-0.43),vK.p(0.10,-0.43),'200',fs=2.9)
labels_col([(vK.p(0.18,-0.15),'C150×65×20×3,2 @ 3 baris'),(vK.p(0.05,-0.26),'PL 8 tab, las sudut 6 dua sisi'),
            (vK.p(0.08,-0.165),'2 baut M16 A325 + ring'),(vK.p(0.0,-0.33),'gelagar WF 400×200×8×13'),(vK.p(0.05,0.03),'stud Ø19 + lantai t 40')],
           295.5,176,90,wrap=34,fs=3.2)
vtitle(240,62,'12','SAMB. DIAFRAGMA','1 : 8')

# ---------- 13. DETAIL SULING-SULING ABUTMEN 1:25 ----------
vS=V(358,170,40.0)
xb=lambda e: float(np.interp(e,[-2.5,-0.85],[-0.30,0.0])); xf=lambda e: float(np.interp(e,[-2.5,-0.85],[0.80,0.50]))
EB2=-2.25
h_earth(vS.pts([(-0.60,EB2),(xb(EB2),EB2),(xb(-0.85),-0.85),(-0.60,-0.85)]),sp=1.6)
h_earth(vS.pts([(xf(E_BED),E_BED),(1.00,E_BED),(1.00,EB2),(xf(EB2),EB2)]),sp=1.6)
h_water(vS.pts([(xf(E_MAN),E_MAN),(1.00,E_MAN),(1.00,E_BED),(xf(E_BED),E_BED)]),z=4.7,sp=1.3)
line([vS.p(xf(E_MAN),E_MAN),vS.p(1.0,E_MAN)],c=BLU,lw=PEN['s'],z=4.8)
h_stone(vS.pts([(xb(EB2),EB2),(xf(EB2),EB2),(xf(-0.85),-0.85),(xb(-0.85),-0.85)]),seed=121,r=1.5)
h_concrete(vS.pts([(0.0,-0.85),(0.50,-0.85),(0.50,-0.62),(0.0,-0.62)]),seed=122,sp=1.3)
brkmark(vS,-0.05,0.55,-0.62); brkmark(vS,-0.35,0.85,EB2)
ei,eo=-1.25,-1.265
fp=[(xb(ei-0.14)-0.25,ei-0.14),(xb(ei-0.14),ei-0.14),(xb(ei+0.14),ei+0.14),(xb(ei+0.14)-0.25,ei+0.14)]
pt_=poly(vS.pts(fp),fc='#efe6cf',ec=INK,lw=PEN['hh'],z=5.6,ls=(0,(2,1)))
rng_=np.random.default_rng(7)
for k in range(26):
    q=(rng_.uniform(fp[0][0],fp[1][0]),rng_.uniform(fp[0][1],fp[2][1])); c__=Circle(vS.p(*q),0.45,fill=False,ec='#555',lw=0.3,zorder=5.7); ax.add_patch(c__); c__.set_clip_path(pt_)
P_=[(xb(ei)-0.02,ei+0.025),(xf(eo)+0.06,eo+0.025),(xf(eo)+0.06,eo-0.025),(xb(ei)-0.02,ei-0.025)]
poly(vS.pts(P_),fc='white',ec=INK,lw=PEN['s'],z=5.9)
a0=vS.p(xf(eo)+0.08,eo-0.03); ax.annotate('',xy=(a0[0]+1.5,a0[1]-5),xytext=a0,arrowprops=dict(arrowstyle='->',lw=0.4,color=BLU),zorder=6)
water_sym(vS.p(0.92,E_MAN)[0],vS.y(E_MAN),'',side='l'); ax.text(*vS.p(0.83,-1.62),'M.A.N.',fontsize=TM,color=BLU,ha='center',va='center',zorder=9.3)
labels_col([(vS.p(xf(-1.5)-0.2,-1.5),'pas. batu kali 1pc:4ps'),(vS.p(0.25,eo+0.012),'pipa PVC Ø2" @1,00, miring 2%'),
            (vS.p(xb(ei)-0.12,ei+0.05),'ijuk + kerikil 2–3 cm, bungkus geotekstil'),(vS.p(-0.45,-1.9),'timbunan dipadatkan')],
           400.5,176,88,wrap=25.5,fs=3.1)
vtitle(335,62,'13','SULING-SULING','1 : 25')

# ---------- 11. KEY PLAN — SITEPLAN LEMBAR 4 (highlight) ----------
os.environ.update(SHIFT6='1',VERSI='TUKAR,K2030',SUMUR_JEDA='1',EAST_ATTACH='1',JEDA='10')
import geom as GM
_units,_oth=GM.build(); LOCk=GM.LOC; VR0,VR1=GM.P['V_R0'],GM.P['V_R1']; VCk=(VR0+VR1)/2
umax=max(c[0] for c in LOCk); ks=round(134.0/(umax+10.2),3); kx0,ky0=566-10.2*ks,84
kp=lambda u,v:(kx0-u*ks,ky0+v*ks)
poly([kp(u,v) for u,v in LOCk],fc='#f7f7f7',ec=INK,lw=PEN['m'],z=5)
poly([kp(0.12,VR0),kp(umax-6,VR0),kp(umax-6,VR1),kp(0.12,VR1)],fc='#d9d9d9',ec='none',z=5.1)
for x in _units:
    poly([kp(x['u0'],x['v0']),kp(x['u1'],x['v0']),kp(x['u1'],x['v1']),kp(x['u0'],x['v1'])],fc='#e8e8e8' if x.get('arsir') else '#cfcfcf',ec='#666',lw=0.25,z=5.2)
for k_ in ('kantor','mess','toilet','musholla','tumum'):
    b=_oth.get(k_)
    if isinstance(b,tuple) and b[1]>b[0]: poly([kp(b[0],b[2]),kp(b[1],b[2]),kp(b[1],b[3]),kp(b[0],b[3])],fc='#bdbdbd',ec='#555',lw=0.25,z=5.25)
poly([kp(0,-6),kp(-2.7,-6),kp(-2.7,196),kp(0,196)],fc='#cfe2f5',ec='none',z=5.05)
poly([kp(-3.0,-6),kp(-10.2,-6),kp(-10.2,196),kp(-3.0,196)],fc='#e3e3e3',ec='none',z=5.0)
txt(*kp(-6.6,168),'JL. RAYA',fs=2.8,rotation=90,bg=False); txt(*kp(150,VCk),'JALAN AKSES PABRIK',fs=2.8,bg=False)
txt(*kp(110,35),'BLOK A',fs=3.0,bg=True); txt(*kp(110,125),'BLOK B',fs=3.0,bg=True)
bc=kp(-1.35,VCk)
poly([kp(1.15,VCk-10.33),kp(-3.85,VCk-10.33),kp(-3.85,VCk+10.33),kp(1.15,VCk+10.33)],fc=RED,ec=RED,lw=0.3,z=5.4)
ax.add_patch(Circle(bc,6.0,fill=False,ec=RED,lw=PEN['b'],zorder=5.5,ls=(0,(3,1.5))))
lead((bc[0]-1,bc[1]+5.8),(bc[0]-30,kp(0,196)[1]+6),'LOKASI JEMBATAN 18,66 / 20,66',fs=3.4,ha='right',c=RED)
north(kx0-umax*ks+6,ky0+165*ks)
vtitle(430,62,'11','KEY PLAN — SITEPLAN',f'± 1 : {int(round(1000/ks,-2)):,}'.replace(',','.'))

# ---------- JADWAL MATERIAL + LEGENDA + SIMBOL ----------
def table(x,y,title,rows,cw,fs=0,rh=5.0,tfs=0,al=None): return K.tabel(x,y,title,rows,cw,f=TM,rh=rh,tf=K.F3,al=al)
TX=575
y_=table(TX,182.5,'JADWAL MATERIAL (perkiraan)',[('Bahan','Spesifikasi','Jumlah'),
    ('Gelagar','WF 400×200×8×13, L 4,90','10 bh / 3,23 t'),('Stud','Ø19×100 las busur','440 bh'),('Diafragma','C150×65×20×3,2','27 bh'),
    ('Bantalan','elastomer + PL 16','20 set'),('Angkur','M20 L400 galvanis','40 bh'),('Lantai','beton fc\' 25 t 40','37,3 m³'),
    ('Tul. lantai','D16-150 ganda','± 4,7 t'),('Kepala abutmen','beton fc\' 25','13,2 m³'),('Pondasi plat','1,50×0,40×18,00','21,6 m³'),
    ('Batu kali','1pc : 4ps','47,5 m³'),('Strauss','Ø30 H 8 m','20 titik'),('Railing','pipa Ø3" galvanis','30 m\' + 8 tg'),('Pelat injak','3,00×0,20×18,66','2 bh'),
    ('Suling PVC','Ø2" L 1,0','36 bh')],[31,47,37],rh=5.1)
lg=[('conc','beton'),('stone','batu kali'),('earth','tanah'),('water','air sungai'),('steel','baja, tul.'),('fill','ijuk + kerikil')]
yl=y_-1.2; ax.text(TX,yl,'LEGENDA & SIMBOL',fontsize=K.F3,weight='bold',va='top',zorder=10); yl-=10.2
for i,(k_,t_) in enumerate(lg):
    x_=TX+(i%3)*39; yy_=yl-(i//3)*6.2; P=[(x_,yy_),(x_+8,yy_),(x_+8,yy_+4.4),(x_,yy_+4.4)]
    if k_=='conc': h_concrete(P,seed=5,sp=1.2,z=10)
    elif k_=='stone': h_stone(P,seed=6,r=1.2,z=10)
    elif k_=='earth': h_earth(P,z=10,sp=1.0); poly(P,ec=INK,lw=PEN['hh'],z=10.2)
    elif k_=='water': h_water(P,z=10,sp=1.4); poly(P,ec=INK,lw=PEN['hh'],z=10.2)
    elif k_=='fill': poly(P,fc='#efe6cf',ec=INK,lw=PEN['hh'],z=10,ls=(0,(2,1)))
    else: poly(P,fc=STEEL,ec=INK,lw=PEN['hh'],z=10)
    ax.text(x_+9.5,yy_+2.2,t_,fontsize=TM,va='center',zorder=10)
ys_=yl-2*6.2+1.2
level(TX+3,ys_-1.8,'elevasi',L=16); water_sym(TX+42,ys_-1.8,'muka air')
line([(TX+78,ys_),(TX+88,ys_)],lw=PEN['hh'],z=9); ax.add_patch(Circle((TX+78,ys_),0.6,fc=INK,ec=INK,zorder=9)); ax.text(TX+89.5,ys_,'keterangan',fontsize=TM,va='center',zorder=9)

# ---------- CEK STRUKTUR + CATATAN + ACUAN ----------
CX=695
y2=table(CX,182.5,'CEK STRUKTUR (SNI 1725 / 1729)',[('Item','Hasil'),
    ('Bentang / jarak gelagar',f'{CJ["L"]:.2f} / {CJ["s"]:.2f} m'.replace('.',',')),('Roda truk T rencana',f'{CJ["P_w"]} kN (DF, FBD 30%)'.replace('.',',')),
    ('Mu / Vu',f'{CJ["Mu"]:.0f} kNm / {CJ["Vu"]:.0f} kN'),
    ('WF400 non-komposit',f'φMn {CJ["phiMn_nc"]:.0f} kNm → {CJ["r_nc"]} TIDAK CUKUP'.replace('.',',')),
    ('WF400 komposit',f'φMn {CJ["phiMn_c"]:.0f} kNm → {CJ["r_c"]} OK'.replace('.',',')),
    ('Geser / lendutan',f'{CJ["r_v"]} OK / {CJ["dLL"]} < {CJ["dlim"]} mm OK'.replace('.',',')),
    ('Stud / beban tiang',f'{CJ["Nst"]} → pasang 22 / ±{CJ["Npile"]/10:.0f} t per tiang'.replace('.',','))],[46,85],rh=5.1)
notes=['Dimensi struktur ikut CAD JEMBATAN1/2; stud, bantalan, kepala abutmen, pelat injak, diafragma, suling & siar muai = tambahan standar.',
       'Bentang 5,00 m > lebar sungai 2,70 m sebagai cadangan: abutmen kiri-kanan di luar alur air.',
       'Abutmen timur masuk bahu jalan raya ±0,85 m → izin dinas PU / pemilik jalan.',
       'Elevasi relatif: ±0,00 = muka atas gelagar; lantai +0,40 = muka jalan masuk. M.A.N, M.A.B & dasar sungai asumsi: wajib ukur + sondir.',
       'Beton fc\' 25 (strauss fc\' 20); tulangan BJTS 420 / BJTP 280; baja BJ37, baut A325, las E70xx, cat zinc primer 75 µm.',
       'Gelagar wajib komposit; angka cek di atas pendahuluan — verifikasi ahli struktur bersertifikat (SKK).']
yc=y2-1.0; ax.text(CX,yc,'CATATAN',fontsize=K.F3,weight='bold',va='top',zorder=10); yc-=5.2
for n_ in notes:
    for k_,l_ in enumerate(K.wrapmm(n_,128,TM)):
        ax.text(CX+(0 if k_==0 else 2.6),yc,('• ' if k_==0 else '')+l_,fontsize=TM,va='top',zorder=10,color=RED if 'wajib komposit' in n_ else INK); yc-=4.05
    yc-=0.35
yc-=0.6; ax.text(CX,yc,'ACUAN',fontsize=K.F3,weight='bold',va='top',zorder=10); yc-=5.0
for l_ in ['SNI 1725:2016 pembebanan jembatan • SNI 1729:2020 baja','SNI 2847:2019 beton • SNI 3967:2008 bantalan elastomer',
           'Spek. Umum Bina Marga 2018 rev.2 • SNI 8460:2017 geoteknik']:
    ax.text(CX,yc,l_,fontsize=TM,va='top',zorder=10); yc-=4.1
out=os.environ.get('OUTJ','/home/claude/work_e/out/STR-01 Detail Jembatan LOD400.pdf')
if os.environ.get('TXTCHK','1')=='1':
    import textcheck as TC
    ov=TC.overlaps(fig); print(f'TEXT-OVERLAP STR-05: {len(ov)}')
    for ar,a_,b_ in ov[:60]: print(f'  {ar:6.2f} @({a_[0]:.0f},{a_[1]:.0f}) [{a_[4]}] x [{b_[4]}]')
print('catatan y akhir',round(yc,1),' tabel kiri y akhir',round(y_,1))
K.save('STR-05','Detail Jembatan')
