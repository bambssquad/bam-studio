"""ars_kit — primitif gambar kerja ARS Rev.1 (mm kertas) di atas draftkit/cadlayer.
Tinggi teks dinyatakan tinggi huruf kapital di kertas (mm). Tebal garis dalam mm."""
import math, functools, random, numpy as np
import draftkit as D
from draftkit import V, CADL, INK, RED, BLU
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.patches import Polygon as MPoly, PathPatch
from matplotlib.path import Path
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from shapely.geometry import Polygon, MultiPolygon, LineString, MultiLineString, Point, box
from shapely.ops import unary_union
from shapely import affinity
import style as S
MM=72/25.4; CAP=0.727
# hierarki garis (mm)
XX,BB,MD,SS,FF,HH,TT=0.70,0.50,0.35,0.25,0.18,0.13,0.09
# palet hemat
C_ST='#e8b0a8'; C_STL='#a8392c'; C_CON='#e4e4e1'; C_BRK='#f1e6cf'; C_BRKL='#b59f74'; C_H2O='#d6e6f4'; C_SOIL='#e3d6c1'; C_SOILL='#9b8866'
C_BG='#9c9c9c'; C_BG2='#bdbdbd'; C_SH='#cfd3d8'; C_DR='#b9c0ca'; C_ZN='#f0f2f4'; C_WD='#ead9b8'; C_BOX='#f0dfbd'; C_BOXL='#a58a5a'; C_GRN='#e8eee2'; C_GRNL='#86957c'; C_YEL='#e0b43c'; C_BLU='#c3d5e4'
def ax(): return D.ax
def fs(h): return h/25.4*72/CAP
def pw(mm): return mm*MM
_fp={b:FontProperties(family=['Inter','DejaVu Sans'],weight='bold' if b else 'normal') for b in (0,1)}
@functools.lru_cache(20000)
def tw(s,h=2.5,b=0):
    """lebar teks satu baris (mm)."""
    if not s: return 0.0
    e=TextPath((0,0),s,size=100,prop=_fp[1 if b else 0]).get_extents(); return (e.x1)/100*(h/CAP)
def wrap(s,w,h=2.5,b=0):
    out=[]
    for par in str(s).split('\n'):
        cur=''
        for wd in par.split(' '):
            t=(cur+' '+wd).strip()
            if cur and tw(t,h,b)>w: out.append(cur); cur=wd
            else: cur=t
        out.append(cur)
    return out
def T(x,y,s,h=2.5,ha='left',va='center',b=0,c=INK,z=14,bg=False,rot=0,ls=1.0,layer='TEKS',**kw):
    with CADL.layer(layer):
        return ax().text(x,y,s,fontsize=fs(h),ha=ha,va=va,weight='bold' if b else 'normal',color=c,zorder=z,rotation=rot,rotation_mode='anchor' if rot else None,linespacing=ls,
                         bbox=dict(fc='white' if bg is True else bg,ec='none',pad=0.9) if bg else None,**kw)
def pol(P,fc='none',ec=INK,lw=SS,z=5,ls='-',layer=None,closed=True):
    p=MPoly(P,closed=closed,fc=fc,ec=ec,lw=pw(lw) if ec!='none' else 0,zorder=z,ls=ls,joinstyle='miter')
    if layer:
        with CADL.layer(layer): ax().add_patch(p)
    else: ax().add_patch(p)
    return p
def geom(g,fc='none',ec=INK,lw=SS,z=5,layer=None):
    """shapely → patch (dengan lubang)."""
    for q in ([g] if g.geom_type=='Polygon' else [k for k in getattr(g,'geoms',[]) if k.geom_type=='Polygon']):
        if q.is_empty: continue
        p=PathPatch(S.holed(q,lambda a,b:(a,b)),fc=fc,ec=ec,lw=pw(lw) if ec!='none' else 0,zorder=z,joinstyle='miter')
        with CADL.layer(layer or CADL.cur()): ax().add_patch(p)
def rc(v,x0,x1,e0,e1,**k): return pol(v.pts([(x0,e0),(x1,e0),(x1,e1),(x0,e1)]),**k)
def ln(P,c=INK,lw=SS,z=6,ls='-',layer=None,cap='butt'):
    with CADL.layer(layer or CADL.cur()): ax().plot([q[0] for q in P],[q[1] for q in P],c=c,lw=pw(lw),zorder=z,ls=ls,solid_capstyle=cap,solid_joinstyle='miter')
def segs(L,c=INK,lw=HH,z=5,layer=None,ls=None):
    if not L: return
    lc=LineCollection([np.asarray(q,float) for q in L],colors=c,linewidths=pw(lw),zorder=z,linestyles=ls or 'solid')
    with CADL.layer(layer or CADL.cur()): ax().add_collection(lc,autolim=False)
def polys(L,fc,ec=INK,lw=HH,z=5,layer=None):
    """L daftar poligon; fc/ec/lw tunggal atau daftar; urutan = painter."""
    if not L: return
    V_=[np.asarray(list(q)+[q[0]],float) for q in L]
    pc=PolyCollection(V_,closed=False,facecolors=fc,edgecolors=ec,linewidths=[pw(w) for w in lw] if isinstance(lw,(list,tuple)) else pw(lw),zorder=z,joinstyle='round')
    with CADL.layer(layer or CADL.cur()): ax().add_collection(pc,autolim=False)
DASH=(0,(6,3)); CEN=(0,(14,3,2,3)); HID=(0,(4,2.4))
# ---------- arsir ----------
def _sh(P): return P if hasattr(P,'geom_type') else Polygon(P).buffer(0)
def _ringpts(g):
    if g.geom_type=='Polygon': return S.holed(g,lambda a,b:(a,b)) if g.interiors else list(g.exterior.coords)[:-1]
def _parts(g): return [g] if g.geom_type=='Polygon' else [k for k in getattr(g,'geoms',[]) if k.geom_type=='Polygon']
def _spec(g,spec,z):
    for q in _parts(g):
        if q.area>0.02: CADL.spec_patch(ax(),_ringpts(q),spec,z)
def _cl(L,g):
    r=MultiLineString([l for l in L if len(l)>1]).intersection(g); out=[]
    def w(k):
        if k.is_empty: return
        if k.geom_type=='LineString': out.append(list(k.coords))
        else:
            for q in getattr(k,'geoms',[]): w(q)
    w(r); return out
def hat(P,ang=45,sp=1.4,c='#777',lw=TT,z=5.1,layer='HATCH-ARSIR',fc=None,dash=None):
    g=_sh(P)
    if fc: geom(g,fc=fc,ec='none',z=z-.02,layer='HATCH-ISIAN')
    x0,y0,x1,y1=g.bounds; cx,cy=(x0+x1)/2,(y0+y1)/2; R=math.hypot(x1-x0,y1-y0)/2+sp; a=math.radians(ang); d=(math.cos(a),math.sin(a)); n=(-d[1],d[0])
    L=[[(cx+n[0]*k-d[0]*R,cy+n[1]*k-d[1]*R),(cx+n[0]*k+d[0]*R,cy+n[1]*k+d[1]*R)] for k in np.arange(-R,R,sp)]
    segs(_cl(L,g),c,lw,z,CADL.SKIP,dash); _spec(g,dict(layer=layer,pat='USER',angle=ang,sp=sp,c=c),z)
def brick(P,h=1.5,w=4.4,c=C_BRKL,lw=TT,z=5.1,fc=C_BRK,y0=None,x0=None):
    """tampak pasangan bata ringan (60×20 cm)."""
    g=_sh(P); a,b,cc,d=g.bounds; b0=b if y0 is None else y0; a0=a if x0 is None else x0
    if fc: geom(g,fc=fc,ec='none',z=z-.02,layer='HATCH-ISIAN')
    L=[]; j=0; y=b0
    while y<d:
        L.append([(a-1,y),(cc+1,y)]); x=a0-w+(w/2 if j%2 else 0)
        while x<cc+w: L.append([(x,y),(x,min(y+h,d+.1))]); x+=w
        y+=h; j+=1
    segs(_cl(L,g),c,lw,z,CADL.SKIP); _spec(g,dict(layer='HATCH-BATA',pat='BRICK',sp=h,c=c),z)
def conc(P,sp=2.0,seed=1,z=5.1,fc=C_CON,c='#666',ec=INK,lw=MD):
    g=_sh(P); 
    if fc: geom(g,fc=fc,ec='none',z=z-.02,layer='HATCH-ISIAN')
    rng=np.random.default_rng(seed); x0,y0,x1,y1=g.bounds; from shapely.prepared import prep; pg=prep(g.buffer(-0.1)); dots=[]; tri=[]
    for x in np.arange(x0,x1,sp):
        for y in np.arange(y0,y1,sp):
            px,py=x+rng.uniform(0,sp),y+rng.uniform(0,sp)
            if not pg.contains(Point(px,py)): continue
            if rng.random()<.24:
                s=rng.uniform(.3,.55)*min(1,sp/1.6); a=rng.uniform(0,6.28); t=[(px+s*math.cos(a+k*2.1),py+s*math.sin(a+k*2.1)) for k in range(3)]; t.append(t[0])
                if pg.contains(Point(t[0])) and pg.contains(Point(t[1])) and pg.contains(Point(t[2])): tri.append(t)
            else: dots.append((px,py))
    segs(tri,c,TT,z,CADL.SKIP)
    if dots:
        d=np.array(dots)
        with CADL.layer(CADL.SKIP): ax().scatter(d[:,0],d[:,1],s=.32,c=c,lw=0,zorder=z)
    _spec(g,dict(layer='HATCH-BETON',pat='AR-CONC',sp=sp*6.0,c=c),z)
    if ec!='none': geom(g,ec=ec,lw=lw,z=z+.3)
def soil(P,z=4.2,bands=6,top=None,sp=1.7,depth=None,c=C_SOIL):
    """tanah: coklat muda bergradasi ke bawah + arsir 3-garis di dekat permukaan."""
    import matplotlib.colors as mc
    g=_sh(P); x0,y0,x1,y1=g.bounds; base=np.array(mc.to_rgb(c)); H=(y1-y0)
    for i in range(bands):
        b=box(x0,y1-H*(i+1)/bands,x1,y1-H*i/bands).intersection(g); t=i/(bands-0.2)
        col=mc.to_hex(base*(1-t)+np.array([1,1,1])*t); geom(b,fc=col,ec='none',z=z-.1,layer='HATCH-ISIAN')
    dp=depth or min(H,6.0); g2=g.intersection(box(x0,y1-dp,x1,y1)); L=[]; R=dp*1.2
    for k in np.arange(x0-R,x1+R,sp*3.4):
        for q in (0,.7,1.4): L.append([(k+q,y1-dp-1),(k+q+dp+1,y1)])
    segs(_cl(L,g2),C_SOILL,TT,z,CADL.SKIP); _spec(g2,dict(layer='HATCH-TANAH',pat='EARTH',sp=sp*4,c=C_SOILL),z)
def sand(P,z=4.3,fc='#f3ead6',sp=1.0,seed=4):
    g=_sh(P); geom(g,fc=fc,ec='none',z=z-.02,layer='HATCH-ISIAN'); rng=np.random.default_rng(seed); x0,y0,x1,y1=g.bounds; n=int((x1-x0)*(y1-y0)/sp/sp)
    pts=[(a,b) for a,b in zip(rng.uniform(x0,x1,n),rng.uniform(y0,y1,n)) if g.contains(Point(a,b))]
    if pts:
        d=np.array(pts)
        with CADL.layer(CADL.SKIP): ax().scatter(d[:,0],d[:,1],s=.18,c=C_SOILL,lw=0,zorder=z)
    _spec(g,dict(layer='HATCH-PASIR',pat='AR-SAND',sp=sp,c=C_SOILL),z)
def water(P,z=5.0):
    g=_sh(P); geom(g,fc=C_H2O,ec='none',z=z,layer='HATCH-AIR'); x0,y0,x1,y1=g.bounds
    ln([(x0,y1),(x1,y1)],c=BLU,lw=SS,z=z+.1); segs([[(x0+(x1-x0)*a,y1-1.0-k*.9),(x0+(x1-x0)*b,y1-1.0-k*.9)] for k,(a,b) in enumerate(((.2,.8),(.32,.68),(.42,.58))) if y1-1.0-k*.9>y0],BLU,TT,z+.1)
def shade(P,c=C_SH,z=5.05): geom(_sh(P),fc=c,ec='none',z=z,layer='HATCH-BAYANGAN')
# ---------- dimensi ----------
def fm(x,n=2): return f'{x:.{n}f}'.replace('.',',')
def dim(a,b,t=None,off=0,h=2.5,sc=None,z=11,ext=2.0,up=1.0,side=1,mmu=False,c=INK,shift=0,gap=1.5):
    """a,b titik kertas; off jarak garis ukur tegak lurus (mm). t teks; tick miring 0,35."""
    with CADL.layer('DIMENSI'):
        (x0,y0),(x1,y1)=a,b; dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=-uy,ux
        A=(x0+nx*off,y0+ny*off); B=(x1+nx*off,y1+ny*off); e=.0
        ln([(A[0]-ux*1.2,A[1]-uy*1.2),(B[0]+ux*1.2,B[1]+uy*1.2)],c=c,lw=HH,z=z)
        if abs(off)>1.2:
            s=math.copysign(1,off)
            for p,q in ((a,A),(b,B)): ln([(p[0]+nx*gap*s,p[1]+ny*gap*s),(q[0]+nx*1.4*s,q[1]+ny*1.4*s)],c=c,lw=TT,z=z)
        k=1.15
        for q in (A,B): ln([(q[0]-k*(ux+nx)*.75,q[1]-k*(uy+ny)*.75),(q[0]+k*(ux+nx)*.75,q[1]+k*(uy+ny)*.75)],c=c,lw=MD,z=z)
        ang=math.degrees(math.atan2(dy,dx)); sg=1
        if ang>90.5 or ang<-89.5: ang+=180; sg=-1
        if t:
            o=(up+h/2)*side*sg
            T((A[0]+B[0])/2+nx*o+ux*shift,(A[1]+B[1])/2+ny*o+uy*shift,t,h=h,ha='center',va='center',rot=ang,z=z+.1,c=c,layer='DIMENSI')
def dims(v,xs,e,off=0,vert=False,n=2,k=1,h=2.5,side=1,txt=None,**kw):
    """rantai dimensi pada nilai model xs di elevasi/posisi e; teks yang tidak muat digeser ke luar/berselang."""
    xs=sorted(xs); alt=0
    for i,(a,b) in enumerate(zip(xs[:-1],xs[1:])):
        t=txt[i] if txt else fm((b-a)*k,n) if n else f'{(b-a)*k:.0f}'
        pa,pb=(v.p(e,a),v.p(e,b)) if vert else (v.p(a,e),v.p(b,e)); L=abs(b-a)*v.sc; w=tw(t,h)
        up=1.0
        if w>L-1.0: alt=1-alt; up=1.0 if alt else 1.0; 
        sh=0
        if w>L-1.0: sh=(L/2+w/2+1.6)*(1 if i==len(xs)-2 else -1 if i==0 else 0); up=1.0 if sh else 1.0+(h+.9)*alt
        dim(pa,pb,t,off=off,h=h,shift=sh,up=up,side=side,**kw)
def lev(x,y,t,side='r',L=16,h=2.5,b=0,c=INK,fill=False,sub=None):
    """tanda peil: segitiga + garis + nilai di atas garis."""
    s=1.7; sg=1 if side=='r' else -1
    with CADL.layer('SIMBOL-ELEVASI'):
        pol([(x-s,y+s*1.5),(x,y+s*1.5),(x,y)],fc=c,ec=c,lw=HH,z=12); pol([(x,y+s*1.5),(x+s,y+s*1.5),(x,y)],fc='white',ec=c,lw=HH,z=12)
        ln([(x-sg*3.0,y),(x+sg*L,y)],c=c,lw=HH,z=11.9)
        T(x+sg*2.6,y+.8+h/2,t,h=h,ha='left' if sg>0 else 'right',b=b,c=c,z=12.2,layer='SIMBOL-ELEVASI')
        if sub: T(x+sg*2.6,y-.9-h/2,sub,h=2.2,ha='left' if sg>0 else 'right',c='#444',z=12.2,layer='SIMBOL-ELEVASI')
# ---------- leader ----------
def _cross(p,q,r,s):
    d=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return d(p,q,r)*d(p,q,s)<0 and d(r,s,p)*d(r,s,q)<0
def dot(p,c=INK,r=.55,z=13): ax().add_patch(D.Circle(p,r,fc=c,ec='none',zorder=z))
def leads(items,x,y1,y0,w=40,h=2.5,ha='left',sh=3.0,lh=None,spread=True,c=INK):
    """kolom keterangan: items [(titik,teks)], kolom di x, dari y1 (atas) ke y0; urutan diatur agar garis tak bersilangan."""
    with CADL.layer('LEADER'):
        lh=lh or h*1.664; W=[wrap(t,w,h) for _,t in items]; n=len(items); sg=1 if ha=='left' else -1; xe=x-sg*sh
        order=sorted(range(n),key=lambda i:-items[i][0][1])
        def slots(order):
            H=[len(W[i])*lh for i in order]; tot=sum(H); g=((y1-y0)-tot)/max(1,n-1) if spread and n>1 else 1.6; g=max(1.2,g); ys=[]; y=y1
            for hh in H: ys.append(y-hh/2); y-=hh+g
            return ys
        for _ in range(200):
            ys=slots(order); hit=False
            for a in range(n):
                for b in range(a+1,n):
                    if _cross(items[order[a]][0],(xe,ys[a]),items[order[b]][0],(xe,ys[b])): order[a],order[b]=order[b],order[a]; hit=True; break
                if hit: break
            if not hit: break
        ys=slots(order)
        for i,y in zip(order,ys):
            p=items[i][0]; ln([p,(xe,y),(x-sg*.8,y)],c=c,lw=HH,z=12.5); dot(p,c); T(x,y,'\n'.join(W[i]),h=h,ha=ha,z=13,c=c,layer='LEADER')
        return ys
def lead(p,q,t,ha='left',h=2.5,w=60,c=INK,sh=3.0,bg=False):
    with CADL.layer('LEADER'):
        sg=1 if ha=='left' else -1; ln([p,(q[0]-sg*sh,q[1]),(q[0]-sg*.8,q[1])],c=c,lw=HH,z=12.5); dot(p,c); T(q[0],q[1],'\n'.join(wrap(t,w,h)),h=h,ha=ha,z=13,c=c,bg=bg,layer='LEADER')
def key(p,n,q=None,r=2.5,h=2.5,c=INK,fc='white'):
    """keynote bernomor; q = posisi gelembung, p = titik objek."""
    q=q or p
    with CADL.layer('LEADER'):
        if q!=p: ln([p,q],c=c,lw=HH,z=12.5); dot(p,c)
        ax().add_patch(D.Circle(q,r,fc=fc,ec=c,lw=pw(SS),zorder=13)); T(q[0],q[1]-.05,str(n),h=h,ha='center',va='center_baseline',b=1,z=13.2,c=c,layer='LEADER')
def klist(x,y,items,w,h=2.5,lh=4.15,cols=1,gap=1.0,r=2.0,start=1,colw=None):
    """daftar keynote bernomor di bawah gambar."""
    n=len(items); per=math.ceil(n/cols); cw=colw or w/cols; ymin=y
    for k in range(cols):
        yy=y
        for i in range(k*per,min(n,(k+1)*per)):
            q=(x+k*cw+r,yy-lh/2+.2); L=wrap(items[i],cw-2*r-3.2,h)
            with CADL.layer('LEADER'): ax().add_patch(D.Circle(q,r,fc='white',ec=INK,lw=pw(FF),zorder=13)); T(q[0],q[1]-.05,str(start+i),h=2.2,ha='center',va='center_baseline',b=1,z=13.2)
            for l in L: T(x+k*cw+2*r+1.4,yy-lh/2,l,h=h); yy-=lh
            yy-=gap
        ymin=min(ymin,yy)
    return ymin
# ---------- judul, tabel, catatan ----------
def scalebar(x,y,sc,tot,step,unit='m',k=1):
    with CADL.layer('JUDUL'):
        n=int(round(tot/step)); 
        for i in range(n): ax().add_patch(D.Rectangle((x+i*step*sc,y),step*sc,1.5,fc=INK if i%2==0 else 'white',ec=INK,lw=pw(HH),zorder=21))
        for i in ((0,n) if step*sc<9 else range(n+1)): T(x+i*step*sc,y+3.3,f'{i*step*k:g}'.replace('.',',')+(f' {unit}' if i==n else ''),h=2.2,ha='center' if i<n else 'left',z=21,layer='JUDUL')
def title(x,y,num,t,sc,bar=None,h=5.0,sheet=None,note=None):
    """judul gambar: gelembung nomor/lembar, judul 5 mm, skala 3 mm, skala grafis."""
    r=7.0
    with CADL.layer('JUDUL'):
        ax().add_patch(D.Circle((x+r,y),r,fc='white',ec=INK,lw=pw(MD),zorder=21)); ln([(x,y),(x+2*r,y)],lw=SS,z=21.1)
        T(x+r,y+3.0,str(num),h=3.6,ha='center',b=1,z=21.2,layer='JUDUL'); T(x+r,y-2.3,sheet or D.SHEET,h=2.2,ha='center',z=21.2,layer='JUDUL')
        xx=x+2*r+3; w=tw(t,h,1); T(xx,y+3.9,t,h=h,b=1,z=21.2,layer='JUDUL'); ln([(x+2*r,y),(xx+w+1,y)],lw=BB,z=21)
        s=f'SKALA {sc}'+(f'   ·   {note}' if note else ''); T(xx,y-3.2,s,h=2.8,z=21.2,layer='JUDUL')
        if bar: scalebar(xx+tw(s,2.8)+10,y-5.7,*bar)
    return xx+w
def head(x,y,t,w,h=3.5):
    T(x,y-h/2,t,h=h,b=1); ln([(x,y-h-1.6),(x+w,y-h-1.6)],lw=MD,z=12,layer='TABEL'); return y-h-1.6
def table(x,y,t,rows,cw,h=2.5,rh=5.4,al=None,hh=3.5,bold_last=False,mw=True):
    """tabel: judul 3,5 mm, kepala tebal; sel dibungkus otomatis. al = perataan per kolom (l/r/c)."""
    W=sum(cw); al=al or 'l'*len(cw)
    if t: y=head(x,y,t,W,hh)
    for i,r in enumerate(rows):
        cells=[wrap(c,cw[j]-2,h,1 if i==0 else 0) for j,c in enumerate(r)]; nl=max(len(c) for c in cells); H=rh+(nl-1)*h*1.6; b=1 if i==0 or (bold_last and i==len(rows)-1) else 0
        if i==0: pol([(x,y),(x+W,y),(x+W,y-H),(x,y-H)],fc='#ececea',ec='none',z=11,layer='HATCH-ISIAN')
        xx=x
        for j,c in enumerate(cells):
            a=al[j]; px=xx+1.0 if a=='l' else xx+cw[j]-1.6 if a=='r' else xx+cw[j]/2
            for k,l in enumerate(c): T(px,y-H/2+((len(c)-1)/2-k)*h*1.6,l,h=h,ha={'l':'left','r':'right','c':'center'}[a],b=b,layer='TABEL')
            xx+=cw[j]
        y-=H; ln([(x,y),(x+W,y)],c=INK if i in (0,len(rows)-1) else '#b5b5b5',lw=SS if i in (0,len(rows)-1) else TT,z=12,layer='TABEL')
    return y
def notes(x,y,t,items,w,h=2.5,lh=4.3,gap=1.2,hh=3.5,num=True):
    if t: y=head(x,y,t,w,hh)-2.0
    for i,n_ in enumerate(items):
        red=n_.startswith('!'); s=n_[1:] if red else n_
        if num: T(x,y-lh/2,f'{i+1}.',h=h,c=RED if red else INK,b=1 if red else 0)
        for l in wrap(s,w-5.5,h): T(x+(5.5 if num else 0),y-lh/2,l,h=h,c=RED if red else INK,b=0); y-=lh
        y-=gap
    return y
def panel(x0,y0,x1,y1): 
    with CADL.layer('PANEL'): ax().add_patch(D.Rectangle((x0,y0),x1-x0,y1-y0,fill=False,ec=INK,lw=pw(SS),zorder=22))
def bubble(x,y,t,r=4.6,h=3.0):
    with CADL.layer('A-GRID'): ax().add_patch(D.Circle((x,y),r,fc='white',ec=INK,lw=pw(SS),zorder=11)); T(x,y,t,h=h,ha='center',va='center_baseline',b=1,z=11.2,layer='A-GRID')
def cen(P,z=3.5,c='#8a8a8a',lw=HH): ln(P,c=c,lw=lw,ls=CEN,z=z,layer='A-GRID')
def cutm(p,d,look,lab,ref,L=9,r=6.8):
    """ujung garis potong: p = titik gelembung (pusat), d = arah garis ke dalam gambar, look = arah pandang."""
    with CADL.layer('SIMBOL-POTONGAN'):
        x,y=p; lx,ly=look; ax().add_patch(MPoly([(x+ly*r*1.02,y+lx*r*1.02),(x-ly*r*1.02,y-lx*r*1.02),(x+lx*r*1.75,y+ly*r*1.75)],closed=True,fc=INK,ec=INK,lw=.2,zorder=12.4))
        ax().add_patch(D.Circle(p,r,fc='white',ec=INK,lw=pw(SS),zorder=12.5)); ln([(x-r,y),(x+r,y)],lw=FF,z=12.6)
        T(x,y+2.6,lab,h=3.2,ha='center',b=1,z=12.7,layer='SIMBOL-POTONGAN'); T(x,y-1.9,ref,h=2.2,ha='center',z=12.7,layer='SIMBOL-POTONGAN')
        ln([(x+d[0]*r,y+d[1]*r),(x+d[0]*(r+L),y+d[1]*(r+L))],lw=XX,z=12.3)
def callout(c,r,tag,ref,q):
    """lingkaran detail putus + gelembung rujukan."""
    with CADL.layer('SIMBOL-DETAIL'):
        ax().add_patch(D.Circle(c,r,fill=False,ec=INK,lw=pw(MD),ls=(0,(4,2)),zorder=12)); a=math.atan2(q[1]-c[1],q[0]-c[0]); R=6.2
        ln([(c[0]+r*math.cos(a),c[1]+r*math.sin(a)),(q[0]-R*math.cos(a),q[1]-R*math.sin(a))],lw=FF,z=12)
        ax().add_patch(D.Circle(q,R,fc='white',ec=INK,lw=pw(SS),zorder=12.5)); ln([(q[0]-R,q[1]),(q[0]+R,q[1])],lw=FF,z=12.6); T(q[0],q[1]+2.4,tag,h=2.8,ha='center',b=1,z=12.7); T(q[0],q[1]-1.9,ref,h=2.2,ha='center',z=12.7)
def north(x,y,r=8,rot=0,bg='none',h=4):
    """rot = derajat searah jarum jam dari atas."""
    a=math.radians(rot); q=lambda dx,dy:(x+dx*math.cos(a)+dy*math.sin(a),y-dx*math.sin(a)+dy*math.cos(a))
    with CADL.layer('SIMBOL'):
        ax().add_patch(D.Circle((x,y),r,fc=bg,ec=INK,lw=pw(SS),zorder=12)); pol([q(0,r*1.05),q(-r*.42,-r*.62),q(0,-r*.3)],fc=INK,lw=HH,z=12.1); pol([q(0,r*1.05),q(r*.42,-r*.62),q(0,-r*.3)],fc='white',lw=HH,z=12.1); T(*q(0,r+h*.8),'U',h=h,ha='center',b=1)
def brk(p,q,s=1.6,z=12.2,lw=SS,ext=2.0):
    """garis putus zig-zag dari p ke q."""
    dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy); u=(dx/L,dy/L); n=(-u[1],u[0]); m=((p[0]+q[0])/2,(p[1]+q[1])/2); f=lambda a,b:(m[0]+u[0]*a+n[0]*b,m[1]+u[1]*a+n[1]*b)
    ln([(p[0]-u[0]*ext,p[1]-u[1]*ext),f(-s,0),f(-s*.45,s*1.5),f(s*.45,-s*1.5),f(s,0),(q[0]+u[0]*ext,q[1]+u[1]*ext)],lw=lw,z=z)
# ---------- blok simbol ----------
class Blk:
    """daftar berurutan poligon/garis pada koordinat lokal (m)."""
    def __init__(s): s.it=[]
    def P(s,pts,fc='white',ec=INK,lw=HH): s.it.append((list(pts)+[pts[0]],fc,ec,lw)); return s
    def L(s,pts,c=INK,lw=HH): s.it.append((list(pts),'none',c,lw)); return s
    def R(s,x0,y0,x1,y1,fc='white',ec=INK,lw=HH): return s.P([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],fc,ec,lw)
    def C(s,x,y,r,fc='white',ec=INK,lw=HH,n=22,ry=None): return s.P([(x+r*math.cos(2*math.pi*k/n),y+(ry or r)*math.sin(2*math.pi*k/n)) for k in range(n)],fc,ec,lw)
    def G(s,g,fc='white',ec=INK,lw=HH):
        for q in _parts(g):
            if not q.is_empty: s.P(list(q.exterior.coords)[:-1],fc,ec,lw)
        return s
    def add(s,o,x=0,y=0,rot=0,mx=1,sc=1):
        c,n=math.cos(rot),math.sin(rot)
        for pts,fc,ec,lw in o.it: s.it.append(([(x+(p[0]*mx*c-p[1]*n)*sc,y+(p[0]*mx*n+p[1]*c)*sc) for p in pts],fc,ec,lw))
        return s
def _gray(c,t):
    import matplotlib.colors as mc
    if c=='none': return c
    a=np.array(mc.to_rgb(c)); g=a.mean(); a=a*.35+g*.65; return mc.to_hex(a*(1-t)+t)
def put(v,blk,x=0,y=0,rot=0,mx=1,sc=1,z=6,layer='A-PERABOT',ghost=0,lwk=1.0):
    """gambar blok pada view v. ghost 0..1 = memudar abu (benda di belakang bidang potong)."""
    b=Blk().add(blk,x,y,rot,mx,sc); 
    if not b.it: return
    G=[np.array([v.p(*q) for q in p]) for p,_,_,_ in b.it]; f=[_gray(i[1],ghost) if ghost else i[1] for i in b.it]; e=[_gray(i[2],ghost) if ghost else i[2] for i in b.it]; w=[pw(i[3]*lwk) for i in b.it]
    pc=PolyCollection(G,closed=False,facecolors=f,edgecolors=e,linewidths=w,zorder=z,joinstyle='round')
    with CADL.layer(layer): ax().add_collection(pc,autolim=False)
def sheet(no,judul,nn):
    f,a=D.sheet(judul,no,f'{nn:02d} / 13'); return f,a
