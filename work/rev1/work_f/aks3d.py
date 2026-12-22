"""Mesin aksonometri vektor: solid -> sisi & tepi tajam -> garis tersembunyi dibuang analitik (hlr.c) -> LineCollection + isian tipis.
Koordinat lokal: X ke barat (0 = as kolom timur), Y ke selatan (0 = as gable utara), Z ke atas; tangan kanan. Satuan m, kertas mm."""
import ctypes, math, os, collections, numpy as np, shapely
from shapely.geometry import Polygon
from matplotlib.collections import LineCollection, PathCollection
from matplotlib.path import Path
from matplotlib.patches import PathPatch
import matplotlib.colors as MC
import cadlayer as CADL
MM=72/25.4
HERE=os.path.dirname(os.path.abspath(__file__))
_L=ctypes.CDLL(os.path.join(HERE,'hlr.so')); _d=np.ctypeslib.ndpointer(np.float64,flags='C'); _i=np.ctypeslib.ndpointer(np.int32,flags='C')
_L.hlr_init.argtypes=[ctypes.c_int,_d]+[ctypes.c_double]*5; _L.hlr_run.argtypes=[ctypes.c_int,_d,_d,ctypes.c_double,ctypes.c_double,_d,_i,ctypes.c_int]; _L.hlr_run.restype=ctypes.c_int
_L.hlr_top.argtypes=[ctypes.c_int,_d,_d]
A3=lambda *q: np.array(q,float)
def newell(P): Q=np.roll(P,-1,0); return np.array([((P[:,1]-Q[:,1])*(P[:,2]+Q[:,2])).sum(),((P[:,2]-Q[:,2])*(P[:,0]+Q[:,0])).sum(),((P[:,0]-Q[:,0])*(P[:,1]+Q[:,1])).sum()])
class Scene:
    def __init__(s,az,el,sc,ox=0,oy=0,k=1.0):
        """az: azimut pengamat dari timur ke utara (45 = isometrik), el: elevasi pandang. sc mm/m. k: koreksi skala aksial (isometri 1,2247)."""
        a,e=math.radians(az),math.radians(el); ca,sa,ce,se=math.cos(a),math.sin(a),math.cos(e),math.sin(e)
        s.r=A3(sa,-ca,0); s.u=A3(ca*se,sa*se,ce); s.v=A3(-ca*ce,-sa*ce,se); s.sc=sc*k; s.o=np.array([ox,oy],float); s.off=np.zeros(3)
        s.F=[]; s.E=[]; s.W=[]; s.tag=None
        l=A3(-0.55,-0.20,0.90); s.l=l/np.linalg.norm(l)
    def p(s,X,Y,Z):
        q=A3(X,Y,Z)+s.off; return (s.o[0]+q@s.r*s.sc, s.o[1]+q@s.u*s.sc)
    def P2(s,Q): Q=np.asarray(Q,float); return np.c_[s.o[0]+Q@s.r*s.sc, s.o[1]+Q@s.u*s.sc]
    # ---- solid ----
    def prism(s,poly,vec,mat,layer='0',w=(0.35,0.13,0.09),smooth=25,occ=True,fill=True,ec=None,cap=(True,True)):
        """w: (garis luar, tepi, lipatan) mm; tepi antar sisi < smooth derajat tidak digambar."""
        P=np.asarray(poly,float)+s.off; vec=np.asarray(vec,float); n=newell(P)
        if n@vec>0: P=P[::-1]; n=-n
        n=n/np.linalg.norm(n); N=len(P); Q=np.roll(P,-1,0); T=P+vec; sn=np.cross(vec,Q-P); sn/=np.maximum(np.linalg.norm(sn,axis=1),1e-12)[:,None]
        st=dict(mat=mat,layer=layer,w=w,ec=ec); st['occ']=occ; st['fill']=fill
        s.F.append((P,n,st)); s.F.append((T[::-1],-n,st))
        cs=math.cos(math.radians(smooth))
        for i in range(N):
            j=(i+1)%N; s.F.append((np.array([P[i],T[i],T[j],P[j]]),sn[i],st))
            s.E.append((P[i],P[j],n,sn[i],st,True)); s.E.append((T[i],T[j],-n,sn[i],st,True)); k=(i-1)%N
            s.E.append((P[i],T[i],sn[k],sn[i],st,sn[k]@sn[i]<cs))
    def box(s,x0,x1,y0,y1,z0,z1,mat,layer='0',**k): s.prism([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],(0,0,z1-z0),mat,layer,**k)
    def xz(s,poly,y0,y1,mat,layer='0',**k): s.prism([(a,y0,b) for a,b in poly],(0,y1-y0,0),mat,layer,**k)
    def yz(s,poly,x0,x1,mat,layer='0',**k): s.prism([(x0,a,b) for a,b in poly],(x1-x0,0,0),mat,layer,**k)
    def cyl(s,p0,p1,r,mat,layer='0',n=16,**k):
        p0,p1=A3(*p0),A3(*p1); d=p1-p0; e=A3(0,0,1) if abs(d[2])<0.9*np.linalg.norm(d) else A3(1,0,0); a=np.cross(d,e); a/=np.linalg.norm(a); b=np.cross(d,a); b/=np.linalg.norm(b)
        s.prism([p0+r*(math.cos(t)*a+math.sin(t)*b) for t in np.linspace(0,2*math.pi,n,endpoint=False)],d,mat,layer,smooth=360/n+8,**k)
    def wire(s,p0,p1,layer='0',lw=0.09,c='#111',ls='-',eps=0.004): s.W.append((A3(*p0)+s.off,A3(*p1)+s.off,layer,lw,c,ls,eps))
    # ---- hitung ----
    def solve(s,eps=0.004,gap=0.6,sub=2.0):
        F=[f for f in s.F if f[1]@s.v>1e-6]; tris=[]; s.vf=[]
        for P,n,st in F:
            q=s.P2(P); 
            if abs(Polygon(q).area)<1e-7: continue
            nv=n@s.v; a=-(n@s.r)/nv/s.sc; b=-(n@s.u)/nv/s.sc; d0=(P[0]@n)/nv   # d = d0 + a (x-ox) + b (y-oy)
            pl=(a,b,d0-a*s.o[0]-b*s.o[1]); s.vf.append((q,pl,n,st))
            if not st['occ']: continue
            if len(q)==4 or len(q)==3 or _convex(q): T=[(q[0],q[i],q[i+1]) for i in range(1,len(q)-1)]
            else: T=[np.array(g.exterior.coords)[:3] for pg in _pols(shapely.make_valid(Polygon(q))) for g in shapely.constrained_delaunay_triangles(pg).geoms]
            for t in T: tris.append([c for z in t for c in (z[0],z[1],pl[0]*z[0]+pl[1]*z[1]+pl[2])])
        T=np.array(tris,float).reshape(-1,9).copy(); s.T=T
        seg=[];ep=[];meta=[]
        def add(p,q,m,e,split):
            n=max(1,int(np.linalg.norm(q-p)/split)) if split else 1
            for k in range(n):
                a=p+(q-p)*k/n; b=p+(q-p)*(k+1)/n; A=s.P2([a,b]); seg.append((*A[0],a@s.v,*A[1],b@s.v)); ep.append(e); meta.append(m)
        for p,q,n1,n2,st,sharp in s.E:
            f1,f2=n1@s.v>1e-6,n2@s.v>1e-6
            if not (f1 or f2): continue
            if f1 and f2:
                if not sharp: continue
                add(p,q,('crease',st),eps,0)
            else: add(p,q,('sil',st),eps,sub)
        for p,q,layer,lw,c,ls,e in s.W: add(p,q,('wire',(layer,lw,c,ls)),e,0)
        E=np.array(seg,float).reshape(-1,6).copy(); eps_=np.array(ep,float)
        allx=np.r_[T[:,0::3].ravel(),E[:,0],E[:,3]]; ally=np.r_[T[:,1::3].ravel(),E[:,1],E[:,4]]
        _L.hlr_init(len(T),T,allx.min()-1,ally.min()-1,allx.max()+1,ally.max()+1,3.0)
        mx=len(E)*40+1000; out=np.zeros(2*mx); cnt=np.zeros(len(E),np.int32); n=_L.hlr_run(len(E),E,eps_,1e-4,0.02,out,cnt,mx); out=out[:2*n].reshape(-1,2)
        idx=np.repeat(np.arange(len(E)),cnt); a=E[idx]; p=a[:,:2]+(a[:,3:5]-a[:,:2])*out[:,:1]; q=a[:,:2]+(a[:,3:5]-a[:,:2])*out[:,1:]; dm=a[:,2]+(a[:,5]-a[:,2])*out.mean(1)
        # uji garis luar: di kedua sisi segmen, apakah latar jauh di belakang (> gap m)?
        mid=(p+q)/2; t=q-p; L=np.maximum(np.hypot(*t.T),1e-9); nn=np.c_[-t[:,1],t[:,0]]/L[:,None]*0.12
        d1=np.zeros(len(mid)); d2=np.zeros(len(mid)); m1=(mid+nn).copy(); m2=(mid-nn).copy(); _L.hlr_top(len(mid),m1,d1); _L.hlr_top(len(mid),m2,d2)
        far=np.minimum(d1,d2)<dm-gap
        G=collections.defaultdict(list)
        for i in range(len(idx)):
            if L[i]<0.05: continue
            kind,st=meta[idx[i]]
            if kind=='wire': key=(st[0],st[1],st[2],st[3])
            else:
                w=st['w'][2] if kind=='crease' else (st['w'][0] if far[i] else st['w'][1])
                if w<=0: continue
                key=(st['layer'],w,st['ec'] or '#111','-')
            G[key].append(((p[i,0],p[i,1]),(q[i,0],q[i,1])))
        s.G={k:_chain(v) for k,v in G.items()}; return s
    def shade(s,mat,n):
        if isinstance(mat,(tuple,list)): col,flat=mat
        else: col,flat=mat,0.0
        c=np.array(MC.to_rgb(col)); I=0.86+0.17*max(0.0,float(n@s.l)); I=min(1.0,I)*(1-flat)+flat
        return MC.to_hex(np.clip(c*I,0,1))
    def fills(s):
        """daerah tampak tiap sisi (sisi depan dikurangi semua penutup di depannya) -> {warna:[polygon]}"""
        V=[f for f in s.vf]; g=shapely.make_valid(np.array([Polygon(f[0]) for f in V],dtype=object)); pl=np.array([f[1] for f in V]); occ=np.array([f[3]['occ'] for f in V])
        tr=shapely.STRtree(g); ii,jj=tr.query(g,predicate='intersects'); m=(ii!=jj)&occ[jj]; ii,jj=ii[m],jj[m]
        X=shapely.intersection(g[ii],g[jj]); ar=shapely.area(X)>1e-5; ii,jj,X=ii[ar],jj[ar],X[ar]
        c=shapely.point_on_surface(X); cx,cy=shapely.get_x(c),shapely.get_y(c)
        di=pl[ii,0]*cx+pl[ii,1]*cy+pl[ii,2]; dj=pl[jj,0]*cx+pl[jj,1]*cy+pl[jj,2]; fr=dj>di+0.003; ii,X=ii[fr],X[fr]
        out=collections.defaultdict(list); order=np.argsort(ii,kind='stable'); ii,X=ii[order],X[order]; st=np.searchsorted(ii,np.arange(len(V)+1))
        for k,(q,p_,n,sty) in enumerate(V):
            if not sty['fill'] or sty['mat'] is None: continue
            z=g[k]
            if st[k+1]>st[k]: z=shapely.difference(z,shapely.union_all(X[st[k]:st[k+1]]))
            z=z.buffer(-.008,join_style='mitre').buffer(.008,join_style='mitre')      # buang serpihan selebar rambut
            if z.is_empty or z.area<1e-4: continue
            out[(sty['layer'],s.shade(sty['mat'],n))].append(z)
        return {k:shapely.union_all(v) for k,v in out.items()}
    def draw(s,ax,z=5,fill=True,lay=True):
        if fill:
            for (layer,col),g in s.fills().items():
                pth=_path(g)
                if pth is None: continue
                pt=PathPatch(pth,fc=col,ec=col,lw=0.05,zorder=z); ax.add_patch(pt); pt.set_gid(CADL.SKIP)
        for (layer,w,c,ls),v in sorted(s.G.items(),key=lambda k:(k[0][1],k[0][0])):
            lc=LineCollection(v,colors=c,linewidths=w*MM,zorder=z+0.2+w*0.1,linestyles=ls,capstyle='round' if ls=='-' else 'butt',joinstyle='round'); ax.add_collection(lc); lc.set_gid(layer)
        return s
def _pols(g): return [g] if g.geom_type=='Polygon' and g.area>1e-7 else [x for h in getattr(g,'geoms',[]) for x in _pols(h)]
def _convex(q):
    d=np.roll(q,-1,0)-q; e=np.roll(d,-1,0); c=d[:,0]*e[:,1]-d[:,1]*e[:,0]; return (c>=-1e-9).all() or (c<=1e-9).all()
def _path(g):
    V=[];C=[]
    for a in ([g] if g.geom_type=='Polygon' else getattr(g,'geoms',[])):
        if a.geom_type!='Polygon': continue
        for r in [a.exterior]+list(a.interiors):
            c=list(r.coords); V+=c; C+=[Path.MOVETO]+[Path.LINETO]*(len(c)-2)+[Path.CLOSEPOLY]
    return Path(V,C) if V else None
def _chain(segs):
    """sambung segmen berurutan & segaris jadi satu agar file ringkas dan putus-putus rata."""
    r=lambda p:(round(p[0],3),round(p[1],3)); out=[]; seen=set()
    for a,b in segs:
        ra,rb=r(a),r(b)
        if (ra,rb) in seen or (rb,ra) in seen: continue
        seen.add((ra,rb))
        if out:
            l=out[-1]
            if r(l[-1])==ra:
                u=(l[-1][0]-l[-2][0],l[-1][1]-l[-2][1]); w=(b[0]-a[0],b[1]-a[1]); cr=abs(u[0]*w[1]-u[1]*w[0])/max(1e-9,math.hypot(*u)*math.hypot(*w))
                if cr<1e-4: l[-1]=b
                else: l.append(b)
                continue
        out.append([a,b])
    return out
