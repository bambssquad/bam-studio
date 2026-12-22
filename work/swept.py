"""Simulasi swept path kinematik (truk gandeng/trailer & truk tunggal) di bidang lokal (u,v)."""
import math, numpy as np
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union

SEMI=dict(kind='semi',L1=3.8,fo=1.4,ro1=0.8,c=0.3,W=2.5,fo2=1.0,L2=10.2,ro2=1.0)     # trailer 40' (±16,5 m)
DAMKAR=dict(kind='rigid',L1=5.5,fo=1.5,ro1=3.0,W=2.5)                                  # truk damkar 10 m

def d(t): return np.array([math.cos(t),math.sin(t)])

def path(x,y,h,segs,ds=0.15):
    """jalur titik acuan (as roda depan saat maju / as roda trailer saat mundur). segs: ('S',L) | ('L'/'R',R,deg)"""
    p=np.array([x,y],float); pts=[p.copy()]; hs=[h]
    for s in segs:
        if s[0]=='S':
            n=max(1,int(s[1]/ds))
            for i in range(n): p=p+d(h)*s[1]/n; pts.append(p.copy()); hs.append(h)
        else:
            R=s[1]; ang=math.radians(s[2]); sg=1 if s[0]=='L' else -1
            n=max(2,int(R*ang/ds))
            for i in range(n): h+=sg*ang/n; p=p+d(h)*R*ang/n; pts.append(p.copy()); hs.append(h)
    return np.array(pts),np.array(hs)

def rect(back,front,t,W):
    n=d(t+math.pi/2)*W/2
    return Polygon([back-n,front-n,front+n,back+n])

def bodies(F,t1,t2,v):
    R=F-v['L1']*d(t1); polys=[rect(R-v['ro1']*d(t1),F+v['fo']*d(t1),t1,v['W'])]
    if v['kind']=='semi':
        K=R+v['c']*d(t1); A=K-v['L2']*d(t2); polys.append(rect(A-v['ro2']*d(t2),K+v['fo2']*d(t2),t2,v['W']))
    return polys

def forward(P,H,v,t2_0=None):
    """as roda depan mengikuti P; kepala & trailer mengikuti traktrix."""
    t1=H[0]; t2=H[0] if t2_0 is None else t2_0
    R=P[0]-v['L1']*d(t1); poses=[]
    if v['kind']=='semi': K=R+v['c']*d(t1); A=K-v['L2']*d(t2)
    for F in P:
        t1=math.atan2(*(F-R)[::-1]); R=F-v['L1']*d(t1)
        if v['kind']=='semi':
            K=R+v['c']*d(t1); t2=math.atan2(*(K-A)[::-1]); A=K-v['L2']*d(t2)
        poses.append((F.copy(),t1,t2))
    return poses

def reverse_trailer(PA,HA,v):
    """mundur: as roda trailer mengikuti PA (arah hadap = HA); kepala mengikuti."""
    poses=[]
    for A,t2 in zip(PA,HA):
        K=A+v['L2']*d(t2); poses.append(K)
    out=[]; Ks=np.array(poses)
    for i,(K,t2) in enumerate(zip(Ks,HA)):
        j=min(i+1,len(Ks)-1); k=max(i-1,0)
        tg=Ks[k]-Ks[j] if i>0 else Ks[0]-Ks[1]            # arah hadap kepala = arah gerak K saat maju (kebalikan mundur)
        t1=math.atan2(tg[1],tg[0]) if np.linalg.norm(tg)>1e-9 else t2
        R=K-v['c']*d(t1); F=R+v['L1']*d(t1); out.append((F,t1,t2))
    return out

def reverse_rigid(PR,HR,v):
    """truk tunggal mundur: as roda belakang mengikuti PR, arah hadap HR."""
    return [(R+v['L1']*d(t),t,t) for R,t in zip(PR,HR)]

def swept(poses,v,step=3):
    return unary_union([b for i,(F,t1,t2) in enumerate(poses) if i%step==0 or i==len(poses)-1 for b in bodies(F,t1,t2,v)]).buffer(0)

def track(poses): return LineString([p[0] for p in poses])
