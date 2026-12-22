"""iso3d — aksonometri vektor murni: poligon 3D -> pohon BSP -> bagian terlihat eksak (shapely) -> isian + garis kontur + tekstur.
Satuan model m, keluaran mm kertas. Tidak ada geometri tersembunyi di PDF/DXF."""
import math, sys, numpy as np
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union, linemerge
from shapely.prepared import prep
import draftkit as D, cadlayer as CADL
from matplotlib.collections import LineCollection
sys.setrecursionlimit(20000)
MM=72/25.4
def _hex(c): c=c.lstrip('#'); return np.array([int(c[i:i+2],16) for i in (0,2,4)],float)
def _tohex(a): return '#%02x%02x%02x'%tuple(int(round(max(0,min(255,q)))) for q in a)
def ear(P):
    """triangulasi poligon sederhana (CCW) -> daftar indeks segitiga."""
    n=len(P); idx=list(range(n)); out=[]
    ar=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n))
    if ar<0: idx=idx[::-1]
    cr=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    g=0
    while len(idx)>3 and g<5000:
        g+=1; ok=False
        for k in range(len(idx)):
            i,j,l=idx[k-1],idx[k],idx[(k+1)%len(idx)]; a,b,c=P[i],P[j],P[l]
            if cr(a,b,c)<=1e-14: continue
            if any(cr(a,b,P[m])>=-1e-14 and cr(b,c,P[m])>=-1e-14 and cr(c,a,P[m])>=-1e-14 for m in idx if m not in (i,j,l)): continue
            out.append((i,j,l)); idx.pop(k); ok=True; break
        if not ok: break
    if len(idx)==3: out.append(tuple(idx))
    return out
class Scene:
    def __init__(s,az=-45,el=30,light=(-0.45,-0.25,0.86)):
        """az: arah pandang dari mana kamera berada (derajat, 0=+x, -90=-y)."""
        a,e=math.radians(az),math.radians(el); c=np.array([math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)])
        s.v=c; s.r=np.array([-math.sin(a),math.cos(a),0.0]); s.u=np.cross(c,s.r); s.l=np.array(light)/np.linalg.norm(light)
        s.items=[]; s.fid=0; s.meta={}
    def p2(s,p): p=np.asarray(p,float); return (float(p@s.r),float(p@s.u))
    # ---- masukan
    def face(s,P,col,edges=None,lw=0.18,tex=None,cull=True,shade=None,lay='S-ISO',ec='#111111',heavy=None):
        P=np.array(P,float); n=np.zeros(3)
        for i in range(len(P)): n+=np.cross(P[i],P[(i+1)%len(P)])
        ln=np.linalg.norm(n)
        if ln<1e-12: return None
        n/=ln; fr=n@s.v
        if cull and fr<=1e-6: return None
        nn=n if fr>0 else -n
        if shade is None: shade=0.83+0.19*max(0,nn@s.l)
        s.fid+=1; s.meta[s.fid]=dict(col=_tohex(_hex(col)*shade+(255-255)*0),tex=tex,lay=lay,n=nn)
        ed=edges if edges is not None else [True]*len(P)
        s._poly(P,ed,s.fid,lw,ec,heavy or [False]*len(P)); return s.fid
    def _poly(s,P,ed,fid,lw,ec,hv):
        s.items.append(dict(k='p',P=P,e=[(bool(a),lw,ec,h) for a,h in zip(ed,hv)],f=fid))
    def seg(s,p,q,col,w,lay='S-TULANGAN',ol=None,z=0):
        """batang (garis tebal w mm) dengan garis tepi ol."""
        s.items.append(dict(k='s',P=np.array([p,q],float),c=col,w=w,lay=lay,ol=ol))
    def path(s,pts,col,w,**k):
        for a,b in zip(pts[:-1],pts[1:]): s.seg(a,b,col,w,**k)
    # ---- benda
    def solid(s,faces,col,lw=0.18,tex=None,lay='S-ISO',ec='#111111',hvy=0.35,cols=None,smooth=None):
        """faces: list (titik, pecahan tri opsional). Kontur luar (rusuk dgn satu sisi terlihat) lebih tebal."""
        info=[]; adj={}
        key=lambda p:tuple(np.round(p,5))
        for fi,F in enumerate(faces):
            P=np.array(F,float); n=np.zeros(3)
            for i in range(len(P)): n+=np.cross(P[i],P[(i+1)%len(P)])
            n/=max(np.linalg.norm(n),1e-15); info.append((P,n))
            for i in range(len(P)):
                k=frozenset((key(P[i]),key(P[(i+1)%len(P)]))); adj.setdefault(k,[]).append(fi)
        vis=[(n@s.v)>1e-6 for _,n in info]
        for fi,(P,n) in enumerate(info):
            if not vis[fi]: continue
            ed=[];hv=[]
            for i in range(len(P)):
                k=frozenset((key(P[i]),key(P[(i+1)%len(P)]))); o=[j for j in adj[k] if j!=fi]
                sil=(not o) or any(not vis[j] for j in o); sm=smooth and o and all(info[j][1]@n>smooth for j in o)
                ed.append(sil or not sm); hv.append(sil)
            c=cols[fi] if cols and cols[fi] else col; t=tex[fi] if isinstance(tex,list) else tex
            s._concave(P,n,c,ed,hv,lw,t,lay,ec,hvy)
    def _concave(s,P,n,col,ed,hv,lw,tex,lay,ec,hvy):
        shade=0.83+0.19*max(0,n@s.l); s.fid+=1; f=s.fid; s.meta[f]=dict(col=_tohex(_hex(col)*shade),tex=tex,lay=lay,n=n); s.meta[f]['hvy']=hvy
        ax=np.argmax(np.abs(n)); i,j=[k for k in range(3) if k!=ax]; Q=[(p[i],p[j]) for p in P]
        m=len(P); conv=True; sg=0
        for k in range(m):
            a,b,c=Q[k-1],Q[k],Q[(k+1)%m]; cr=(b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0])
            if abs(cr)>1e-12:
                if sg==0: sg=np.sign(cr)
                elif np.sign(cr)!=sg: conv=False
        if conv: s.items.append(dict(k='p',P=P,e=[(bool(a),lw,ec,h) for a,h in zip(ed,hv)],f=f)); return
        for t in ear(Q):
            e=[]
            for k in range(3):
                a,b=t[k],t[(k+1)%3]; ii=None
                if (a+1)%m==b: ii=a
                elif (b+1)%m==a: ii=b
                e.append((False,lw,ec,False) if ii is None else (bool(ed[ii]),lw,ec,hv[ii]))
            s.items.append(dict(k='p',P=P[list(t)],e=e,f=f))
    def prism(s,poly,fr,h,col,**k):
        """ekstrusi poligon 2D; fr=(asal,ex,ey) , arah = ex×ey × h."""
        o,ex,ey=[np.array(q,float) for q in fr]; ez=np.cross(ex,ey); ez/=np.linalg.norm(ez)
        ar=sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly)))
        if ar<0: poly=poly[::-1]
        a=[o+ex*p[0]+ey*p[1] for p in poly]; b=[q+ez*h for q in a]; n=len(poly)
        if h<0: a,b=b,a
        F=[a[::-1],b]+[[a[i],a[(i+1)%n],b[(i+1)%n],b[i]] for i in range(n)]
        s.solid(F,col,**k)
    def box(s,x0,x1,y0,y1,z0,z1,col,**k): s.prism([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],((0,0,z0),(1,0,0),(0,1,0)),z1-z0,col,**k)
    def cyl(s,c,ax,r,h,col,n=20,a0=0,a1=360,**k):
        """silinder (atau sektor) sepanjang ax dari c."""
        ax=np.array(ax,float); ax/=np.linalg.norm(ax); t=np.array([1.0,0,0]) if abs(ax[0])<0.9 else np.array([0,1.0,0]); ex=t-ax*(t@ax); ex/=np.linalg.norm(ex); ey=np.cross(ax,ex)
        full=abs(a1-a0-360)<1e-6; th=np.radians(np.linspace(a0,a1,n+1)); P=[(r*math.cos(q),r*math.sin(q)) for q in (th[:-1] if full else th)]
        if not full and abs(a1-a0-180)>1e-6: P=[(0,0)]+P
        k.setdefault('smooth',0.80); s.prism(P,(c,ex,ey),h,col,**k)
    def wf(s,p0,p1,up,d,bf,tw,tf,col,**k):
        """profil WF dari p0 ke p1; up = arah tinggi d."""
        p0,p1=np.array(p0,float),np.array(p1,float); ax=p1-p0; Ln=np.linalg.norm(ax); ax/=Ln; up=np.array(up,float); up-=ax*(up@ax); up/=np.linalg.norm(up); si=np.cross(up,ax)
        # ex×ey = ax -> ex=si', ey=up
        ex=np.cross(up,ax); 
        if np.cross(ex,up)@ax<0: ex=-ex
        h,b=d/2,bf/2; w=tw/2
        P=[(-b,-h),(b,-h),(b,-h+tf),(w,-h+tf),(w,h-tf),(b,h-tf),(b,h),(-b,h),(-b,h-tf),(-w,h-tf),(-w,-h+tf),(-b,-h+tf)]
        s.prism(P,(p0,ex,up),Ln,col,**k)
    def plate(s,c,ex,ey,w,h,t,col,hole=None,cut=None,**k):
        """plat w×h tebal t, pusat c (tengah tebal)."""
        ex,ey=np.array(ex,float),np.array(ey,float); ex/=np.linalg.norm(ex); ey/=np.linalg.norm(ey); ez=np.cross(ex,ey)
        P=cut or [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]; s.prism(P,(np.array(c,float)-ez*t/2,ex,ey),t,col,**k)
    def bolt(s,c,ax,d,col='#6d7480',L=0.0,nut=True,wash=True,k=1.0,**kw):
        """kepala/mur segi enam + ring pada muka di c, keluar searah ax."""
        c=np.array(c,float); ax=np.array(ax,float); ax/=np.linalg.norm(ax); r=d*0.92*k; kw.setdefault('lay','S-BAUT')
        if wash: s.cyl(c,ax,r*1.18,d*0.16,'#a9b0ba',n=16,hvy=0.13,lw=0.09,**kw); c=c+ax*d*0.16
        s.cyl(c,ax,r,d*0.66,col,n=6,smooth=None,hvy=0.18,lw=0.13,**kw); c=c+ax*d*0.66
        if L>0: s.cyl(c,ax,d*0.5,L,'#8d95a1',n=10,hvy=0.13,lw=0.09,**kw)
    def rod(s,p,q,d,col,n=10,**k):
        p,q=np.array(p,float),np.array(q,float); s.cyl(p,q-p,d/2,np.linalg.norm(q-p),col,n=n,**k)
    def weldb(s,p,q,na,nb,a,col='#3b3b3b'):
        """las sudut: prisma segitiga kaki a sepanjang p-q, arah kaki na & nb."""
        p,q,na,nb=[np.array(x,float) for x in (p,q,na,nb)]; na/=np.linalg.norm(na); nb/=np.linalg.norm(nb)
        A=[p,p+na*a,p+nb*a]; B=[x+(q-p) for x in A]
        ax=(q-p)/np.linalg.norm(q-p)
        if np.cross(na,nb)@ax<0: A=[A[0],A[2],A[1]]; B=[B[0],B[2],B[1]]
        s.solid([A[::-1],B]+[[A[i],A[(i+1)%3],B[(i+1)%3],B[i]] for i in range(3)],col,lw=0.09,hvy=0.13,lay='S-LAS')
    # ---- BSP
    @staticmethod
    def _pl(P):
        n=np.zeros(3)
        for i in range(len(P)): n+=np.cross(P[i],P[(i+1)%len(P)])
        n/=np.linalg.norm(n); return n,float(n@P.mean(0))
    def _split(s,it,n,c,eps=1e-6):
        P=it['P']; d=P@n-c
        if it['k']=='s':
            if (np.abs(d)<=1e-5).all(): return it,None,None
            if (d>=-1e-9).all(): return None,it,None
            if (d<=1e-9).all(): return None,None,it
            t=d[0]/(d[0]-d[1]); m=P[0]+(P[1]-P[0])*t; a=dict(it,P=np.array([P[0],m])); b=dict(it,P=np.array([m,P[1]]))
            return (None,a,b) if d[0]>0 else (None,b,a)
        if (np.abs(d)<=eps).all(): return it,None,None
        if (d>=-eps).all(): return None,it,None
        if (d<=eps).all(): return None,None,it
        F=[];Fe=[];B=[];Be=[]; N=len(P)
        for i in range(N):
            j=(i+1)%N; e=it['e'][i]; a,b=d[i],d[j]
            if a>=-eps: F.append(P[i])
            if a<=eps: B.append(P[i])
            no=(False,)+tuple(e[1:3])+(False,)
            if a>eps and b<-eps:
                m=P[i]+(P[j]-P[i])*(a/(a-b)); Fe.append(e); F.append(m); Fe.append(no); B.append(m); Be.append(e)
            elif a<-eps and b>eps:
                m=P[i]+(P[j]-P[i])*(a/(a-b)); Be.append(e); B.append(m); Be.append(no); F.append(m); Fe.append(e)
            else:
                if a>eps: Fe.append(e)
                elif a<-eps: Be.append(e)
                else:                                   # titik di bidang
                    if b>eps: Fe.append(e); Be.append(no)
                    elif b<-eps: Be.append(e); Fe.append(no)
                    else: Fe.append(e); Be.append(e)
        fr=dict(it,P=np.array(F),e=Fe) if len(F)>=3 else None; bk=dict(it,P=np.array(B),e=Be) if len(B)>=3 else None
        def ok(q):
            if q is None: return None
            A=np.zeros(3); PP=q['P']
            for i in range(len(PP)): A+=np.cross(PP[i]-PP[0],PP[(i+1)%len(PP)]-PP[0])
            return q if np.linalg.norm(A)>1e-10 else None
        return None,ok(fr),ok(bk)
    def _order(s,items,out,rng):
        st=[('b',items)]
        while st:
            op,its=st.pop()
            if op=='o': out.extend(its); continue
            pol=[i for i in its if i['k']=='p']
            if not pol:
                out.extend(sorted(its,key=lambda i:i['P'].mean(0)@s.v)); continue
            best=None
            cand=[pol[j] for j in rng.choice(len(pol),min(len(pol),7),replace=False)]
            samp=its if len(its)<160 else [its[j] for j in rng.choice(len(its),160,replace=False)]
            for q in cand:
                n,c=s._pl(q['P']); f=b=sp=0
                for i in samp:
                    d=i['P']@n-c
                    if (d>=-1e-6).all(): f+=1
                    elif (d<=1e-6).all(): b+=1
                    else: sp+=1
                sc=sp*4+abs(f-b)
                if best is None or sc<best[0]: best=(sc,n,c)
            _,n,c=best; co=[];fr=[];bk=[]
            for i in its:
                a,f,b=s._split(i,n,c)
                if a is not None: co.append(a)
                if f is not None: fr.append(f)
                if b is not None: bk.append(b)
            co=sorted(co,key=lambda i:(i['k']=='s'))
            if n@s.v>0: st+= [('b',fr),('o',co),('b',bk)]
            else: st+= [('b',bk),('o',co),('b',fr)]
        return out
    # ---- keluaran
    def draw(s,ox,oy,sc,z=5,seed=3,stat=True):
        rng=np.random.default_rng(seed); order=s._order(s.items,[],rng); cov=Polygon(); faces={}; edges={}; segs=[]
        M=lambda p:(ox+float(p@s.r)*sc,oy+float(p@s.u)*sc)
        chunks=[]                                            # tutupan bertahap (indeks grid sederhana)
        from shapely.strtree import STRtree
        big=Polygon(); small=[]
        def covered(g):
            u=None
            if not big.is_empty and big.intersects(g): u=big
            loc=[q for q in small if q.intersects(g)]
            if loc: u=unary_union(loc+([u] if u is not None else []))
            return u
        for r,it in enumerate(reversed(order)):
            P=[M(p) for p in it['P']]
            if it['k']=='s':
                g=LineString(P)
                if g.length<1e-6: continue
                u=covered(g); g=g.difference(u) if u is not None else g
                for q in getattr(g,'geoms',[g]):
                    if q.geom_type=='LineString' and q.length>0.02: segs.append((r,list(q.coords),it))
                continue
            g=Polygon(P)
            if g.area<1e-7: continue
            g=g if g.is_valid else g.buffer(0); u=covered(g.buffer(0.02))
            vis=g.difference(u) if u is not None else g
            if not vis.is_empty and vis.area>1e-4: faces.setdefault(it['f'],[]).append((r,vis))
            for i in range(len(P)):
                a,lw,ec,h=it['e'][i]
                if not a: continue
                l=LineString([P[i],P[(i+1)%len(P)]])
                if l.length<1e-6: continue
                l=l.difference(u.buffer(-0.03)) if u is not None else l
                w=s.meta[it['f']].get('hvy',0.35) if h else lw
                for q in getattr(l,'geoms',[l]):
                    if q.geom_type=='LineString' and q.length>0.03: edges.setdefault((w,ec,s.meta[it['f']]['lay']),[]).append(q)
            small.append(g.buffer(0.012,join_style=2))
            if len(small)>40: big=unary_union([big]+small); small=[]
        nf=0
        for f,L_ in faces.items():
            m=s.meta[f]; g=unary_union([q.buffer(0.02,join_style=2) for _,q in L_]).buffer(-0.012,join_style=2); r=min(q for q,_ in L_)
            for pg in getattr(g,'geoms',[g]):
                if pg.is_empty or pg.geom_type!='Polygon' or pg.area<2e-3: continue
                nf+=1; s._fill(pg,m['col'],z,m['lay'])
                if m['tex']: s._tex(pg,m,z+0.1,rng,ox,oy,sc)
        for (w,ec,lay),L_ in edges.items():
            g=unary_union(L_); g=linemerge(g) if g.geom_type!='LineString' else g
            with CADL.layer(lay+'-GARIS'):
                for q in getattr(g,'geoms',[g]):
                    if q.length<0.05: continue
                    c=list(q.coords); D.ax.plot([p[0] for p in c],[p[1] for p in c],c=ec,lw=w*MM,zorder=z+(0.5 if w<0.3 else 0.6),solid_capstyle='round',solid_joinstyle='round')
        N=len(order)
        for r,c,it in sorted(segs,key=lambda q:-q[0]):
            zz=z+0.3+0.15*(1-r/N)
            with CADL.layer(it['lay']):
                X,Y=[p[0] for p in c],[p[1] for p in c]
                if it['ol']: D.ax.plot(X,Y,c=it['ol'],lw=(it['w']+0.22)*MM,zorder=zz,solid_capstyle='butt')
                D.ax.plot(X,Y,c=it['c'],lw=it['w']*MM,zorder=zz+1e-4,solid_capstyle='butt')
        if stat: print(f'  iso: {len(s.items)} benda -> {len(order)} pecahan, {nf} muka, {len(segs)} batang')
        s.M=lambda p:M(np.asarray(p,float))
    def _fill(s,pg,col,z,lay):
        from matplotlib.patches import PathPatch
        import style as S
        with CADL.layer('HATCH-ISO-'+lay.replace('S-','')):
            if pg.interiors: D.ax.add_patch(PathPatch(S.holed(pg,lambda x,y:(x,y)),fc=col,ec=col,lw=0.05,zorder=z))
            else: D.poly(list(pg.exterior.coords)[:-1],fc=col,ec=col,lw=0.05,z=z)
    def _tex(s,pg,m,z,rng,ox,oy,sc):
        x0,y0,x1,y1=pg.bounds; t=m['tex']; pr=prep(pg)
        if t[0]=='beton':
            sp=t[1]; n=int((x1-x0)*(y1-y0)/(sp*sp)*2.0)+1; P=[(rng.uniform(x0,x1),rng.uniform(y0,y1)) for _ in range(n)]; P=[p for p in P if pr.contains(Point(p))]
            if P:
                with CADL.layer('HATCH-TITIK'): D.ax.scatter([p[0] for p in P],[p[1] for p in P],s=0.45,c='#5f5f5f',linewidths=0,zorder=z)
            sg=[]
            for p in P[::8]:
                r=sp*rng.uniform(0.25,0.42); a=rng.uniform(0,6.28); q=[(p[0]+r*math.cos(a+k*2.094),p[1]+r*math.sin(a+k*2.094)) for k in range(3)]
                if pr.contains(Polygon(q)): sg.append(q+[q[0]])
            if sg:
                with CADL.layer('HATCH-TITIK'): D.ax.add_collection(LineCollection(sg,lw=0.09*MM,colors='#777',zorder=z))
        if t[0]=='tanah':
            sp=t[1]; n=int((x1-x0)*(y1-y0)/(sp*sp))+1; sg=[]
            for _ in range(n):
                p=(rng.uniform(x0,x1),rng.uniform(y0,y1)); l=rng.uniform(0.6,1.6); q=LineString([p,(p[0]+l,p[1]+l*rng.uniform(-0.2,0.2))])
                if pr.contains(q): sg.append(list(q.coords))
            if sg:
                with CADL.layer('HATCH-TITIK'): D.ax.add_collection(LineCollection(sg,lw=0.13*MM,colors='#8a734c',zorder=z))
