"""strkit — alat gambar struktur Rev.1 di atas draftkit: ukuran teks dalam mm kertas, dimensi, leader tanpa silang,
arsir material (beton, tanah bergradasi, bata, baja potong), judul & tabel. Semua ber-layer (DXF)."""
import os, math
os.environ.update(SHIFT6='1',VERSI='TUKAR,K2030',SUMUR_JEDA='1',EAST_ATTACH='1',JEDA='10',MAT='paving')
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties, get_font, findfont
from matplotlib.collections import LineCollection
from matplotlib.patches import PathPatch
from matplotlib.path import Path
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union
import draftkit as D, cadlayer as CADL
from draftkit import V, INK
MM=72/25.4
P7,P5,P35,P25,P18,P13,P09=[k*MM for k in (0.70,0.50,0.35,0.25,0.18,0.13,0.09)]
fs=lambda mm: mm/0.2565                       # tinggi huruf besar Inter = 0,727 em
F22,F25,F3,F35,F4,F5=[fs(k) for k in (2.25,2.5,3.0,3.5,4.0,5.0)]
RED='#b3261e'; BLU='#1f5fa8'; GRY='#7a7a7a'
C_CUT='#eebcad'; C_BJ='#f7e3dc'; C_BJE='#8f2a1c'; C_RB='#b8321f'     # baja potong / tampak / tepi / tulangan
C_BTN='#e9e9e6'; C_BATA='#f0dfc0'; C_TNH=(214,190,152); C_AIR='#e3eef8'
_F={}
def tw(s,f,bold=False):
    """lebar teks (mm)."""
    if bold not in _F: _F[bold]=get_font(findfont(FontProperties(family=plt.rcParams['font.family'],weight='bold' if bold else 'normal')))
    g=_F[bold]; g.set_size(f,72); m=0
    for l in s.split('\n'):
        g.set_text(l); m=max(m,g.get_width_height()[0]/64)
    return m*25.4/72
def wrapmm(s,w,f,bold=False):
    out=[]
    for para in s.split('\n'):
        cur=''
        for wd in para.split(' '):
            t=(cur+' '+wd) if cur else wd
            if cur and tw(t,f,bold)>w: out.append(cur); cur=wd
            else: cur=t
        out.append(cur)
    return out
lhm=lambda f: f*0.3528*1.22                   # jarak baris (mm)
def T(x,y,t,f=F25,ha='left',va='center',c=INK,bold=False,bg=False,z=12,rot=0,ls=1.0,lay='TEKS-UMUM',pad=0.5):
    with CADL.layer(lay):
        return D.ax.text(x,y,t,fontsize=f,ha=ha,va=va,color=c,weight='bold' if bold else 'normal',zorder=z,rotation=rot,rotation_mode='anchor' if rot else 'default',
                         linespacing=ls,bbox=dict(fc='white' if bg is True else bg,ec='none',pad=pad*MM*0.8) if bg else None)
def L(P,c=INK,lw=P25,z=6,ls='-',lay=None,cap='butt'):
    def go():
        l,=D.ax.plot([q[0] for q in P],[q[1] for q in P],c=c,lw=lw,zorder=z,ls=ls,solid_capstyle=cap,solid_joinstyle='miter'); return l
    if lay:
        with CADL.layer(lay): return go()
    return go()
def P_(P,fc='none',ec=INK,lw=P25,z=5,ls='-',lay=None):
    def go(): return D.poly(P,fc=fc,ec=ec,lw=lw,z=z,ls=ls)
    if lay:
        with CADL.layer(lay): return go()
    return go()
def R_(v,x0,x1,y0,y1,**k): return P_(v.pts([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]),**k)
def C_(x,y,r,fc='none',ec=INK,lw=P25,z=6,ls='-',lay=None):
    p=D.Circle((x,y),r,fc=fc,ec=ec,lw=lw,zorder=z,ls=ls)
    if lay:
        with CADL.layer(lay): D.ax.add_patch(p)
    else: D.ax.add_patch(p)
    return p
DASH=(0,(9,4)); DOT=(0,(16,3,2,3))
def fill(P,fc,z=4,lay='HATCH-ISIAN'):
    with CADL.layer(lay): return D.poly(P,fc=fc,ec='none',z=z)
# ---------- arsir ----------
def beton(P,seed=1,sp=2.0,z=5,lw=P7,fc=C_BTN,edge=True):
    """beton terpotong: abu muda + titik + segitiga agregat, tepi 0,70."""
    from matplotlib.patches import Polygon as MP
    pg=Polygon(P); x0,y0,x1,y1=pg.bounds; rng=np.random.default_rng(seed)
    with CADL.layer(CADL.SKIP):
        clip=D.poly(P,fc=fc,ec='none',z=z-0.1)
        n=int(pg.area/(sp*sp)*2.2)+2; A=pg.area/max(1e-6,(x1-x0)*(y1-y0)); m=int(n/max(A,0.05))
        s_=D.ax.scatter(rng.uniform(x0,x1,m),rng.uniform(y0,y1,m),s=0.5,c='#666',zorder=z,linewidths=0); s_.set_clip_path(clip)
        segs=[]
        for _ in range(max(1,m//9)):
            cx,cy=rng.uniform(x0,x1),rng.uniform(y0,y1); r=sp*rng.uniform(0.28,0.46); a=rng.uniform(0,6.28)
            t=[(cx+r*math.cos(a+k*2.094),cy+r*math.sin(a+k*2.094)) for k in range(3)]; segs.append(t+[t[0]])
        lc=LineCollection(segs,lw=P09,colors='#777',zorder=z); lc.set_clip_path(clip); D.ax.add_collection(lc)
    CADL.spec_patch(D.ax,P,dict(layer='HATCH-BETON',pat='AR-CONC',sp=sp*3.0,c='#666666',opaque=True,bg=fc),z)
    if edge: P_(P,ec=INK,lw=lw,z=z+0.4,lay='S-BETON-TEPI')
def grad(P,rgb=C_TNH,top=None,depth=None,n=14,z=3,a0=1.0,a1=0.08):
    """isian bergradasi turun (tanah)."""
    pg=Polygon(P).buffer(0); x0,y0,x1,y1=pg.bounds; top=y1 if top is None else top; depth=(top-y0) if depth is None else depth
    with CADL.layer('HATCH-TANAH-ISIAN'):
        for i in range(n):
            t=(i+0.5)/n; k=a0+(a1-a0)*t; col='#%02x%02x%02x'%tuple(int(255-(255-c)*k) for c in rgb)
            b=box(x0-1,top-depth*(i+1)/n,x1+1,top-depth*i/n if i else y1+1).intersection(pg)
            for g in getattr(b,'geoms',[b]):
                if g.geom_type=='Polygon' and g.area>0.01: D.poly(list(g.exterior.coords)[:-1],fc=col,ec='none',z=z)
def tanah(P,top=None,z=3,n=14,line=None,a0=0.95):
    grad(P,top=top,z=z,n=n,a0=a0)
    if line:                                                    # garis muka tanah + arsir pendek
        (xa,ya),(xb,yb)=line; L([(xa,ya),(xb,yb)],lw=P35,z=z+0.6,lay='A-TANAH')
        ln=math.hypot(xb-xa,yb-ya); segs=[]
        for k in np.arange(3,ln-2,11):
            for d in (0,1.2,2.4): segs.append([(xa+(xb-xa)*(k+d)/ln,ya),(xa+(xb-xa)*(k+d)/ln-2.6,ya-2.6)])
        with CADL.layer('A-TANAH'):
            for s in segs: L(s,lw=P13,c='#6b5a3c',z=z+0.5)
def arsir(P,ang=45,sp=1.6,c='#555',lw=P13,z=5.1,layer='HATCH-ARSIR'):
    pg=Polygon(P).buffer(0); x0,y0,x1,y1=pg.bounds; cx,cy=(x0+x1)/2,(y0+y1)/2; R=math.hypot(x1-x0,y1-y0); ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang)); segs=[]
    for t in np.arange(-R/2,R/2,sp):
        g=LineString([(cx-sa*t-ca*R,cy+ca*t-sa*R),(cx-sa*t+ca*R,cy+ca*t+sa*R)]).intersection(pg)
        for q in getattr(g,'geoms',[g]):
            if q.geom_type=='LineString' and q.length>0.05: segs.append(list(q.coords))
    with CADL.layer(CADL.SKIP): D.ax.add_collection(LineCollection(segs,lw=lw,colors=c,zorder=z))
    CADL.spec_patch(D.ax,P,dict(layer=layer,pat='USER',angle=ang,sp=sp,c=c),z)
def baja(P,z=6,lw=P35,sp=1.3,c=C_CUT,ec=INK):
    """baja terpotong: merah bata muda + arsir 45."""
    fill(P,c,z=z,lay='HATCH-BAJA-ISIAN'); arsir(P,45,sp,c='#a5503f',lw=P09,z=z+0.05,layer='HATCH-BAJA'); P_(P,ec=ec,lw=lw,z=z+0.1,lay='S-BAJA')
def bata(P,h=2.0,w=6.0,z=5,lw=P5,bg=C_BATA):
    pg=Polygon(P).buffer(0); x0,y0,x1,y1=pg.bounds; segs=[]
    fill(P,bg,z=z-0.1,lay='HATCH-BATA-ISIAN')
    for j,yy in enumerate(np.arange(y0,y1,h)):
        cand=[LineString([(x0,yy),(x1,yy)])]+[LineString([(xx,yy),(xx,yy+h)]) for xx in np.arange(x0+(j%2)*w/2,x1,w)]
        for g in cand:
            q=g.intersection(pg)
            for r in getattr(q,'geoms',[q]):
                if r.geom_type=='LineString' and r.length>0.05: segs.append(list(r.coords))
    with CADL.layer(CADL.SKIP): D.ax.add_collection(LineCollection(segs,lw=P09,colors='#a08a62',zorder=z))
    CADL.spec_patch(D.ax,P,dict(layer='HATCH-BATA',pat='BRICK',sp=h,c='#a08a62'),z); P_(P,ec=INK,lw=lw,z=z+0.3,lay='A-DINDING')
# ---------- notasi ----------
def num(v,d=0): return f'{v:,.{d}f}'.replace(',','#').replace('.',',').replace('#','.')
def dim(a,b,t,off=0,f=F25,z=9,ext=True,side=1,tick=1.5,gap=1.0,out=None,c=INK,bg=False):
    """garis dimensi: tebal 0,13, tanda miring 0,35; teks 2,5 mm di atas garis. out=+1/-1: teks di luar (segmen pendek)."""
    with CADL.layer('DIMENSI'):
        (x0,y0),(x1,y1)=a,b; Ln=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/Ln,(y1-y0)/Ln; nx,ny=-uy,ux
        A=(x0+nx*off,y0+ny*off); B=(x1+nx*off,y1+ny*off); L([A,B],c=c,lw=P13,z=z)
        if ext and abs(off)>0.1:
            s=math.copysign(1,off)
            for p,q in ((a,A),(b,B)): L([(p[0]+nx*gap*s,p[1]+ny*gap*s),(q[0]+nx*1.5*s,q[1]+ny*1.5*s)],c=c,lw=P09,z=z)
        for q in (A,B): L([(q[0]-(ux+nx)*tick*0.62,q[1]-(uy+ny)*tick*0.62),(q[0]+(ux+nx)*tick*0.62,q[1]+(uy+ny)*tick*0.62)],c=c,lw=P35,z=z)
        ang=math.degrees(math.atan2(uy,ux)); h=f*0.2565
        if ang>90.1 or ang<-89.9: ang+=180
        k=side*(h/2+1.0); W=tw(t,f); mx,my=(A[0]+B[0])/2+nx*k,(A[1]+B[1])/2+ny*k
        if out:
            e=B if out>0 else A; s=1 if out>0 else -1; m=W/2+1.4
            L([e,(e[0]+ux*s*(W+2),e[1]+uy*s*(W+2))],c=c,lw=P13,z=z); mx,my=e[0]+ux*s*m+nx*k,e[1]+uy*s*m+ny*k
        D.ax.text(mx,my,t,fontsize=f,ha='center',va='center',rotation=ang,rotation_mode='anchor',zorder=z+0.2,color=c,bbox=dict(fc='white',ec='none',pad=0.25) if bg else None)
def rantai(v,vals,e,off=0,f=F25,vert=False,u='m',side=1,bg=False):
    """rantai dimensi; u='m' (2 desimal) atau 'mm'. Segmen sempit -> teks naik satu tingkat."""
    vals=sorted(vals); prev=False
    for i,(a,b) in enumerate(zip(vals[:-1],vals[1:])):
        t=num(b-a,2) if u=='m' else num((b-a)*1000)
        p,q=(v.p(e,a),v.p(e,b)) if vert else (v.p(a,e),v.p(b,e)); Ln=math.hypot(q[0]-p[0],q[1]-p[1]); W=tw(t,f)
        out=None
        if W>Ln-1.2:
            if i==0: out=-1
            elif i==len(vals)-2: out=1
        dim(p,q,t,off=off,f=f,side=side,out=out,bg=bg)
def level(x,y,t,f=F25,side='r',w=None,c=INK,bg=False):
    """tanda elevasi: segitiga + garis + nilai."""
    with CADL.layer('SIMBOL-ELEVASI'):
        s=1.7; k=1 if side=='r' else -1; W=w or tw(t,f)+6
        P_([(x-s,y+s*1.5),(x+s,y+s*1.5),(x,y)],fc='white',ec=c,lw=P25,z=9); fill([(x,y),(x,y+s*1.5),(x+s*k,y+s*1.5)],c,z=9.05,lay='SIMBOL-ELEVASI')
        L([(x-k*2.4,y),(x+k*W,y)],c=c,lw=P13,z=9); D.ax.text(x+k*2.8,y+2.4,t,fontsize=f,ha='left' if side=='r' else 'right',va='center',zorder=9.2,color=c,weight='bold',bbox=dict(fc='white',ec='none',pad=0.6) if bg else None)
def _x(a,b,c,d):
    f=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return f(a,b,c)*f(a,b,d)<-1e-9 and f(c,d,a)*f(c,d,b)<-1e-9
def labels(items,x,ylo,yhi,w=50,side='r',f=F25,sh=3.0,c=INK,arrow=False,gap=1.6,even=False):
    """kolom label: items=[((px,py),teks[,warna])]; teks di x (rata), lebar w mm; posisi mengikuti titik, tidak bertumpuk, leader tidak menyilang."""
    n=len(items); B=[wrapmm(i[1],w,f) for i in items]; Hh=[len(b)*lhm(f)+gap for b in B]
    order=sorted(range(n),key=lambda i:(-items[i][0][1],items[i][0][0]))
    def place(o):
        ys=[]; tot=sum(Hh)
        if even or tot>(yhi-ylo): 
            sp=max(0,(yhi-ylo-tot)/max(1,n-1)) ; y=yhi
            for i in o: ys.append(y-Hh[i]/2); y-=Hh[i]+sp
            return ys
        y=yhi
        for i in o:
            t=min(y-Hh[i]/2,items[i][0][1]); ys.append(t); y=t-Hh[i]/2
        lo=ylo
        for k in range(len(o)-1,-1,-1):
            ys[k]=max(ys[k],lo+Hh[o[k]]/2); lo=ys[k]+Hh[o[k]]/2
        return ys
    s=1 if side=='r' else -1
    for _ in range(60):
        ys=place(order); bad=False
        for i in range(n):
            for j in range(i+1,n):
                a,b=items[order[i]][0],items[order[j]][0]
                if _x(a,(x-s*sh,ys[i]),b,(x-s*sh,ys[j])): order[i],order[j]=order[j],order[i]; bad=True; break
            if bad: break
        if not bad: break
    for y,i in zip(ys,order):
        p=items[i][0]; cc=items[i][2] if len(items[i])>2 else c
        with CADL.layer('LEADER'):
            L([p,(x-s*sh,y),(x-s*0.6,y)],c=cc,lw=P13,z=11)
            C_(p[0],p[1],0.65,fc=cc,ec='white',lw=P09,z=11.2)
            D.ax.text(x+s*0.4,y,'\n'.join(B[i]),fontsize=f,ha='left' if side=='r' else 'right',va='center',color=cc,zorder=11.5,linespacing=1.0,bbox=dict(fc='white',ec='none',pad=0.5))
    return ys
def lead(p,q,t,f=F25,side='r',c=INK,w=None,bold=False,z=11,sh=2.5):
    s=1 if side=='r' else -1; b=wrapmm(t,w,f) if w else t.split('\n')
    with CADL.layer('LEADER'):
        L([p,(q[0]-s*sh,q[1]),q],c=c,lw=P13,z=z); C_(p[0],p[1],0.65,fc=c,ec='white',lw=P09,z=z+0.2)
        D.ax.text(q[0]+s*0.8,q[1],'\n'.join(b),fontsize=f,ha='left' if side=='r' else 'right',va='center',color=c,zorder=z+0.4,linespacing=1.0,weight='bold' if bold else 'normal',bbox=dict(fc='white',ec='none',pad=0.5))
def judul(x,y,n,t,sk,scm=None,bar=None,sub=None,f=F5,xb=None):
    """judul gambar: gelembung nomor/lembar r 6,5 + judul 5 mm + skala 3 mm + skala grafis."""
    with CADL.layer('JUDUL'):
        r=6.6; C_(x+r,y,r,fc='white',lw=P35,z=21); L([(x,y),(x+2*r,y)],lw=P18,z=21.1)
        D.ax.text(x+r,y+2.9,n,fontsize=F35,ha='center',va='center',weight='bold',zorder=21.2); D.ax.text(x+r,y-2.6,D.SHEET,fontsize=F22,ha='center',va='center',zorder=21.2)
        D.ax.text(x+2*r+2.5,y+3.2,t,fontsize=f,weight='bold',va='center',zorder=21.2); W=tw(t,f,True)
        L([(x+2*r+2.5,y-0.6),(x+2*r+2.5+W,y-0.6)],lw=P5,z=21)
        s=f'SKALA {sk}'+(f'   {sub}' if sub else ''); D.ax.text(x+2*r+2.5,y-4.2,s,fontsize=F3,va='center',zorder=21.2)
        if scm and bar:
            tot,st=bar; xb=xb or x+2*r+2.5+max(W,tw(s,F3))+7; m=int(round(tot/st))
            for i in range(m): P_([(xb+i*st*scm,y-1.6),(xb+(i+1)*st*scm,y-1.6),(xb+(i+1)*st*scm,y),(xb+i*st*scm,y)],fc=INK if i%2==0 else 'white',lw=P13,z=21)
            for i,ttx in ((0,'0'),(m,num(tot,2).rstrip('0').rstrip(',')+' m')): D.ax.text(xb+i*st*scm,y+2.6,ttx,fontsize=F22,ha='center',va='center',zorder=21.2)
    return x+2*r+2.5+W
def panel(x0,y0,x1,y1):
    with CADL.layer('PANEL'): P_([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],lw=P35,z=19)
def tabel(x,y,title,rows,cw,f=F25,rh=5.6,al=None,tf=F35,head='#e8ebef',foot=False,colr=None,hl=1):
    """tabel: judul 3,5 mm, baris kepala diarsir; al='lrrr..'; colr={(i,j):warna}."""
    W=sum(cw); al=al or 'l'*len(cw); colr=colr or {}
    with CADL.layer('TABEL'):
        if title: D.ax.text(x,y-2.0,title,fontsize=tf,weight='bold',va='center',zorder=12); y-=5.6
        top=y; yy=y; hs=[]
        for i,r in enumerate(rows):
            cells=[str(c).split('\n') for c in r]; h=max(len(c) for c in cells)*lhm(f)+(rh-lhm(f)); hs.append(h)
            if i<hl: fill([(x,yy-h),(x+W,yy-h),(x+W,yy),(x,yy)],head,z=10,lay='TABEL')
            if foot and i==len(rows)-1: fill([(x,yy-h),(x+W,yy-h),(x+W,yy),(x,yy)],'#f3f4f6',z=10,lay='TABEL')
            xx=x
            for j,c in enumerate(cells):
                a=al[j]; px=xx+1.2 if a=='l' else xx+cw[j]-1.4 if a=='r' else xx+cw[j]/2
                D.ax.text(px,yy-h/2,'\n'.join(c),fontsize=f,ha={'l':'left','r':'right','c':'center'}[a],va='center',weight='bold' if (i<hl or (foot and i==len(rows)-1) or (i,j) in colr) else 'normal',color=colr.get((i,j),INK),zorder=12,linespacing=1.0); xx+=cw[j]
            yy-=h; L([(x,yy),(x+W,yy)],lw=P25 if (i<hl or i==len(rows)-1) else P09,c=INK if (i<hl or i==len(rows)-1) else '#999',z=11)
        L([(x,top),(x+W,top)],lw=P35,z=11)
        xx=x
        for w in cw[:-1]: xx+=w; L([(xx,top),(xx,yy)],lw=P09,c='#999',z=11)
    return yy
def catatan(x,y,title,items,w,f=F25,tf=F35,gap=1.2,num_=True):
    """catatan bernomor; '!' = merah."""
    with CADL.layer('TABEL'):
        if title: D.ax.text(x,y-2.0,title,fontsize=tf,weight='bold',va='center',zorder=12); y-=6.4
        for i,s in enumerate(items):
            c=RED if s.startswith('!') else INK; s=s.lstrip('!'); ind=5.0 if num_ else 0
            b=wrapmm(s,w-ind,f)
            if num_: D.ax.text(x,y-lhm(f)/2,f'{i+1}.',fontsize=f,va='center',zorder=12,color=c)
            for l in b: D.ax.text(x+ind,y-lhm(f)/2,l,fontsize=f,va='center',zorder=12,color=c); y-=lhm(f)
            y-=gap
    return y
def bubble(x,y,t,r=5.0,f=F35):
    with CADL.layer('A-GRID'): C_(x,y,r,fc='white',lw=P25,z=8); D.ax.text(x,y,t,fontsize=f,ha='center',va='center',weight='bold',zorder=8.2)
def tag(x,y,t,f=F25,fc='white',ec=INK,c=INK,z=11,pad=1.0,bold=True):
    """label kotak kecil (P1, S1, ...)."""
    W=tw(t,f,bold)+2*pad; H=f*0.2565+2*pad
    with CADL.layer('TEKS-TAG'):
        P_([(x-W/2,y-H/2),(x+W/2,y-H/2),(x+W/2,y+H/2),(x-W/2,y+H/2)],fc=fc,ec=ec,lw=P18,z=z); D.ax.text(x,y,t,fontsize=f,ha='center',va='center',weight='bold' if bold else 'normal',color=c,zorder=z+0.1)
def callout(x,y,n,sh,r=6.5,c=RED):
    """rujukan detail: nomor / lembar."""
    with CADL.layer('SIMBOL-DETAIL'):
        C_(x,y,r,fc='white',ec=c,lw=P35,z=13); L([(x-r,y),(x+r,y)],c=c,lw=P18,z=13.1)
        D.ax.text(x,y+2.3,n,fontsize=F25,ha='center',va='center',weight='bold',color=c,zorder=13.2); D.ax.text(x,y-2.3,sh,fontsize=F22,ha='center',va='center',color=c,zorder=13.2)
def utara(x,y,r=8):
    with CADL.layer('SIMBOL'):
        C_(x,y,r,fc='white',lw=P25,z=9); a=0.42
        P_([(x,y+r),(x-r*a,y-r*0.62),(x,y-r*0.28)],fc=INK,lw=P13,z=9.1); P_([(x,y+r),(x+r*a,y-r*0.62),(x,y-r*0.28)],fc='white',lw=P13,z=9.1)
        D.ax.text(x,y+r+3.2,'U',fontsize=F4,ha='center',va='center',weight='bold',zorder=9.2)
def putus(x0,x1,y,z=9,amp=2.2,lw=P25,c=INK):
    xm=(x0+x1)/2; L([(x0,y),(xm-1.8,y),(xm-0.7,y+amp),(xm+0.7,y-amp),(xm+1.8,y),(x1,y)],lw=lw,z=z,c=c)
def putusv(x,y0,y1,z=9,amp=2.2,lw=P25,c=INK):
    ym=(y0+y1)/2; L([(x,y0),(x,ym-1.8),(x+amp,ym-0.7),(x-amp,ym+0.7),(x,ym+1.8),(x,y1)],lw=lw,z=z,c=c)
def las(x,y,tx,ty,ukuran,ket='',both=False,keliling=False,side='r',tail=None):
    """simbol las sudut AWS: panah -> garis acuan + segitiga; bulatan = keliling."""
    s=1 if side=='r' else -1; W=17+(tw(ket,F25)+2 if ket else 0)
    with CADL.layer('S-LAS-SIMBOL'):
        a=math.atan2(ty-y,tx-x); L([(x,y),(tx,ty),(tx+s*W,ty)],lw=P18,z=12)
        P_([(x,y),(x+2.4*math.cos(a+0.28),y+2.4*math.sin(a+0.28)),(x+2.4*math.cos(a-0.28),y+2.4*math.sin(a-0.28))],fc=INK,lw=P09,z=12.1)
        bx=tx+s*9.5
        P_([(bx-1.6,ty),(bx-1.6,ty-3.0),(bx+1.6,ty)],fc='white',lw=P18,z=12.1)
        if both: P_([(bx-1.6,ty),(bx-1.6,ty+3.0),(bx+1.6,ty)],fc='white',lw=P18,z=12.1)
        D.ax.text(bx-2.4,ty-2.2,ukuran,fontsize=F25,ha='right',va='center',zorder=12.2)
        if both: D.ax.text(bx-2.4,ty+2.2,ukuran,fontsize=F25,ha='right',va='center',zorder=12.2)
        if keliling: C_(tx,ty,1.2,fc='white',lw=P18,z=12.2)
        if ket: D.ax.text(tx+s*(13 if s>0 else W-0.5),ty-2.2 if s>0 else ty-2.2,ket,fontsize=F25,ha='left',va='center',zorder=12.2)
def sheet(judul_,no,lembar): 
    D.sheet(judul_,no,f'{lembar} / 13'); D.ax.set_rasterization_zorder(None); return D.ax
OUT='/home/claude/gam/out'
def save(no,nm,prev=True):
    import textcheck as TC, dxfexport, ezdxf
    fig=D.fig; ov=TC.overlaps(fig); print(f'TEXT-OVERLAP {no}: {len(ov)}')
    for ar,a_,b_ in ov[:40]: print(f'  {ar:6.2f} @({a_[0]:.0f},{a_[1]:.0f}) [{a_[4]}] x [{b_[4]}]')
    import matplotlib.text as mt
    kecil=[(round(t.get_fontsize()*0.2565,2),t.get_text()[:30]) for a in fig.axes for t in a.findobj(mt.Text) if t.get_text().strip() and t.get_fontsize()*0.2565<2.2]
    print('TEKS <2,2 mm:',len(kecil),kecil[:8])
    out=[(b[4],[round(q) for q in b[:4]]) for b in TC.text_boxes(fig) if b[0]<20 or b[2]>831 or b[1]<10 or b[3]>584]; print('TEKS LUAR BINGKAI:',out[:8])
    fig.savefig(f'{OUT}/{no}.pdf')
    if os.environ.get('DXF','1')=='1':
        p=f'{OUT}/{no} {nm}.dxf'; dxfexport.export(fig,p); d=ezdxf.readfile(p); a=d.audit(); print('DXF AUDIT',no,'error',len(a.errors),'fix',len(a.fixes))
    plt.close(fig); return len(ov)
