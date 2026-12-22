"""draftkit — primitif gambar kerja A1 (mm kertas) bersama: lembar, hatch, dimensi, notasi, tabel, kop SAP.
Dipakai lembar gudang Mojowiryo LOD 400. Semua artist ber-layer (cadlayer) untuk ekspor DXF."""
import os, ast, json, math, datetime, textwrap
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon as MPoly, Circle, Ellipse, Wedge
import cadlayer as CADL
import style as S
PEN=S.PEN; INK='#111'; RED='#b03030'; BLU='#1f5fa8'; STEEL='#c0392b'; GRY='#777'
SHEET='ARS-01'; ax=None; fig=None
_src=open('/home/claude/work_f/make.py').read().replace("'Rev.0 • '+datetime.date.today().strftime('%d-%m-%Y')","'Rev.1 · 22-12-2026'"); assert 'Rev.1 • 22-12-2026' in _src; _tree=ast.parse(_src)
_g=dict(INK=INK,Rectangle=Rectangle,os=os,datetime=datetime,PROYEK_NAMA='PABRIK INSCOM',PEMILIK_NAMA='INScom',A_SITE=55582.837,CADL=CADL)
for nd in _tree.body:
    if isinstance(nd,ast.FunctionDef) and nd.name in ('_fit','kop_strip'): exec(compile(ast.Module([nd],[]),'make','exec'),_g)
kop_strip=_g['kop_strip']
W,H=841.0,594.0; X0,Y0,X1,Y1=20,10,831,584; KH=40
def sheet(judul,no,lembar,skala='SEPERTI\nTERTERA'):
    global ax,fig,SHEET
    SHEET=no
    fig=plt.figure(figsize=(W/25.4,H/25.4)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis('off')
    with CADL.layer('KOP'):
        ax.add_patch(Rectangle((X0,Y0),X1-X0,Y1-Y0,fill=False,lw=1.6,ec=INK,zorder=20))
    kop_strip(ax,X0,Y0,X1-X0,KH,judul,no,skala,lembar,'A1 (841×594)',f=1.45)
    return fig,ax
def save(path_pdf,dxf=None,png=None):
    import textcheck as TC
    ov=TC.overlaps(fig); print(f'TEXT-OVERLAP {SHEET}: {len(ov)}')
    for ar,a_,b_ in ov[:40]: print(f'  {ar:6.2f} @({a_[0]:.0f},{a_[1]:.0f}) [{a_[4]}] x [{b_[4]}]')
    fig.savefig(path_pdf)
    if png: fig.savefig(png,dpi=70)
    if dxf:
        import dxfexport; dxfexport.export(fig,dxf)
    plt.close(fig); return len(ov)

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

def north(x,y):
    ax.add_patch(Circle((x,y),4.0,fill=False,ec=INK,lw=PEN['s'],zorder=9)); poly([(x,y+4.0),(x-1.8,y-2.6),(x,y-1.2)],fc=INK,ec=INK,lw=0.2,z=9.1); poly([(x,y+4.0),(x+1.8,y-2.6),(x,y-1.2)],fc='white',ec=INK,lw=0.3,z=9.1)
    ax.text(x,y+6.2,'U',fontsize=5.5,ha='center',va='center',weight='bold',zorder=9.2)
def table(x,y,title,rows,cw,fs=3.9,rh=5.3,tfs=5.0):
    ax.text(x,y,title,fontsize=tfs,weight='bold',va='top',zorder=10); y-=5.6
    ax.plot([x,x+sum(cw)],[y+1.4,y+1.4],c=INK,lw=PEN['s'],zorder=10)
    for i,r_ in enumerate(rows):
        xx=x
        for j,c_ in enumerate(r_): ax.text(xx+0.6,y,c_,fontsize=fs,va='top',weight='bold' if i==0 else 'normal',zorder=10); xx+=cw[j]
        y-=rh
        ax.plot([x,x+sum(cw)],[y+1.2,y+1.2],c='#bbb' if i else INK,lw=PEN['hh'],zorder=10)
    return y

# ---------- layer CAD ----------
def _edge_base(fn):
    return fn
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
def h_lines(P,ang=45,sp=1.2,c='#888',lw=0.25,z=4.6,layer='HATCH-ARSIR'):
    """arsir garis sejajar (baja potong / bata / dsb.)."""
    pt=poly(P,fc='none',ec='none',z=z-0.1)
    xs=[q[0] for q in P]; ys=[q[1] for q in P]; cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2; R=math.hypot(max(xs)-min(xs),max(ys)-min(ys))
    ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    with CADL.layer(CADL.SKIP):
        for t in np.arange(-R,R,sp):
            l_,=ax.plot([cx-sa*t-ca*R,cx-sa*t+ca*R],[cy+ca*t-sa*R,cy+ca*t+sa*R],c=c,lw=lw,zorder=z); l_.set_clip_path(pt)
    CADL.spec_patch(ax,P,dict(layer=layer,pat='USER',angle=ang,sp=sp,c=c),z)
def h_brick(P,h=1.2,w=2.4,c='#999',z=4.6,bg=None):
    pt=poly(P,fc=bg or 'none',ec='none',z=z-0.1); xs=[q[0] for q in P]; ys=[q[1] for q in P]
    with CADL.layer(CADL.SKIP):
        for j,yy in enumerate(np.arange(min(ys),max(ys),h)):
            l_,=ax.plot([min(xs),max(xs)],[yy,yy],c=c,lw=0.25,zorder=z); l_.set_clip_path(pt)
            for xx in np.arange(min(xs)+(j%2)*w/2,max(xs),w):
                l_,=ax.plot([xx,xx],[yy,min(yy+h,max(ys))],c=c,lw=0.25,zorder=z); l_.set_clip_path(pt)
    CADL.spec_patch(ax,P,dict(layer='HATCH-BATA',pat='BRICK',sp=h,c=c,bg=bg),z)
def h_solid(P,fc,z=4.5,layer='HATCH-ISIAN'):
    with CADL.layer(layer): return poly(P,fc=fc,ec='none',z=z)
dim=CADL.on('DIMENSI')(dim); chain=CADL.on('DIMENSI')(chain); level=CADL.on('SIMBOL-ELEVASI')(level)
water_sym=CADL.on('SIMBOL-AIR')(water_sym); cutmark=CADL.on('SIMBOL-POTONGAN')(cutmark); vtitle=CADL.on('JUDUL')(vtitle)
panel=CADL.on('PANEL')(panel); lead=CADL.on('LEADER')(lead); labels_col=CADL.on('LEADER')(labels_col); north=CADL.on('SIMBOL')(north)
table=CADL.on('TABEL')(table); scalebar=CADL.on('JUDUL')(scalebar)
import contextlib
@contextlib.contextmanager
def inset(x0,y0,x1,y1):
    """gambar di dalam kotak terpotong (clip) — koordinat tetap mm kertas."""
    global ax
    main=ax; a=fig.add_axes([x0/W,y0/H,(x1-x0)/W,(y1-y0)/H]); a.set_xlim(x0,x1); a.set_ylim(y0,y1); a.axis('off'); a.patch.set_alpha(0)
    ax=a
    try: yield a
    finally:
        for t in a.texts: t.set_clip_on(True)
        ax=main
