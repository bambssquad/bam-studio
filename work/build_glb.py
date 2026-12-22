"""Model 3D blok A1–A4 (4 bentang 23 m × 66 m) dari PARAMS gamtek → GLB bernama per kategori (untuk mesin sap-gudang-3d, mode ganti).
Bingkai proyek: x = u − 30 (A1 di kiri), z = 68,5 − v (z=0 tepi jalan akses, +z menjauh), y ke atas, meter."""
import math, numpy as np, trimesh
from trimesh.transformations import rotation_matrix, translation_matrix
from gparams import *
X0=12.24; NS=4; L=66.0; NB=int(L/BAY); W=NS*SPAN
parts=[]
def add(name,mesh): parts.append((name,mesh))
def box(name,x0,y0,z0,x1,y1,z1):
    m=trimesh.creation.box(extents=[abs(x1-x0),abs(y1-y0),abs(z1-z0)]); m.apply_translation([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]); add(name,m)
def ibeam_y(name,x,z,y0,y1,d=WF['d'],b=WF['bf'],tw=WF['tw'],tf=WF['tf']):
    """kolom: badan searah x (tinggi profil d di x), flens tegak lurus (lebar b di z)."""
    box(name,x-d/2,y0,z-b/2,x-d/2+tf,y1,z+b/2); box(name,x+d/2-tf,y0,z-b/2,x+d/2,y1,z+b/2); box(name,x-d/2+tf,y0,z-tw/2,x+d/2-tf,y1,z+tw/2)
def beam_xy(name,p1,p2,z,d=WF['d'],b=WF['bf'],tw=WF['tw'],tf=WF['tf'],off=0.0):
    """balok di bidang x-y (kuda-kuda) pada z, garis kerja p1→p2 di tepi atas dikurangi d/2."""
    (x1,y1),(x2,y2)=p1,p2; L_=math.hypot(x2-x1,y2-y1); a=math.atan2(y2-y1,x2-x1)
    for (dy0,dy1,zw) in ((d/2-tf,d/2,b/2),(-d/2,-d/2+tf,b/2),(-d/2+tf,d/2-tf,tw/2)):
        m=trimesh.creation.box(extents=[L_,dy1-dy0,2*zw]); m.apply_translation([0,(dy0+dy1)/2,0])
        m.apply_transform(rotation_matrix(a,[0,0,1])); m.apply_translation([(x1+x2)/2,(y1+y2)/2,z]); add(name,m)
def prism(name,pts2d,z0,z1):
    """prisma dari poligon x-y, diekstrusi z0..z1."""
    pts=[(x,y) for x,y in pts2d]
    from shapely.geometry import Polygon
    m=trimesh.creation.extrude_polygon(Polygon(pts),height=z1-z0); m.apply_translation([0,0,z0]); add(name,m)
def cyl(name,x,z,y0,y1,r):
    m=trimesh.creation.cylinder(radius=r,height=y1-y0,sections=16); m.apply_translation([x,(y0+y1)/2,z]); add(name,m)
xs=[X0+i*SPAN for i in range(NS+1)]; zs=[j*BAY for j in range(NB+1)]
ang=math.atan(SLOPE)
# --- pondasi, pedestal, strauss
for x in xs:
    for z in zs:
        box('pondasi plat',x-.75,E_FB,z-.75,x+.75,E_FT,z+.75)
        box('pondasi pedestal',x-PED[0]/2,E_FT,z-PED[1]/2,x+PED[0]/2,E_PED,z+PED[1]/2)
        for k in (-1,1): cyl('pondasi strauss',x+k*.45,z,E_PB,E_FB,.15)
        box('kolom base plate',x-.175,E_PED,z-.125,x+.175,E_PED+.016,z+.125)
# --- sloof
for x in xs: box('sloof',x-.1,-.4,0,x+.1,0,L)
for z in zs: box('sloof',X0,-.4,z-.1,X0+W,0,z+.1)
# --- lantai
box('lantai beton',X0+.13,-.15,.13,X0+W-.13,0,L-.13)
# --- kolom
for x in xs:
    for z in zs: ibeam_y('kolom WF',x,z,E_PED+.016,E_EAVE)
# --- kuda-kuda + haunch + bubungan
d=WF['d']
for z in zs:
    for s in range(NS):
        x0=xs[s]; xm=x0+SPAN/2; x1=x0+SPAN
        for (xa,xb) in ((x0,xm),(x1,xm)):
            sg=1 if xb>xa else -1; xe=xa+sg*d/2
            ya=E_EAVE+SLOPE*abs(xe-xa); beam_xy('kuda rafter',(xe,ya),(xb,E_RIDGE),z)
            hp=[(xe,ya-d/2/math.cos(ang)),(xe+sg*1.5,ya+SLOPE*1.5-d/2/math.cos(ang)),(xe,ya-d/2/math.cos(ang)-.22)]
            if sg<0: hp=hp[::-1]
            prism('kuda haunch',hp,z-.003,z+.003)
# --- gording + atap + talang
tsheet=.0
for s in range(NS):
    x0=xs[s]; xm=x0+SPAN/2; x1=x0+SPAN
    n=int((SPAN/2/math.cos(ang))//PROF['gjar'])
    for (xa,sg) in ((x0,1),(x1,-1)):
        for k in range(n+1):
            xx=xm-sg*k*PROF['gjar']*math.cos(ang)
            if (xx-xa)*sg<0: continue
            yy=E_RIDGE+d/2/math.cos(ang)-SLOPE*abs(xx-xm)
            box('gording CNP',xx-.025,yy,-.3,xx+.025,yy+.125,L+.3)
        oh=OVH if ((s==0 and sg>0) or (s==NS-1 and sg<0)) else 0.0
        xs0=xa-sg*oh; ys0=E_EAVE+d/2/math.cos(ang)+.125-SLOPE*oh; ye=E_RIDGE+d/2/math.cos(ang)+.125
        pa,pb=(xs0,ys0),(xm,ye); Lr=math.hypot(pb[0]-pa[0],pb[1]-pa[1]); a=math.atan2(pb[1]-pa[1],pb[0]-pa[0])
        m=trimesh.creation.box(extents=[Lr,.03,L+2*.6]); m.apply_transform(rotation_matrix(a,[0,0,1])); m.apply_translation([(pa[0]+pb[0])/2,(pa[1]+pb[1])/2+.015,L/2]); add('atap galvalume',m)
    box('atap nok',xm-.25,E_RIDGE+d/2/math.cos(ang)+.13,-.6,xm+.25,E_RIDGE+d/2/math.cos(ang)+.2,L+.6)
for x,sg in ((X0-OVH,-1),(X0+W+OVH,1)):
    e=E_EAVE+d/2+.1-SLOPE*OVH; box('talang luar',min(x,x+sg*.22),e-.18,-.6,max(x,x+sg*.22),e,L+.6)
for x in xs[1:-1]: box('talang lembah',x-.3,E_EAVE+d/2-.05,-.6,x+.3,E_EAVE+d/2+.08,L+.6)
for x in (X0-.4,X0+W+.4):
    for z in zs[::2]: cyl('talang pipa RD',x,z+.45 if z<L else z-.45,0,E_EAVE,.055)
for x in xs[1:-1]:
    for z in zs[::2]: cyl('talang pipa RD',x+.2,z+.25 if z<L else z-.25,0,E_EAVE,.055)
# --- dinding bata (±0..+3) dengan bukaan pintu di depan (z=0), seng +3..+7,5 + gable
t0,t1=.13,.25
doors=[(xs[i]+SPAN/2-DOOR['w']/2,xs[i]+SPAN/2+DOOR['w']/2) for i in range(NS)]
def wall_x(name,z0,z1,y0,y1,holes):
    xx=[X0-t1]+[q for h in holes for q in h]+[X0+W+t1]
    for a_,b_ in zip(xx[0::2],xx[1::2]): box(name,a_,y0,z0,b_,y1,z1)
wall_x('dinding bata',-t1,-t0,0,E_BATA,doors); wall_x('dinding bata',L+t0,L+t1,0,E_BATA,[])
box('dinding bata',X0-t1,0,-t1,X0-t0,E_BATA,L+t1); box('dinding bata',X0+W+t0,0,-t1,X0+W+t1,E_BATA,L+t1)
# seng samping
box('clad cladding dinding',X0-t1-.02,E_BATA,0,X0-t1,E_EAVE,L); box('clad cladding dinding',X0+W+t1,E_BATA,0,X0+W+t1+.02,E_EAVE,L)
for (z0_,z1_,dh) in ((-t1-.02,-t1,True),(L+t1,L+t1+.02,False)):
    for i in range(NS):
        x0=xs[i]; xm=x0+SPAN/2; x1=x0+SPAN
        if dh:
            a_,b_=doors[i]
            prism('clad cladding dinding',[(x0,E_BATA),(a_,E_BATA),(a_,DOOR['h']),(b_,DOOR['h']),(b_,E_BATA),(x1,E_BATA),(x1,E_EAVE),(xm,E_RIDGE),(x0,E_EAVE)],z0_,z1_)
        else:
            prism('clad cladding dinding',[(x0,E_BATA),(x1,E_BATA),(x1,E_EAVE),(xm,E_RIDGE),(x0,E_EAVE)],z0_,z1_)
# leger
for x in (X0-.19,X0+W+.19):
    for e in LEGER_E+[E_EAVE-.06]: box('gording leger CNP',x-.0625,e-.0625,0,x+.0625,e+.0625,L)
# pintu geser + rel + kanopi
for (a_,b_) in doors:
    cx=(a_+b_)/2
    box('pintu geser daun kiri',a_-.1,0.02,-t1-.12,cx,DOOR['h'],-t1-.07); box('pintu geser daun kanan',cx,0.02,-t1-.20,b_+.1,DOOR['h'],-t1-.15)
    box('pintu rel atas',a_-2.6,DOOR['h']+.02,-t1-.24,b_+2.6,DOOR['h']+.14,-t1-.10)
    cw,cd,ce=DOOR['canopy']; box('kanopi',cx-cw/2,ce,-t1-cd,cx+cw/2,ce+.12,-t1)
# ikatan angin atap (silang) di bentang ujung & tengah
for j in (0,NB//2,NB-1):
    for s in range(NS):
        x0=xs[s]; xm=x0+SPAN/2
        for (xa,xb) in ((x0,xm),(xm,x0+SPAN)):
            for (za,zb) in ((zs[j],zs[j+1]),(zs[j+1],zs[j])):
                ya=E_RIDGE-SLOPE*abs(xa-xm)+d/2; yb=E_RIDGE-SLOPE*abs(xb-xm)+d/2
                p1=np.array([xa,ya,za]); p2=np.array([xb,yb,zb]); v=p2-p1; Ln=np.linalg.norm(v)
                m=trimesh.creation.cylinder(radius=.008,height=Ln,sections=6)
                zax=np.array([0,0,1.]); ax_=np.cross(zax,v/Ln); sa=np.linalg.norm(ax_)
                if sa>1e-9: m.apply_transform(rotation_matrix(math.atan2(sa,np.dot(zax,v/Ln)),ax_/sa))
                m.apply_translation((p1+p2)/2); add('kuda ikatan angin',m)
sc=trimesh.Scene()
from collections import Counter
cnt=Counter()
for nm,m in parts:
    cnt[nm]+=1; sc.add_geometry(m,node_name=f'{nm} {cnt[nm]}',geom_name=f'{nm} {cnt[nm]}')
out='/root/eng/projects/mojowiryo/in/blokA1-A4.glb'; sc.export(out)
print('parts',len(parts),dict(Counter(n.split()[0] for n,_ in parts)),'->',out)
