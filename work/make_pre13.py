"""Siteplan + data regulasi -> PDF A3 (matplotlib) + DXF (ezdxf, koordinat UTM 49S)."""
import math, json, datetime
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Rectangle, FancyArrow, Circle, PathPatch
from matplotlib.backends.backend_pdf import PdfPages
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
import ezdxf
from geom import *

units, other = build()
OUT='/home/claude/work/out'; import os; os.makedirs(OUT,exist_ok=True)

def R(u0,u1,v0,v1): return box(min(u0,u1),min(v0,v1),max(u0,u1),max(v0,v1))
def toU(g): return [l2u(x,y) for x,y in g.exterior.coords]
def l2p(u,v): return (-u, v)
def toP(g): return [l2p(x,y) for x,y in g.exterior.coords]

# ---------------- elemen tapak (lokal u,v) ----------------
umax = max(x['u1'] for x in units)
VCr=(P['V_R0']+P['V_R1'])/2
CDS_R=15.0; CDS_U=west_u(VCr)-2.5-CDS_R-0.5                     # bundaran putar balik truk Ø30 m
from shapely.geometry import Point as _Pc
CDS=_Pc(CDS_U,VCr).buffer(CDS_R,96)
ISL_R=3.5; APR_W=1.5                                            # pulau taman R3,5 + apron mountable 1,5 (truk/trailer)
ISLAND=_Pc(CDS_U,VCr).buffer(ISL_R,64); TAPRON=_Pc(CDS_U,VCr).buffer(ISL_R+APR_W,64).difference(ISLAND)
ROAD_U = umax+2.0                                               # bundaran dihapus: jalan pabrik buntu di ujung unit terakhir
jalan_pabrik = R(P['GATE_D'], ROAD_U, P['V_R0'], P['V_R1']).intersection(INNER)
SAL_W=0.80                                                      # U-ditch 60x60 + dinding = 0,80 m
SALJ = unary_union([R(P['GATE_D'],ROAD_U,P['V_R0'],P['V_R0']+SAL_W), R(P['GATE_D'],ROAD_U,P['V_R1']-SAL_W,P['V_R1'])])
rear_road = Polygon()
gud = [R(x['u0'],x['u1'],x['v0'],x['v1']) for x in units if not x.get('arsir')]
rth_unit = [R(x['u0'],x['u1'],x['v0'],x['v1']) for x in units if x.get('arsir')]
def fire_lane(x, LMAX=46.0, LW=6.0, TB=6.0):
    """Jalur damkar di jeda: batang 6 m maks 46 m dari jalan pabrik + T putar balik selebar jeda di ujungnya."""
    uc=(x['u0']+x['u1'])/2; L=min(LMAX, x['v1']-x['v0'])
    if x['blok']=='A': vs, ve = x['v1'], x['v1']-L
    else:              vs, ve = x['v0'], x['v0']+L
    stem=R(uc-LW/2,uc+LW/2,min(vs,ve),max(vs,ve))
    tb=R(x['u0'],x['u1'],ve,ve+(TB if x['blok']=='A' else -TB))
    return [stem.union(tb)]
k = other['kantor']; kantor = R(*k)
pk = other['parkir']; parkir = R(*pk)
ps = other['pos']; pos = Polygon(ps)
gd = other['gardu']; gardu = R(*gd)
musholla = R(*other['musholla']); toilet = R(*other['toilet']); tumum = R(*other['tumum']); motor = R(*other['motor']); mess = R(*other['mess'])
LANE_IN = R(*other['lane_in']); LANE_OUT = Polygon(); LANE_CON = R(10.0,16.0,P['V_R1'],88.5)
# ---- gerbang tunggal: jembatan 8 m + lengkung R2 (12 m di tepi jalan), ceruk kotak 10 m, geser 11 m + swing 1,2 m ----
XS=-3.0; XJ=-10.2; CLX=-6.6                    # tepi jalan raya (3 m dari pagar), tepi luar jalan, as jalan
VC=(P['V_R0']+P['V_R1'])/2; JW=P['JEMB_W']; GD=P['GATE_D']; FR=P['FLARE_R']
G0=VC-P['GATE_SL']/2; GS=VC+P['GATE_SL']/2; G1=GS+P['GATE_SW']      # geser G0..GS (truk), swing GS..G1 (motor)
JB0,JB1=VC-JW/2,VC+JW/2                        # jembatan lurus 8 m
E0=E1=None
from shapely.geometry import LineString as _LS, Point as _P2, MultiLineString as _MLS
def _flare(vs,sgn,r):   # isian lengkung di mulut jembatan (sisi jalan raya)
    sq=R(XS,XS+r,vs-sgn*r if sgn>0 else vs, vs if sgn>0 else vs+r)
    return sq.difference(_P2(XS+r, vs-sgn*r).buffer(r,64))
JEMB = R(XS,0,JB0,JB1).union(_flare(JB0,1,FR)).union(_flare(JB1,-1,FR))     # jembatan 8 m + lengkung R2 = 12 m
JEMB_K = Polygon()
FENCE_LINE = _MLS([[(GD,G1),(0,G1)]+[LOC[2],LOC[3],LOC[4],LOC[5],LOC[0],LOC[1]]+[(0,G0),(GD,G0)]])
GATE_APRON = R(0,GD,G0,G1)                     # ceruk kotak = area tunggu
util_gwt = R(*other['pompa']); util_ipal = R(*other['tps']); genset = R(*other['genset']); tpsb3 = R(*other['tpsb3'])
gwt_ug = R(*other['gwt']); ipal_ug = R(*other['ipal'])
# ---- strip keliling 2,5 m (N, S, W) + pagar tembok di batas persil ----
front_cut = R(-1, 2.5, 2.5, top_v(3.0))
STRIP = SITE.difference(INNER).difference(front_cut)
PAGAR = FENCE_LINE.buffer(0.12, cap_style=2, join_style=2).intersection(SITE.buffer(0.2))
SAL_K = SITE.buffer(-0.35, join_style=2).difference(SITE.buffer(-0.90, join_style=2)).intersection(STRIP)
PED = SITE.buffer(-0.90, join_style=2).difference(INNER).intersection(STRIP)
# ---- perkerasan per fungsi ----
built = unary_union(gud+[kantor,pos,gardu,util_gwt,util_ipal,musholla,toilet,tumum,mess,genset,tpsb3])
RIGID = unary_union([R(P['GSB'],P['U0'],P['V_SB0'],P['V_R0']), R(16.0,P['U0'],P['V_R1'],88.5),
                     jalan_pabrik, R(P['U0'],umax,P['V_R0'],P['V_R1']), GATE_APRON, R(0,GD,G0,G1),
                     R(P['U0']-6,P['U0'],88.5,top_v(P['U0']))]).intersection(SITE)       # truk + jalur damkar 6 m
pk = other['parkir']
CROSS = R(2.0,33.0,116.0,122.0)                                                         # jalur silang karyawan
AISLE = R(27.0,33.0,94.0,116.0)                                                         # jalur parkir mobil (1 arah)
ASPAL = unary_union([LANE_IN, LANE_CON, AISLE, CROSS]).intersection(SITE)               # jalur kendaraan karyawan
PAVM = unary_union([R(22.0,27.0,96.0,116.0), R(33.0,38.0,96.0,116.0)])                   # stall mobil 2 x 8
parkir = PAVM
mo = other['motor']; MOTOR_AISLE=[(4.0,6.5),(10.5,13.0),(17.0,19.5)]
PAVMO = R(mo[0],mo[0]+21.5,122.0,mo[3]).difference(unary_union([R(a_,b_,122.0,mo[3]) for a_,b_ in MOTOR_AISLE]))
ASPAL = ASPAL.union(unary_union([R(a_,b_,122.0,mo[3]) for a_,b_ in MOTOR_AISLE]))
motor = PAVMO
WALK = unary_union([R(20.0,22.0,96.0,116.0), R(8.25,11.5,94.5,115.5)])   # selasar/plaza musholla–toilet umum
PEDW = unary_union([PED, WALK])
paved = unary_union([RIGID, ASPAL, PAVM, PAVMO, PEDW]).difference(built).difference(SAL_K).difference(PAGAR)
green = SITE.difference(built).difference(paved).difference(SAL_K).difference(PAGAR)
apron = RIGID

A_SITE = SITE.area
A_GUD = sum(g.area for g in gud)
A_BLD = built.area
A_GRN = green.area
A_PAV = paved.intersection(SITE).area
KDB = A_BLD/A_SITE; KLB = (A_BLD+mess.area+2*kantor.area)/A_SITE   # mess 2 lt, kantor 3 lt
KDH = A_GRN/A_SITE
stats = dict(A_SITE=A_SITE,A_GUD=A_GUD,A_BLD=A_BLD,A_GRN=A_GRN,A_PAV=A_PAV,KDB=KDB,KLB=KLB,KDH=KDH,
             n_unit=len(gud), n_rth=len(rth_unit))
json.dump(stats, open(f'{OUT}/stats.json','w'), indent=1)
print({k:(round(v,3) if isinstance(v,float) else v) for k,v in stats.items()})

# ---------------- konteks luar (saluran, bahu, jalan raya, jembatan) ----------------
CTX = dict(sal=R(-2.7,0,-40,190), bahu=R(XS,-2.7,-40,190), jalan=R(XJ,XS,-40,190),
           jemb=JEMB, jembk=JEMB_K)
CL = [(CLX,-40),(CLX,190)]

# ======================= PDF =======================
A3=(420/25.4, 297/25.4)
SCALE=1000.0
INK='#111'; GREY='#777'
plt.rcParams['font.family']='DejaVu Sans'

def kop(fig, judul, no, skala, lembar):
    # strip kop bawah: y 8..48 mm, x 10..410
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,420); ax.set_ylim(0,297); ax.axis('off')
    ax.add_patch(Rectangle((10,8),400,281,fill=False,lw=1.1,ec=INK))
    ax.add_patch(Rectangle((10,8),400,40,fill=False,lw=0.9,ec=INK))
    xs=[10,62,150,232,300,350,410]
    for x in xs[1:-1]: ax.plot([x,x],[8,48],lw=0.6,c=INK)
    # logo SAP monogram
    import style as S
    S.logo(ax,14,33.5,44)
    ax.text(14,28.5,'PT SELARAS ADHI PERKASA',fontsize=5.6,weight='bold',va='center')
    ax.text(14,20,'Konsultan Perencana\nSipil • Struktur Baja • Arsitektur • ME',fontsize=4.3,va='center',color='#333',linespacing=1.3)
    ax.text(14,11.5,'Rev.0 • '+datetime.date.today().strftime('%d-%m-%Y'),fontsize=4.6,color='#333')
    def cell(x0,x1,lab,val,y_lab=44.5,y_val=38,fs=6.2,wrap=None):
        ax.text(x0+2.5,y_lab,lab,fontsize=4.3,color='#555',va='center')
        ax.text(x0+2.5,y_val,val,fontsize=fs,weight='bold',va='top',linespacing=1.35)
    cell(62,150,'PROYEK','GUDANG & REPACKING INScom®\nMOJOWIRYO')
    ax.text(64.5,23.5,'LOKASI',fontsize=4.3,color='#555')
    ax.text(64.5,20.5,'Desa Mojowiryo, Kec. Kemlagi, Kab. Mojokerto, Jawa Timur\nUTM 49S  E 649.896 / N 9.179.800 (titik SE)',fontsize=4.8,va='top',linespacing=1.4)
    cell(150,232,'PEMILIK / PEMOHON','INScom® (PT — nama badan\nhukum dikonfirmasi)',fs=5.6)
    ax.text(152.5,23.5,'LUAS LAHAN TERUKUR',fontsize=4.3,color='#555')
    ax.text(152.5,20.5,'55.582 m²  (gambar ukur CV Jasa Karya Eng.)',fontsize=5.2,va='top',weight='bold')
    cell(232,300,'JUDUL GAMBAR',judul,fs=6.4)
    ax.text(234.5,23.5,'DIGAMBAR / DIPERIKSA / DISETUJUI',fontsize=4.3,color='#555')
    for i,x in enumerate([234.5,256,277.5]):
        ax.plot([x,x+19],[12,12],lw=0.4,c=INK)
    cell(300,350,'SKALA',skala,fs=9)
    ax.text(302.5,23.5,'KERTAS',fontsize=4.3,color='#555'); ax.text(302.5,20,'A3 (420×297)',fontsize=6,weight='bold',va='top')
    cell(350,410,'NO. GAMBAR',no,fs=13)
    ax.text(352.5,23.5,'LEMBAR',fontsize=4.3,color='#555'); ax.text(352.5,20,lembar,fontsize=8,weight='bold',va='top')
    return ax

def plot_poly(ax, pts, **kw):
    ax.add_patch(MPoly(pts, closed=True, **kw))

def draw_cds(ax,cc,k,full=True):
    """Bundaran putar balik: pulau taman, apron mountable, ring jalur, arah putar searah jarum jam, swept path, notasi R."""
    import style as S
    PEN=S.PEN
    from matplotlib.patches import Arc
    cx,cy=cc
    ax.add_patch(Circle(cc,CDS_R*k,fill=False,ec=INK,lw=PEN['m'],zorder=5.85))
    ax.add_patch(Circle(cc,(ISL_R+APR_W)*k,fc='white',ec=INK,lw=PEN['s'],zorder=6))
    S.lines(ax,[(cx+(ISL_R+APR_W)*k*math.cos(t),cy+(ISL_R+APR_W)*k*math.sin(t)) for t in np.linspace(0,2*math.pi,48)],angle=30,sp=0.5*k,lw=PEN['hh'],c=S.LIGHT,z=6.05)
    ax.add_patch(Circle(cc,ISL_R*k,fc='white',ec=INK,lw=PEN['m'],zorder=6.1))
    S.grass(ax,[(cx+ISL_R*k*math.cos(t),cy+ISL_R*k*math.sin(t)) for t in np.linspace(0,2*math.pi,48)],sp=1.1*k,z=6.15)
    S.tree(ax,cx,cy,r=2.2*k,z=6.3,seed=7)
    # swept path trailer 40' (luar 13,7 / dalam 5,8)
    for rr in (13.7,5.8):
        ax.add_patch(Circle(cc,rr*k,fill=False,ec=INK,lw=PEN['hh'],ls=(0,(1.2,1.2)),zorder=6.2))
    # arah putar searah jarum jam (lajur kiri)
    rr=9.8*k
    for a0 in (150,30,-90):
        ax.add_patch(Arc(cc,2*rr,2*rr,theta1=a0-55,theta2=a0,lw=PEN['s'],color=INK,zorder=6.4))
        t=math.radians(a0-55); p=(cx+rr*math.cos(t),cy+rr*math.sin(t)); d=(math.sin(t),-math.cos(t))
        ax.annotate('',xy=(p[0]+d[0]*0.01,p[1]+d[1]*0.01),xytext=(p[0]-d[0]*1.6*k,p[1]-d[1]*1.6*k),arrowprops=dict(arrowstyle='-|>',mutation_scale=3.2*max(1,k/1.6),lw=PEN['s'],color=INK),zorder=6.5)
    # notasi radius
    fs=3.0 if not full else 4.6
    for ang,rad,txt in ((205,CDS_R,'R15,00'),(-25,ISL_R+APR_W,'R5,00'),(155,ISL_R,'R3,50')):
        t=math.radians(ang); p=(cx+rad*k*math.cos(t),cy+rad*k*math.sin(t))
        ax.plot([cx,p[0]],[cy,p[1]],c=INK,lw=PEN['hh'],zorder=6.6)
        ax.add_patch(MPoly([p,(p[0]-0.9*k*math.cos(t)+0.35*k*math.sin(t),p[1]-0.9*k*math.sin(t)-0.35*k*math.cos(t)),(p[0]-0.9*k*math.cos(t)-0.35*k*math.sin(t),p[1]-0.9*k*math.sin(t)+0.35*k*math.cos(t))],closed=True,fc=INK,ec=INK,lw=0.1,zorder=6.7))
        q=(cx+(rad+1.6)*k*math.cos(t),cy+(rad+1.6)*k*math.sin(t)) if rad==CDS_R else (cx+rad*0.55*k*math.cos(t),cy+rad*0.55*k*math.sin(t))
        ax.text(*q,txt,fontsize=fs,ha='center',va='center',zorder=6.8,bbox=dict(fc='white',ec='none',pad=0.1))
    if full:
        t=math.radians(-62); a=(cx+(ISL_R+APR_W)*k*math.cos(t),cy+(ISL_R+APR_W)*k*math.sin(t)); b=(cx+CDS_R*k*math.cos(t),cy+CDS_R*k*math.sin(t))
        ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=6.6)
        for q in (a,b): ax.plot([q[0]-0.6,q[0]+0.6],[q[1]-0.6,q[1]+0.6],c=INK,lw=PEN['f'],zorder=6.6)
        mpt=((a[0]+b[0])/2,(a[1]+b[1])/2); ax.text(*mpt,'10,00',fontsize=fs-0.6,ha='center',va='center',rotation=-62+180-180,zorder=6.8,bbox=dict(fc='white',ec='none',pad=0.1))
    else:
        ax.text(cx,cy+CDS_R*k+4.0,'BUNDARAN PUTAR BALIK TRUK Ø30 m\n(detail E — ARS-04)',fontsize=3.0,ha='center',va='center',zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.2))

def sheet_site(pdf):
    import style as S
    PEN=S.PEN
    fig=plt.figure(figsize=A3)
    kop(fig,'SITUASI / SITEPLAN\nRENCANA TAPAK','ARS-01','1 : 1000','01 / 07')
    ax=fig.add_axes([14/420,52/297,392/420,231/297])
    ax.set_xlim(-367,25); ax.set_ylim(-36,195); ax.set_aspect('equal'); ax.axis('off')
    T=lambda g: toP(g)
    def poly_pts(g):
        if len(g.interiors): return S.holed(g, lambda a,b: l2p(a,b))
        return [l2p(*c) for c in g.exterior.coords]
    def geoms(g): return [x for x in getattr(g,'geoms',[g]) if x.geom_type=='Polygon' and x.area>1]
    # ---- konteks luar persil ----
    S.stipple(ax,T(CTX['jalan']),sp=0.55,s=0.10,seed=11)                 # aspal
    ax.add_patch(MPoly(T(CTX['jalan']),closed=True,fill=False,ec=INK,lw=PEN['s'],zorder=4))
    S.stipple(ax,T(CTX['bahu']),sp=2.0,s=0.10,seed=12)
    ax.add_patch(MPoly(T(CTX['bahu']),closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=4))
    S.water(ax,T(CTX['sal']),sp=1.4)
    ax.add_patch(MPoly(T(CTX['sal']),closed=True,fill=False,ec=INK,lw=PEN['m'],zorder=4))
    c=[l2p(*p) for p in CL]; ax.plot([c[0][0],c[1][0]],[c[0][1],c[1][1]],ls=(0,(14,3,2,3)),c=INK,lw=PEN['h'],zorder=4)
    for key,rr,v0_,v1_ in (('jemb',FR,JB0,JB1),):
        jb=T(CTX[key]); ax.add_patch(MPoly(jb,closed=True,fc='white',ec=INK,lw=PEN['s'],zorder=5))
        S.lines(ax,jb,angle=0,sp=0.9,lw=PEN['hh'],c=S.LIGHT,z=5.1)
        for vv in (v0_,v1_):   # railing
            a=l2p(XS+rr,vv);b=l2p(0,vv); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['b'],zorder=5.2,solid_capstyle='butt')
    # ---- hijau & perkerasan ----
    for g in geoms(green): S.grass(ax,poly_pts(g),sp=3.4,seed=int(g.area)%97)
    for g in geoms(RIGID.difference(built)): S.concrete(ax,poly_pts(g),sp=2.8,seed=int(g.area)%89)
    for g in geoms(ASPAL): S.stipple(ax,poly_pts(g),sp=0.42,s=0.10,seed=int(g.area)%83)
    for g in geoms(PAVM): S.paving(ax,poly_pts(g),w=1.0,h=0.5)
    for g in geoms(PAVMO): S.lines(ax,poly_pts(g),angle=45,sp=0.7,lw=PEN['hh'],c=S.LIGHT,z=2); S.lines(ax,poly_pts(g),angle=-45,sp=0.7,lw=PEN['hh'],c=S.LIGHT,z=2)
    for g in geoms(PEDW): S.paving(ax,poly_pts(g),w=1.6,h=0.8)
    # saluran jalan akses (U-ditch + grill) + outlet ke kali
    for g in geoms(SALJ):
        pp=poly_pts(g); ax.add_patch(MPoly(pp,closed=True,fc='white',ec='none',zorder=5.6))
        S.lines(ax,pp,angle=90,sp=0.5,lw=PEN['hh'],c=INK,z=5.7)
        ax.add_patch(MPoly(pp,closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=5.8))
    for vv in (P['V_R0']+SAL_W/2, P['V_R1']-SAL_W/2):
        for uu in np.arange(60,ROAD_U-10,60):
            ax.annotate('',xy=l2p(uu-6,vv),xytext=l2p(uu,vv),arrowprops=dict(arrowstyle='-|>',mutation_scale=2.5,lw=PEN['hh'],color=INK),zorder=5.9)
        a=l2p(GD,vv);b=l2p(-1.35,vv); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['s'],ls=(0,(3,1.2)),zorder=5.9)
    ax.text(*l2p(-1.5,P['V_R0']+3.0),'outlet Ø60\n→ kali',fontsize=2.4,ha='center',va='center',zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.1))
    for g in geoms(ASPAL):   # tepi jalur aspal
        ax.add_patch(PathPatch(S.holed(g,lambda a,b:l2p(a,b)),fill=False,ec=INK,lw=PEN['h'],zorder=5.5))
    # sambungan/dilatasi jalan pabrik tiap 6 m
    for uu in np.arange(P['U0'],umax,6.0):
        a=l2p(uu,P['V_R0']);b=l2p(uu,P['V_R1']); ax.plot([a[0],b[0]],[a[1],b[1]],c=S.LIGHT,lw=PEN['hh'],zorder=2.5)
    a=l2p(P['U0'],70);b=l2p(umax,70); ax.plot([a[0],b[0]],[a[1],b[1]],c=S.LIGHT,lw=PEN['hh'],ls=(0,(6,4)),zorder=2.5)
    # ---- bayangan bangunan ----
    for x in units:
        if not x.get('arsir'): S.shadow(ax,T(R(x['u0'],x['u1'],x['v0'],x['v1'])))
    for g in [kantor,pos,gardu,util_gwt,util_ipal,musholla,toilet,tumum,mess,genset,tpsb3]: S.shadow(ax,T(g),dx=0.8,dy=-0.8)
    JEDA_LIST=[]
    # ---- gudang: denah atap ----
    for x in units:
        g=R(x['u0'],x['u1'],x['v0'],x['v1']); pts=T(g)
        if x.get('arsir'):
            ax.add_patch(MPoly(pts,closed=True,fc='white',ec='none',zorder=3.5))
            S.grassblock(ax,pts,sp=1.4,z=3.6,seed=x['no'])
            ax.add_patch(MPoly(pts,closed=True,fill=False,ec=INK,lw=PEN['h'],ls=(0,(4,2)),zorder=6))
            for lg in fire_lane(x):
                ax.add_patch(MPoly(T(lg),closed=True,fill=False,ec=INK,lw=PEN['s'],ls=(0,(6,2)),zorder=6.2))
            JEDA_LIST.append(x)
            continue
        ax.add_patch(MPoly(pts,closed=True,fc='white',ec='none',zorder=4))
        S.lines(ax,pts,angle=0,sp=1.0,lw=PEN['hh'],c=S.LIGHT,z=4.1)           # gelombang atap metal (searah kemiringan)
        um=(x['u0']+x['u1'])/2; a=l2p(um,x['v0']);b=l2p(um,x['v1'])
        ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['f'],ls=(0,(12,2,2,2)),zorder=4.5)   # nok
        for uu in (x['u0']+0.6,x['u1']-0.6):  # talang
            a=l2p(uu,x['v0']);b=l2p(uu,x['v1']); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=4.5)
        ax.add_patch(MPoly(pts,closed=True,fill=False,ec=INK,lw=PEN['b'],zorder=6,joinstyle='miter'))
        vdoor = x['v1'] if x['blok']=='A' else x['v0']
        a=l2p(x['u0']+6,vdoor); b=l2p(x['u1']-6,vdoor)
        ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['xx']*2.2,solid_capstyle='butt',zorder=6.5)
        # kanopi loading 4 m (garis putus)
        cp=R(x['u0']+4,x['u1']-4,vdoor,vdoor+(4 if x['blok']=='A' else -4))
        ax.add_patch(MPoly(T(cp),closed=True,fill=False,ec=INK,lw=PEN['h'],ls=(0,(3,2)),zorder=6))
    # (notasi putar balik digambar setelah dimline tersedia)
    # ---- bangunan kecil ----
    for g,lab in [(kantor,'KANTOR 3 LT\n12×15'),(mess,'MESS KARYAWAN\n2 LT  8×24'),(musholla,'MUSHOLLA\n8×8'),(toilet,'TOILET\n+ WUDHU'),(tumum,'TOILET\nUMUM'),(pos,'POS\nSATPAM'),(gardu,'GARDU\nPLN'),(util_gwt,'R.POMPA'),(util_ipal,'TPS'),(genset,'GENSET'),(tpsb3,'TPS B3')]:
        pts=T(g); ax.add_patch(MPoly(pts,closed=True,fc='white',ec='none',zorder=4))
        S.lines(ax,pts,angle=45,sp=0.8,lw=PEN['hh'],c=S.LIGHT,z=4.1)
        ax.add_patch(MPoly(pts,closed=True,fill=False,ec=INK,lw=PEN['b'],zorder=6))
        ctr=g.centroid; ax.text(*l2p(ctr.x,ctr.y),lab,fontsize=(2.8 if lab.startswith(('TOILET','POS')) else 3.3),rotation=(90 if lab.startswith('MESS') else 0),ha='center',va='center',zorder=8,
                                bbox=dict(fc='white',ec='none',pad=0.4))
    # parkir motor: 7 baris stall 2 m (sejajar v), jalur 2,5 m
    nmot=0
    for g in geoms(PAVMO):
        ax.add_patch(MPoly(poly_pts(g),closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=6))
        b_=g.bounds
        for r0 in np.arange(b_[0],b_[2]-0.1,2.0):
            a=l2p(r0,b_[1]);b2=l2p(r0,b_[3]); ax.plot([a[0],b2[0]],[a[1],b2[1]],c=INK,lw=PEN['hh'],zorder=6)
            nmot+=int((b_[3]-b_[1])/0.75)
            for vv in np.arange(b_[1],b_[3]+0.01,1.5):
                a=l2p(r0,vv);b2=l2p(r0+2.0,vv); ax.plot([a[0],b2[0]],[a[1],b2[1]],c=S.LIGHT,lw=PEN['hh'],zorder=6)
    ax.text(*l2p(12.75,130.5),f'PARKIR MOTOR  ±{nmot} unit',fontsize=3.4,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.4))
    # parkir mobil 2 x 8 stall 2,5 x 5,0
    nmob=0
    for g in geoms(PAVM):
        b_=g.bounds; ax.add_patch(MPoly(poly_pts(g),closed=True,fill=False,ec=INK,lw=PEN['s'],zorder=6))
        for vv in np.arange(b_[1],b_[3]+0.01,2.5):
            a=l2p(b_[0],vv);b2=l2p(b_[2],vv); ax.plot([a[0],b2[0]],[a[1],b2[1]],c=INK,lw=PEN['h'],zorder=6)
        nmob+=int((b_[3]-b_[1])/2.5)
    ax.text(*l2p(30,106),f'PARKIR MOBIL\n{nmob} slot',fontsize=3.3,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.4))
    # ---- sirkulasi ----
    def flow(pts,style,lw,z=9.3):
        P_=[l2p(*p) for p in pts]
        for p0,p1 in zip(P_[:-1],P_[1:]):
            ax.annotate('',xy=p1,xytext=p0,arrowprops=dict(arrowstyle='-|>,head_width=0.4,head_length=0.9',mutation_scale=3.2,lw=lw,color=INK,ls=style,shrinkA=0,shrinkB=0),zorder=z)
    flow([(-6,76.3),(4,76.3),(12.4,77.6),(12.4,90),(20,90),(28.8,90),(28.8,104),(28.8,118.2),(20,118.2),(10,118.2)],(0,(3,1.5)),PEN['h'])
    flow([(10,120.2),(20,120.2),(31.4,120.2),(31.4,104),(31.4,93),(20,93),(14.6,93),(14.6,79),(4,76.9),(-6,76.9)],(0,(3,1.5)),PEN['h'])
    flow([(-8,67),(-2,67),(GD+3,67),(30,67)],'solid',PEN['s']); flow([(30,74),(GD+3,74),(-2,74),(-8,74)],'solid',PEN['s'])
    ax.text(*l2p(18,92.6),'JALUR KARYAWAN 6 m',fontsize=3.0,ha='center',va='center',zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.2))
    # ---- pohon peneduh (hanya di area hijau, tidak saling tumpuk) ----
    from shapely.geometry import Point as _Pt
    _blk=unary_union([R(x['u0'],x['u1'],x['v0'],x['v1']) for x in units]+[built,paved])
    _placed=[]
    def _tree(u,v,r,seed):
        if _blk.intersects(_Pt(u,v).buffer(r*0.9)) or not SITE.buffer(-0.5).contains(_Pt(u,v).buffer(r)): return
        if any(math.hypot(u-a,v-b)<r+rb+0.8 for a,b,rb in _placed): return
        _placed.append((u,v,r)); S.tree(ax,*l2p(u,v),r=r,seed=seed)
    for vv in np.arange(4,140,8.5):
        if P['V_R0']-3<vv<P['V_R1']+3 or abs(vv-83)<5 or abs(vv-(gd[2]+gd[3])/2)<4: continue
        _tree(2.6,vv,2.3,int(vv))
    for uu in np.arange(52,umax,12):
        nv=north_v(uu);
        if nv-P['V_NB1']>7: _tree(uu,P['V_NB1']+(nv-P['V_NB1'])/2,2.6,int(uu))
    for vv in np.arange(15,180,14):
        wu=west_u(vv);
        if wu-umax>16: _tree(wu-13,vv,3.0,int(vv)+5)
    # ---- gerbang: geser 11 m (truk) + swing 1,2 m (motor) ----
    a=l2p(GD,G0);b=l2p(GD,GS); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['s'],ls=(0,(3,1.5)),zorder=9)
    a2=l2p(GD+0.6,G0);b2=l2p(GD+0.6,G0-P['GATE_SL']); ax.plot([a2[0],b2[0]],[a2[1],b2[1]],c=INK,lw=PEN['hh'],ls=(0,(1.5,1)),zorder=9)
    for q in [(GD,GS)]: ax.add_patch(Rectangle((l2p(*q)[0]-0.6,l2p(*q)[1]-0.6),1.2,1.2,fc=INK,ec=INK,zorder=9.6))
    ax.add_patch(matplotlib.patches.Arc(l2p(GD,G1),2*P['GATE_SW'],2*P['GATE_SW'],theta1=180,theta2=270,lw=PEN['hh'],zorder=9.6))
    ax.annotate('',xy=l2p(GD-1.2,G1-2),xytext=l2p(GD-1.2,G0+2),arrowprops=dict(arrowstyle='<->',lw=PEN['h'],color=INK),zorder=9)
    ax.text(*l2p(GD+2.6,VC),'GESER 11,00 + SWING 1,20',fontsize=3.0,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(GD/2-0.3,VC),'AREA TUNGGU\nKONTAINER',fontsize=3.0,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    for q in [(GD,G0),(GD,G1)]: ax.add_patch(Rectangle((l2p(*q)[0]-0.6,l2p(*q)[1]-0.6),1.2,1.2,fc=INK,ec=INK,zorder=9.6))
    # ---- firewall antar unit (bata full + parapet) ----
    for bl in 'AB':
        us=[x for x in units if x['blok']==bl]
        for x0_,x1_ in zip(us[:-1],us[1:]):
            if x0_.get('arsir') or x1_.get('arsir'): continue
            vv1=min(x0_['v1'],x1_['v1']); a=l2p(x0_['u1'],x0_['v0']); b=l2p(x0_['u1'],vv1)
            ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['xx']*1.6,solid_capstyle='butt',zorder=6.8)
    # ---- hidran halaman (jangkauan ±35 m) ----
    HYD=[(uu,P['V_R0']-1.2) for uu in (40,110,189.5,260)]+[(uu,P['V_R1']+1.2) for uu in (75,145,225,300)]+[(10,50),(41,110),(umax+8,P['V_R1']+22)]
    # ---- PJU tenaga surya INScom (showcase) + area uji outdoor ----
    def pju(xy,s=1.0):
        ax.add_patch(Rectangle((xy[0]-0.8*s,xy[1]+0.5*s),1.6*s,0.8*s,fc='white',ec=INK,lw=PEN['hh'],zorder=9.5))
        S.lines(ax,[(xy[0]-0.8*s,xy[1]+0.5*s),(xy[0]+0.8*s,xy[1]+0.5*s),(xy[0]+0.8*s,xy[1]+1.3*s),(xy[0]-0.8*s,xy[1]+1.3*s)],90,0.4*s,c=INK,z=9.55)
        ax.add_patch(Circle(xy,0.45*s,fc=INK,ec=INK,zorder=9.6))
    bnds=sorted(set([x['u0'] for x in units if not x.get('arsir')]+[x['u1'] for x in units]))
    for uu in bnds[::2]:
        if uu<CDS_U-16: pju(l2p(uu,P['V_R0']+1.4)); pju(l2p(uu,P['V_R1']-1.4))
    for vv in list(np.arange(12,58,11))+[110.5,122,134]:
        if not built.buffer(1.2).contains(_Pc(5.2,vv)): pju(l2p(5.2,vv))
    TEST=R(300,340,96,176).intersection(INNER.buffer(-1.5))
    if not TEST.is_empty:
        ax.add_patch(MPoly(T(TEST),closed=True,fill=False,ec=INK,lw=PEN['s'],ls=(0,(6,2)),zorder=9.3))
        b_=TEST.bounds
        from shapely.geometry import Point as _Pq
        for uu in np.arange(b_[0]+4,b_[2]-2,7.0):
            for vv in np.arange(b_[1]+4,b_[3]-2,8.0):
                if TEST.contains(_Pq(uu,vv)): pju(l2p(uu,vv),0.9)
        ctr=TEST.centroid; ax.text(*l2p(ctr.x,ctr.y),'AREA UJI & DEMO\nPJU TENAGA SURYA\n(burn-in outdoor 72 jam)',fontsize=3.3,ha='center',va='center',rotation=90,zorder=9.7,bbox=dict(fc='white',ec='none',pad=0.4))
    for x in units:
        if x.get('arsir'): HYD.append(((x['u0']+x['u1'])/2, x['v0']+4 if x['blok']=='A' else x['v1']-4))
    for hu,hv in HYD:
        c_=l2p(hu,hv); ax.add_patch(Circle(c_,1.3,fc='white',ec=INK,lw=PEN['s'],zorder=9.7))
        ax.text(*c_,'H',fontsize=3.0,ha='center',va='center',weight='bold',zorder=9.8)
    # ---- batas lahan + GSB ----
    bp=[l2p(*p) for p in LOC]
    ax.add_patch(MPoly(bp,closed=True,fill=False,ec=INK,lw=PEN['s'],ls=(0,(16,2.5,2.5,2.5)),zorder=9))
    for p in bp: ax.add_patch(Rectangle((p[0]-1.2,p[1]-1.2),2.4,2.4,fc='white',ec=INK,lw=PEN['s'],zorder=9.5))
    gsb=[l2p(P['GSB'],-2),l2p(P['GSB'],150)]
    ax.plot([gsb[0][0],gsb[1][0]],[gsb[0][1],gsb[1][1]],c=INK,lw=PEN['f'],ls=(0,(8,2,1.5,2,1.5,2)),zorder=8)
    t=l2p(P['GSB']-1.2,18); ax.text(*t,'GSB 12,00 m',rotation=90,fontsize=4.2,ha='left',va='bottom',zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    # ---- label unit ----
    for x in units:
        cu=(x['u0']+x['u1'])/2; cv=(x['v0']+x['v1'])/2; lab=f"{x['blok']}{x['no']}"
        if x.get('arsir'):
            ax.text(*l2p(cu,cv),f"JEDA API {x['L']:.0f} m — GRASS BLOCK  {x['L']:.0f} × {x['W']:.0f} m\njalur damkar ≤46 m + T putar balik",fontsize=3.6,ha='center',va='center',rotation=90,zorder=10,
                    bbox=dict(fc='white',ec=INK,lw=PEN['hh'],pad=0.8))
        else:
            ax.text(*l2p(cu,cv),f"{lab} — {FUNC.get(lab,'GUDANG')}\n{x['L']:.0f} × {x['W']:.0f} m  •  {x['luas']:,.0f} m²".replace(',','.'),fontsize=3.6,ha='center',va='center',rotation=90,zorder=10,
                    bbox=dict(fc='white',ec='none',pad=0.7))
    # tag nomor gudang (lingkaran) di depan pintu
    for x in units:
        if x.get('arsir'): continue
        vv=(x['v1']-5) if x['blok']=='A' else (x['v0']+5); c_=l2p((x['u0']+x['u1'])/2,vv)
        ax.add_patch(Circle(c_,2.0,fc='white',ec=INK,lw=PEN['h'],zorder=10)); ax.text(*c_,f"{x['blok']}{x['no']}",fontsize=3.4,ha='center',va='center',weight='bold',zorder=10.5)
    # label area
    ax.text(*l2p(33.5,30),'HALAMAN / APRON\nMANUVER TRUK',fontsize=4.6,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.6))
    ax.text(*l2p(185,70),'JALAN AKSES PABRIK  —  16,00 m  (rigid K-350 14,40 + saluran U-ditch 2×0,80)',fontsize=4.6,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.6))
    for uu in [70,140,250]:
        a=l2p(uu,66.5); b=l2p(uu-8,66.5); ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=PEN['h'],color=INK),zorder=8)
        a=l2p(uu-8,73.5); b=l2p(uu,73.5); ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=PEN['h'],color=INK),zorder=8)
    ax.text(*l2p(CLX-1.2,100),'JALAN RAYA   CL +52,575',fontsize=4.6,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.4))
    ax.text(*l2p(-4.2,25),'SALURAN / KALI',fontsize=3.8,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(-1.35,JB0-16),'JEMBATAN 8,00 + lengkung R2 (12,00)',fontsize=2.6,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    # ---- strip keliling: pagar tembok + saluran + pedestrian ----
    for g in geoms(PAGAR): ax.add_patch(PathPatch(S.holed(g,lambda a,b:l2p(a,b)),fc=INK,ec=INK,lw=PEN['hh'],zorder=8.6))
    for g in geoms(SAL_K):
        S.water(ax,poly_pts(g),sp=0.18,z=7.5)
        ax.add_patch(PathPatch(S.holed(g,lambda a,b:l2p(a,b)),fill=False,ec=INK,lw=PEN['hh'],zorder=7.6))
    ib=[l2p(*c) for c in INNER.exterior.coords]
    ax.add_patch(MPoly(ib,closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=7.6))
    for g in [gwt_ug,ipal_ug]:
        ax.add_patch(MPoly(T(g),closed=True,fill=False,ec=INK,lw=PEN['h'],ls=(0,(2.5,1.5)),zorder=8))
    ax.text(*l2p(*gwt_ug.centroid.coords[0]),'GWT HYDRANT\n(bawah tanah)',fontsize=3.0,ha='center',va='center',zorder=8.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(*ipal_ug.centroid.coords[0]),'IPAL biotech\n(bawah tanah)',fontsize=3.0,ha='center',va='center',zorder=8.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(255,-1.2),'STRIP 2,50 m : PAGAR TEMBOK + SALURAN + PEDESTRIAN',fontsize=3.2,ha='center',va='center',zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.2))
    # tanda potongan A (strip selatan) -> ARS-03
    for uu,sgn in ((150,1),):
        a=l2p(uu,-4.5); b=l2p(uu,5.0)
        ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['s'],ls=(0,(10,2,2,2)),zorder=9.7)
        for q in (a,b):
            ax.add_patch(Circle(q,2.2,fc='white',ec=INK,lw=PEN['h'],zorder=9.8)); ax.text(*q,'A',fontsize=3.6,ha='center',va='center',weight='bold',zorder=9.9)
        ax.text(b[0]+3.2,b[1],'ARS-03',fontsize=2.8,va='center',zorder=9.9)
    # elevasi titik
    for (uu,vv,txt) in [(20,70,'+53,075'),(185,58,'±0,00 = +53,075'),(CLX,-25,'CL +52,575')]:
        p_=l2p(uu,vv); ax.plot(*p_,marker='v',ms=2.2,c=INK,zorder=9); ax.text(p_[0]+1.5,p_[1]+0.4,txt,fontsize=3.4,zorder=9)
    # ---- dimensi batas (data ukur) ----
    sides=[('349,181 m',0,1,5),('142,370 m',1,2,24),('264,457 m',2,3,-4),('16,338 m',3,4,4),('74,532 m',4,5,5),('187,989 m',5,0,5)]
    cen=np.array(SITE.centroid.coords[0])
    for txt,i,j,off in sides:
        a=np.array(LOC[i]);b=np.array(LOC[j]); m=(a+b)/2; dv=b-a; n=np.array([-dv[1],dv[0]])/np.linalg.norm(dv)
        if np.dot(n,m-cen)<0: n=-n
        pt=m+n*off
        A_=np.array(l2p(*a));B_=np.array(l2p(*b)); ang=math.degrees(math.atan2(B_[1]-A_[1],B_[0]-A_[0]))
        ang = ang-180 if ang>90 else (ang+180 if ang<-90 else ang)
        ax.text(*l2p(*pt),txt,fontsize=4.8,ha='center',va='center',rotation=ang,weight='bold',zorder=10,bbox=dict(fc='white',ec='none',pad=0.3))
    def dimline(p0,p1,txt,fs=3.6):
        a=l2p(*p0);b=l2p(*p1)
        ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=9)
        ang=math.atan2(b[1]-a[1],b[0]-a[0])
        for q in (a,b):  # tick 45°
            ax.plot([q[0]-0.9*math.cos(ang+math.pi/4),q[0]+0.9*math.cos(ang+math.pi/4)],[q[1]-0.9*math.sin(ang+math.pi/4),q[1]+0.9*math.sin(ang+math.pi/4)],c=INK,lw=PEN['f'],zorder=9)
        m=((a[0]+b[0])/2,(a[1]+b[1])/2); d=math.degrees(ang); d = d-180 if d>90 else (d+180 if d<-90 else d)
        ax.text(m[0],m[1],txt,fontsize=fs,ha='center',va='center',rotation=d,zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    # ---- notasi jalur damkar, T putar balik & lengan T ----
    for x in JEDA_LIST:
        uc=(x['u0']+x['u1'])/2; L=min(46.0,x['v1']-x['v0']); sg=-1 if x['blok']=='A' else 1
        vs=x['v1'] if x['blok']=='A' else x['v0']; ve=vs+sg*L; vt=ve+sg*6.0
        dimline((x['u1']-1.0,vs),(x['u1']-1.0,ve),'46,00 maks',fs=2.6)
        dimline((x['u0'],vt+sg*1.2),(x['u1'],vt+sg*1.2),'15,00',fs=2.6)
        dimline((x['u0'],ve+sg*3.0),(uc-3,ve+sg*3.0),'4,5',fs=2.2); dimline((uc+3,ve+sg*3.0),(x['u1'],ve+sg*3.0),'4,5',fs=2.2)
        dimline((uc-3,vs+sg*8),(uc+3,vs+sg*8),'6,00',fs=2.4)
        ax.text(*l2p(uc,ve+sg*1.2),'T PUTAR BALIK',fontsize=2.7,ha='center',va='center',weight='bold',zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.15))
        for ua in ((x['u0']+uc-3)/2,(uc+3+x['u1'])/2):
            ax.text(*l2p(ua,ve+sg*4.6),'LENGAN T',fontsize=1.9,ha='center',va='center',zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.1))
        ax.text(*l2p(uc,vs+sg*12),'JALUR DAMKAR\n6 m',fontsize=2.4,ha='center',va='center',zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.15))
        # manuver 3 titik: maju -> mundur ke lengan -> maju keluar
        p0=l2p(uc+1.2,ve+sg*5); p1=l2p(x['u1']-1.5,ve+sg*1.5); p2=l2p(uc-1.2,ve-sg*6)
        ax.annotate('',xy=p1,xytext=p0,arrowprops=dict(arrowstyle='-|>',mutation_scale=3,lw=PEN['h'],color=INK,connectionstyle='arc3,rad=%.2f'%(0.4*sg)),zorder=9.7)
        ax.annotate('',xy=p2,xytext=p1,arrowprops=dict(arrowstyle='-|>',mutation_scale=3,lw=PEN['h'],color=INK,ls=(0,(2,1)),connectionstyle='arc3,rad=%.2f'%(0.4*sg)),zorder=9.7)
    U4=P['U0']-4
    dimline((U4,0),(U4,P['V_SB0']),'2,5',fs=2.8); dimline((U4,P['V_SB0']),(U4,P['V_SB1']),'60,00')
    dimline((U4,P['V_R0']),(U4,P['V_R1']),'16,00'); dimline((U4,P['V_NB0']),(U4,P['V_NB1']),'66,00')
    for k_ in range(0,6):
        dimline((P['U0']+23*k_,-9),(P['U0']+23*(k_+1),-9),'23,00')
    dimline((0,-9),(P['GSB'],-9),'12,00'); dimline((P['GSB'],-9),(P['U0'],-9),'32,00')
    dimline((k[0],k[3]+1.6),(k[1],k[3]+1.6),'12,00'); dimline((k[1],k[3]+1.6),(P['U0'],k[3]+1.6),'6,00',fs=3)
    dimline((pk[0],pk[2]-1.6),(pk[1],pk[2]-1.6),'16,00')
    dimline((-11.5,G0-7),(-11.5,G0),'',fs=3) if False else None
    dimline((XJ-1.5,JB0),(XJ-1.5,JB1),'8,00',fs=3); dimline((GD+1.6,G0),(GD+1.6,G1),'12,20',fs=3); dimline((0,G0-3),(GD,G0-3),f'{GD:.2f}'.replace('.',','),fs=3)
    # ---- utara + skala ----
    nu=float(np.array([0,1])@ux); nv_=float(np.array([0,1])@vy); nd=np.array([-nu,nv_]); nd/=np.linalg.norm(nd)
    nx,ny=-8,176
    ax.add_patch(Circle((nx,ny),7,fill=False,ec=INK,lw=PEN['h'],zorder=9))
    tip=(nx+nd[0]*9,ny+nd[1]*9); bl=(nx-nd[0]*6+nd[1]*3,ny-nd[1]*6-nd[0]*3); br=(nx-nd[0]*6-nd[1]*3,ny-nd[1]*6+nd[0]*3)
    ax.add_patch(MPoly([tip,(nx,ny),bl],closed=True,fc=INK,ec=INK,lw=PEN['h'],zorder=9.5))
    ax.add_patch(MPoly([tip,(nx,ny),br],closed=True,fc='white',ec=INK,lw=PEN['h'],zorder=9.5))
    ax.text(nx+nd[0]*12,ny+nd[1]*12,'U',ha='center',va='center',fontsize=7,weight='bold',zorder=9.5)
    sx,sy=-75,-31
    for i in range(5):
        ax.add_patch(Rectangle((sx+i*10,sy),10,1.4,fc=INK if i%2==0 else 'white',ec=INK,lw=PEN['h'],zorder=9))
        ax.text(sx+i*10,sy+2.4,str(i*10),fontsize=3.6,ha='center')
    ax.text(sx+50,sy+2.4,'50 m',fontsize=3.6,ha='center')
    # ---- legenda material ----
    lx,ly=-365,-33
    items=[('roof','Atap metal gelombang (gudang)'),('rth','Jeda api 15 m — grass block'),('grass','Rumput / taman'),
           ('conc','Rigid beton K-350 (truk, damkar)'),('asp','Aspal (jalur karyawan, jalan raya)'),('pav','Paving block (parkir mobil)'),
           ('pmo','Paving diagonal (parkir motor)'),('ped','Paving pedestrian / selasar'),('small','Atap beton (kantor/utilitas)')]
    for i,(k_,t_) in enumerate(items):
        col=i//3; row=i%3; xx=lx+col*80; yy=ly+19-row*7; sq=[(xx,yy),(xx+8,yy),(xx+8,yy+4.5),(xx,yy+4.5)]
        if k_=='roof': S.lines(ax,sq,0,0.9,c=S.LIGHT,z=9)
        if k_=='rth': S.grassblock(ax,sq,sp=1.1,z=9)
        if k_=='grass': S.grass(ax,sq,sp=2.0,z=9)
        if k_=='conc': S.concrete(ax,sq,sp=1.1,z=9)
        if k_=='pav': S.paving(ax,sq,z=9)
        if k_=='water': S.water(ax,sq,sp=1.4,z=9)
        if k_=='asp': S.stipple(ax,sq,sp=0.42,s=0.1,z=9)
        if k_=='pmo': S.lines(ax,sq,45,0.7,c=S.LIGHT,z=9); S.lines(ax,sq,-45,0.7,c=S.LIGHT,z=9)
        if k_=='ped': S.paving(ax,sq,w=1.6,h=0.8,z=9)
        if k_=='small': S.lines(ax,sq,45,0.8,c=S.LIGHT,z=9)
        ax.add_patch(MPoly(sq,closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=9.5))
        ax.text(xx+10,yy+2.2,t_,fontsize=4,va='center')
    xx=lx+240
    ax.plot([xx,xx+8],[ly+21,ly+21],c=INK,lw=PEN['xx'],ls=(0,(16,2.5,2.5,2.5))); ax.text(xx+10,ly+21,'Batas lahan (data ukur)',fontsize=4,va='center')
    ax.plot([xx,xx+8],[ly+14,ly+14],c=INK,lw=PEN['f'],ls=(0,(8,2,1.5,2,1.5,2))); ax.text(xx+10,ly+14,'Garis sempadan bangunan',fontsize=4,va='center')
    ax.plot([xx+1,xx+7],[ly+7,ly+7],c=INK,lw=PEN['xx']*2.2,solid_capstyle='butt'); ax.text(xx+10,ly+7,'Pintu loading + kanopi',fontsize=4,va='center')
    ax.plot([xx+60,xx+68],[ly+21,ly+21],c=INK,lw=PEN['xx']*1.6,solid_capstyle='butt'); ax.text(xx+70,ly+21,'Firewall bata + parapet 1 m',fontsize=4,va='center')
    ax.add_patch(Circle((xx+64,ly+14),1.3,fc='white',ec=INK,lw=PEN['s'])); ax.text(xx+64,ly+14,'H',fontsize=3,ha='center',va='center',weight='bold'); ax.text(xx+70,ly+14,'Hidran halaman',fontsize=4,va='center')
    ax.annotate('',xy=(xx+68,ly+7),xytext=(xx+60,ly+7),arrowprops=dict(arrowstyle='-|>',lw=PEN['s'],color=INK)); ax.text(xx+70,ly+7,'Sirkulasi truk (2 arah)',fontsize=4,va='center')
    pju((xx+4,ly+0.0)); ax.text(xx+10,ly+0.5,'PJU tenaga surya INScom',fontsize=4,va='center')
    ax.annotate('',xy=(xx+68,ly+0.5),xytext=(xx+60,ly+0.5),arrowprops=dict(arrowstyle='-|>',lw=PEN['h'],color=INK,ls=(0,(3,1.5)))); ax.text(xx+70,ly+0.5,'Sirkulasi karyawan (2 arah)',fontsize=4,va='center')
    # ---- data tapak + catatan ----
    tx,ty=-152,190
    rows=[('Luas lahan',f"{A_SITE:,.0f} m²"),('Gudang ('+str(len(gud))+' unit)',f"{A_GUD:,.0f} m²"),
          ('Total lantai dasar',f"{A_BLD:,.0f} m²"),('KDB  (maks 60%)',f"{KDB*100:.1f} %"),('KDH  (min 20%)',f"{KDH*100:.1f} %"),
          ('KLB  (maks 7)',f"{KLB:.2f}"),('Peil ±0,00 gudang','+53,075 (CL+0,50)')]
    ax.text(tx,ty+3,'DATA TAPAK',fontsize=5,weight='bold')
    ax.plot([tx,tx+58],[ty+1.5,ty+1.5],c=INK,lw=PEN['s'])
    for i,(a_,b_) in enumerate(rows):
        yy=ty-i*4.6
        ax.text(tx,yy,a_,fontsize=4.4,va='top'); ax.text(tx+58,yy,b_.replace(',','#').replace('.',',').replace('#','.'),fontsize=4.4,va='top',ha='right',weight='bold')
        ax.plot([tx,tx+58],[yy-3.9,yy-3.9],c=S.LIGHT,lw=PEN['hh'])
    notes=('CATATAN:\n1. Batas & luas dari Gambar Ukur Lahan Sawah/Tebu Mojowiryo (UTM WGS84 49S).\n'
           '2. GSB 12,00 m dari batas persil = asumsi; final ikut KKPR/KRK & rekomendasi sempadan saluran.\n'
           f'3. Jeda api 15 m grass block (A7, B7): jalur damkar 6 m ≤46 m + T putar balik 15×6 (lengan 2×4,5 m) = RTH + akses damkar; KDB {KDB*100:.1f}% (batas 60%).\n'                    '   Strip keliling 2,50 m = pagar tembok + saluran U-ditch + pedestrian (detail ARS-03).\n'
           '4. Gudang: firewall bata antar unit + parapet 1 m, sprinkler + hidran + GWT (Permen PU 26/2008).\n'
           '5. Gerbang tunggal: jembatan 8 m + lengkung R2, ceruk kotak 10 m, pintu geser 11 m + swing 1,2 m (motor);\n'
           '   jalan pabrik 16 m + saluran kiri-kanan, ujung buntu (bundaran dihapus — DEVIASI, lihat ARS-02).\n'
           '6. Peil & urugan: acuan CL jalan +52,575; elevasi final ikut rekomendasi peil banjir.')
    ax.text(-88,193,notes,fontsize=3.7,va='top',linespacing=1.45)
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-01_preview.png',dpi=110); plt.close(fig)

def sheet_reg(pdf):
    fig=plt.figure(figsize=A3)
    ax=kop(fig,'DATA TAPAK, INTENSITAS\n& REGULASI PBG–SLF','ARS-02','—','02 / 07')
    def h(x,y,t): ax.text(x,y,t,fontsize=7.2,weight='bold',va='top')
    def p_(x,y,t,fs=5.2): ax.text(x,y,t,fontsize=fs,va='top',linespacing=1.5)
    # kolom 1: tabel luas
    h(18,281,'1. TABEL LUAS & INTENSITAS')
    rows=[('No','Uraian','Jumlah','Luas (m²)')]
    nA=[x for x in units if x['blok']=='A' and not x.get('arsir')]; nB=[x for x in units if x['blok']=='B' and not x.get('arsir')]
    Ls=sorted(set(int(x['W']) for x in nB))
    rows+= [('1','Gudang Blok A  23×60',f"{len(nA)} unit",sum(x['luas'] for x in nA)),
            ('2',f"Gudang Blok B  23×({Ls[0]}–{Ls[-1]}) bertangga",f"{len(nB)} unit",sum(x['luas'] for x in nB)),
            ('3','Kantor 12×15  +  Mess 2 lt 8×24','2 unit',180.0+192.0),('4','Musholla 8×8 + toilet 6×4 + toilet umum 6×10','3 unit',64.0+24.0+60.0),('5','Pos satpam 4×6','1 unit',24.0),
            ('6','Gardu PLN 3×4','1 unit',12.0),('7','Rumah pompa 5×4 + TPS 4×3','2 unit',util_gwt.area+util_ipal.area),
            ('8','GWT & IPAL (bawah tanah)','—',0.0),('9','Jeda api grass block (RTH)',f"{sum(1 for x in units if x.get('arsir'))} jalur",sum(x['luas'] for x in units if x.get('arsir')))]
    y=273
    cols=[18,26,86,112,140]
    for i,r in enumerate(rows):
        fw='bold' if i==0 else 'normal'
        for j,v in enumerate(r):
            s=v if isinstance(v,str) else f"{v:,.0f}".replace(',','.')
            ax.text(cols[j]+(25 if j==3 else 0),y,s,fontsize=5,va='top',weight=fw,ha='right' if j==3 else 'left')
        ax.plot([18,140],[y-3.6,y-3.6],c=INK if i==0 else '#bbb',lw=0.5 if i==0 else 0.3)
        y-=4.6
    tot=[('Total lantai dasar (KDB)',A_BLD),('Ruang terbuka hijau (KDH)',A_GRN),('Perkerasan',A_PAV),('Luas lahan',A_SITE)]
    for a_,b_ in tot:
        ax.text(26,y,a_,fontsize=5,va='top',weight='bold'); ax.text(137,y,f"{b_:,.0f}".replace(',','.'),fontsize=5,va='top',ha='right',weight='bold'); y-=4.6
    y-=2
    chk=[('KDB',f"{KDB*100:.1f}%",'≤ 60%',KDB<=0.60),('KLB',f"{KLB:.2f}",'≤ 7',KLB<=7),('KDH',f"{KDH*100:.1f}%",'≥ 20%',KDH>=0.20)]
    ax.text(18,y,'Cek terhadap RTRW (zonasi industri):',fontsize=5.2,va='top',weight='bold'); y-=5
    for a_,b_,c_,ok in chk:
        ax.text(22,y,f"{a_}  rencana {b_}   batas {c_}",fontsize=5.2,va='top')
        ax.text(110,y,'MEMENUHI' if ok else 'BELUM',fontsize=5.2,va='top',weight='bold',color='#2d6a2d' if ok else '#b03030'); y-=4.8
    y-=3
    h(18,y,'2. ASUMSI DESAIN (dikunci)'); y-=7
    p_(18,y,'• Blok A 23×60; Blok B lebar 23 m, panjang bertangga; jalan 16 m (14,4 + saluran 2×0,8).\n'
            '• Strip keliling 2,5 m (pagar+saluran+pedestrian); GSB 12 m dari batas persil.\n'
            '• Musholla + toilet menempel pagar depan; toilet umum 6×10; pos 4×6 di gerbang truk; parkir motor ±170.\n'
            '• Jembatan 16 m + lengkung R5; pagar menjorok 8 m (antre kontainer); izin saluran.\n'
            '• Gudang 1 lt baja WF bentang 23 m; firewall bata + parapet 1 m; sprinkler + hidran.\n'
            '• Peil ±0,00 = +53,075 (CL jalan +52,575 + 0,50); urugan rata-rata ±1 m.',fs=5.6)
    # 8. KEY PLAN (mini, 1:2500)
    h(18,y-36,'3. KEY PLAN ZONASI')
    kax=fig.add_axes([18/420,58/297,124/420,(y-46-58)/297]); kax.set_aspect('equal'); kax.axis('off')
    sc=lambda g:[(-a_,b_) for a_,b_ in g.exterior.coords]
    kax.add_patch(MPoly(sc(SITE),fc='#dcebd5',ec=INK,lw=0.8))
    for g in getattr(paved,'geoms',[paved]):
        if g.area>1: kax.add_patch(MPoly(sc(g),fc='#f2f0ea',ec='none'))
    for x in units:
        g=R(x['u0'],x['u1'],x['v0'],x['v1'])
        kax.add_patch(MPoly(sc(g),fc='#cfe3c4' if x.get('arsir') else ('#d9d9d9' if x['blok']=='A' else '#bdbdbd'),ec=INK,lw=0.3))
    for g in [kantor,pos,gardu,util_gwt,util_ipal,musholla,toilet,tumum,mess,genset,tpsb3]: kax.add_patch(MPoly(sc(g),fc='#555',ec=INK,lw=0.3))
    kax.text(-180,32,f'BLOK A  ({len(nA)} unit 23×60)',fontsize=5,ha='center',va='center',weight='bold')
    kax.text(-150,110,f'BLOK B  ({len(nB)} unit, panjang bertangga)',fontsize=5,ha='center',va='center',weight='bold')
    kax.text(-25,40,'HALAMAN',fontsize=4.2,ha='center',va='center',rotation=90)
    kax.set_xlim(-355,15); kax.set_ylim(-8,195)
    # kolom 2: regulasi
    x2=150
    h(x2,281,'4. REGULASI ACUAN (KAB. MOJOKERTO)')
    p_(x2,273,
       '• Perda Kab. Mojokerto No. 9/2012 – RTRW 2012–2032:\n'
       '   – Kec. Kemlagi masuk arahan kawasan industri (Pasal 46 ayat 3 huruf b,\n'
       '     bersama Kec. Jetis & Dawarblandong).\n'
       '   – Zonasi industri: KDB maks 60%, KLB maks 7, KDH min 20% (Pasal 68 ayat 7).\n'
       '   – Sempadan sungai di permukiman 10–15 m; anak sungai luar permukiman 50 m (Pasal 34).\n'
       '   – RTRW sedang direvisi → kesesuaian lokasi WAJIB lewat KKPR/PKKPR (OSS).\n'
       '• Permen PUPR 8/PRT/M/2015 – sempadan saluran irigasi tak bertanggul min. = kedalaman\n'
       '   saluran (min. 1 m); bertanggul min. = tinggi tanggul, dari kaki tanggul luar.\n'
       '• PP 16/2021 jo. PP 28/2025 – PBG & SLF; pelaku usaha mengajukan lewat OSS → SIMBG.\n'
       '• Perda Kab. Mojokerto No. 2/2022 – Retribusi PBG (cek pembaruan Perda PDRD).\n'
       '• Instansi: DPUPR Kab. Mojokerto (Bidang PBG, SDA), DPMPTSP, DLH, Dinas Perhubungan.\n'
       '• Proteksi kebakaran: Permen PU 26/2008 (akses pemadam, hydrant, APAR, jarak bangunan).',fs=5.8)
    h(x2,229,'5. ALUR PBG')
    flow=['NIB + KKPR\n(OSS)','Persetujuan\nLingkungan','Konsultasi\nTPA/TPT\n(SIMBG)','Retribusi\n(SKRD)','PBG\nterbit']
    for i,t in enumerate(flow):
        bx=x2+i*51
        ax.add_patch(Rectangle((bx,204),44,17,fill=False,ec=INK,lw=0.7))
        ax.text(bx+22,212.5,t,fontsize=5.6,ha='center',va='center',linespacing=1.3)
        if i<4: ax.annotate('',xy=(bx+50.5,212.5),xytext=(bx+44.5,212.5),arrowprops=dict(arrowstyle='-|>',lw=0.6))
    h(x2,197,'6. ALUR SLF (setelah konstruksi)')
    flow2=['Konstruksi +\ninspeksi penilik','Surat pernyataan\nkelaikan (pengawas)','Unggah ke\nSIMBG','SLF + SBKBG\nterbit']
    for i,t in enumerate(flow2):
        bx=x2+i*64
        ax.add_patch(Rectangle((bx,172),56,17,fill=False,ec=INK,lw=0.7))
        ax.text(bx+28,180.5,t,fontsize=5.6,ha='center',va='center',linespacing=1.3)
        if i<3: ax.annotate('',xy=(bx+63.5,180.5),xytext=(bx+56.5,180.5),arrowprops=dict(arrowstyle='-|>',lw=0.6))
    h(x2,165,'7. CHECKLIST DOKUMEN PBG')
    p_(x2,157,
       'ADMINISTRASI\n'
       '☐ Sertifikat tanah (SHM/HGB) + PBB   ☐ KTP/akta badan usaha + NIB\n'
       '☐ KKPR/PKKPR   ☐ Persetujuan lingkungan (SPPL/UKL-UPL/AMDAL sesuai skala)\n'
       '☐ Rekomendasi peil banjir & garis sempadan saluran   ☐ Izin jembatan/akses saluran\n'
       '☐ Andalalin (bila disyaratkan Dishub)   ☐ Surat pernyataan kepemilikan\n'
       'TEKNIS (ditandatangani tenaga ahli ber-SKK)\n'
       '☐ ARS: situasi, denah, tampak, potongan, rencana atap, detail, spesifikasi\n'
       '☐ STR: penyelidikan tanah (sondir), perhitungan, denah pondasi/kolom/balok, detail\n'
       '☐ MEP: listrik, air bersih, air kotor/IPAL, drainase & resapan, proteksi kebakaran\n'
       '☐ RAB & data perencana   ☐ Gambar 3D (opsional, membantu sidang TPA)',fs=5.8)
    h(x2,121,'8. CHECKLIST SLF')
    p_(x2,113,'☐ PBG   ☐ As-built drawing   ☐ Laporan pengawasan & uji (beton, baja, tanah)\n'
             '☐ Uji fungsi hydrant/APAR & instalasi listrik (SLO)   ☐ Surat pernyataan kelaikan fungsi',fs=5.8)
    h(x2,90,'9. PROTEKSI KEBAKARAN & JEDA API')
    p_(x2,82,
       '• Permen PU 26/PRT/M/2008 Tabel 2.2.3: jarak antar bangunan tinggi >8–14 m = >3 s.d. 6 m\n'
       '   → gudang nok ±12 m: jeda 15 m sudah di atas syarat bila deret dipisah jadi bangunan terpisah.\n'
       '• Butir 2.3.4: akses damkar gudang lebar ≥ 6 m, ≥ 2 m dari bangunan, min. 2 sisi; perkerasan\n'
       '   metal / paving blok / lapisan diperkuat (grass block perlu disetujui Damkar & TPA).\n'
       '• DIPILIH: firewall bata full tiap pemisah unit + parapet 1 m di atas atap, sprinkler otomatis\n'
       '   semua gudang, hidran halaman ±35 m + GWT; TKA final ikut TPA / rekomendasi Damkar.\n'
       '• Butir 2.3.4.2: akses >46 m wajib fasilitas belokan (R luar ≥10,5 m). (!) Bundaran ujung jalan\n'
       '   pabrik DIHAPUS atas permintaan pemilik → DEVIASI, perlu persetujuan Damkar/TPA; T di jeda api tetap.',fs=4.9)
    ax.text(18,56,'Catatan: ringkasan regulasi untuk perencanaan; angka final mengikuti KKPR, KRK & hasil konsultasi TPA/TPT DPUPR Kab. Mojokerto.',
            fontsize=4.6,style='italic',color='#444',va='top')
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-02_preview.png',dpi=110); plt.close(fig)

def sheet_detail(pdf):
    import style as S
    PEN=S.PEN
    fig=plt.figure(figsize=A3)
    kop(fig,'DETAIL STRIP KELILING, PAGAR\n& POTONGAN JALAN PABRIK','ARS-03','1:25 / 1:50 / 1:150','03 / 07')
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,420); ax.set_ylim(0,297); ax.axis('off')
    rng=np.random.default_rng(5)
    def F(ox,oy,sc):  # meter -> mm kertas
        return lambda x,z:(ox+x*1000/sc, oy+z*1000/sc)
    def P_(f,pts): return [f(*p) for p in pts]
    def rect(x0,z0,x1,z1): return [(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
    def outline(f,pts,lw=PEN['b'],ls='solid',fc='none',z=6):
        ax.add_patch(MPoly(P_(f,pts),closed=True,fc=fc,ec=INK,lw=lw,ls=ls,zorder=z))
    def stone(f,pts,z=3):   # pasangan batu kali
        clip=S._clip(ax,P_(f,pts),z=z); x0,y0,x1,y1=S._bbox(P_(f,pts)); segs=[]
        for x in np.arange(x0,x1,3.2):
            for y in np.arange(y0,y1,2.6):
                cx,cy=x+rng.uniform(0,2),y+rng.uniform(0,1.6); r=rng.uniform(1.0,1.5); n=rng.integers(5,7)
                a=np.sort(rng.uniform(0,2*np.pi,n)); p=[(cx+r*np.cos(t),cy+0.75*r*np.sin(t)) for t in a]
                segs+= [[p[i],p[(i+1)%n]] for i in range(n)]
        from matplotlib.collections import LineCollection
        lc=LineCollection(segs,lw=PEN['hh'],colors=INK,zorder=z); lc.set_clip_path(clip); ax.add_collection(lc)
    def earth(f,pts,z=2):   # tanah asli: garis miring bertingkat
        S.lines(ax,P_(f,pts),angle=45,sp=2.2,lw=PEN['hh'],c=S.HAT,z=z)
        S.stipple(ax,P_(f,pts),sp=1.1,s=0.25,seed=8,z=z)
    def fill_sand(f,pts,z=2): S.stipple(ax,P_(f,pts),sp=0.55,s=0.18,seed=9,z=z)
    def conc(f,pts,z=3): S.concrete(ax,P_(f,pts),sp=1.6,seed=3,z=z)
    def brick(f,pts,z=3): S.lines(ax,P_(f,pts),angle=45,sp=1.0,lw=PEN['hh'],c=INK,z=z)
    def elev(f,x,zv,txt,left=False):
        p=f(x,zv); ax.plot([p[0]-6 if left else p[0],p[0] if left else p[0]+6],[p[1],p[1]],c=INK,lw=PEN['hh'],zorder=8)
        ax.add_patch(MPoly([(p[0],p[1]),(p[0]-1.2,p[1]+1.8),(p[0]+1.2,p[1]+1.8)],closed=True,fc=INK,ec=INK,lw=0.2,zorder=8))
        ax.text(p[0]+(-7 if left else 7),p[1]+0.4,txt,fontsize=4.6,ha='right' if left else 'left',va='bottom',zorder=8)
    def dim_h(f,x0,x1,zv,txt,fs=4.4):
        a=f(x0,zv);b=f(x1,zv); ax.plot([a[0],b[0]],[a[1],a[1]],c=INK,lw=PEN['hh'],zorder=8)
        for q in (a,b): ax.plot([q[0]-0.9,q[0]+0.9],[q[1]-0.9,q[1]+0.9],c=INK,lw=PEN['f'],zorder=8); ax.plot([q[0],q[0]],[q[1]-1.6,q[1]+1.6],c=INK,lw=PEN['hh'],zorder=8)
        ax.text((a[0]+b[0])/2,a[1]+0.8,txt,fontsize=fs,ha='center',va='bottom',zorder=8)
    def dim_v(f,xv,z0,z1,txt,fs=4.4):
        a=f(xv,z0);b=f(xv,z1); ax.plot([a[0],a[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=8)
        for q in (a,b): ax.plot([q[0]-0.9,q[0]+0.9],[q[1]-0.9,q[1]+0.9],c=INK,lw=PEN['f'],zorder=8); ax.plot([q[0]-1.6,q[0]+1.6],[q[1],q[1]],c=INK,lw=PEN['hh'],zorder=8)
        ax.text(a[0]-1.0,(a[1]+b[1])/2,txt,fontsize=fs,ha='right',va='center',rotation=90,zorder=8)
    KET=[]
    def leader(f,x,zv,tx,ty,txt):
        n=len(KET)+1; KET.append(txt.replace('\n',' '))
        p=f(x,zv); q=f(tx,ty)
        ax.plot([p[0],q[0]],[p[1],q[1]],c=INK,lw=PEN['hh'],zorder=9)
        ax.add_patch(Circle(p,0.45,fc=INK,ec='none',zorder=9))
        ax.add_patch(Circle(q,2.2,fc='white',ec=INK,lw=PEN['h'],zorder=9.5)); ax.text(*q,str(n),fontsize=4.2,ha='center',va='center',weight='bold',zorder=9.6)
    def title(x,y,code,txt,sc):
        ax.add_patch(Circle((x+4,y),4,fill=False,ec=INK,lw=PEN['s'])); ax.text(x+4,y,code,fontsize=7,ha='center',va='center',weight='bold')
        ax.text(x+11,y+1.2,txt,fontsize=7,weight='bold',va='center'); ax.plot([x+11,x+11+len(txt)*2.0],[y-1.3,y-1.3],c=INK,lw=PEN['s'])
        ax.text(x+11,y-4,f'SKALA {sc}',fontsize=4.8,va='center')

    # =============== POTONGAN A-A 1:25 ===============
    f=F(44,162,25)   # origin = batas persil, z=0 = lantai gudang ±0,00 (+53,075)
    zP=-0.15; zA=-1.05   # muka pedestrian ; tanah asli (sawah tetangga)
    # tanah asli tetangga & di bawah urugan
    earth(f,[(-0.8,zA),(0,zA),(0,-2.05),(-0.8,-2.05)])
    earth(f,[(0.80,-1.05),(3.1,-1.05),(3.1,-2.05),(0.80,-2.05)])
    ax.plot(*zip(*P_(f,[(-0.8,zA),(0,zA)])),c=INK,lw=PEN['s'],zorder=5)
    ax.plot(*zip(*P_(f,[(0.80,zA),(3.1,zA)])),c=INK,lw=PEN['hh'],ls=(0,(4,2)),zorder=5)
    # urugan tanah dipadatkan
    fill_sand(f,[(0.35,zA),(3.1,zA),(3.1,-0.36),(0.35,-0.36)])
    # talud batu kali (sisi luar tegak di batas)
    tal=[(0,-1.85),(0.80,-1.85),(0.35,-0.35),(0,-0.35)]
    stone(f,tal); outline(f,tal,lw=PEN['m'])
    outline(f,rect(-0.02,-1.95,0.85,-1.85),lw=PEN['h']); fill_sand(f,rect(-0.02,-1.95,0.85,-1.85))   # pasir urug 10 cm
    # pipa suling-suling
    for zz in (-0.95,):
        a=f(-0.05,zz-0.03);b=f(0.55,zz+0.03); ax.add_patch(Rectangle((a[0],a[1]),b[0]-a[0],1.5,fc='white',ec=INK,lw=PEN['hh'],zorder=7))
    # sloof 15/20
    sl=rect(0,-0.35,0.15,-0.15); conc(f,sl); outline(f,sl,lw=PEN['m'])
    # dinding bata 1/2 bata + plester (tebal 15)
    H_W=2.40; zt=zP+H_W
    wl=rect(0.015,-0.15,0.135,zt-0.15); brick(f,wl)
    outline(f,rect(0,-0.15,0.15,zt-0.15),lw=PEN['b'])
    rb=rect(0,zt-0.15,0.15,zt); conc(f,rb); outline(f,rb,lw=PEN['m'])
    outline(f,rect(-0.03,zt,0.18,zt+0.05),lw=PEN['h'])   # lis/coping
    # planter rumput
    pl_=[(0.15,-0.35),(0.35,-0.35),(0.35,zP-0.02),(0.15,zP-0.02)]; S.grass(ax,P_(f,pl_),sp=2.2,z=3)
    # U-ditch precast 40x40 (luar 55x55) + lantai kerja
    ud=[(0.35,-0.75),(0.90,-0.75),(0.90,zP),(0.825,zP),(0.825,-0.675),(0.425,-0.675),(0.425,zP),(0.35,zP)]
    conc(f,ud); outline(f,ud,lw=PEN['m'])
    outline(f,rect(0.33,-0.80,0.92,-0.75),lw=PEN['h'])
    gr=rect(0.40,zP-0.03,0.85,zP); outline(f,gr,lw=PEN['h'],fc='white')
    for xx in np.arange(0.43,0.84,0.05):
        a=f(xx,zP-0.03);b=f(xx,zP); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=7)
    wa=f(0.425,-0.60);wb=f(0.825,-0.60); ax.plot([wa[0],wb[0]],[wa[1],wa[1]],c=INK,lw=PEN['hh'],zorder=7)
    S.water(ax,P_(f,rect(0.43,-0.675,0.82,-0.60)),sp=0.9,z=6)
    # pedestrian: paving 6 cm + pasir 5 cm
    pv=[(0.90,zP-0.06),(2.35,zP-0.06+0.029*0),(2.35,zP),(0.90,zP)]
    outline(f,rect(0.90,zP-0.06,2.35,zP),lw=PEN['s'])
    for xx in np.arange(0.90,2.35,0.10):
        a=f(xx,zP-0.06);b=f(xx,zP); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=7)
    sd=rect(0.90,zP-0.11,2.35,zP-0.06); fill_sand(f,sd,z=4); outline(f,sd,lw=PEN['hh'])
    # kanstin 15/30
    kn=rect(2.35,-0.40,2.50,0.00); conc(f,kn); outline(f,kn,lw=PEN['m'])
    # apron beton rigid di dalam (t=25)
    ap=rect(2.50,-0.45,3.1,-0.20); conc(f,ap); outline(f,[(3.1,-0.45),(2.50,-0.45),(2.50,-0.20),(3.1,-0.20)],lw=PEN['s'])
    outline(f,rect(2.50,-0.55,3.1,-0.45),lw=PEN['hh']); fill_sand(f,rect(2.50,-0.55,3.1,-0.45))
    # garis batas persil
    a=f(0,-2.15);b=f(0,2.75); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['f'],ls=(0,(10,2,2,2)),zorder=9)
    ax.text(*f(0,2.82),'BATAS PERSIL',fontsize=4.4,ha='center',va='bottom')
    ax.text(*f(-0.62,-0.93),'LAHAN TETANGGA',fontsize=4.4,ha='center',va='center',color='#444')
    ax.text(*f(1.7,-1.55),'TANAH ASLI',fontsize=4.2,ha='center',va='center',color='#444',bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*f(2.0,-0.72),'URUGAN TANAH DIPADATKAN (lapis 20 cm, 95% SPD)',fontsize=4.0,ha='center',va='center',bbox=dict(fc='white',ec='none',pad=0.3))
    # dimensi
    dim_h(f,0,0.15,2.55,'15',fs=3.8); dim_h(f,0.15,0.35,2.55,'20',fs=3.8); dim_h(f,0.35,0.90,2.55,'55',fs=3.8)
    dim_h(f,0.90,2.35,2.55,'145'); dim_h(f,2.35,2.50,2.55,'15',fs=3.8)
    dim_h(f,0,2.50,2.95,'250  (STRIP KELILING)')
    dim_v(f,-0.55,zP,zt,'240'); dim_v(f,-0.55,-1.85,-0.35,'150')
    elev(f,2.5,0.0,'±0,00 = +53,075 (lantai gudang)'); elev(f,1.6,zP,'−0,15 muka pedestrian')
    elev(f,-0.25,zA,'−1,05 tanah asli',left=True); elev(f,0.15,zt+0.05,'+2,30 puncak pagar')
    # label pemanggil
    leader(f,0.08,1.4,0.75,1.55,'Pagar tembok ½ bata merah, plester 1:4\n+ acian, cat eksterior; tebal jadi 15 cm')
    leader(f,0.07,zt-0.07,0.75,2.15,'Ring balk 15/15 — 4Ø10, sk Ø8-150')
    leader(f,0.07,-0.25,0.75,0.95,'Sloof 15/20 — 4Ø10, sk Ø8-150')
    leader(f,0.25,-1.2,-0.45,-0.25,'Talud pasangan batu kali 1Pc:4Ps\n(penahan urugan), atas 35 / bawah 80')
    leader(f,0.2,-0.95,-0.45,-0.70,'Suling-suling PVC Ø2" @ 2,00 m')
    leader(f,0.62,-0.72,1.25,0.55,'U-ditch precast 40×40 + tutup grill\nbaja (di perlintasan: cover beton)')
    leader(f,1.7,zP-0.03,1.85,0.75,'Paving block t=6 cm (K-300) + pasir 5 cm\nkemiringan 2% ke saluran')
    leader(f,2.42,-0.2,2.35,1.15,'Kanstin beton 15/30 K-225')
    leader(f,2.8,-0.32,2.85,0.75,'Perkerasan rigid t=25 cm K-350\n+ lantai kerja / pasir 10 cm')
    title(20,68,'A','POTONGAN A–A  STRIP KELILING','1 : 25')
    for i,t in enumerate(KET):
        col=i//3; row=i%3; x0=20+col*62; y0=59.5-row*3.6
        ax.add_patch(Circle((x0+1.6,y0),1.5,fc='white',ec=INK,lw=PEN['hh'])); ax.text(x0+1.6,y0,str(i+1),fontsize=3.4,ha='center',va='center',weight='bold')
        ax.text(x0+4.5,y0,t,fontsize=3.1,va='center')

    # =============== TAMPAK PAGAR 1:50 ===============
    g=F(215,214,50); L_=9.0
    ax.plot(*zip(*P_(g,[(-0.4,zP),(L_+0.4,zP)])),c=INK,lw=PEN['b'],zorder=6)
    S.grass(ax,P_(g,rect(-0.4,zP-0.35,L_+0.4,zP)),sp=1.8,z=2)
    tp=rect(0,-1.85,L_,-0.35)
    ax.add_patch(MPoly(P_(g,tp),closed=True,fill=False,ec=INK,lw=PEN['h'],ls=(0,(3,2)),zorder=5))
    ax.add_patch(MPoly(P_(g,rect(0,-0.35,L_,-0.15)),closed=True,fill=False,ec=INK,lw=PEN['h'],ls=(0,(3,2)),zorder=5))
    outline(g,rect(0,zP,L_,zt-0.15),lw=PEN['m'])
    S.stipple(ax,P_(g,rect(0,zP,L_,zt-0.15)),sp=1.4,s=0.15,seed=21,z=3,c=S.LIGHT)   # plester aci
    outline(g,rect(0,zt-0.15,L_,zt),lw=PEN['m']); outline(g,rect(-0.03,zt,L_+0.03,zt+0.05),lw=PEN['h'])
    for i in range(4):
        xc=i*3.0; outline(g,rect(xc-0.075 if i else 0,zP,xc+0.075 if i<3 else L_,zt),lw=PEN['m'],fc='white',z=7)
        pass
    for i in range(3): dim_h(g,i*3.0,(i+1)*3.0,zt+0.5,'300')
    dim_v(g,-0.6,zP,zt,'240'); dim_v(g,-0.6,-1.85,-0.35,'150')
    ax.text(*g(L_/2,-1.1),'TALUD BATU KALI (di bawah tanah)',fontsize=4.2,ha='center',va='center',color='#444')
    ax.text(*g(L_+0.5,1.1),'kolom praktis\n15/15 @ 3,00 m\n4Ø10, sk Ø8-150',fontsize=4.2,va='center')
    title(210,170,'B','TAMPAK PAGAR TEMBOK (dari dalam)','1 : 50')

    # =============== DENAH DETAIL STRIP 1:50 ===============
    h=F(210,98,50)
    # y = jarak dari batas ke dalam (0..2.5), x = sepanjang pagar
    def hr(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    for i in range(4):
        xc=i*3.0; c_=hr(max(0,xc-0.075),0,min(L_,xc+0.075),0.15 if 0<i<3 else 0.15)
    wall=hr(0,0,L_,0.15); ax.add_patch(MPoly(P_(h,wall),closed=True,fc='#bdbdbd',ec=INK,lw=PEN['b'],zorder=6))
    for i in range(1,3):
        xc=i*3.0; ax.add_patch(MPoly(P_(h,hr(xc-0.075,-0.0,xc+0.075,0.15)),closed=True,fc=INK,ec=INK,lw=PEN['h'],zorder=6.5))
    S.grass(ax,P_(h,hr(0,0.15,L_,0.35)),sp=1.2,z=3)
    ud_o=hr(0,0.35,L_,0.90); conc(h,ud_o); outline(h,ud_o,lw=PEN['s'])
    ud_i=hr(0,0.425,L_,0.825); ax.add_patch(MPoly(P_(h,ud_i),closed=True,fc='white',ec=INK,lw=PEN['h'],zorder=4))
    S.lines(ax,P_(h,ud_i),angle=90,sp=0.9,lw=PEN['hh'],c=INK,z=4.1)
    S.paving(ax,P_(h,hr(0,0.90,L_,2.35)),w=4.0,h=2.0,z=3)
    outline(h,hr(0,0.90,L_,2.35),lw=PEN['h'])
    kn2=hr(0,2.35,L_,2.50); conc(h,kn2); outline(h,kn2,lw=PEN['s'])
    S.concrete(ax,P_(h,hr(0,2.50,L_,3.1)),sp=1.6,z=3)
    ax.plot(*zip(*P_(h,[(-0.3,0),(L_+0.3,0)])),c=INK,lw=PEN['f'],ls=(0,(10,2,2,2)),zorder=9)
    for y0,y1,t in [(0,0.15,'15'),(0.15,0.35,'20'),(0.35,0.90,'55'),(0.90,2.35,'145'),(2.35,2.50,'15')]:
        pass
    dim_v(h,-0.5,0,2.5,'250')
    # potongan mark
    a=h(4.5,-0.4);b=h(4.5,3.0); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['s'],ls=(0,(10,2,2,2)),zorder=9)
    for q in (a,b): ax.add_patch(Circle(q,2.2,fc='white',ec=INK,lw=PEN['h'],zorder=9.5)); ax.text(*q,'A',fontsize=4,ha='center',va='center',weight='bold',zorder=9.6)
    for yy,t in [(0.07,'pagar tembok + kolom praktis'),(0.25,'planter rumput'),(0.62,'U-ditch 40×40 + grill'),(1.6,'pedestrian paving block'),(2.42,'kanstin 15/30'),(2.8,'apron beton rigid')]:
        p=h(L_,yy); ax.plot([p[0],p[0]+5],[p[1],p[1]],c=INK,lw=PEN['hh']); ax.text(p[0]+6,p[1],t,fontsize=4.2,va='center')
    ax.text(*h(0.2,-0.55),'LAHAN TETANGGA',fontsize=4.2,va='center',color='#444')
    title(210,82,'C','DENAH DETAIL STRIP KELILING','1 : 50')

    # catatan
    # =============== D. POTONGAN JALAN AKSES PABRIK 1:150 ===============
    K=1000/150.0; X0=222; Y0=59.5
    q=lambda v,z:(X0+v*K, Y0+z*K)
    def poly(pts,**kw): ax.add_patch(MPoly([q(*p) for p in pts],closed=True,**kw))
    Wr=16.0; sw=0.80
    # tanah dasar
    S.lines(ax,[q(-1.6,-1.25),q(Wr+1.6,-1.25),q(Wr+1.6,-0.5),q(-1.6,-0.5)],45,1.4,c=S.HAT,z=2)
    # lantai gudang kiri & kanan
    for v0_,v1_ in ((-1.6,0),(Wr,Wr+1.6)):
        poly([(v0_,-0.2),(v1_,-0.2),(v1_,0),(v0_,0)],fc='white',ec=INK,lw=PEN['s'],zorder=4); S.concrete(ax,[q(v0_,-0.2),q(v1_,-0.2),q(v1_,0),q(v0_,0)],sp=1.0,z=4.1)
    for vv,sgn in ((0,-1),(Wr,1)):
        a=q(vv+sgn*0.15,0);b=q(vv+sgn*0.15,1.6); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['b'])
        ax.plot([q(vv,1.1)[0],q(vv+sgn*0.8,1.1)[0]],[q(0,1.1)[1]]*2,c=INK,lw=PEN['h'],ls=(0,(3,1.5)))   # kanopi
    ax.text(*q(-0.8,0.6),'GUDANG A',fontsize=3.6,ha='center',va='center',rotation=90)
    ax.text(*q(Wr+0.8,0.6),'GUDANG B',fontsize=3.6,ha='center',va='center',rotation=90)
    # perkerasan rigid crown 2%
    top=[(sw,-0.20),(Wr/2,-0.20+0.02*(Wr/2-sw)),(Wr-sw,-0.20)]
    pts=top+[(Wr-sw,-0.45),(sw,-0.45)]
    poly(pts,fc='white',ec=INK,lw=PEN['m'],zorder=4); S.concrete(ax,[q(*p) for p in pts],sp=1.0,z=4.1)
    poly([(sw,-0.50),(Wr-sw,-0.50),(Wr-sw,-0.45),(sw,-0.45)],fill=False,ec=INK,lw=PEN['hh'],zorder=4)
    poly([(sw,-0.70),(Wr-sw,-0.70),(Wr-sw,-0.50),(sw,-0.50)],fill=False,ec=INK,lw=PEN['hh'],zorder=4); S.stipple(ax,[q(sw,-0.70),q(Wr-sw,-0.70),q(Wr-sw,-0.50),q(sw,-0.50)],sp=0.5,s=0.12,z=4)
    # U-ditch kiri-kanan + grill
    for v0_ in (0,Wr-sw):
        ud=[(v0_,-0.95),(v0_+sw,-0.95),(v0_+sw,-0.20),(v0_+sw-0.1,-0.20),(v0_+sw-0.1,-0.85),(v0_+0.1,-0.85),(v0_+0.1,-0.20),(v0_,-0.20)]
        poly(ud,fc='white',ec=INK,lw=PEN['m'],zorder=4.5); S.concrete(ax,[q(*p) for p in ud],sp=1.0,z=4.6)
        poly([(v0_+0.1,-0.25),(v0_+sw-0.1,-0.25),(v0_+sw-0.1,-0.20),(v0_+0.1,-0.20)],fc=INK,ec=INK,lw=PEN['hh'],zorder=4.7)
        ax.plot([q(v0_+0.1,-0.7)[0],q(v0_+sw-0.1,-0.7)[0]],[q(0,-0.7)[1]]*2,c=INK,lw=PEN['hh'],zorder=4.7)
    # dimensi
    for a_,b_,t in ((0,sw,'80'),(sw,Wr-sw,'1440 (rigid K-350 t=25)'),(Wr-sw,Wr,'80'),(0,Wr,'1600  JALAN AKSES PABRIK')):
        zz=1.85 if '1600' not in t else 2.35
        ax.plot([q(a_,zz)[0],q(b_,zz)[0]],[q(0,zz)[1]]*2,c=INK,lw=PEN['hh'])
        for vv in (a_,b_): ax.plot([q(vv,zz)[0]]*2,[q(0,zz)[1]-0.8,q(0,zz)[1]+0.8],c=INK,lw=PEN['hh'])
        ax.text(q((a_+b_)/2,zz)[0],q(0,zz)[1]+0.6,t,fontsize=3.4 if len(t)<5 else 3.8,ha='center',va='bottom')
    for vv,s_ in ((4.0,'← 2%'),(12.0,'2% →')): ax.text(*q(vv,-0.02),s_,fontsize=3.4,ha='center',va='bottom')
    ax.text(*q(0.4,-1.15),'U-ditch 60×60\n+ grill baja HD',fontsize=3.0,ha='left',va='top')
    title(340,63,'D','POTONGAN JALAN AKSES PABRIK','1 : 150')
    ax.text(312,96.5,('CATATAN:\n1. Strip 2,50 m berlaku di sisi utara, selatan & barat; sisi jalan raya pagar di batas persil + gerbang di jembatan.\n'
                    '2. Tinggi pagar 2,40 m dari muka pedestrian = asumsi (sama dg proyek Jetis); konfirmasi sebelum DED.\n'
                    '3. Saluran keliling dialirkan ke saluran kota/kali depan; elevasi invert ikut rekomendasi peil banjir.\n'
                    '4. Mutu & tulangan indikatif — final ikut perhitungan struktur.'),fontsize=3.0,va='top',linespacing=1.35)
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-03_preview.png',dpi=110); plt.close(fig)

def sheet_gate(pdf):
    import style as S
    PEN=S.PEN
    fig=plt.figure(figsize=A3)
    kop(fig,'DETAIL GERBANG, POS SATPAM\n& PERKERASAN','ARS-04','1:250 / 1:150 / 1:100 / 1:25','04 / 07')
    pax=fig.add_axes([0,0,1,1]); pax.set_xlim(0,420); pax.set_ylim(0,297); pax.axis('off')
    def title(x,y,code,txt,sc):
        pax.add_patch(Circle((x+4,y),4,fill=False,ec=INK,lw=PEN['s'])); pax.text(x+4,y,code,fontsize=7,ha='center',va='center',weight='bold')
        pax.text(x+11,y+1.2,txt,fontsize=7,weight='bold',va='center'); pax.plot([x+11,x+11+len(txt)*2.0],[y-1.3,y-1.3],c=INK,lw=PEN['s'])
        pax.text(x+11,y-4,f'SKALA {sc}',fontsize=4.8,va='center')

    # ================= A. DENAH GERBANG 1:250 =================
    SC=250.0; U0_,U1_=-14.0,38.0; V0_,V1_=45.0,99.0
    W=(U1_-U0_)*1000/SC; H=(V1_-V0_)*1000/SC
    ax=fig.add_axes([16/420,66/297,W/420,H/297]); ax.set_xlim(-U1_,-U0_); ax.set_ylim(V0_,V1_); ax.set_aspect('equal'); ax.axis('off')
    clipbox=R(U0_,U1_,V0_,V1_)
    def P_(g): return [l2p(*c) for c in g.exterior.coords]
    def gs(g):
        g=g.intersection(clipbox); return [x for x in getattr(g,'geoms',[g]) if x.geom_type=='Polygon' and x.area>0.05]
    def holed(g): return S.holed(g,lambda a,b:l2p(a,b))
    # konteks
    for g in gs(CTX['jalan']): S.stipple(ax,P_(g),sp=0.25,s=0.25,seed=1); ax.add_patch(MPoly(P_(g),closed=True,fill=False,ec=INK,lw=PEN['s'],zorder=4))
    for g in gs(CTX['bahu']): S.stipple(ax,P_(g),sp=0.9,s=0.25,seed=2); ax.add_patch(MPoly(P_(g),closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=4))
    for g in gs(CTX['sal']): S.water(ax,P_(g),sp=0.8); ax.add_patch(MPoly(P_(g),closed=True,fill=False,ec=INK,lw=PEN['m'],zorder=4))
    c=[l2p(CLX,V0_),l2p(CLX,V1_)]; ax.plot([c[0][0],c[1][0]],[c[0][1],c[1][1]],ls=(0,(14,3,2,3)),c=INK,lw=PEN['h'],zorder=4)
    for key,rr,a_,b_ in (('jemb',FR,JB0,JB1),):
        for g in gs(CTX[key]):
            ax.add_patch(MPoly(P_(g),closed=True,fc='white',ec=INK,lw=PEN['m'],zorder=5)); S.lines(ax,P_(g),0,0.5,c=S.LIGHT,z=5.1)
        for vv in (a_,b_):
            p0=l2p(XS+rr,vv);p1=l2p(0,vv); ax.plot([p0[0],p1[0]],[p0[1],p1[1]],c=INK,lw=PEN['xx'],zorder=5.3,solid_capstyle='butt')
    # perkerasan + hijau
    for g in gs(green): S.grass(ax,P_(g) if not len(g.interiors) else holed(g),sp=1.6,seed=3)
    for g in gs(RIGID.difference(built)): S.concrete(ax,P_(g) if not len(g.interiors) else holed(g),sp=1.3,seed=4)
    for g in gs(ASPAL): S.stipple(ax,P_(g),sp=0.22,s=0.22,seed=5); ax.add_patch(MPoly(P_(g),closed=True,fill=False,ec=INK,lw=PEN['s'],zorder=5.5))
    for g in gs(PEDW): S.paving(ax,P_(g),w=0.8,h=0.4)
    for g in gs(PAVM): S.paving(ax,P_(g),w=0.8,h=0.4)
    # kanstin tepi jalur karyawan & apron
    for g in gs(ASPAL): ax.add_patch(MPoly(P_(g),closed=True,fill=False,ec=INK,lw=PEN['m'],zorder=5.6))
    # bangunan
    for g,lab in [(pos,'POS\nSATPAM'),(toilet,'TOILET'),(musholla,'MUSHOLLA')]:
        for gg in gs(g):
            ax.add_patch(MPoly(P_(gg),closed=True,fc='white',ec=INK,lw=PEN['b'],zorder=6)); S.lines(ax,P_(gg),45,0.5,c=S.LIGHT,z=6.1)
            ctr=gg.centroid; ax.text(*l2p(ctr.x,ctr.y),lab,fontsize=5.2,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    # pagar
    for g in gs(PAGAR): ax.add_patch(MPoly(P_(g),closed=True,fc=INK,ec=INK,lw=PEN['h'],zorder=7))
    for q in [(GD,G0),(GD,GS),(GD,G1)]:
        p=l2p(*q); ax.add_patch(Rectangle((p[0]-0.35,p[1]-0.35),0.7,0.7,fc=INK,ec=INK,zorder=7.5))
    # pintu geser 11 m (1 daun) + ruang simpan ke selatan, pintu swing 1,2 m (motor)
    a=l2p(GD,G0);b=l2p(GD,GS); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['s'],zorder=7)
    a=l2p(GD+0.5,G0);b=l2p(GD+0.5,G0-P['GATE_SL']); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],ls=(0,(2,1)),zorder=7)
    a=l2p(GD,G1);b=l2p(GD+P['GATE_SW'],G1); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['s'],zorder=7)
    ax.add_patch(matplotlib.patches.Arc(l2p(GD,G1),2*P['GATE_SW'],2*P['GATE_SW'],theta1=180,theta2=270,lw=PEN['hh'],zorder=7))
    # trailer 40' contoh di area tunggu
    tr=R(-7.0,9.5,VC-1.25,VC+1.25)
    ax.add_patch(MPoly(P_(tr),closed=True,fill=False,ec=INK,lw=PEN['s'],ls=(0,(4,1.5)),zorder=8))
    ax.add_patch(MPoly(P_(R(-7.0,-4.0,VC-1.25,VC+1.25)),closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=8))
    ax.text(*l2p(3.0,VC),'TRAILER 40\' ±16,5 m\n(kepala ±4 m di jalan)',fontsize=4.2,ha='center',va='center',zorder=8.5,bbox=dict(fc='white',ec='none',pad=0.2))
    # sirkulasi
    def flow(pts,style,lw):
        P2=[l2p(*p) for p in pts]
        for p0,p1 in zip(P2[:-1],P2[1:]):
            ax.annotate('',xy=p1,xytext=p0,arrowprops=dict(arrowstyle='-|>,head_width=0.4,head_length=0.9',mutation_scale=5,lw=lw,color=INK,ls=style,shrinkA=0,shrinkB=0),zorder=9)
    flow([(-9,76.2),(4,76.2),(12.4,77.4),(12.4,90.2),(30,90.2)],(0,(3,1.5)),PEN['h'])
    flow([(30,92.8),(14.6,92.8),(14.6,79.0),(4,76.9),(-9,76.9)],(0,(3,1.5)),PEN['h'])
    flow([(-9,67),(-2,67),(GD+2,67),(30,67)],'solid',PEN['s']); flow([(30,73.5),(GD+2,73.5),(-2,73.5),(-9,73.5)],'solid',PEN['s'])
    # dimensi
    def dim(p0,p1,txt,fs=5.4,off=0):
        a=l2p(*p0);b=l2p(*p1); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=9)
        ang=math.atan2(b[1]-a[1],b[0]-a[0])
        for q in (a,b): ax.plot([q[0]-0.6*math.cos(ang+math.pi/4),q[0]+0.6*math.cos(ang+math.pi/4)],[q[1]-0.6*math.sin(ang+math.pi/4),q[1]+0.6*math.sin(ang+math.pi/4)],c=INK,lw=PEN['f'],zorder=9)
        d=math.degrees(ang); d=d-180 if d>90 else (d+180 if d<-90 else d)
        ax.text((a[0]+b[0])/2,(a[1]+b[1])/2,txt,fontsize=fs,ha='center',va='center',rotation=d,zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    dim((XJ-1.6,JB0),(XJ-1.6,JB1),'JEMBATAN 8,00 (+ R2 = 12,00)',fs=4.6)
    dim((GD+2.2,G0),(GD+2.2,GS),'PINTU GESER 11,00')
    dim((GD+2.2,GS),(GD+2.2,G1),'1,2',fs=3.6)
    dim((0,G0-2.0),(GD,G0-2.0),'10,00 (ceruk)',fs=5)
    dim((XS,VC+4.5),(GD,VC+4.5),'13,00 (tepi jalan → pintu)',fs=5)
    dim((XS,52),(0,52),'3,00',fs=5)
    ax.text(*l2p(XS+1.2,JB0-3.0),'R2',fontsize=5,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(XS+1.2,JB1+3.0),'R2',fontsize=5,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(GD+5.0,G1-1.0),'swing 1,2 (motor)',fontsize=3.8,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(GD/2,VC+2.5),'AREA TUNGGU\nKONTAINER',fontsize=5,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(CLX,57),'JALAN RAYA',fontsize=5.6,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(-1.35,51),'SALURAN',fontsize=4.2,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(20,70.5),'JALAN AKSES PABRIK 16,00',fontsize=5.6,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(24,91.5),'JALUR KARYAWAN 6,00',fontsize=5.2,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(25,56),'APRON RIGID K-350',fontsize=5.2,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    # potongan perkerasan tanda
    for (uu,vv,cd) in [(25,52,'1'),(18,90.8,'2'),(27,97.5,'3')]:
        p=l2p(uu,vv); ax.add_patch(Circle(p,1.1,fc='white',ec=INK,lw=PEN['h'],zorder=10)); ax.text(*p,cd,fontsize=4,ha='center',va='center',weight='bold',zorder=10.5)
    # utara
    nu=float(np.array([0,1])@ux); nv_=float(np.array([0,1])@vy); nd=np.array([-nu,nv_]); nd/=np.linalg.norm(nd)
    nx,ny=-30,49
    ax.annotate('',xy=(nx+nd[0]*3,ny+nd[1]*3),xytext=(nx-nd[0]*2,ny-nd[1]*2),arrowprops=dict(arrowstyle='-|>',mutation_scale=6,lw=PEN['s'],color=INK))
    ax.text(nx+nd[0]*4.2,ny+nd[1]*4.2,'U',fontsize=6,ha='center',va='center',weight='bold')
    title(16,58,'A','DENAH GERBANG, JEMBATAN & SIRKULASI','1 : 250')

    # ================= B. TAMPAK PINTU GESER 1:100 =================
    f=lambda x,z:(232+x*10,236+z*10)    # 1:100, origin kiri bawah tiang
    def rect(x0,z0,x1,z1): return [f(x0,z0),f(x1,z0),f(x1,z1),f(x0,z1)]
    pax.plot([f(-0.6,0)[0],f(14.0,0)[0]],[f(0,0)[1]]*2,c=INK,lw=PEN['b'])
    S.lines(pax,rect(-0.6,-0.3,14.0,0),45,0.9,c=S.HAT,z=2)
    for x0 in (0,11.4,13.0):
        pax.add_patch(MPoly(rect(x0,0,x0+0.4,2.6),closed=True,fc='white',ec=INK,lw=PEN['m'],zorder=4)); S.concrete(pax,rect(x0,0,x0+0.4,2.6),sp=1.1,z=4.1)
        pax.add_patch(MPoly(rect(x0-0.05,2.6,x0+0.45,2.7),closed=True,fc=INK,ec=INK,zorder=4.2))
    for d0,d1,wheel in ((0.4,11.4,True),(11.8,13.0,False)):
        pax.add_patch(MPoly(rect(d0,0.08,d1,2.4),closed=True,fill=False,ec=INK,lw=PEN['m'],zorder=5))
        pax.add_patch(MPoly(rect(d0+0.08,0.16,d1-0.08,2.32),closed=True,fill=False,ec=INK,lw=PEN['hh'],zorder=5))
        for x in np.arange(d0+0.3,d1-0.1,0.15):
            pax.plot([f(x,0.16)[0]]*2,[f(x,0.16)[1],f(x,2.32)[1]],c=INK,lw=PEN['hh']*0.7,zorder=5)
        for zz in (0.9,1.7):
            pax.plot([f(d0+0.08,zz)[0],f(d1-0.08,zz)[0]],[f(0,zz)[1]]*2,c=INK,lw=PEN['h'],zorder=5.1)
        if wheel:
            for x in (d0+0.6,d1-0.6): pax.add_patch(Circle(f(x,0.04),0.6,fc='white',ec=INK,lw=PEN['hh'],zorder=5.2))
        else:
            for zz in (0.4,2.0): pax.add_patch(Rectangle(f(d0-0.02,zz),0.4,1.2,fc=INK,zorder=5.3))     # engsel
    pax.plot([f(0.4,0.02)[0],f(11.4,0.02)[0]],[f(0,0.02)[1]]*2,c=INK,lw=PEN['s'],zorder=5)
    for a_,b_,t in ((0.4,11.4,'11,00 geser (truk)'),(11.8,13.0,'1,20'),(0,13.4,'13,40 (luar tiang)')):
        zz=3.15 if 'luar' not in t else 3.6
        pax.plot([f(a_,zz)[0],f(b_,zz)[0]],[f(0,zz)[1]]*2,c=INK,lw=PEN['hh'])
        for q in (a_,b_): pax.plot([f(q,zz)[0]]*2,[f(0,zz-0.12)[1],f(0,zz+0.12)[1]],c=INK,lw=PEN['hh'])
        pax.text(f((a_+b_)/2,zz)[0],f(0,zz+0.15)[1],t,fontsize=4.2,ha='center',va='bottom')
    pax.text(f(12.4,-0.5)[0],f(0,-0.5)[1],'swing (motor)',fontsize=3.6,ha='center',va='center')
    pax.plot([f(13.8,0)[0]]*2,[f(0,0)[1],f(0,2.4)[1]],c=INK,lw=PEN['hh']); pax.text(f(14.1,1.2)[0],f(0,1.2)[1],'2,40',fontsize=4.2,rotation=90,va='center')
    pax.text(f(6.7,-1.1)[0],f(0,-1.1)[1],'Daun geser 1 daun rangka hollow 50×100 + jeruji 40×40, rel V + roda, motor otomatis (simpan ke selatan 11 m);\npintu swing 1,2 m rangka & jeruji sama, engsel + grendel; tiang beton 40/40',fontsize=3.8,ha='center',va='center')
    title(230,214,'B','TAMPAK PINTU GESER 11 m + SWING 1,2 m','1 : 100')

    # ================= C. DENAH POS SATPAM 1:150 (kotak 4x6) =================
    K=1000/150.0
    pu0,pv0=ps[0]; pu1,pv1=ps[2]
    pf=lambda u,v:(378+(-(u-(pu0+pu1)/2))*K, 180+(v-(pv0+pv1)/2)*K)
    def prc(u0,u1,v0,v1,**k): 
        q=[pf(u0,v0),pf(u1,v0),pf(u1,v1),pf(u0,v1)]; pax.add_patch(MPoly(q,closed=True,**k)); return q
    q=prc(pu0,pu1,pv0,pv1,fc='white',ec=INK,lw=PEN['xx'],zorder=5); S.lines(pax,q,45,0.8,c=S.LIGHT,z=5.05)
    prc(pu0+0.15,pu1-0.15,pv0+0.15,pv1-0.15,fc='white',ec=INK,lw=PEN['m'],zorder=5.1)
    prc(pu1-1.55,pu1-0.15,pv1-1.55,pv1-0.15,fc='white',ec=INK,lw=PEN['s'],zorder=5.2)          # WC
    pax.plot([pf(pu0+2.6,0)[0]]*2,[pf(0,pv0+0.15)[1],pf(0,pv1-0.15)[1]],c=INK,lw=PEN['s'],zorder=5.2)   # sekat registrasi | jaga
    for (u0_,u1_) in ((pu0+0.5,pu0+2.3),(pu0+3.0,pu1-0.5)):                                      # kaca selatan → area tunggu
        a_=pf(u0_,pv0); b_=pf(u1_,pv0)
        pax.plot([a_[0],b_[0]],[a_[1],b_[1]],c='white',lw=PEN['xx']*1.5,zorder=5.3); pax.plot([a_[0],b_[0]],[a_[1],b_[1]],c=INK,lw=PEN['hh'],zorder=5.4)
    a_=pf(pu0,pv0+0.8); b_=pf(pu0,pv1-0.8)                                                       # loket kaca ke jalan
    pax.plot([a_[0],b_[0]],[a_[1],b_[1]],c='white',lw=PEN['xx']*1.5,zorder=5.3); pax.plot([a_[0],b_[0]],[a_[1],b_[1]],c=INK,lw=PEN['hh'],zorder=5.4)
    d0=pf(pu1,pv0+0.6); d1=pf(pu1,pv0+1.5)                                                       # pintu sisi dalam (barat)
    pax.plot([d0[0],d1[0]],[d0[1],d1[1]],c='white',lw=PEN['xx']*1.6,zorder=5.3)
    pax.add_patch(matplotlib.patches.Arc(d0,1.8*K,1.8*K,theta1=0,theta2=90,lw=PEN['hh'],zorder=5.4))
    pax.plot([pf(-0.0,0)[0]]*2,[pf(0,pv0-1.0)[1],pf(0,pv1+0.6)[1]],c=INK,lw=PEN['m'],zorder=5)   # pagar depan
    pax.plot([pf(-0.0,0)[0],pf(GD,0)[0]],[pf(0,pv0-0.25)[1]]*2,c=INK,lw=PEN['m'],zorder=5)       # pagar ceruk
    pax.text(*pf(pu0+4.3,(pv0+pv1)/2+0.3),'R. JAGA\n+ CCTV',fontsize=4.0,ha='center',va='center',zorder=6)
    pax.text(*pf(pu0+1.3,(pv0+pv1)/2),'registrasi\nsopir',fontsize=3.4,ha='center',va='center',zorder=6)
    pax.text(*pf(pu1-0.85,pv1-0.85),'WC',fontsize=3.2,ha='center',va='center',zorder=6)
    pax.text(*pf((pu0+pu1)/2,pv0-1.2),'kaca ↓ area tunggu / pintu swing',fontsize=3.4,ha='center',va='center',zorder=6)
    pax.text(*pf(-0.8,(pv0+pv1)/2),'pagar depan',fontsize=3.2,rotation=90,ha='center',va='center',zorder=6)
    pax.text(*pf((pu0+pu1)/2,pv1+0.8),'6,00 × 4,00 m',fontsize=3.8,ha='center',va='center',zorder=6)
    title(300,146,'C','DENAH POS SATPAM','1 : 150')

    # ================= E. bundaran dihapus =================
    pax.text(226,200,('E — BUNDARAN PUTAR BALIK: DIHAPUS (permintaan pemilik)\n'
                      '• Jalan pabrik 16 m kini buntu di ujung unit terakhir.\n'
                      '• (!) Permen PU 26/2008 butir 2.3.4.2: akses damkar >46 m wajib\n'
                      '  fasilitas belokan R luar ≥10,5 m → DEVIASI, perlu persetujuan\n'
                      '  Damkar / TPA. Jalur damkar + T di jeda api tetap.\n'
                      '• Truk & trailer keluar dengan mundur ke apron loading.'),fontsize=4.2,va='top',linespacing=1.5)

    # ================= D. POTONGAN PERKERASAN 1:25 =================
    secs=[('1','RIGID K-350 (truk/apron)',[('Beton K-350 t=25 cm, wiremesh M8-150','conc',0.25),('Lantai kerja K-100 t=5 cm','lean',0.05),('Sirtu dipadatkan t=20 cm','sirtu',0.20)]),
          ('2','ASPAL (jalur karyawan)',[('AC-WC 4 cm','asp',0.04),('AC-BC 6 cm','asp2',0.06),('Base kelas A t=20 cm','base',0.20),('Sirtu t=15 cm','sirtu',0.15)]),
          ('3','PAVING (parkir & pedestrian)',[('Paving K-300 t=8 (mobil) / 6 cm (motor)','pav',0.08),('Pasir urug t=5 cm','sand',0.05),('Sirtu dipadatkan t=15 cm','sirtu',0.15)]),
          ('4','GRASS BLOCK (jeda api)',[('Grass block K-300 t=10 cm + rumput','gb',0.10),('Pasir t=5 cm','sand',0.05),('Base kelas A t=20 cm','base',0.20)])]
    for i,(cd,nm,lay) in enumerate(secs):
        ox=232+i*44; oy=118; sc=40.0   # 1:25 -> 1 m = 40 mm
        z=0.0; wid=1.0
        for (txt,kind,t) in lay:
            r_=[(ox,oy-(z+t)*sc),(ox+wid*sc,oy-(z+t)*sc),(ox+wid*sc,oy-z*sc),(ox,oy-z*sc)]
            if kind=='conc': S.concrete(pax,r_,sp=1.4,z=3)
            if kind=='lean': S.stipple(pax,r_,sp=0.5,s=0.15,z=3)
            if kind in ('sirtu','base'):
                S.stipple(pax,r_,sp=0.7,s=0.2,z=3)
                rng_=np.random.default_rng(i)
                for _ in range(int(wid*sc*t*sc/14)):
                    pax.add_patch(Circle((ox+rng_.uniform(1,wid*sc-1),oy-(z+rng_.uniform(0.1,0.9)*t)*sc),rng_.uniform(0.35,0.8) if kind=='base' else rng_.uniform(0.2,0.5),fill=False,ec=INK,lw=PEN['hh'],zorder=3.2))
            if kind in ('asp','asp2'): S.stipple(pax,r_,sp=0.28 if kind=='asp' else 0.4,s=0.15,z=3)
            if kind=='sand': S.stipple(pax,r_,sp=0.35,s=0.1,z=3)
            if kind=='pav':
                for xx in np.arange(ox,ox+wid*sc,4.0): pax.plot([xx,xx],[oy-t*sc-z*sc,oy-z*sc],c=INK,lw=PEN['h'],zorder=3.3)
            if kind=='gb':
                for xx in np.arange(ox,ox+wid*sc,6.0):
                    pax.add_patch(Rectangle((xx+1.2,oy-(z+t)*sc+0.5),3.6,t*sc-0.5,fc='white',ec=INK,lw=PEN['hh'],zorder=3.3))
                    for k_ in range(3): pax.plot([xx+1.8+k_*1.1,xx+2.1+k_*1.1],[oy-z*sc,oy-z*sc+1.0],c=INK,lw=PEN['hh'],zorder=3.4)
            pax.add_patch(MPoly(r_,closed=True,fill=False,ec=INK,lw=PEN['s'],zorder=4))
            z+=t
        # tanah dasar
        r_=[(ox,oy-(z+0.12)*sc),(ox+wid*sc,oy-(z+0.12)*sc),(ox+wid*sc,oy-z*sc),(ox,oy-z*sc)]
        S.lines(pax,r_,45,1.6,c=S.HAT,z=2); pax.plot([ox,ox+wid*sc],[oy-z*sc]*2,c=INK,lw=PEN['s'])
        pax.add_patch(Circle((ox+3,oy+6),2.4,fc='white',ec=INK,lw=PEN['h'])); pax.text(ox+3,oy+6,cd,fontsize=5,ha='center',va='center',weight='bold')
        pax.text(ox+7,oy+6,nm,fontsize=4.4,weight='bold',va='center')
        zz=0.0
        for j,(txt,kind,t) in enumerate(lay):
            pax.text(ox,oy-(z+0.12)*sc-3.0-j*2.7,f'• {txt}',fontsize=3.3,va='center')
    pax.text(232,79,'Tanah dasar: urugan dipadatkan 95% SPD (lapis 20 cm), CBR ≥ 6%.',fontsize=4.2,va='center')
    title(230,132,'D','POTONGAN TIPIKAL PERKERASAN','1 : 25')
    # catatan sirkulasi
    pax.text(232,74,('SIRKULASI:\n• Truk: jembatan 8 m (+R2) → ceruk 10 m → pintu geser 11 m → jalan akses pabrik 16 m (2 arah) → loading.\n'
                     '• Karyawan: jembatan yang sama → pintu swing 1,2 m (motor) → jalur 6 m DUA ARAH → parkir (lorong 2 arah) →\n'
                     '   jalur silang → parkir motor; keluar lewat jalur yang sama. Tidak bersilangan dengan truk.\n'
                     '• Pos satpam 6×4 di sudut utara ceruk: loket ke area tunggu kontainer & pintu swing.'),
             fontsize=4.2,va='top',linespacing=1.5)
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-04_preview.png',dpi=110); plt.close(fig)

def sheet_prog(pdf):
    import style as S
    PEN=S.PEN
    fig=plt.figure(figsize=A3)
    ax=kop(fig,'PROGRAM RUANG, ZONASI\n& ALUR REPACKING INScom®','ARS-05','—','05 / 07')
    def h(x,y,t): ax.text(x,y,t,fontsize=7.2,weight='bold',va='top')
    ZS={'IN':('#ececec','',  'Receiving & inspeksi masuk'),'QC':('#d4d4d4','xxx','QC lab & uji fungsi'),
        'RM':('#f6f6f6','...','Gudang bahan impor'),'RP':('#bdbdbd','///','Lini repacking & rebranding'),
        'PK':('#e2e2e2','---','Kemasan, label, laser marking'),'BAT':('#9a9a9a','\\\\\\\\','Produk berbaterai LiFePO4'),
        'FG':('#ffffff','oo','Gudang barang jadi'),'OUT':('#b0b0b0','++','Dispatch & e-commerce'),
        'RMA':('#c8c8c8','||','Retur / RMA & servis garansi'),'EXP':('#ffffff','','Cadangan ekspansi')}
    # ---------- 1. alur proses ----------
    h(18,281,'1. ALUR PROSES REPACKING & REBRANDING')
    B=[('KONTAINER\nIMPOR CHINA',20,262),('RECEIVING\nA1',58,262),('INSPEKSI QC\nA2 (AQL, uji)',96,262),('GUDANG BAHAN\nA3–A6',134,262),
       ('REPACKING\nA8–A9',134,236),('BARANG JADI\nB3–B9',96,236),('DISPATCH B1\nE-COM B2',58,236),('TRUK / KURIR\nNASIONAL',20,236)]
    for t,x,y in B:
        ax.add_patch(Rectangle((x,y-7),32,14,fc='white',ec=INK,lw=PEN['m'])); ax.text(x+16,y,t,fontsize=5.0,ha='center',va='center',linespacing=1.25)
    def arr(a,b,ls='solid'): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',mutation_scale=6,lw=PEN['s'],color=INK,ls=ls))
    for (t1,x1,y1),(t2,x2,y2) in zip(B[:4],B[1:4]): arr((x1+32,y1),(x2,y2))
    arr((150,255),(150,243));
    for (t1,x1,y1),(t2,x2,y2) in zip(B[4:7],B[5:8]): arr((x1,y1),(x2+32,y2))
    # input kemasan, baterai, retur
    for t,x,y in [('KEMASAN, LABEL,\nLASER MARKING A10–A11',134,212),('PRODUK BERBATERAI\nA12 (kompartemen)',96,212),('RETUR / RMA\nB10',58,212)]:
        ax.add_patch(Rectangle((x,y-6),32,12,fc='white',ec=INK,lw=PEN['h'],ls=(0,(3,1.5)))); ax.text(x+16,y,t,fontsize=4.4,ha='center',va='center',linespacing=1.25)
    arr((150,218),(150,229),'dashed'); arr((112,218),(112,229),'dashed'); arr((74,229),(74,218),'dashed')
    ax.text(18,201,'Di lini repacking: buka kemasan asal → uji fungsi / burn-in (lampu 2–8 jam, PJU surya di area uji outdoor)\n'
                   '→ rebranding (laser marking / label logo INScom®, label SNI & Bahasa Indonesia, kartu garansi) → kemas ulang\n'
                   '→ QC akhir (sampling AQL) → barang jadi. Retur garansi masuk B10, suku cadang kembali ke lini.',fontsize=4.3,va='top',linespacing=1.5)
    # ---------- 2. key plan zonasi ----------
    h(18,183,'2. ZONASI FUNGSI (KEY PLAN)')
    kax=fig.add_axes([18/420,96/297,170/420,80/297]); kax.set_aspect('equal'); kax.axis('off')
    sc=lambda g:[(-a_,b_) for a_,b_ in g.exterior.coords]
    kax.add_patch(MPoly(sc(SITE),fc='white',ec=INK,lw=0.7))
    kax.add_patch(MPoly(sc(jalan_pabrik.buffer(0)),fc='#efefef',ec='none'))
    for x in units:
        lab=f"{x['blok']}{x['no']}"; g=R(x['u0'],x['u1'],x['v0'],x['v1'])
        if x.get('arsir'):
            kax.add_patch(MPoly(sc(g),fc='white',ec=INK,lw=0.3,hatch='....')); continue
        z=ZONE.get(lab,'EXP'); fc,ht,_=ZS[z]
        kax.add_patch(MPoly(sc(g),fc=fc,ec=INK,lw=0.4,hatch=ht))
        c_=g.centroid; kax.text(-c_.x,c_.y,lab,fontsize=3.4,ha='center',va='center',weight='bold',bbox=dict(fc='white',ec='none',pad=0.2))
    for g,lab in [(kantor,'K'),(mess,'M'),(musholla,''),(toilet,''),(tumum,''),(pos,''),(genset,''),(tpsb3,''),(util_gwt,''),(util_ipal,'')]:
        kax.add_patch(MPoly(sc(g),fc='#444',ec=INK,lw=0.3))
    kax.add_patch(MPoly(sc(R(300,340,96,176).intersection(INNER.buffer(-1.5))),fc='white',ec=INK,lw=0.4,ls=(0,(3,1.5))))
    kax.set_xlim(-352,30); kax.set_ylim(-6,195)
    for i,(k_,(fc,ht,t)) in enumerate(ZS.items()):
        col=i//5; row=i%5; x0=20+col*86; y0=90-row*5.2
        ax.add_patch(Rectangle((x0,y0-1.8),7,3.6,fc=fc,ec=INK,lw=0.4,hatch=ht)); ax.text(x0+9,y0,t,fontsize=4.3,va='center')
    # ---------- 3. tabel program ----------
    x2=212
    h(x2,281,'3. PROGRAM RUANG')
    rows=[('Zona','Unit','Luas (m²)','Keterangan')]
    for z,(fc,ht,t) in ZS.items():
        us=[x for x in units if not x.get('arsir') and ZONE.get(f"{x['blok']}{x['no']}")==z]
        if not us: continue
        rows.append((t,', '.join(f"{x['blok']}{x['no']}" for x in us),sum(x['luas'] for x in us),
                     {'IN':'dock leveller + ramp kontainer, timbangan','QC':'bench uji, burn-in rack, uji IP & isolasi, ESD',
                      'RM':'rak selektif 4 tingkat, forklift reach','RP':'meja kerja ESD, conveyor, sealer, label printer',
                      'PK':'stok karton/label, mesin laser fiber, printer','BAT':'firewall 2 jam, deteksi panas, sprinkler, SOC ≤50%',
                      'FG':'rak selektif / drive-in, blok proyek','OUT':'staging, pick-pack, marketplace',
                      'RMA':'uji ulang, servis, stok suku cadang','EXP':'cadangan / disewakan'}[z]))
    others=[('Kantor 3 lt','—',540.0,'L1 lobby + showroom, L2 kantor, L3 training dealer'),
            ('Mess 2 lt','—',384.0,'L1 kantin + loker/ganti, L2 kamar'),
            ('Musholla + toilet + pos','—',112.0,'musholla & toilet menempel pagar depan'),
            ('Toilet umum','—',60.0,'karyawan gudang + sopir truk (shower)'),
            ('Genset + TPS B3 + pompa','—',100.0,'B3: baterai, lampu & e-waste rusak'),
            ('Area uji PJU surya','RTH',None,'tiang uji outdoor, sekaligus demo')]
    y=273; cols=[x2,x2+48,x2+86,x2+108]
    for i,r in enumerate(rows+others):
        fw='bold' if i==0 else 'normal'
        for j,v in enumerate(r):
            s_=v if isinstance(v,str) else ('—' if v is None else f"{v:,.0f}".replace(',','.'))
            ax.text(cols[j]+(18 if j==2 else 0),y,s_,fontsize=4.3 if j!=3 else 3.9,va='top',weight=fw,ha='right' if j==2 else 'left')
        ax.plot([x2,405],[y-3.4,y-3.4],c=INK if i in (0,len(rows)-1) else '#bbb',lw=0.5 if i in (0,len(rows)-1) else 0.3)
        y-=4.3
    # ---------- 4. kebutuhan khusus ----------
    y-=3
    h(x2,y,'4. KEBUTUHAN KHUSUS REPACKING ELEKTRONIK'); y-=7
    ax.text(x2,y,('• Lantai epoxy + area ESD (anti-statik) di QC & lini repacking; meja kerja grounded.\n'
                  '• Penerangan 300–500 lux di lini (LED highbay INScom), ventilasi/exhaust untuk laser marking.\n'
                  '• Produk berbaterai LiFePO4 (PJU surya): kompartemen terpisah firewall, deteksi panas/asap,\n'
                  '  sprinkler, jarak rak ke dinding, SOC simpan ±30–50%, karantina unit rusak.\n'
                  '• Dock leveller + ramp kontainer 40\' di A1 (masuk) & B1 (keluar); forklift charging room.\n'
                  '• Listrik: trafo/gardu + genset + ATS untuk lini & server; PV atap gudang (brand surya INScom).\n'
                  '• CCTV & akses kontrol (barang bernilai, retur), ruang server/WMS, Wi-Fi gudang.\n'
                  '• Kantin, loker, toilet sesuai jumlah karyawan; P3K & klinik kecil; jalur evakuasi.'),
            fontsize=4.2,va='top',linespacing=1.5)
    y-=44
    h(x2,y,'5. IZIN & STANDAR PRODUK (CEK)'); y-=7
    ax.text(x2,y,('• KBLI sesuai kegiatan (perdagangan besar alat listrik + jasa pengepakan) di OSS + API-U.\n'
                  '• Produk SNI wajib (lampu, saklar, kotak kontak, MCB): SPPT-SNI atas nama pemilik merek/importir,\n'
                  '  label SNI & Bahasa Indonesia, Nomor Pendaftaran Barang (NPB) bila disyaratkan.\n'
                  '• Proyek PJU pemerintah umumnya mensyaratkan TKDN — repacking saja nilai TKDN-nya rendah.\n'
                  '• Limbah B3 (baterai, lampu rusak): TPS B3 berizin + manifest pengangkut (PP 22/2021).\n'
                  '• Persetujuan lingkungan & K3 (penyimpanan baterai lithium, forklift, listrik).'),
            fontsize=4.2,va='top',linespacing=1.5)
    ax.text(18,56,'Catatan: program disusun dari profil produk INScom® (penerangan, komponen industri, aksesoris, tools); kapasitas & jumlah karyawan dikonfirmasi pemilik.',
            fontsize=4.4,style='italic',color='#444',va='top')
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-05_preview.png',dpi=110); plt.close(fig)

exec(open('/home/claude/work/sheets_b.py').read())
with PdfPages(f'{OUT}/Gamtek_Siteplan_Gudang_Mojowiryo.pdf') as pdf:
    sheet_site(pdf); sheet_reg(pdf); sheet_detail(pdf); sheet_gate(pdf); sheet_prog(pdf); sheet_gudang(pdf); sheet_lini(pdf)

# ======================= DXF (UTM meter) =======================
doc=ezdxf.new('R2018', setup=True); doc.units=ezdxf.units.M
msp=doc.modelspace()
LY={'A-BATAS':(7,'DASHDOT'),'A-GSB':(1,'DASHED'),'A-GUDANG':(7,'CONTINUOUS'),'A-RTH':(3,'CONTINUOUS'),'A-BANGUNAN':(7,'CONTINUOUS'),
    'A-PERKERASAN':(8,'CONTINUOUS'),'A-PARKIR':(8,'CONTINUOUS'),'C-JALAN':(8,'CONTINUOUS'),'C-SALURAN':(5,'CONTINUOUS'),'C-JEMBATAN':(7,'CONTINUOUS'),
    'A-TEKS':(7,'CONTINUOUS'),'A-DIM':(2,'CONTINUOUS'),'A-PINTU':(4,'CONTINUOUS'),'A-KOP':(7,'CONTINUOUS')}
LW={'A-BATAS':70,'A-GSB':18,'A-GUDANG':50,'A-RTH':13,'A-BANGUNAN':50,'A-PERKERASAN':18,'A-PARKIR':25,'C-JALAN':25,'C-SALURAN':35,
    'C-JEMBATAN':35,'A-TEKS':18,'A-DIM':13,'A-PINTU':70,'A-KOP':35}
for n,(c,lt) in LY.items(): doc.layers.add(n,color=c,linetype=lt,lineweight=LW.get(n,18))
for n,c,lw in [('H-ATAP',8,9),('H-BETON',8,9),('H-PAVING',8,9),('H-RUMPUT',8,9),('H-AIR',8,9),('H-ASPAL',8,9),('H-ATAP-BETON',8,9),
               ('A-NOK',7,18),('A-TALANG',8,9),('A-KANOPI',7,13),('A-POHON',7,13),('A-LOGO',7,0)]:
    doc.layers.add(n,color=c,lineweight=lw)
def pl(g,layer,close=True):
    msp.add_lwpolyline(toU(g) if hasattr(g,'exterior') else g,close=close,dxfattribs={'layer':layer})
def tx(s,uv,h,layer='A-TEKS',rot=None):
    E,N=l2u(*uv); ang=math.degrees(math.atan2(vy[1],vy[0])) if rot is None else rot
    m=msp.add_mtext(s,dxfattribs={'layer':layer,'char_height':h,'attachment_point':5,'rotation':ang})
    m.set_location((E,N))
pl([l2u(*p) for p in LOC],'A-BATAS')
msp.add_line(l2u(P['GSB'],-2),l2u(P['GSB'],155),dxfattribs={'layer':'A-GSB'})
for x in units:
    g=R(x['u0'],x['u1'],x['v0'],x['v1'])
    if x.get('arsir'):
        pl(g,'A-RTH')
        tx(f"JEDA API {x['L']:.0f} m\\PGRASS BLOCK\\P{x['L']:.0f}x{x['W']:.0f}",((x['u0']+x['u1'])/2,(x['v0']+x['v1'])/2),1.6)
    else:
        pl(g,'A-GUDANG'); vdoor=x['v1'] if x['blok']=='A' else x['v0']
        msp.add_line(l2u(x['u0']+6,vdoor),l2u(x['u1']-6,vdoor),dxfattribs={'layer':'A-PINTU','lineweight':70})
        tx(f"GUDANG {x['blok']}{x['no']}\\P{x['L']:.0f} x {x['W']:.0f} m\\P{x['luas']:.0f} m2",((x['u0']+x['u1'])/2,(x['v0']+x['v1'])/2),1.8)
for g,lab in [(kantor,'KANTOR 12x15'),(mess,'MESS 2LT 8x24'),(musholla,'MUSHOLLA 8x8'),(toilet,'TOILET 6x4'),(tumum,'TOILET UMUM 6x10'),(pos,'POS SATPAM'),(gardu,'GARDU PLN'),(util_gwt,'R.POMPA'),(util_ipal,'TPS'),(genset,'GENSET'),(tpsb3,'TPS B3')]:
    pl(g,'A-BANGUNAN'); c=g.centroid; tx(lab,(c.x,c.y),1.2,rot=math.degrees(math.atan2(ux[1],ux[0]))+180)
[pl(gg,'A-PARKIR') for gg in getattr(PAVM,'geoms',[PAVM])]; c=PAVM.centroid; tx('PARKIR MOBIL 16 SLOT',(c.x,c.y),1.2,rot=math.degrees(math.atan2(ux[1],ux[0]))+180)
for g in getattr(paved,'geoms',[paved]):
    if g.area>1 and g.geom_type=='Polygon': pl(g,'A-PERKERASAN')
pl(CTX['jalan'],'C-JALAN'); pl(CTX['bahu'],'C-JALAN'); pl(CTX['sal'],'C-SALURAN'); pl(CTX['jemb'],'C-JEMBATAN')
msp.add_line(l2u(*CL[0]),l2u(*CL[1]),dxfattribs={'layer':'C-JALAN','linetype':'CENTER'})
tx('JALAN RAYA  CL +52.575',(CLX+1.2,100),2.5)
tx('JALAN AKSES PABRIK lebar 15.00 m',(185,70),2.5,rot=math.degrees(math.atan2(ux[1],ux[0]))+180)
# dimensi aligned
def dim(p0,p1,off):
    d=msp.add_aligned_dim(p1=l2u(*p0),p2=l2u(*p1),distance=off,dimstyle='EZDXF',dxfattribs={'layer':'A-DIM'},
                          override={'dimtxt':1.5,'dimasz':1.0,'dimdec':2,'dimdsep':ord(',')}); d.render()
dim((P['U0']-2,0),(P['U0']-2,P['V_SB0']),2); dim((P['U0']-2,P['V_SB0']),(P['U0']-2,P['V_SB1']),2)
dim((P['U0']-2,P['V_R0']),(P['U0']-2,P['V_R1']),2); dim((P['U0']-2,P['V_NB0']),(P['U0']-2,P['V_NB1']),2)
dim((0,-6),(P['GSB'],-6),-2); dim((P['GSB'],-6),(P['U0'],-6),-2); dim((P['U0'],-6),(P['U0']+23,-6),-2)
for i in range(6):
    dim(LOC[i],LOC[(i+1)%6],-6 if i in (0,1) else 6)
# kop sederhana di bawah gambar (model space, skala 1:1000 -> 1 mm kertas = 1 m)
E0=min(p[0] for p in UTM)-20; N0=min(p[1] for p in UTM)-95
for (x0,y0,x1,y1) in [(0,0,400,40),(52,0,140,40),(140,0,222,40),(222,0,290,40),(290,0,340,40)]:
    msp.add_lwpolyline([(E0+x0,N0+y0),(E0+x1,N0+y0),(E0+x1,N0+y1),(E0+x0,N0+y1)],close=True,dxfattribs={'layer':'A-KOP'})
for s,(x,y),hh in [('PT SELARAS ADHI PERKASA',(4,24),2.6),('PROYEK:',(55,33),1.6),('GUDANG & REPACKING',(55,28),2.4),('INScom MOJOWIRYO',(55,24),2.4),
                   ('Desa Mojowiryo, Kec. Kemlagi,',(55,14),1.8),('Kab. Mojokerto, Jawa Timur',(55,10.5),1.8),('SITUASI / SITEPLAN',(225,28),2.8),
                   ('SKALA 1:1000 (A3)',(293,28),2.4),('ARS-01',(345,24),6),(f'KDB {KDB*100:.1f}%',(143,30),2.4),(f'KDH {KDH*100:.1f}%',(143,25),2.4),(f'KLB {KLB:.2f}',(143,20),2.4),
                   ('Luas lahan 55.582 m2',(143,12),2.0),('UTM WGS84 Zona 49S (meter)',(225,12),1.8)]:
    msp.add_text(s,dxfattribs={'layer':'A-KOP','height':hh}).set_placement((E0+x,N0+y))
# ---- hatch material + detail atap ----
def H(g,layer,pat,sc,ang=0):
    for gg in getattr(g,'geoms',[g]):
        if gg.geom_type!='Polygon' or gg.area<1: continue
        h=msp.add_hatch(dxfattribs={'layer':layer})
        (h.set_solid_fill() if pat=='SOLID' else h.set_pattern_fill(pat,scale=sc,angle=ang))
        h.paths.add_polyline_path(toU(gg)[:-1],is_closed=True,flags=1)
        for r_ in gg.interiors: h.paths.add_polyline_path([l2u(x,y) for x,y in r_.coords][:-1],is_closed=True)
AZ=math.degrees(math.atan2(ux[1],ux[0]))   # arah u dalam UTM
for x in units:
    g=R(x['u0'],x['u1'],x['v0'],x['v1'])
    if x.get('arsir'): H(g,'H-RUMPUT','SQUARE',0.05); continue
    H(g,'H-ATAP','LINE',1.0,AZ)
    um=(x['u0']+x['u1'])/2; msp.add_line(l2u(um,x['v0']),l2u(um,x['v1']),dxfattribs={'layer':'A-NOK','linetype':'CENTER','ltscale':0.3})
    for uu in (x['u0']+0.6,x['u1']-0.6): msp.add_line(l2u(uu,x['v0']),l2u(uu,x['v1']),dxfattribs={'layer':'A-TALANG'})
    vdoor=x['v1'] if x['blok']=='A' else x['v0']
    pl(R(x['u0']+4,x['u1']-4,vdoor,vdoor+(4 if x['blok']=='A' else -4)),'A-KANOPI')
H(green,'H-RUMPUT','GRASS',0.12)
H(RIGID.difference(built).difference(SALJ),'H-BETON','AR-CONC',0.09)
for gg in getattr(SALJ,'geoms',[SALJ]):
    if gg.area>0.5: pl(gg,'C-SALURAN'); H(gg,'H-AIR','ANSI37',0.3)
H(ASPAL,'H-ASPAL','AR-SAND',0.08)
H(PAVM,'H-PAVING','AR-BRSTD',0.02)
H(PAVMO,'H-PAVING','AR-HBONE',0.02)
H(PEDW,'H-PAVING','AR-BRSTD',0.012)
msp.add_line(l2u(GD,G0),l2u(GD,GS),dxfattribs={'layer':'A-PAGAR','linetype':'DASHED'})
H(CTX['sal'],'H-AIR','AR-RROOF',0.05,AZ+90)
H(CTX['jalan'],'H-ASPAL','AR-SAND',0.12)
for g in [kantor,pos,gardu,util_gwt,util_ipal,musholla,toilet,tumum,mess,genset,tpsb3]: H(g,'H-ATAP-BETON','ANSI31',0.6)
msp.add_line(l2u(GD,G0),l2u(GD,G1),dxfattribs={'layer':'A-PAGAR','linetype':'DASHED'})
pl(GATE_APRON,'A-PERKERASAN')
c=motor.centroid; tx('PARKIR MOTOR +-150',(c.x,c.y),1.2,rot=math.degrees(math.atan2(ux[1],ux[0]))+180)
for gg in getattr(PAVMO,'geoms',[PAVMO]): pl(gg,'A-PARKIR')
for n_,c_,lw_ in [('A-PAGAR',7,50),('A-SALURAN-KELILING',5,18),('A-PEDESTRIAN',8,13),('A-BAWAH-TANAH',7,18)]: doc.layers.add(n_,color=c_,lineweight=lw_)
H(PAGAR,'A-PAGAR','SOLID',1)
for gg in getattr(SAL_K,'geoms',[SAL_K]):
    if gg.area>1: pl(gg,'A-SALURAN-KELILING')
pl(INNER,'A-PEDESTRIAN')
for gg in (gwt_ug,ipal_ug): msp.add_lwpolyline(toU(gg),close=True,dxfattribs={'layer':'A-BAWAH-TANAH','linetype':'DASHED','ltscale':0.2})
# pohon
import numpy as _np
def ptree(u,v,r):
    E,N=l2u(u,v); msp.add_circle((E,N),r,dxfattribs={'layer':'A-POHON'})
    for t in _np.linspace(0,2*math.pi,7)[:-1]: msp.add_line((E,N),(E+0.6*r*math.cos(t),N+0.6*r*math.sin(t)),dxfattribs={'layer':'A-POHON'})
for vv in _np.arange(4,140,8.5):
    if not (P['V_R0']-3<vv<P['V_R1']+3): ptree(2.6,vv,2.3)
for x in units:
    if x.get('arsir'):
        for vv in _np.arange(x['v0']+6,x['v1']-3,11): ptree(x['u0']+6.5,vv,3.0); ptree(x['u1']-6.5,vv+5,3.0)
# logo SAP di kop (solid hatch, lubang = path dalam)
import style as _S
k_=44/692.0; lx0,ly0=E0+4,N0+30
hl=msp.add_hatch(color=7,dxfattribs={'layer':'A-LOGO'}); hl.set_solid_fill(color=7)
for i_,sub in enumerate(_S.SAP_SUBS):
    hl.paths.add_polyline_path([(lx0+px*k_,ly0+(165-py)*k_) for px,py in sub],is_closed=True,flags=1 if i_==0 else 0)
doc.saveas(f'{OUT}/Siteplan_Gudang_Mojowiryo.dxf')
print('saved')
