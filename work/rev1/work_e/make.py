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
import cadlayer as CADL, style as _S0; CADL.wrap_style(_S0)
from geom import *

units, other = build()
OUT='/home/claude/work_e/out'; import os; os.makedirs(OUT,exist_ok=True)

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
HH = Polygon(); ROAD_U = west_u((P['V_R0']+P['V_R1'])/2)           # Rev-29: hammerhead dihapus, jalan pabrik buntu di pagar belakang
jalan_pabrik = R(P['GATE_D'], ROAD_U, P['V_R0'], P['V_R1']).union(HH).intersection(INNER)
SAL_W=0.80                                                      # U-ditch 60x60 + dinding = 0,80 m
SALJ = unary_union([R(P['GATE_D'],ROAD_U,P['V_R0'],P['V_R0']+SAL_W), R(P['GATE_D'],ROAD_U,P['V_R1']-SAL_W,P['V_R1'])])
rear_road = Polygon()
gud = [R(x['u0'],x['u1'],x['v0'],x['v1']) for x in units if not x.get('arsir')]
rth_unit = [R(x['u0'],x['u1'],x['v0'],x['v1']) for x in units if x.get('arsir')]
def fire_lane(x, LMAX=46.0, LW=8.0, TB=6.0):
    """Jalur damkar di jeda: batang 6 m maks 46 m dari jalan pabrik + T putar balik selebar jeda di ujungnya."""
    uc=(x['u0']+x['u1'])/2; L=min(LMAX, x['v1']-x['v0']); LW=min(LW,(x['u1']-x['u0'])-2.0)   # Rev-46: saluran 1 m kiri-kanan, jalur damkar 8 m
    if x['blok']=='A': vs, ve = x['v1'], x['v1']-L
    else:              vs, ve = x['v0'], x['v0']+L
    stem=R(uc-LW/2,uc+LW/2,min(vs,ve),max(vs,ve))
    tb=R(x['u0'],x['u1'],ve,ve+(TB if x['blok']=='A' else -TB))
    return [stem.union(tb)]
k = other['kantor']; kantor = R(*k)
pk = other['parkir']; parkir = R(*pk)
ps = other['pos']; pos = Polygon(ps)
gd = other['gardu']; gardu = R(*gd)
musholla = R(*other['musholla']); toilet = R(*other['toilet']); tumum = R(*other['tumum']); wcn_=other['wcn']; wcn = R(*wcn_); motor = R(*other['motor']); mess = R(*other['mess']) if other.get('mess') else Polygon()
LANE_IN = R(*other['lane_in']); LANE_OUT = Polygon()
# ---- gerbang tunggal: jembatan 8 m + lengkung R2 (12 m di tepi jalan), ceruk kotak 10 m, geser 11 m + swing 1,10 m ----
XS=-3.0; XJ=-10.2; CLX=-6.6                    # tepi jalan raya (3 m dari pagar), tepi luar jalan, as jalan
DV=P['DV']; VC=(P['V_R0']+P['V_R1'])/2; JW=P['JEMB_W']; GD=P['GATE_D']; FR=P['FLARE_R']
JB0,JB1=VC-JW/2,VC+JW/2                        # jembatan 18 m di tepi jalan
TP=0.4                                          # tiang pagar 40/40
TPM=P['TP_MID']; CKS=P['CK_ST']; MW=0.0          # Rev-40: cekungan mulut corong: dari ujung miring naik 2 m (utara/selatan), lurus 2,50 m ke pagar/jembatan
GW=TP+P['GATE_SL']+TPM+P['GATE_SW']+TP          # kelompok gerbang 13,40 m (tiang 40 + geser 11 + tiang 50 + swing 1,10 + tiang 40)
CK0=VC-GW/2; CK1=VC+GW/2                        # mulut corong di garis gerbang
G0=CK0+TP; GS=G0+P['GATE_SL']; SWV0=GS+TPM; SWV1=SWV0+P['GATE_SW']; G1=SWV1
RAIL0=G0-P['GATE_SL']-0.3                       # rel geser lanjut ke selatan (daun simpan ke selatan, di balik dinding pemandu)
E0=E1=None
from shapely.geometry import LineString as _LS, Point as _P2, MultiLineString as _MLS
# ---- zona kantor Rev-28 (relatif thd kantor; u = barat) ----
KU0,KU1,KV0,KV1=k
FENCE_V=83.0+DV                                    # pagar pemisah zona kantor vs jalan pabrik (ganti pos lama)
# Rev-34: zona depan menyempit 23 m (tambah B/A depan) — kantor tetap 15x25, parkir mobil 2 baris + 1 lorong 2 arah, motor di selatan kantor
R1_=(2.5,8.0); AI=(8.0,14.0); R2_=(14.0,19.0)    # Rev-45: strip motor timur 5,5 m | lorong 6 m (2 arah) | baris barat
E0=R1_[0]; AM=None; WK_=(R2_[1],R2_[1])
FU=P['U0']-2.0                                  # pagar pembatas: 2 m dari gudang B1/A1
PKN=(KV0-7.0,KV0-2.0)                           # Rev-65: baris parkir mobil HADAP UTARA di muka kantor (setelah teras 2 m)
DL=(KV0-13.0,KV0-7.0)                           # Rev-65: drop-off 6 m di selatan baris parkir = hardstanding damkar (7–13 m dari muka)
EXU=(KU1-6.0,KU1)                               # jalur keluar 6 m dari drop-off ke apron
AO=EXU
OPEN_IN=AI; OPEN_OUT=AO
NA1=math.floor(min(top_v(u_) for u_ in (AI[0],R2_[1]))*2)/2; NA0=NA1-6.0     # ruang putar (T) di ujung utara lorong
SA0,SA1=FENCE_V,89.5+DV                            # lantai masuk / penghubung selatan
MZ=(R2_[1]+0.6,EXU[0]-0.5,FENCE_V+1.0,DL[0]-1.0)  # (lama) zona selatan kantor
# Rev-44: MOBIL di selatan kantor (2 baris + lorong 6 m apron<->drop-off), MOTOR di strip timur + baris 2 m sisi barat lorong
CR_E=(16.0,21.0); MZA=(21.0,27.0); CR_W=(27.0,32.0); CV0=84.0+DV; CV1=min(101.5,CV0+2.5*math.floor((DL[0]-7.0-CV0)/2.5+1e-6))
MOT_E=(2.5,4.5); MOT_A=(4.5,6.0); MOT_W=(6.0,8.0); MOT_M=(14.0,16.0); MV0,MV1,MVX=90.5+DV,132.5,129.5   # motor timur: baris | lorong 1,5 m searah | baris (bolak-balik)
EAST_AT=os.environ.get('EAST_ATTACH')=='1'
if EAST_AT: MOT_E=(0.12,2.12); MOT_A=(2.12,3.62); MOT_W=(3.62,5.62)            # Rev-55 varian: blok motor menempel pagar timur
K2030='K2030' in os.environ.get('VERSI','').split(',')
if K2030 and EAST_AT:                                                            # Rev-63: kantor 20 m -> lorong & baris utara geser ke timur, selasar >= 1,8 m
    AI=(MOT_W[1],MOT_W[1]+6.0); R2_=(AI[1],AI[1]+5.0); MOT_M=(AI[1],AI[1]+2.0); OPEN_IN=AI
    MZ=(R2_[1]+0.6,EXU[0]-0.5,FENCE_V+1.0,DL[0]-1.0)
    NA1=math.floor(min(top_v(u_) for u_ in (AI[0],R2_[1]))*2)/2; NA0=NA1-6.0
WALK_M=R(MOT_W[1],AI[0],MV0,MVX) if AI[0]-MOT_W[1]>1.0 else Polygon()         # jalan pejalan kaki sisi barat blok motor -> WC utara
def _flare(vs,sgn,r):   # isian lengkung di mulut jembatan (sisi jalan raya)
    sq=R(XS,XS+r,vs-sgn*r if sgn>0 else vs, vs if sgn>0 else vs+r)
    return sq.difference(_P2(XS+r, vs-sgn*r).buffer(r,64))
JEMB = R(XS,0,JB0-MW,JB1+MW).union(_flare(JB0-MW,1,FR)).union(_flare(JB1+MW,-1,FR))     # jembatan 18 m + lengkung R1 = 20 m di tepi jalan
JEMB_K = Polygon()
FENCE_LINE = _MLS([[(GD,GS),(GD,SWV0)],[(GD,SWV1),(GD,CK1),(CKS,JB1),(CKS,JB1+MW),(0,JB1+MW)]+[LOC[2],LOC[3],LOC[4],LOC[5],LOC[0],LOC[1]]+[(0,JB0-MW),(CKS,JB0-MW),(CKS,JB0),(GD,CK0),(GD,G0)],
                   [(GD,CK0),(GD,RAIL0-0.4)],                                         # dinding pemandu / simpan daun geser
                   # Rev-33: pagar zona kantor dihapus
                   [(FU,-1.0),(FU,P['V_R0'])],[(FU,P['V_R1']),(FU,north_v(FU)+1.0)]])   # pagar pembatas gudang | zona depan (jalan pabrik tetap terbuka)
GATE_APRON = Polygon([(0,JB0-MW),(CKS,JB0-MW),(CKS,JB0),(GD,CK0),(GD,CK1),(CKS,JB1),(CKS,JB1+MW),(0,JB1+MW)])   # corong: lurus 2 m (18 m) lalu miring ke 13,40 m = area tunggu
util_gwt = R(*other['pompa']); util_ipal = R(*other['tps']); genset = R(*other['genset']); tpsb3 = R(*other['tpsb3'])
gwt_ug = R(*other['gwt']); ipal_ug = R(*other['ipal'])
# ---- strip keliling 2,5 m (N, S, W) + pagar tembok di batas persil ----
front_cut = R(-1, 2.5, 2.5, top_v(3.0))
STRIP = SITE.difference(INNER).difference(front_cut)
PAGAR = FENCE_LINE.buffer(0.12, cap_style=2, join_style=2).intersection(SITE.buffer(0.2))
SAL_K = SITE.buffer(-0.35, join_style=2).difference(SITE.buffer(-0.90, join_style=2)).intersection(STRIP)
PED = SITE.buffer(-0.90, join_style=2).difference(INNER).intersection(STRIP)
# ---- perkerasan per fungsi ----
built = unary_union(gud+[kantor,pos,gardu,util_gwt,util_ipal,musholla,toilet,tumum,genset,tpsb3,mess,wcn])
SAL_K = SAL_K.difference(built.buffer(0.05)); PED = PED.difference(built)       # Rev-54: strip terpotong bangunan yang menempel pagar
PA      = R(KU0,KU1,DL[0],DL[1])                   # hardstanding damkar 6 x 15 = jalur drop-off muka selatan kantor (2–8 m dari muka)
UPW=max(c_[0] for c_ in pos.exterior.coords)       # Rev-55: muka barat pos (loket)
APRON_P = R(UPW+0.1,FU,P['V_R1'],FENCE_V)               # apron antara jalan pabrik & zona kantor (sampai sisi barat pos)
SPLAY = unary_union([Polygon([(AI[1],DL[0]-6.0),(AI[1]+6.0,DL[0]),(AI[1],DL[0])]),
                     Polygon([(EXU[0],DL[0]-7.0),(EXU[0]-7.0,DL[0]),(EXU[0],DL[0])])])   # serongan sudut (putar damkar ke drop-off)
ROAD    = unary_union([R(AI[0],AI[1],86.3+DV,NA1), R(UPW+0.1,AI[1],SA0,86.3+DV)])                    # lorong 2 arah + mulut masuk (sisi barat pos)
NC      = unary_union([R(AI[0],R2_[1],NA0,NA1),                                           # ruang putar utara
                       R(AI[1],KU1,DL[0],DL[1]), R(EXU[0],EXU[1],FENCE_V,DL[1]), SPLAY])   # drop-off selatan kantor + jalur keluar
RIGID = unary_union([R(P['GSB'],FU,P['V_SB0'],P['V_R0']), R(9.6,P['GSB'],15.0,P['V_R0']), APRON_P,
                     jalan_pabrik, R(P['U0'],umax,P['V_R0'],P['V_R1']), GATE_APRON,
                     ]).intersection(SITE).difference(mess)       # truk + lapis perkerasan damkar
pk = other['parkir']
CAR_AISLE = unary_union([ROAD, NC])
STALL_ROWS=[(R(KU0,KU0+2.5*int((KU1-KU0)/2.5+1e-6),PKN[0],PKN[1]),'u'),(R(R2_[0],R2_[1],DL[1],NA0),'v')]
# Rev-65: blok MOTOR selatan drop-off (bekas baris mobil N-S): lorong penghubung 2,5 m (2 arah) + modul baris 2 | lorong 2,5 (2 arah) | baris 2
MK_A=(FENCE_V+0.5,FENCE_V+3.0); MK_TOP=DL[0]-0.5; MK_U1=EXU[0]-0.5
MK_ROWS=[]; MK_AIS=[R(AI[1],EXU[0],MK_A[0],MK_A[1])]
_u=AI[1]
while _u+6.5<=MK_U1+1e-6:
    MK_ROWS+= [R(_u,_u+2.0,MK_A[1],MK_TOP), R(_u+4.5,_u+6.5,MK_A[1],MK_TOP)]; MK_AIS.append(R(_u+2.0,_u+4.5,MK_A[1],MK_TOP)); _u+=6.5
if _u+4.5<=MK_U1+1e-6: MK_AIS.append(R(_u,_u+2.5,MK_A[1],MK_TOP)); MK_ROWS.append(R(_u+2.5,_u+4.5,MK_A[1],MK_TOP)); _u+=4.5
_spl=SPLAY.buffer(0.5)
MK_ROWS=[g.difference(_spl) for g in MK_ROWS]; MK_ROWS=[g for g in MK_ROWS if g.area>3.0]; MK_AIS=[g.difference(SPLAY) for g in MK_AIS]
# Rev-65: blok MOTOR apron selatan (ganti parkir mobil selatan), baris memanjang T-B, lorong 2 arah 2,5 m
MS_V0=10.5; MS_TOP=22.5+DV; MS_ROWS=[]; MS_AIS=[]
# Rev-66: akses motor selatan lewat tepi PAGAR PEMBATAS: lajur tepi utara jalan pabrik -> zebra -> lajur 2,5 m (2 arah) sepanjang pagar -> lorong blok
MS_LANE=R(FU-2.7,FU-0.2,MS_V0,P['V_R0']); MS_U=(13.5,FU-3.3)
MS_KERB=[R(FU-3.3,FU-2.7,MS_TOP,P['V_R0']), R(MS_U[0],FU-3.3,MS_TOP,MS_TOP+0.6)]        # pot tanaman/kerb pemisah apron truk
ML_N=(P['V_R1']-0.8-2.5,P['V_R1']-0.8); ML_ROAD=R(GD+0.6,FU-0.2,ML_N[0],ML_N[1])      # lajur motor 2,5 m tepi utara jalan pabrik (cat)
MS_ZEBRA=R(FU-2.7,FU-0.2,P['V_R0'],ML_N[0]); MS_PED=R(12.0,MS_U[0],MS_V0,MS_TOP)        # zebra motor & jalan kaki ke WC/musholla
_v=MS_V0
while _v+6.5<=MS_TOP+1e-6:
    MS_ROWS+=[R(MS_U[0],MS_U[1],_v,_v+2.0),R(MS_U[0],MS_U[1],_v+4.5,_v+6.5)]; MS_AIS.append(R(MS_U[0],MS_U[1],_v+2.0,_v+4.5)); _v+=6.5
if _v+4.5<=MS_TOP+1e-6: MS_AIS.append(R(MS_U[0],MS_U[1],_v,_v+2.5)); MS_ROWS.append(R(MS_U[0],MS_U[1],_v+2.5,_v+4.5)); _v+=4.5
SHIFT6=os.environ.get('SHIFT6')=='1'
CPS_ROWS=[]; CPS_AISLE=Polygon()
if SHIFT6:                                                                        # Rev-64: parkir mobil apron selatan (band bebas di bawah lintasan truk)
    _cu1=FU-0.5; _n1=int((_cu1-13.0)/2.5+1e-6)
    CPS_ROWS=[(R(13.0,13.0+2.5*_n1,10.5,15.5),'u'),(R(13.0,23.0,21.5,26.5),'u'),(R(_cu1-10.0,_cu1,21.5,26.5),'u')]
    CPS_AISLE=R(12.0,FU,15.5,21.5)
    pass
PAVM = unary_union([r for r,_ in STALL_ROWS])                                             # stall 2,5 x 5
parkir = PAVM
mo = (MZ[0],MZ[1],MZ[2],MZ[3])
MOTOR_LANE = R(UPW+0.3,UPW+2.3,CK1,86.5+DV)  # lajur motor: swing -> muka loket POS -> sepanjang apron -> parkir motor
_mw=MZ[1]-MZ[0]; MOT_L=[(MZ[0]+2.0,MZ[0]+4.5),(MZ[1]-4.5,MZ[1]-2.0)]                   # 2 lorong 2,5 m
MOTOR_PAD  = Polygon()
MOTOR_IN   = MOTOR_PAD
MOTOR_AISLES=[MOTOR_LANE, R(MOT_A[0],MOT_A[1],86.5+DV,MV1), R(MOT_A[0],MOT_W[1],86.5+DV,MV0), R(MOT_W[0],MOT_W[1],MVX,MV1)]+MK_AIS+MS_AIS
MOT_ROWS=[R(*MOT_E,MV0,MV1), R(*MOT_W,MV0,MVX)]+MK_ROWS+MS_ROWS
PAVMO = unary_union([R(*MOT_E,MV0,MV1), R(*MOT_W,MV0,MVX)]+MK_ROWS+MS_ROWS)
PAVMO = PAVMO.difference(SPLAY.buffer(0.5))
SERVIS = R(0.5,P['GSB'],7.0,10.0).difference(PAGAR.buffer(0.05))                          # jalan servis 3 m ke genset & gardu PLN
_ub=max(x['u1'] for x in units); SERVIS_T = R(_ub,west_inner(13.0),2.5,P['V_R0']).intersection(INNER)   # jalan servis TPS di barat A12
ASPAL = unary_union([CAR_AISLE]+MOTOR_AISLES+[SERVIS,SERVIS_T]).intersection(SITE).difference(PA)   # jalur kendaraan karyawan + servis
RIGID = unary_union([RIGID, PA])
if os.environ.get('SHIFT6')=='1': RIGID = unary_union([RIGID, R(7.4,12.5,28.0,CK0-1.0)])        # Rev-64: perkerasan T3 + lintasan putar
motor = PAVMO
LOBBY = R(KU0,KU1,KV0-2.0,KV0); SELASAR = R(R2_[1],KU0,DL[1],NA1)
JWC = R(wcn_[1],AI[0],MVX,wcn_[3])                                                   # Rev-55: jalan depan WC utara (lorong motor keluar + akses WC)
WALK = unary_union([LOBBY,SELASAR,WALK_M,JWC])                                                                 # teras lobby selatan + selasar timur kantor
DAMKAR_B = PA
PEDW = unary_union([PED, WALK])
def sal_jeda(x):
    """Saluran 1 m kiri-kanan jeda api. Rev-62: bila sumur bor jatuh di saluran, saluran DIBELOKKAN mengitari bak sumur (45°, jarak bebas 30 cm).
    Kembali: (list poligon saluran, info belokan atau None)."""
    from shapely.geometry import LineString as _L0, Point as _Pt0
    J=R(x['u0'],x['u1'],x['v0'],x['v1']); out=[]; info=None
    BOR_=_Pt0(*sumur_pt()) if os.environ.get('SUMUR_JEDA')=='1' else None
    for side,(a0,a1) in (('T',(x['u0'],x['u0']+1.0)),('B',(x['u1']-1.0,x['u1']))):
        band=R(a0,a1,x['v0'],x['v1'])
        if BOR_ is None or not band.buffer(0.9).contains(BOR_) or not J.contains(BOR_): out.append(band); continue
        sg=1 if side=='T' else -1; PAD=1.20; CLR=0.30; HALF=1.50
        ucx=(a0+a1)/2; edge_new=BOR_.x+sg*(PAD/2+CLR); off=(edge_new-(a0 if sg==1 else a1))   # geser saluran menjauhi sumur
        uc2=ucx+off; vs=BOR_.y; dv=abs(off)
        cl=_L0([(ucx,x['v0']-1),(ucx,vs-HALF-dv),(uc2,vs-HALF),(uc2,vs+HALF),(ucx,vs+HALF+dv),(ucx,x['v1']+1)])
        out.append(cl.buffer(0.5,cap_style=2,join_style=2).intersection(J))
        cov=cl.buffer(0.5,cap_style=2,join_style=2).intersection(box(min(ucx,uc2)-1,vs-HALF-dv,max(ucx,uc2)+1,vs+HALF+dv))
        info=dict(side=side,off=off,v0=vs-HALF-dv,v1=vs+HALF+dv,uc=ucx,uc2=uc2,pad=R(BOR_.x-PAD/2,BOR_.x+PAD/2,vs-PAD/2,vs+PAD/2),cover=cov,BOR=BOR_,x=x)
    return out,info
SAL_JEDA = unary_union([g for x in units if x.get('arsir') for g in sal_jeda(x)[0]])   # saluran 1 m kiri-kanan jeda api
paved = unary_union([RIGID, ASPAL, PAVM, PAVMO, PEDW]).difference(built).difference(SAL_K).difference(PAGAR)
green = SITE.difference(built).difference(paved).difference(SAL_K).difference(PAGAR).difference(SAL_JEDA)
apron = RIGID
MAT=os.environ.get('MAT','rigid')            # 'rigid' (beton/aspal) | 'paving' (semua perkerasan paving block)
GB_W=0.60                                     # bobot grass block thd KDH (Permen ATR/BPN 14/2022: grass block 0,60/m², rumput 1,00/m²)
GB=Polygon(); JLANE=Polygon(); GSB_GREEN=Polygon()
if MAT=='paving':
    GSB_GREEN = R(1.0,7.4 if SHIFT6 else 9.6,13.0,CK0-1.0).difference(unary_union([musholla,toilet,tumum,GATE_APRON.buffer(0.3)]))                                        # strip GSB selatan tak dipakai truk -> taman
    RIGID = RIGID.difference(GSB_GREEN); apron = RIGID
    JLANE = unary_union([g for x in units if x.get('arsir') for g in fire_lane(x)]).intersection(unary_union(rth_unit)).difference(SAL_JEDA)
    GB = unary_union([JLANE, PAVM])                                              # grass block: jalur damkar jeda + parkir mobil
    paved = unary_union([RIGID, ASPAL, PAVM, PAVMO, PEDW, JLANE]).difference(built).difference(SAL_K).difference(PAGAR).difference(unary_union(MS_KERB))
    green = SITE.difference(built).difference(paved).difference(SAL_K).difference(PAGAR).difference(SAL_JEDA)

A_SITE = SITE.area
A_GUD = sum(g.area for g in gud)
A_BLD = built.area
A_GRN = green.area
A_PAV = paved.intersection(SITE).area
KDB = A_BLD/A_SITE; KLB = (A_BLD+2*kantor.area)/A_SITE   # kantor 3 lt, mess 1 lt
A_GB = GB.area
KDH = (A_GRN + GB_W*A_GB)/A_SITE if MAT=='paving' else A_GRN/A_SITE
KDH_GB100 = (A_GRN + A_GB)/A_SITE
stats = dict(MAT=MAT,A_GB=A_GB,A_SITE=A_SITE,A_GUD=A_GUD,A_BLD=A_BLD,A_GRN=A_GRN,A_PAV=A_PAV,KDB=KDB,KLB=KLB,KDH=KDH,
             n_unit=len(gud), n_rth=len(rth_unit))
json.dump(stats, open(f'{OUT}/stats.json','w'), indent=1)
print({k:(round(v,3) if isinstance(v,float) else v) for k,v in stats.items()})

# ---------------- konteks luar (saluran, bahu, jalan raya, jembatan) ----------------
CTX = dict(sal=R(-2.7,0,-40,190), bahu=R(XS,-2.7,-40,190), jalan=R(XJ,XS,-40,190),
           jemb=JEMB, jembk=JEMB_K)
CL = [(CLX,-40),(CLX,190)]

# ---------------- simulasi swept path (trailer 40' & damkar) ----------------
import swept as SW
TRUK_L=[14.5,19.5]+([9.5] if os.environ.get('SHIFT6')=='1' else []); TRUK_V=(31.5+DV,50.0+DV); TRUK_UR=32.0; TRUK_Y=67.3+DV
def _M(segs,x=4.0,y=66.5+DV,h=0.0,t2=None,v=SW.SEMI): Pp,H=SW.path(x,y,h,segs); return SW.forward(Pp,H,v,t2_0=t2)
LEAF_ST=R(GD+0.15,GD+0.55,RAIL0,G0); _OBS=unary_union([gardu,genset,PAGAR,LEAF_ST,tumum,musholla,mess,toilet]+gud+[r_.buffer(-0.2) for r_ in MS_ROWS]+MS_KERB+[MS_LANE.buffer(-0.1)]); _PAV=unary_union([paved,jalan_pabrik,CTX['jalan'],JEMB,R(-3,0,JB0,JB1)]).buffer(0.05)
def _cost(qq,vv): s_=SW.swept(qq,vv,step=4); return 20*s_.intersection(_OBS).area+s_.difference(_PAV).area
SIM={}
for k_,uL in zip('ABC',TRUK_L):
    if k_=='C':                                                                 # Rev-66: T3 cari lajur turun & lurus yang tidak menyapu parkir motor selatan
        q=min((_M([('S',14+ur_-30),('R',12,90),('S',st_),('R',(ur_-uL)/2,180),('S',13+(20-st_))],y=TRUK_Y) for ur_ in (30.0,30.5,31.0,31.5,32.0) for st_ in (16.0,17.0,18.0,19.0,20.0)),key=lambda qq:_cost(qq,SW.SEMI))
    else: q=_M([('S',14+TRUK_UR-30),('R',12,90),('S',20),('R',(TRUK_UR-uL)/2,180),('S',13)],y=TRUK_Y)
    F,t1,t2=q[-1]
    best=min(((Rx,pre) for Rx in (12,14,16,18,20) for pre in (0,2,4,6,8)),key=lambda c:_cost(_M(([('S',c[1])] if c[1] else [])+[('R',c[0],90),('S',22)],F[0],F[1],t1,t2),SW.SEMI))
    e=_M(([('S',best[1])] if best[1] else [])+[('R',best[0],90),('S',22)],F[0],F[1],t1,t2)
    SIM[k_]=(q,e)
VD=SW.DAMKAR
def _art(q): return max(abs(((p[1]-p[2]+math.pi)%(2*math.pi))-math.pi) for p in q)
# ---- simulasi area kantor: MPV, truk engkel, damkar (loop searah + drop-off + putar balik di lorong 2) ----
MPV=dict(kind='rigid',L1=2.75,fo=0.90,ro1=1.05,W=1.80)          # Innova ±4,7 m
ENGKEL=dict(kind='rigid',L1=3.35,fo=1.10,ro1=1.75,W=2.00)       # Elf/Canter engkel ±6,2 m
_STALLS=[]
for r_,o_ in STALL_ROWS:
    b_=r_.bounds; n_=int(((b_[2]-b_[0]) if o_=='u' else (b_[3]-b_[1]))/2.5+1e-6)
    for i in range(n_): _STALLS.append(R(b_[0]+i*2.5,b_[0]+(i+1)*2.5,b_[1],b_[3]) if o_=='u' else R(b_[0],b_[2],b_[1]+i*2.5,b_[1]+(i+1)*2.5))
_CARS=lambda ex=None: unary_union([g.buffer(-0.35) for g in _STALLS if g is not ex])
_OBS_N=lambda ex=None: unary_union([built,PAGAR,PAVMO,_CARS(ex)]+gud)
def _costN(qq,vv,ex=None): s_=SW.swept(qq,vv,step=2); return 20*s_.intersection(_OBS_N(ex)).area+s_.difference(_PAV).area
import itertools as _it
def _best(fn,grid,vv,ex=None):
    bb=None
    for g_ in _it.product(*grid):
        q=fn(*g_)
        if q is None: continue
        c_=_costN(q,vv,ex)
        if bb is None or c_<bb[0]: bb=(c_,g_,q)
    return bb
# 1) loop searah: jalan pabrik -> lorong MASUK (timur) -> penghubung utara -> lorong KELUAR / drop-off lobby (sisi kiri) -> keluar
V_ST=80.0+DV
_vd=(DL[0]+DL[1])/2; _ue=(EXU[0]+EXU[1])/2
def _ploop(ui,rr,rd,vv):          # lorong -> belok kanan ke drop-off muka selatan kantor -> belok kanan ke jalur keluar
    a_=_vd-V_ST-rr; b_=(_ue-rd)-(ui+rr); e_=(_vd-rd)-(80.0+DV)
    if min(a_,b_,e_)<0: return None
    Pp,H=SW.path(ui,V_ST,math.pi/2,[('S',a_),('R',rr,90),('S',b_),('R',rd,90),('S',e_)]); return SW.forward(Pp,H,vv)
SIMN={}
_ai=(AI[0]+AI[1])/2; _ao=_ue; _na=(NA0+NA1)/2
for nm,vv in (('MPV',MPV),('ENGKEL',ENGKEL)):
    RG=(5.0,5.5,6.0) if nm=='MPV' else (6.0,6.5,7.0)
    SIMN[nm]=_best(lambda ui,rr,rd,vv=vv:_ploop(ui,rr,rd,vv),[(AI[1]-2.5,AI[1]-2.0,AI[1]-1.5),RG,RG],vv)
# 2) MPV parkir: lorong MASUK -> belok kanan masuk stall baris tengah
_tgt=min([g for g in _STALLS if abs(g.bounds[0]-AI[1])<0.01],key=lambda g:abs(g.bounds[1]-125.0)); _vs=(_tgt.bounds[1]+_tgt.bounds[3])/2
def _stall(ur,r,s2):
    a_=_vs-(88.0+DV)-r
    if a_<0: return None
    Pp,H=SW.path(ur,88.0+DV,math.pi/2,[('S',a_),('R',r,90),('S',s2)]); return SW.forward(Pp,H,MPV)
SIMN['STALL']=_best(_stall,[tuple(AI[0]+d_ for d_ in (0.2,0.6,1.0,1.5,2.0,2.5)),(5.0,5.5,6.0),(0.0,0.5,1.0,1.5,2.0)],MPV,ex=_tgt)
_PK=[g for g in _STALLS if abs(g.bounds[1]-PKN[0])<0.01 and g.bounds[0]>=KU0-0.01]
def _stall2(ux,r,s2):                                       # Rev-65: dari drop-off (arah barat) belok kanan-utara masuk baris hadap utara
    _vd2=(DL[0]+DL[1])/2; a_=(_us2-r)-ux
    if a_<0: return None
    Pp,H=SW.path(ux,_vd2,0.0,[('S',a_),('L',r,90),('S',s2)]); return SW.forward(Pp,H,MPV)
_bst=None
for _tg in _PK:
    _us2=(_tg.bounds[0]+_tg.bounds[2])/2
    _rs=_best(_stall2,[(AI[1]+0.5,AI[1]+1.5,AI[1]+2.5,AI[1]+4.0),(4.5,5.0,5.5,6.0,6.5,7.0),(0.0,0.5,1.0,1.5,2.0,2.5,3.0,3.5)],MPV,ex=_tg)
    if _rs and (_bst is None or _rs[0]<_bst[0][0]): _bst=(_rs,_tg,_us2)
SIMN['STALL2']=_bst[0]; _tgt2=_bst[1]; _us2=_bst[2]
# 3) damkar: dari gerbang masuk jalan pabrik, belok kanan ke lorong KELUAR, berdiri di hardstanding PA (6 x 15), keluar mundur
def _dkP(v0,r1,r2):               # damkar: gerbang geser -> jalan pabrik -> kiri ke jalur keluar -> kiri ke drop-off (hardstanding) muka selatan kantor, sejajar muka
    x0=0.0; a_=_ue-r1-x0
    if a_<0: return None
    s2=(_vd-r2)-(v0+r1)
    if s2<0: return None
    Pp,H=SW.path(x0,v0,0.0,[('S',a_),('L',r1,90),('S',s2),('L',r2,90),('S',max(0.0,(_ue-r2)-(KU0+3.0)))]); return SW.forward(Pp,H,VD)
SIMN['DAMKAR']=_best(_dkP,[tuple(v_+DV for v_ in (64.5,65.5,66.5,67.5,68.5)),(8.0,9.0,10.0,11.0,12.0),(6.5,7.0,7.5,8.0,9.0)],VD)
for nm_,vv_ in (('MPV',MPV),('ENGKEL',ENGKEL),('STALL',MPV),('STALL2',MPV)):
    s_=SW.swept(SIMN[nm_][2],vv_); print(f'SIM-N {nm_} param {SIMN[nm_][1]}: tabrak {s_.intersection(_OBS_N({"STALL":_tgt,"STALL2":_tgt2}.get(nm_))).area:.2f} m2, keluar perkerasan {s_.difference(_PAV).area:.2f} m2')
s_=SW.swept(SIMN['DAMKAR'][2],VD); print(f"SIM-N DAMKAR param {SIMN['DAMKAR'][1]}: tabrak {s_.intersection(_OBS_N()).area:.2f} m2, keluar perkerasan {s_.difference(_PAV).area:.2f} m2")
SWEPT_DRAW=[(SW.swept(SIM['A'][0],SW.SEMI),(0,(4,2))),(SW.swept(SIM['B'][0],SW.SEMI),(0,(4,2))),(SW.swept(SIM['A'][1],SW.SEMI),(0,(2,2))),
]
SWEPT_N=[(SW.swept(SIMN['ENGKEL'][2],ENGKEL),(0,(4,2))),(SW.swept(SIMN['MPV'][2],MPV),(0,(2,1.5))),(SW.swept(SIMN['STALL'][2],MPV),(0,(2,1.5))),(SW.swept(SIMN['STALL2'][2],MPV),(0,(2,1.5)))]+[(SW.swept(SIMN['DAMKAR'][2],VD),(0,(3,2)))]
SWEPT_DRAW+=SWEPT_N
# Rev-66: simulasi MOTOR (±1,9 m) swing -> lajur tepi utara jalan -> zebra -> lajur tepi pagar pembatas -> lorong blok selatan -> slot
MOTOR=dict(kind='rigid',L1=1.30,fo=0.30,ro1=0.30,W=0.80)
_mais=sorted(MS_AIS,key=lambda g:g.bounds[1])[len(MS_AIS)//2]; _mrow=[g for g in MS_ROWS if abs(g.bounds[1]-_mais.bounds[3])<0.01][0]
_mst=R((MS_U[0]+MS_U[1])/2-0.375,(MS_U[0]+MS_U[1])/2+0.375,_mrow.bounds[1],_mrow.bounds[3])
_OBS_M=unary_union([built,PAGAR,LEAF_ST]+gud+MS_KERB+[r_.buffer(-0.2).difference(_mst.buffer(0.3)) for r_ in MS_ROWS]+[R(uL-1.4,uL+1.4,TRUK_V[0],TRUK_V[1]) for uL in TRUK_L])
_PAV_M=unary_union([_PAV,MS_LANE,ML_ROAD,MS_ZEBRA,R(MS_U[1],FU-0.2,MS_V0,MS_TOP)]+MS_AIS+MS_ROWS).buffer(0.05)
def _mpath(r1,r2,r3,dv):
    x0=GD+2.4; v0=(ML_N[0]+ML_N[1])/2; ul=FU-2.05; va=_mais.bounds[3]-dv; us=(_mst.bounds[0]+_mst.bounds[2])/2
    a1=(ul-r1)-x0; sd=(v0-r1)-(va+r2); se=(ul-r2)-(us+r3); si=max(0.0,(_mst.bounds[1]+1.5)-(va+r3))
    if min(a1,sd,se)<0: return None
    Pp,H=SW.path(x0,v0,0.0,[('S',a1),('R',r1,90),('S',sd),('R',r2,90),('S',se),('R',r3,90),('S',si)]); return SW.forward(Pp,H,MOTOR)
_bm=None
for g_ in _it.product((2.0,2.5,3.0),(1.2,1.5,2.0,2.5),(0.9,1.1,1.3,1.5,1.8),(0.65,1.25,1.85)):
    q_=_mpath(*g_)
    if q_ is None: continue
    s_=SW.swept(q_,MOTOR,step=2); c_=20*s_.intersection(_OBS_M).area+s_.difference(_PAV_M).area
    if _bm is None or c_<_bm[0]: _bm=(c_,g_,q_)
SIMM=_bm; s_=SW.swept(SIMM[2],MOTOR)
print(f'SIM-M MOTOR selatan param {SIMM[1]}: tabrak {s_.intersection(_OBS_M).area:.2f} m2, keluar perkerasan {s_.difference(_PAV_M).area:.2f} m2')
SWEPT_DRAW+=[(s_,(0,(1.5,1)))]
if 'C' in SIM: SWEPT_DRAW+=[(SW.swept(SIM['C'][0],SW.SEMI),(0,(4,2))),(SW.swept(SIM['C'][1],SW.SEMI),(0,(2,2)))]
SWEPT_TRACK=[SW.track(SIM['A'][0]),SW.track(SIM['A'][1])]
SWEPT_TAG=['SIM-TRUK']*3+['SIM-TRUK','SIM-MOBIL','SIM-MOBIL','SIM-MOBIL','SIM-DAMKAR','SIM-MOTOR']+(['SIM-TRUK']*2 if 'C' in SIM else [])
if len(SWEPT_TAG)!=len(SWEPT_DRAW): print('WARN SWEPT_TAG',len(SWEPT_TAG),len(SWEPT_DRAW))
for nm,qq,vv in [('A masuk',SIM['A'][0],SW.SEMI),('A keluar',SIM['A'][1],SW.SEMI),('B masuk',SIM['B'][0],SW.SEMI),('B keluar',SIM['B'][1],SW.SEMI)]+([('C masuk',SIM['C'][0],SW.SEMI),('C keluar',SIM['C'][1],SW.SEMI)] if 'C' in SIM else []):
    s_=SW.swept(qq,vv); print(f'SIM {nm}: tabrak {s_.intersection(_OBS).area:.2f} m2, keluar perkerasan {s_.difference(_PAV).area:.2f} m2')

# ======================= PDF =======================
A3=(420/25.4, 297/25.4)
SCALE=1000.0
INK='#111'; GREY='#777'
plt.rcParams['font.family']='DejaVu Sans'

PROYEK_NAMA='PABRIK INSCOM'; PEMILIK_NAMA='INScom'
LEMBAR_OVR={}                                  # override nomor lembar per no. gambar (mis. set layout 01/02)
KERTAS='A3 (420×297)'
def _fit(txt,wmm,fsmax,bold=True):
    n=max(len(l) for l in str(txt).split('\n')); k=0.215 if bold else 0.2
    return max(3.0,min(fsmax,wmm/(n*k)))
@CADL.on('KOP')
def kop_strip(ax,x0,y0,W,H,judul,no,skala,lembar,kertas,f=1.0):
    """kop/title block horizontal, satuan mm pada ax (0..lebar kertas)."""
    import style as S, logo_inscom as LI
    KT_=8.7 if f>1.2 else 0      # Rev.1: teks kop A1 min. 2,2 mm (tinggi huruf besar)
    fr=[0.135,0.205,0.150,0.175,0.140,0.085,0.110]
    xs=[x0]; [xs.append(xs[-1]+W*q) for q in fr]
    ax.add_patch(Rectangle((x0,y0),W,H,fill=False,lw=0.9*f,ec=INK,zorder=20))
    for x in xs[1:-1]: ax.plot([x,x],[y0,y0+H],lw=0.5*f,c=INK,zorder=20)
    def lab(x,y,t): ax.text(x,y,t,fontsize=max(3.9*f,KT_),color='#555',va='top',zorder=21)
    pad=2.2*f; top=y0+H-1.6*f
    # 1 konsultan
    lw_=(xs[1]-xs[0])-2*pad; wl=min(lw_*0.92,H*0.34/0.2385); hh=S.logo(ax,xs[0]+pad,y0+H*0.53,wl)
    ax.text(xs[0]+pad,y0+H*0.40,'PT SELARAS ADHI PERKASA',fontsize=max(_fit('PT SELARAS ADHI PERKASA',lw_,5.4*f),KT_*1.03),weight='bold',va='center',zorder=21)
    ax.text(xs[0]+pad,y0+H*0.24,'Konsultan Perencana\nSipil • Struktur Baja • Arsitektur • ME',fontsize=max(3.8*f,KT_),va='center',color='#333',linespacing=1.3 if f<1.2 else 1.08,zorder=21)
    ax.text(xs[0]+pad,y0+H*0.07,'Rev.1 • 22-12-2026',fontsize=max(3.8*f,KT_),color='#333',va='center',zorder=21)
    # 2 proyek + lokasi
    w2=xs[2]-xs[1]-2*pad
    lab(xs[1]+pad,top,'PROYEK')
    ax.text(xs[1]+pad,y0+H*0.70,PROYEK_NAMA,fontsize=_fit(PROYEK_NAMA,w2,11*f),weight='bold',va='center',zorder=21)
    ax.plot([xs[1],xs[2]],[y0+H*0.52]*2,lw=0.35*f,c=INK,zorder=20)
    lab(xs[1]+pad,y0+H*0.52-1.2*f,'LOKASI')
    ax.text(xs[1]+pad,y0+H*0.36,'Desa Mojowiryo, Kec. Kemlagi, Kab. Mojokerto, Jawa Timur\nUTM 49S  E 649.896 / N 9.179.800 (titik SE)',fontsize=_fit('Desa Mojowiryo, Kec. Kemlagi, Kab. Mojokerto, Jawa Timur',w2,max(4.3*f,KT_),False),va='top',linespacing=1.35 if f<1.2 else 1.12,zorder=21)
    ax.text(xs[1]+pad,y0+H*0.08,f'Luas lahan terukur: {A_SITE:,.0f} m²'.replace(',','.'),fontsize=max(4.2*f,KT_),weight='bold',va='center',zorder=21)
    # 3 pemilik + logo INScom
    w3=xs[3]-xs[2]-2*pad
    lab(xs[2]+pad,top,'PEMILIK / PEMOHON')
    lw3=min(w3*0.70,(H*0.50)/0.52); LI.draw(ax,(xs[2]+xs[3])/2-lw3/2,y0+H*0.30,lw3,z=21)
    ax.text((xs[2]+xs[3])/2,y0+H*0.15,PEMILIK_NAMA,fontsize=7.5*f,weight='bold',ha='center',va='center',zorder=21)
    # 4 judul
    w4=xs[4]-xs[3]-2*pad
    lab(xs[3]+pad,top,'JUDUL GAMBAR')
    _vl=os.environ.get('VER_LABEL','')
    ax.text(xs[3]+pad,y0+H*(0.58 if _vl else 0.50),judul,fontsize=_fit(judul,w4,8.0*f),weight='bold',va='center',linespacing=1.35,zorder=21)
    if _vl: ax.text(xs[3]+pad,y0+H*0.17,'VERSI: '+_vl,fontsize=_fit('VERSI: '+_vl,w4,5.2*f),weight='bold',color='#b03030',va='center',zorder=21)
    # 5 pengesahan
    lab(xs[4]+pad,top,'PENGESAHAN')
    for i,t in enumerate(['DIGAMBAR','DIPERIKSA','DISETUJUI']):
        yy=y0+H*(0.62-i*0.24)
        ax.text(xs[4]+pad,yy,t,fontsize=max(3.6*f,KT_),color='#444',va='bottom',zorder=21)
        ax.plot([xs[4]+pad+14*f,xs[5]-pad],[yy,yy],lw=0.3*f,c=INK,zorder=20)
    # 6 skala + kertas
    w6=xs[6]-xs[5]-2*pad; ym=y0+H*0.42
    ax.plot([xs[5],xs[6]],[ym,ym],lw=0.35*f,c=INK,zorder=20)
    lab(xs[5]+pad,top,'SKALA')
    sk='\n'.join(skala.split(' / ')) if len(skala)>9 else skala
    ax.text((xs[5]+xs[6])/2,(ym+top)/2-1*f,sk,fontsize=_fit(sk,w6,9*f)*(0.9 if '\n' in sk else 1),weight='bold',ha='center',va='center',linespacing=1.15,zorder=21)
    lab(xs[5]+pad,ym-1.2*f,'KERTAS')
    ax.text((xs[5]+xs[6])/2,y0+H*0.16,kertas,fontsize=max(_fit(kertas,w6,5.2*f),KT_),weight='bold',ha='center',va='center',zorder=21)
    # 7 no gambar + lembar
    w7=xs[7]-xs[6]-2*pad
    ax.plot([xs[6],xs[7]],[ym,ym],lw=0.35*f,c=INK,zorder=20)
    lab(xs[6]+pad,top,'NO. GAMBAR')
    ax.text((xs[6]+xs[7])/2,(ym+top)/2-1*f,no,fontsize=_fit(no,w7,14*f),weight='bold',ha='center',va='center',zorder=21)
    lab(xs[6]+pad,ym-1.2*f,'LEMBAR')
    ax.text((xs[6]+xs[7])/2,y0+H*0.16,lembar,fontsize=9*f,weight='bold',ha='center',va='center',zorder=21)

def clip_all(ax):
    for a_ in list(ax.collections)+list(ax.patches)+list(ax.lines)+list(ax.texts):
        a_.set_clip_on(True); a_.set_clip_box(ax.bbox)

def kop(fig, judul, no, skala, lembar):
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,420); ax.set_ylim(0,297); ax.axis('off')
    ax.add_patch(Rectangle((10,8),400,281,fill=False,lw=1.1,ec=INK))
    kop_strip(ax,10,8,400,40,judul,no,skala,LEMBAR_OVR.get(no,lembar),KERTAS)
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

SITE_TXT_OBS=[(-258,-152,163,196),(-153,-93,160,197),(-89,-23,153,197),(-20,-3,158,180),(13.5,21.5,70,122),(-153,-147,-8,-1),(-262,-200,166,180)]   # blok teks atas + utara + callout gerbang (koord. plot)
def sheet_site(pdf, fig=None, rect=None, xlim=(-367,25), ylim=(-36,195), fsk=1.0, legend=True):
    import style as S
    PEN=S.PEN
    own = fig is None
    if own:
        fig=plt.figure(figsize=A3)
        kop(fig,'SITUASI / SITEPLAN\nRENCANA TAPAK','ARS-01','1 : 1000','01 / 07')
        rect=[14/420,52/297,392/420,231/297]
    ax=fig.add_axes(rect)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_aspect('equal'); ax.axis('off')
    if fsk!=1.0:
        _t0=ax.text
        def _tx(*a_,**k_):
            if 'fontsize' in k_: k_['fontsize']=k_['fontsize']*fsk
            return _t0(*a_,**k_)
        ax.text=_tx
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
    S.water(ax,T(CTX['sal']),sp=2.4,c='#b5b5b5')
    ax.add_patch(MPoly(T(CTX['sal']),closed=True,fill=False,ec='#9a9a9a',lw=PEN['hh'],zorder=4))
    c=[l2p(*p) for p in CL]; ax.plot([c[0][0],c[1][0]],[c[0][1],c[1][1]],ls=(0,(14,3,2,3)),c=INK,lw=PEN['h'],zorder=4)
    for key,rr,v0_,v1_ in (('jemb',FR,JB0-MW,JB1+MW),):
        jb=T(CTX[key]); ax.add_patch(MPoly(jb,closed=True,fc='white',ec=INK,lw=PEN['s'],zorder=5))
        S.lines(ax,jb,angle=0,sp=0.9,lw=PEN['hh'],c=S.LIGHT,z=5.1)
        for vv in (v0_,v1_):   # railing
            a=l2p(XS+rr,vv);b=l2p(0,vv); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['b'],zorder=5.2,solid_capstyle='butt')
    # ---- hijau & perkerasan ----
    for g in geoms(green): S.grass(ax,poly_pts(g),sp=4.2,seed=int(g.area)%97,c='#9c9c9c')
    if MAT=='paving':
        for g in geoms(RIGID.difference(built)): S.paving(ax,poly_pts(g),w=3.0,h=1.5,c='#c2c2c2')          # paving K-450 t=10 (truk)
        for g in geoms(ASPAL): S.paving(ax,poly_pts(g),w=1.6,h=0.8,c='#b8b8b8'); S.lines(ax,poly_pts(g),45,2.4,lw=PEN['hh']*0.7,c='#d0d0d0',z=2.1)   # paving K-350 t=8
        for g in geoms(PAVM): S.grassblock(ax,poly_pts(g),sp=0.9,seed=int(g.area)%7)                       # grass block parkir mobil
    else:
        for g in geoms(RIGID.difference(built)): S.concrete(ax,poly_pts(g),sp=3.2,seed=int(g.area)%89,c='#a8a8a8')
        for g in geoms(ASPAL): S.stipple(ax,poly_pts(g),sp=0.42,s=0.10,seed=int(g.area)%83)
        for g in geoms(PAVM): S.paving(ax,poly_pts(g),w=1.0,h=0.5)
    for g in geoms(PAVMO): S.lines(ax,poly_pts(g),angle=45,sp=0.9,lw=PEN['hh']*0.8,c='#cfcfcf',z=2)
    for g in geoms(WALK): S.paving(ax,poly_pts(g),w=1.6,h=0.8)
    for g in geoms(PED): S.lines(ax,poly_pts(g),angle=45,sp=0.55,lw=PEN['hh']*0.8,c='#8a8a8a',z=2.2)   # strip keliling: arsir miring
    # parkir truk: 2 lajur di barat rel geser + simulasi swept path
    for ki,(uL) in enumerate(TRUK_L):
        st=R(uL-1.75,uL+1.75,TRUK_V[0],TRUK_V[1]); ax.add_patch(MPoly(T(st),closed=True,fill=False,ec='#444',lw=PEN['h'],zorder=6))
        ax.text(*l2p(uL,TRUK_V[0]+3),f'T{ki+1}',fontsize=2.6,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.1))
    ax.text(*l2p(np.mean(TRUK_L),(TRUK_V[0]+TRUK_V[1])/2),'PARKIR TRUK',fontsize=3.0,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.2))
    for i_,(sw_,ls_) in enumerate(SWEPT_DRAW):
        with CADL.layer(SWEPT_TAG[i_] if i_<len(SWEPT_TAG) else 'SIM-KENDARAAN'):
            for g_ in geoms(sw_): ax.add_patch(MPoly(T(g_),closed=True,fill=False,ec='#5a5a5a',lw=PEN['hh'],ls=ls_,zorder=6.3))
    with CADL.layer('SIM-TRUK'):
        for tr_ in SWEPT_TRACK: ax.plot(*zip(*[l2p(*c) for c in tr_.coords]),c='#5a5a5a',lw=PEN['hh'],ls=(0,(6,2,1,2)),zorder=6.3)
    # saluran jalan akses (U-ditch + grill) + outlet ke kali
    for g in geoms(SALJ):
        pp=poly_pts(g); ax.add_patch(MPoly(pp,closed=True,fc='white',ec='none',zorder=5.6))
        S.lines(ax,pp,angle=90,sp=0.8,lw=PEN['hh'],c='#c4c4c4',z=5.7)
        ax.add_patch(MPoly(pp,closed=True,fill=False,ec='#9a9a9a',lw=PEN['hh'],zorder=5.8))
    for vv in (P['V_R0']+SAL_W/2, P['V_R1']-SAL_W/2):
        for uu in np.arange(60,ROAD_U-10,60):
            ax.annotate('',xy=l2p(uu-6,vv),xytext=l2p(uu,vv),arrowprops=dict(arrowstyle='-|>',mutation_scale=2.0,lw=PEN['hh'],color='#aaa'),zorder=5.9)
        a=l2p(GD,vv);b=l2p(-1.35,vv); ax.plot([a[0],b[0]],[a[1],b[1]],c='#aaa',lw=PEN['hh'],ls=(0,(3,1.2)),zorder=5.9)
    ax.text(*l2p(-1.5,P['V_R0']+3.0),'outlet Ø60',fontsize=2.0,color='#777',ha='center',va='center',zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.1))
    for g in geoms(ASPAL):   # tepi jalur aspal
        ax.add_patch(PathPatch(S.holed(g,lambda a,b:l2p(a,b)),fill=False,ec=INK,lw=PEN['h'],zorder=5.5))
    # sambungan/dilatasi jalan pabrik tiap 6 m
    for uu in np.arange(P['U0'],umax,6.0):
        a=l2p(uu,P['V_R0']);b=l2p(uu,P['V_R1']); ax.plot([a[0],b[0]],[a[1],b[1]],c=S.LIGHT,lw=PEN['hh'],zorder=2.5)
    a=l2p(P['U0'],70);b=l2p(umax,70); ax.plot([a[0],b[0]],[a[1],b[1]],c=S.LIGHT,lw=PEN['hh'],ls=(0,(6,4)),zorder=2.5)
    # ---- bayangan bangunan ----
    for x in units:
        if not x.get('arsir'): S.shadow(ax,T(R(x['u0'],x['u1'],x['v0'],x['v1'])),dx=0.6,dy=-0.6,fc='#d9d9d9')
    for g in [kantor,pos,gardu,util_gwt,util_ipal,musholla,toilet,tumum,genset,tpsb3,mess,wcn]: S.shadow(ax,T(g),dx=0.6,dy=-0.6,fc='#d9d9d9')
    JEDA_LIST=[]; SAL_INFO=[]
    # ---- gudang: denah atap ----
    for x in units:
        g=R(x['u0'],x['u1'],x['v0'],x['v1']); pts=T(g)
        if x.get('arsir'):
            ax.add_patch(MPoly(pts,closed=True,fc='white',ec='none',zorder=3.5))
            if MAT=='paving':
                S.grass(ax,pts,sp=4.2,seed=x['no'],c='#9c9c9c',z=3.6)
                for lg in fire_lane(x): S.grassblock(ax,T(lg.intersection(g)),sp=1.4,z=3.7,seed=x['no'])
            else: S.grassblock(ax,pts,sp=1.4,z=3.6,seed=x['no'])
            ax.add_patch(MPoly(pts,closed=True,fill=False,ec=INK,lw=PEN['h'],ls=(0,(4,2)),zorder=6))
            for lg in fire_lane(x):
                ax.add_patch(MPoly(T(lg),closed=True,fill=False,ec=INK,lw=PEN['s'],ls=(0,(6,2)),zorder=6.2))
            _sj,_si=sal_jeda(x)
            for sj in _sj:
                pj=T(sj); ax.add_patch(MPoly(pj,closed=True,fc='white',ec='none',zorder=6.05)); S.water(ax,pj,sp=0.35,z=6.06,c='#bbbbbb')
                ax.add_patch(MPoly(pj,closed=True,fill=False,ec=INK,lw=PEN['hh'],zorder=6.07))
            if _si:                                                                          # Rev-62: saluran belok mengitari sumur bor
                for gq in (getattr(_si['cover'],'geoms',None) or [_si['cover']]):
                    pq=T(gq); ax.add_patch(MPoly(pq,closed=True,fc='white',ec=INK,lw=PEN['hh'],zorder=6.08)); S.lines(ax,pq,angle=90,sp=0.18,lw=PEN['hh']*0.7,c='#555',z=6.09)
                pp=T(_si['pad']); ax.add_patch(MPoly(pp,closed=True,fc='#dfe8f3',ec='#1f5fa8',lw=PEN['s'],zorder=6.1))
                SAL_INFO.append(_si)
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
    for g,lab in [(kantor,'KANTOR 3 LT\n'+f'{KU1-KU0:.0f}×{KV1-KV0:.0f}'),(musholla,'MUSHOLLA\n6,5×10'),(toilet,''),(wcn,''),(tumum,'KANTIN\n6,5×15'),(pos,'POS 2 RUANG\n'+f"{pos_geom()['W']:.2f}×{pos_geom()['H']:.2f}".replace('.',',')),(mess,''),(gardu,'GARDU PLN\n5×4'),(util_gwt,'R.POMPA\n4×3'),(util_ipal,'TPS\n4×3'),(genset,'GENSET\n6×4'),(tpsb3,'TPS B3\n5×4')]:
        pts=T(g); ax.add_patch(MPoly(pts,closed=True,fc='white',ec='none',zorder=4))
        S.lines(ax,pts,angle=45,sp=0.8,lw=PEN['hh'],c=S.LIGHT,z=4.1)
        ax.add_patch(MPoly(pts,closed=True,fill=False,ec=INK,lw=PEN['b'],zorder=6))
        ctr=g.centroid
        if lab: ax.text(*l2p(ctr.x,ctr.y),lab,fontsize=(2.2 if lab.startswith(('WC','POS','TOILET','GENSET','GARDU','R.POMPA','TPS')) else 3.0),rotation=(90 if lab.startswith(('MUSHOLLA','KANTIN','POS')) and (g.bounds[3]-g.bounds[1])>(g.bounds[2]-g.bounds[0]) else 0),ha='center',va='center',zorder=8,
                                bbox=dict(fc='white',ec='none',pad=0.4))
    # pos: sekat r. pos / istirahat (sama dengan denah LOD 400)
    _pg=pos_geom(); ax.plot(*zip(l2p(_pg['UW'],_pg['v_part']),l2p(_pg['UE'],_pg['v_part'])),c=INK,lw=PEN['s'],zorder=6.5)
    # mess 5 kamar @3x3
    _ms=other['mess']
    _msv=(_ms[3]-_ms[2])>(_ms[1]-_ms[0])           # mess memanjang utara-selatan (versi tukar)
    for i_ in range(1,5):
        if _msv: vv=_ms[2]+i_*3.0; ax.plot(*zip(l2p(_ms[0],vv),l2p(_ms[1],vv)),c=INK,lw=PEN['s'],zorder=6.5)
        else: uu=_ms[0]+i_*3.0; ax.plot(*zip(l2p(uu,_ms[2]),l2p(uu,_ms[3])),c=INK,lw=PEN['s'],zorder=6.5)
    for i_ in range(5):
        if _msv: ax.text(*l2p((_ms[0]+_ms[1])/2,_ms[2]+1.5+i_*3.0),f'K{i_+1}',fontsize=1.8,ha='center',va='center',zorder=8)
        else: ax.text(*l2p(_ms[0]+1.5+i_*3.0,(_ms[2]+_ms[3])/2),f'K{i_+1}',fontsize=1.8,ha='center',va='center',zorder=8)
    if _msv: ax.text(*l2p(_ms[1]+1.3,(_ms[2]+_ms[3])/2),'MESS 3×15 — 5 kamar @3×3',fontsize=2.4,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.1))
    else: ax.text(*l2p((_ms[0]+_ms[1])/2,_ms[3]+1.3),'MESS 15×3 — 5 kamar @3×3',fontsize=2.4,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.1))
    # sekat dalam WC (pria | wanita) + wudhu
    _wb=other['wcn']; _wm=(_wb[2]+_wb[3])/2
    _tb_=other['toilet']
    for p0,p1 in [((_tb_[0],19.0),(_tb_[1],19.0)),((_wb[0],_wm),(_wb[1],_wm))]:
        ax.plot(*zip(l2p(*p0),l2p(*p1)),c=INK,lw=PEN['s'],zorder=6.5)
    for p0,p1 in [((_tb_[0],16.8),(_tb_[1],16.8)),((_tb_[0],21.2),(_tb_[1],21.2))]:
        ax.plot(*zip(l2p(*p0),l2p(*p1)),c=INK,lw=PEN['hh'],ls=(0,(2,1)),zorder=6.5)
    _b9=[x for x in units if x['blok']=='B' and not x.get('arsir') and abs(x['W']-P['B_MAX'])<0.01 and not R(x['u0'],x['u1'],x['v0'],x['v1']).within(INNER.buffer(0.2))]
    from shapely.ops import nearest_points as _np
    for x in [x for x in units if not R(x['u0'],x['u1'],x['v0'],x['v1']).within(INNER.buffer(0.005))]:
        for c in R(x['u0'],x['u1'],x['v0'],x['v1']).exterior.coords[:-1]:
            dd=SITE.exterior.distance(_Pc(*c))
            if dd>=2.5: continue
            pb=_np(SITE.exterior,_Pc(*c))[0]; nx_,ny_=(c[0]-pb.x)/dd,(c[1]-pb.y)/dd          # normal ke dalam
            pi=(pb.x+nx_*2.5,pb.y+ny_*2.5)                                                     # garis strip dalam
            a0=l2p(pb.x,pb.y); a1=l2p(*c); a2=l2p(*pi)
            ax.plot([a0[0],a2[0]],[a0[1],a2[1]],c=INK,lw=PEN['hh'],zorder=10.5)
            for q in (a0,a1,a2): ax.add_patch(Circle(q,0.35,fc=INK,ec=INK,zorder=10.6))
            fx=-1; ha_='right'; dys=(5,-3,-7.5) if c[0]<120 else (-8,-12,-16)
            ax.annotate(f'sisa strip {dd:.2f} m'.replace('.',','),xy=((a0[0]+a1[0])/2,(a0[1]+a1[1])/2),xytext=(a1[0]+9*fx,a1[1]+dys[0]),fontsize=2.6,zorder=10.7,ha=ha_,
                        arrowprops=dict(arrowstyle='-',lw=PEN['hh'],color=INK),bbox=dict(fc='white',ec='none',pad=0.1))
            ax.annotate(f'masuk strip {2.5-dd:.2f} m'.replace('.',','),xy=((a1[0]+a2[0])/2,(a1[1]+a2[1])/2),xytext=(a1[0]+9*fx,a1[1]+dys[1]),fontsize=2.6,weight='bold',zorder=10.7,ha=ha_,
                        arrowprops=dict(arrowstyle='-',lw=PEN['hh'],color=INK),bbox=dict(fc='white',ec='none',pad=0.1))
            ax.text(a1[0]+9*fx,a1[1]+dys[2],f"sudut {x['blok']}{x['no']} (strip 2,50)",fontsize=2.2,zorder=10.7,ha=ha_,bbox=dict(fc='white',ec='none',pad=0.1))
    # parkir motor: baris stall 2 m sejajar u, lorong 2,5 m ke jalur karyawan
    nmot=0
    for g in geoms(PAVMO):
        ax.add_patch(MPoly(poly_pts(g),closed=True,fill=False,ec='#555',lw=PEN['hh'],zorder=6))
        b_=g.bounds
        for vv in np.arange(b_[1],b_[3]+0.01,0.75):
            a=l2p(b_[0],vv);b2=l2p(b_[2],vv); ax.plot([a[0],b2[0]],[a[1],b2[1]],c='#b0b0b0',lw=PEN['hh']*0.8,zorder=6)
        nmot+=int((b_[3]-b_[1])/0.75+1e-6)
    # blok kendaraan (simulasi okupansi): motor 0,6x1,8 per slot 0,75x2,0
    global N_MOTOR
    N_MOTOR=0
    for g0 in MOT_ROWS:
      for g in geoms(g0.difference(SPLAY.buffer(0.5)) if g0.area>0 else g0):
        b_=g.bounds; ns_=(b_[2]-b_[0])<(b_[3]-b_[1]); nn_=0
        L_=(b_[3]-b_[1]) if ns_ else (b_[2]-b_[0])
        for i_ in range(int(L_/0.75+1e-6)):
            c_=(b_[1] if ns_ else b_[0])+(i_+0.5)*0.75
            st_=R(b_[0]+0.1,b_[2]-0.1,c_-0.3,c_+0.3) if ns_ else R(c_-0.3,c_+0.3,b_[1]+0.1,b_[3]-0.1)
            if not g.buffer(0.01).contains(st_): continue
            nn_+=1; ax.add_patch(MPoly(poly_pts(st_),closed=True,fc='#d4d4d4',ec='#555',lw=PEN['hh']*0.6,zorder=6.2))
        ax.add_patch(MPoly(poly_pts(g),closed=True,fill=False,ec='#444',lw=PEN['hh'],zorder=6.15)); N_MOTOR+=nn_
        cc_=g.centroid; ax.text(*l2p(cc_.x,cc_.y),f'MOTOR ±{nn_}',fontsize=2.2 if ns_ else 1.9,ha='center',va='center',rotation=90 if ns_ else 0,zorder=8,bbox=dict(fc='white',ec='none',pad=0.12))
    for g in geoms(PAVM): ax.add_patch(MPoly(poly_pts(g),closed=True,fill=False,ec='#444',lw=PEN['h'],zorder=6))
    for g in _STALLS:
        ax.add_patch(MPoly(T(g),closed=True,fill=False,ec='#777',lw=PEN['hh'],zorder=6))
        if g is _tgt or g is _tgt2: continue
        b_=g.bounds; cu_=(b_[0]+b_[2])/2; cv_=(b_[1]+b_[3])/2
        if (b_[2]-b_[0])<(b_[3]-b_[1]):                                            # baris arah u (mobil memanjang utara-selatan)
            ax.add_patch(MPoly(poly_pts(R(cu_-0.9,cu_+0.9,cv_-2.3,cv_+2.3)),closed=True,fc='#d4d4d4',ec='#444',lw=PEN['hh']*0.8,zorder=6.2))
            for dv_ in (-0.9,0.8):
                a_=l2p(cu_-0.8,cv_+dv_); b2_=l2p(cu_+0.8,cv_+dv_); ax.plot([a_[0],b2_[0]],[a_[1],b2_[1]],c='#444',lw=PEN['hh']*0.6,zorder=6.3)
            continue
        ax.add_patch(MPoly(poly_pts(R(cu_-2.3,cu_+2.3,cv_-0.9,cv_+0.9)),closed=True,fc='#d4d4d4',ec='#444',lw=PEN['hh']*0.8,zorder=6.2))
        for du_ in (-0.9,0.8):
            a_=l2p(cu_+du_,cv_-0.8); b2_=l2p(cu_+du_,cv_+0.8); ax.plot([a_[0],b2_[0]],[a_[1],b2_[1]],c='#444',lw=PEN['hh']*0.6,zorder=6.3)
    nmob=len(_STALLS); n_s=sum(1 for g in _STALLS if abs(g.bounds[1]-PKN[0])<0.01 and g.bounds[0]>=KU0-0.01); n_n=nmob-n_s
    ax.text(*l2p((KU0+KU1)/2,PKN[0]-0.55),f'MOBIL {n_s} slot hadap utara ↑',fontsize=2.0,ha='center',va='center',zorder=9.45,bbox=dict(fc='white',ec='none',pad=0.08))
    ax.text(*l2p((R2_[0]+R2_[1])/2,124.5),f'MOBIL {n_n} slot',fontsize=2.4,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.15))
    # ---- sirkulasi ----
    @CADL.on('SIM-ALUR')
    def flow(pts,style,lw,z=9.3):
        P_=[l2p(*p) for p in pts]
        for p0,p1 in zip(P_[:-1],P_[1:]):
            ax.annotate('',xy=p1,xytext=p0,arrowprops=dict(arrowstyle='-|>,head_width=0.4,head_length=0.9',mutation_scale=3.2,lw=lw,color=INK,ls=style,shrinkA=0,shrinkB=0),zorder=z)
    ax.text(*l2p((AI[0]+AI[1])/2,122),'LORONG 6 m (2 arah)',fontsize=2.6,ha='center',va='center',rotation=90,zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.15))
    ax.text(*l2p((AO[0]+AO[1])/2,98),'JALUR KELUAR 6 m',fontsize=2.6,ha='center',va='center',rotation=90,zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.15))
    @CADL.on('SIM-ALUR')
    def flow_m(pts,lw=PEN['h'],ls=(0,(1.5,1))):     # garis putus + panah di tengah segmen panjang (tidak menumpuk di gerbang)
        P_=[l2p(*p) for p in pts]; ax.plot(*zip(*P_),c=INK,lw=lw,ls=ls,zorder=9.3)
        for p0,p1 in zip(P_[:-1],P_[1:]):
            L=math.hypot(p1[0]-p0[0],p1[1]-p0[1])
            if L<4: continue
            dx,dy=(p1[0]-p0[0])/L,(p1[1]-p0[1])/L; m=(p0[0]+dx*L*0.55,p0[1]+dy*L*0.55)
            ax.annotate('',xy=(m[0]+dx*0.8,m[1]+dy*0.8),xytext=m,arrowprops=dict(arrowstyle='-|>,head_width=0.4,head_length=0.9',mutation_scale=3.2,lw=lw,color=INK,shrinkA=0,shrinkB=0),zorder=9.35)
    # mobil: loop searah — masuk jalan 6 m (barat) -> lorong 2 / drop-off lobby -> penghubung -> lorong 1 -> keluar jalur karyawan
    _ai=(AI[0]+AI[1])/2; _ao=(AO[0]+AO[1])/2; _na=(NA0+NA1)/2
    _vd=(DL[0]+DL[1])/2; _ue=(EXU[0]+EXU[1])/2
    flow_m([(GD+0.8,66.6+DV),(_ai+1.0,66.6+DV),(_ai+1.0,_vd),(_ue,_vd),(_ue,FENCE_V-1.0),(_ue-3.0,73.6+DV),(GD+0.8,73.6+DV)],lw=PEN['s'],ls=(0,(3,1.5)))
    flow_m([(_ai-1.0,NA0),(_ai-1.0,FENCE_V+2.0)],lw=PEN['h'],ls=(0,(3,1.5)))
    ax.text(*l2p(_ue,80.6+DV),'KELUAR',fontsize=2.4,ha='center',va='center',zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.1))
    ax.text(*l2p((AI[1]+EXU[0])/2,_vd),'DROP-OFF = HARDSTANDING DAMKAR 6×15',fontsize=2.0,ha='center',va='center',zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.1))
    ax.text(*l2p((AI[0]+R2_[1])/2,_na),'RUANG PUTAR',fontsize=2.2,ha='center',va='center',zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.1))
    ax.text(*l2p(FU,40),'PAGAR PEMBATAS (2 m dari gudang)',fontsize=2.4,ha='center',va='center',rotation=90,zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.1))
    ax.text(*l2p(FU,128),'PAGAR PEMBATAS',fontsize=2.2,ha='center',va='center',rotation=90,zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.1))
    ax.text(*l2p(_ai,84.6+DV),'MASUK',fontsize=2.4,ha='center',va='center',zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.1))
    flow_m([(-6,75.95+DV),(UPW+0.9,75.95+DV),(UPW+0.9,88.5+DV),((MOT_A[0]+MOT_A[1])/2,88.5+DV),((MOT_A[0]+MOT_A[1])/2,(MVX+MV1)/2+0.3)],lw=PEN['hh']*1.2)     # motor masuk: swing → loket → lorong motor searah ke utara
    flow_m([((MOT_A[0]+MOT_A[1])/2,(MVX+MV1)/2+0.3),(9.0,(MVX+MV1)/2+0.3),(9.0,86.5+DV),(UPW+1.9,84.0+DV),(UPW+1.9,76.6+DV),(-6,76.6+DV)],lw=PEN['hh']*1.2)      # motor keluar: ujung utara → lorong → loket
    for _g in MK_AIS[1:]:                                                          # Rev-65: lorong motor 2 arah (bolak-balik)
        _b=_g.bounds; _c=(_b[0]+_b[2])/2
        flow_m([(_c-0.55,_b[1]+0.3),(_c-0.55,_b[3]-0.3)],lw=PEN['hh']); flow_m([(_c+0.55,_b[3]-0.3),(_c+0.55,_b[1]+0.3)],lw=PEN['hh'])
    _b=MK_AIS[0].bounds; flow_m([(_b[0]+0.3,_b[1]+0.7),(_b[2]-0.3,_b[1]+0.7)],lw=PEN['hh']); flow_m([(_b[2]-0.3,_b[3]-0.7),(_b[0]+0.3,_b[3]-0.7)],lw=PEN['hh'])
    for _g in MS_AIS:
        _b=_g.bounds; _c=(_b[1]+_b[3])/2
        flow_m([(_b[0]+0.5,_c-0.55),(_b[2]-0.5,_c-0.55)],lw=PEN['hh']); flow_m([(_b[2]-0.5,_c+0.55),(_b[0]+0.5,_c+0.55)],lw=PEN['hh'])
    # Rev-66: akses motor selatan: swing -> lajur tepi utara jalan pabrik -> zebra -> lajur tepi pagar pembatas -> lorong blok
    for g_,lb_ in ((ML_ROAD,None),(MS_LANE,None)):
        pz=T(g_); ax.add_patch(MPoly(pz,closed=True,fill=False,ec=INK,lw=PEN['hh'],ls=(0,(4,2)),zorder=8.55))
    pz=T(MS_ZEBRA); ax.add_patch(MPoly(pz,closed=True,fc='white',ec=INK,lw=PEN['hh'],zorder=8.6)); S.lines(ax,pz,angle=0,sp=1.0,lw=PEN['m'],c=INK,z=8.65)
    for g_ in MS_KERB:
        pz=T(g_); ax.add_patch(MPoly(pz,closed=True,fc='#cfe8bf',ec='#3f7f2a',lw=PEN['hh'],zorder=8.5))
    pz=T(MS_PED); ax.add_patch(MPoly(pz,closed=True,fill=False,ec='#777',lw=PEN['hh'],ls=(0,(1,1)),zorder=8.5))
    ax.text(*l2p((MS_PED.bounds[0]+MS_PED.bounds[2])/2,(MS_V0+MS_TOP)/2),'jalan kaki → WC / musholla',fontsize=1.6,rotation=90,ha='center',va='center',zorder=9.2,bbox=dict(fc='white',ec='none',pad=0.05))
    _lu=(MS_LANE.bounds[0]+MS_LANE.bounds[2])/2
    flow_m([(GD+1.2,ML_N[0]+0.6),(_lu+0.55,ML_N[0]+0.6),(_lu+0.55,MS_V0+0.4)],lw=PEN['hh']*1.2)
    flow_m([(_lu-0.55,MS_V0+0.4),(_lu-0.55,ML_N[1]-0.6),(GD+1.2,ML_N[1]-0.6)],lw=PEN['hh']*1.2)
    ax.text(*l2p(_lu,(MS_TOP+P['V_R0'])/2),'LAJUR MOTOR 2,50 (2 arah) tepi pagar pembatas',fontsize=1.9,rotation=90,ha='center',va='center',zorder=9.25,bbox=dict(fc='white',ec='none',pad=0.06))
    ax.text(*l2p((AI[1]+FU)/2+4.0,(ML_N[0]+ML_N[1])/2),'LAJUR MOTOR 2,50 (cat) → parkir motor selatan',fontsize=1.7,ha='center',va='center',zorder=9.25,bbox=dict(fc='white',ec='none',pad=0.05))
    ax.text(*l2p(_lu,P['V_R0']-1.6),'ZEBRA',fontsize=1.5,ha='center',va='center',zorder=9.3,bbox=dict(fc='white',ec='none',pad=0.04))
    ax.text(*l2p((MS_U[0]+MS_U[1])/2,MS_TOP+0.3),'pot tanaman / kerb pemisah apron truk',fontsize=1.5,ha='center',va='center',zorder=9.3,bbox=dict(fc='white',ec='none',pad=0.04))
    flow([(-8,67+DV),(-2,67+DV),(GD+3,67+DV),(30,67+DV)],'solid',PEN['s']); flow([(30,74+DV),(GD+3,74+DV),(-2,74+DV),(-8,74+DV)],'solid',PEN['s'])
    if False: ax.text(*l2p(21,100),'',fontsize=3.0,ha='center',va='center',rotation=90,zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.2))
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
    # ---- gerbang: geser 11 m (truk & mobil) + swing 1,10 m (motor) — notasi jelas untuk awam ----
    # pintu geser 11 m: daun (posisi tutup) + REL V lanjut ke selatan (daun disimpan di atas rel saat buka)
    a=l2p(GD,G0);b=l2p(GD,GS); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['m'],ls=(0,(4,1.5)),zorder=9)
    RU=GD+0.35; r0=l2p(RU,RAIL0); r1=l2p(RU,GS+0.2); ax.plot([r0[0],r1[0]],[r0[1],r1[1]],c=INK,lw=PEN['s'],zorder=9.1)   # rel
    for vv in np.arange(RAIL0+0.6,GS,1.4):
        p=l2p(RU,vv); ax.plot([p[0]-0.35,p[0]+0.35],[p[1],p[1]],c=INK,lw=PEN['hh'],zorder=9.1)                       # bantalan rel
    ax.add_patch(Rectangle((l2p(RU,RAIL0)[0]-0.3,l2p(RU,RAIL0)[1]-0.3),0.6,0.6,fc=INK,ec=INK,zorder=9.2))           # stopper ujung rel
    st=[l2p(GD+0.15,G0-P['GATE_SL']),l2p(GD+0.55,G0-P['GATE_SL']),l2p(GD+0.55,G0),l2p(GD+0.15,G0)]
    ax.add_patch(MPoly(st,closed=True,fill=False,ec=INK,lw=PEN['hh'],ls=(0,(1.2,1)),zorder=9.15))                   # daun saat buka (tersimpan)
    ax.annotate('',xy=l2p(GD+1.4,G0-6.0),xytext=l2p(GD+1.4,G0-1.0),arrowprops=dict(arrowstyle='-|>',mutation_scale=3.5,lw=PEN['h'],color=INK),zorder=9.2)
    ax.text(*l2p(GD+2.6,G0-5.6),'REL GESER ±22 m',fontsize=2.3,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.1))
    # swing 1,10 m tepat di utara pintu geser: engsel di tiang pojok, daun membuka ke dalam (barat)
    hp=l2p(GD,SWV0)                    # engsel di tiang selatan (bersama pintu geser), daun buka ke dalam ke arah selatan
    ax.add_patch(matplotlib.patches.Arc(hp,2*P['GATE_SW'],2*P['GATE_SW'],theta1=90,theta2=180,lw=PEN['h'],ls=(0,(1,0.8)),zorder=9.6))
    ax.plot(*zip(hp,l2p(GD+P['GATE_SW'],SWV0)),c=INK,lw=PEN['m'],zorder=9.6)
    _g0=l2p(GD,SWV0);_g1=l2p(GD,SWV1); ax.plot([_g0[0],_g1[0]],[_g0[1],_g1[1]],c='white',lw=PEN['xx']*1.6,zorder=9.55,solid_capstyle='butt')   # bukaan pagar
    for q,w in [((GD,G0-TP/2),0.8),((GD,GS+TPM/2),0.9),((GD,SWV1+TP/2),0.5)]:
        ax.add_patch(Rectangle((l2p(*q)[0]-w/2,l2p(*q)[1]-w/2),w,w,fc=INK,ec=INK,zorder=9.7))
    # tag bernomor di gerbang
    def tag(u,v,n,r=1.05):
        p=l2p(u,v); ax.add_patch(Circle(p,r,fc=INK,ec=INK,zorder=9.8)); ax.text(*p,n,fontsize=2.9,color='white',weight='bold',ha='center',va='center',zorder=9.9)
    tag(GD+4.2,65.5+DV,'1'); tag(GD-1.4,74.5+DV,'2',r=0.9)
    ax.text(*l2p(GD/2-0.6,VC-2.2),'AREA TUNGGU\nKONTAINER',fontsize=2.8,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.25))
    # keterangan gerbang (di luar tapak, sisi timur jalan raya) — bahasa awam + dimensi
    def callout(u,v,lines,fs=3.0):
        ax.text(*l2p(u,v),lines,fontsize=fs,rotation=90,ha='center',va='center',linespacing=1.35,zorder=9.9,
                bbox=dict(fc='white',ec=INK,lw=PEN['h'],boxstyle='round,pad=0.5'))
    _gsl=f"{P['GATE_SL']:.2f}".replace('.',','); _gsw=f"{P['GATE_SW']:.2f}".replace('.',',')
    callout(-17.6,96.0+DV,'KETERANGAN GERBANG MASUK\n'
                       f"① PINTU GESER  lebar {_gsl} m  — truk & mobil;\n"
                       '     1 daun di atas REL, digeser ke selatan (rel ±22 m), tinggi 2,40 m\n'
                       f"② PINTU SWING  lebar {_gsw} m, tepat di sebelah pintu geser — khusus MOTOR;\n"
                       '     engsel di tiang selatan, daun buka ke dalam ke arah selatan; lewat muka loket POS (dicek satpam)',fs=2.9)
    # ---- firewall antar unit (bata full + parapet) ----
    for bl in 'AB':
        us=[x for x in units if x['blok']==bl]
        for x0_,x1_ in zip(us[:-1],us[1:]):
            if x0_.get('arsir') or x1_.get('arsir'): continue
            vv1=min(x0_['v1'],x1_['v1']); a=l2p(x0_['u1'],x0_['v0']); b=l2p(x0_['u1'],vv1)
            ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['xx']*1.6,solid_capstyle='butt',zorder=6.8)
    # ---- hidran halaman (jangkauan ±35 m) ----
    HYD=[(uu,P['V_R0']-1.2) for uu in (P['U0']-1.0,110,189.5,260)]+[(uu,P['V_R1']+1.2) for uu in (75,145,225,300)]+[(11.5,13.0),((KU0-1.5,KV0+12.0) if KU0-R2_[1]>3.0 else (KU1+1.0,KV0+4.0))]
    # ---- PJU tenaga surya INScom (showcase) + area uji outdoor ----
    def pju(xy,s=1.0):
        ax.add_patch(Rectangle((xy[0]-0.8*s,xy[1]+0.5*s),1.6*s,0.8*s,fc='white',ec=INK,lw=PEN['hh'],zorder=9.5))
        S.lines(ax,[(xy[0]-0.8*s,xy[1]+0.5*s),(xy[0]+0.8*s,xy[1]+0.5*s),(xy[0]+0.8*s,xy[1]+1.3*s),(xy[0]-0.8*s,xy[1]+1.3*s)],90,0.4*s,c=INK,z=9.55)
        ax.add_patch(Circle(xy,0.45*s,fc=INK,ec=INK,zorder=9.6))
    bnds=sorted(set([x['u0'] for x in units if not x.get('arsir')]+[x['u1'] for x in units]))
    for uu in bnds[::2]:
        if uu<CDS_U-16: pju(l2p(uu,P['V_R0']+1.4)); pju(l2p(uu,P['V_R1']-1.4))
    for vv in list(np.arange(12,58,11))+[110.5,122,134]:
        if not built.buffer(1.2).contains(_Pc(0.9,vv)) and not PAVMO.buffer(0.6).contains(_Pc(0.9,vv)): pju(l2p(0.9,vv))
    ax.text(*l2p(ROAD_U-14,VC),'UJUNG JALAN (BUNTU)\ntruk & damkar putar balik\ndi APRON DEPAN',fontsize=2.6,ha='center',va='center',rotation=90,zorder=9.7,bbox=dict(fc='white',ec=INK,lw=PEN['hh'],pad=0.4))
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
    t=l2p(P['GSB']-1.2,28.0 if SHIFT6 else 36); ax.text(*t,'GSB 12,00 m',rotation=90,fontsize=4.2,ha='left',va='bottom',zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    # ---- label unit ----
    for x in units:
        cu=(x['u0']+x['u1'])/2; cv=(x['v0']+x['v1'])/2; lab=f"{x['blok']}{x['no']}"
        if x.get('arsir'):
            _vl=(x['v1']-28.5) if x['blok']=='A' else (x['v0']+28.5)
            ax.text(*l2p(cu,_vl),f"JEDA API {x['W']:.0f} m × {x['L']:.0f} m\nsaluran 1 + damkar 8 + saluran 1",fontsize=3.0,ha='center',va='center',rotation=90,zorder=10,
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
    ax.text(*l2p(24.0,56.0),'APRON MANUVER TRUK',fontsize=4.6,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.6))
    ax.text(*l2p((jalan_pabrik.bounds[0]+jalan_pabrik.bounds[2])/2,VC),('JALAN AKSES PABRIK  —  16,00 m  (paving K-450 t=10 14,40 + saluran U-ditch 2×0,80)' if MAT=='paving' else 'JALAN AKSES PABRIK  —  16,00 m  (rigid K-350 14,40 + saluran U-ditch 2×0,80)'),fontsize=4.6,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.6))
    for uu in [70,140,250]:
        a=l2p(uu,66.5+DV); b=l2p(uu-8,66.5+DV); ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=PEN['h'],color=INK),zorder=8)
        a=l2p(uu-8,73.5+DV); b=l2p(uu,73.5+DV); ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=PEN['h'],color=INK),zorder=8)
    ax.text(*l2p(CLX-1.2,100),'JALAN RAYA   CL +52,575',fontsize=4.6,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.4))
    for vv_ in (19.0,118.0): ax.text(*l2p(-1.35,vv_),'SUNGAI / KALI  lebar '+f"{-CTX['sal'].bounds[0]:.2f}".replace('.',',')+' m  •  pagar tembok di tepi sungai (jarak 0,00)',fontsize=2.4,ha='center',va='center',rotation=90,zorder=8.8,bbox=dict(fc='white',ec='none',pad=0.15))
    # Rev-53: notasi PAGAR BATAS (tembok keliling) — label + panah ke garis pagar
    def _plab(txt_pt,tip,rot):
        ax.annotate('PAGAR BATAS (TEMBOK)',xy=l2p(*tip),xytext=l2p(*txt_pt),fontsize=2.4,weight='bold',rotation=rot,ha='center',va='center',zorder=10,
                    arrowprops=dict(arrowstyle='-|>',mutation_scale=4,lw=PEN['hh'],color=INK),bbox=dict(fc='white',ec='none',pad=0.15))
    _plab((-5.2,136.0),(0.0,131.0),90); _plab((60.0,-2.4),(52.0,0.0),0)
    _wv=150.0; _plab((west_u(_wv)+3.2,_wv),(west_u(_wv-6.0),_wv-6.0),90)
    ax.text(*l2p(-1.35,JB0-16),'JEMBATAN '+f'{JW+2*MW:.2f}'.replace('.',',')+' + lengkung R'+f'{FR:.0f}'+' ('+f'{JW+2*MW+2*FR:.2f}'.replace('.',',')+')',fontsize=2.6,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    # ---- strip keliling: pagar tembok + saluran + pedestrian ----
    for g in geoms(PAGAR): ax.add_patch(PathPatch(S.holed(g,lambda a,b:l2p(a,b)),fc=INK,ec=INK,lw=PEN['hh'],zorder=8.6))
    for g in geoms(SAL_K):
        S.water(ax,poly_pts(g),sp=0.3,z=7.5,c='#bbbbbb')
        ax.add_patch(PathPatch(S.holed(g,lambda a,b:l2p(a,b)),fill=False,ec=INK,lw=PEN['hh'],zorder=7.6))
    ib=[l2p(*c) for c in INNER.exterior.coords]
    ax.add_patch(MPoly(ib,closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=7.6))
    for g in [gwt_ug,ipal_ug]:
        ax.add_patch(MPoly(T(g),closed=True,fill=False,ec=INK,lw=PEN['h'],ls=(0,(2.5,1.5)),zorder=8))
    ax.text(*l2p(24.0,MS_TOP+1.3),'GWT HYDRANT (bawah tanah, di bawah parkir motor)',fontsize=2.2,ha='center',va='center',zorder=8.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(ipal_ug.centroid.x,ipal_ug.bounds[1]+1.0),'IPAL (bwh tanah)',fontsize=2.2,ha='center',va='center',zorder=8.5,bbox=dict(fc='white',ec='none',pad=0.15))
    ax.text(*l2p(255,-1.2),'STRIP 2,50 m : PAGAR TEMBOK + SALURAN + PEDESTRIAN',fontsize=3.2,ha='center',va='center',zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.2))
    # tanda potongan A (strip selatan) -> ARS-03
    for uu,sgn in ((150,1),):
        a=l2p(uu,-4.5); b=l2p(uu,5.0)
        ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['s'],ls=(0,(10,2,2,2)),zorder=9.7)
        for q in (a,b):
            ax.add_patch(Circle(q,2.2,fc='white',ec=INK,lw=PEN['h'],zorder=9.8)); ax.text(*q,'A',fontsize=3.6,ha='center',va='center',weight='bold',zorder=9.9)
        ax.text(b[0]+3.2,b[1],'ARS-03',fontsize=2.8,va='center',zorder=9.9)
    # elevasi titik
    for (uu,vv,txt) in [(20,70+DV,'+53,075'),(130,58+DV,'±0,00 = +53,075'),(CLX,-25,'CL +52,575')]:
        p_=l2p(uu,vv); ax.plot(*p_,marker='v',ms=2.2,c=INK,zorder=9); ax.text(p_[0]+1.5,p_[1]+0.4,txt,fontsize=3.4,zorder=9)
    # ---- dimensi batas (data ukur) — Rev-50: garis dimensi di LUAR batas, garis bantu + tick, teks di posisi bebas ----
    sides=[('349,181',0,1,4.5),('142,370',1,2,min(23.5,xlim[1]-1.2)),('264,457',2,3,1.8),('16,338',3,4,2.6),('74,532',4,5,3.2),('187,989',5,0,6.0)]
    cen=np.array(SITE.centroid.coords[0])
    for txt,i,j,off in sides:
        a=np.array(LOC[i]);b=np.array(LOC[j]); dv=b-a; L_=np.linalg.norm(dv); t_=dv/L_; n=np.array([-dv[1],dv[0]])/L_
        if SITE.contains(_Pc(*((a+b)/2+n*0.5))): n=-n          # normal ke LUAR (aman untuk sisi cekung)
        p0=a+n*off; p1=b+n*off
        for q_,e_ in ((a,p0),(b,p1)): ax.plot(*zip(l2p(*(q_+n*0.8)),l2p(*(e_+n*1.2))),c=INK,lw=PEN['hh'],zorder=9.4)   # garis bantu
        A_=np.array(l2p(*p0)); B_=np.array(l2p(*p1)); ax.plot([A_[0],B_[0]],[A_[1],B_[1]],c=INK,lw=PEN['h'],zorder=9.4)
        ang_r=math.atan2(B_[1]-A_[1],B_[0]-A_[0])
        for q in (A_,B_): ax.plot([q[0]-1.2*math.cos(ang_r+math.pi/4),q[0]+1.2*math.cos(ang_r+math.pi/4)],[q[1]-1.2*math.sin(ang_r+math.pi/4),q[1]+1.2*math.sin(ang_r+math.pi/4)],c=INK,lw=PEN['s'],zorder=9.45)
        ang=math.degrees(ang_r); ang = ang-180 if ang>90 else (ang+180 if ang<-90 else ang)
        lab=f'BATAS {txt} m'; wl=len(lab)*0.95+1.5; best=None
        for tt in (0.5,0.4,0.6,0.3,0.7,0.22,0.78,0.15,0.85):
            c_=A_+(B_-A_)*tt; hw=abs(math.cos(ang_r))*wl/2+abs(math.sin(ang_r))*1.4; hh=abs(math.sin(ang_r))*wl/2+abs(math.cos(ang_r))*1.4
            if all(c_[0]+hw<o[0] or c_[0]-hw>o[1] or c_[1]+hh<o[2] or c_[1]-hh>o[3] for o in SITE_TXT_OBS) and xlim[0]+2<c_[0]-hw and c_[0]+hw<xlim[1]-2:
                best=c_; break
        if best is None: best=A_+(B_-A_)*0.5
        ax.text(best[0],best[1],lab,fontsize=3.8,ha='center',va='center',rotation=ang,weight='bold',zorder=10,bbox=dict(fc='white',ec='none',pad=0.25))
    @CADL.on('DIMENSI')
    def dimline(p0,p1,txt,fs=3.6):
        a=l2p(*p0);b=l2p(*p1)
        ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=9)
        ang=math.atan2(b[1]-a[1],b[0]-a[0])
        for q in (a,b):  # tick 45°
            ax.plot([q[0]-0.9*math.cos(ang+math.pi/4),q[0]+0.9*math.cos(ang+math.pi/4)],[q[1]-0.9*math.sin(ang+math.pi/4),q[1]+0.9*math.sin(ang+math.pi/4)],c=INK,lw=PEN['f'],zorder=9)
        m=((a[0]+b[0])/2,(a[1]+b[1])/2); d=math.degrees(ang); d = d-180 if d>90 else (d+180 if d<-90 else d)
        ax.text(m[0],m[1],txt,fontsize=fs,ha='center',va='center',rotation=d,zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    # ---- Rev-63: dimensi sungai / kali di sisi timur (lebar, jarak pagar, panjang sepanjang batas) ----
    _vS0,_vN1=LOC[1][1],LOC[2][1]; _vb0,_vb1=JB0-MW-FR,JB1+MW+FR; _ws=-CTX['sal'].bounds[0]
    for _vv in (4.0,138.5):
        dimline((-_ws,_vv),(0,_vv),f'{_ws:.2f}'.replace('.',','),fs=1.7); dimline((XS,_vv),(-_ws,_vv),f'{-_ws-XS:.2f}'.replace('.',','),fs=1.3)
    _us=XS+0.15
    dimline((_us,_vS0),(_us,_vb0),'sungai '+f'{_vb0-_vS0:.2f}'.replace('.',','),fs=1.8)
    dimline((_us,_vb1),(_us,_vN1),'sungai '+f'{_vN1-_vb1:.2f}'.replace('.',','),fs=1.8)
    dimline((XJ+0.9,_vS0),(XJ+0.9,_vN1),'panjang sungai sepanjang batas timur '+f'{_vN1-_vS0:.2f}'.replace('.',',')+' (dilintasi jembatan '+f'{_vb1-_vb0:.2f}'.replace('.',',')+')',fs=1.8)
    for x in JEDA_LIST:
        uc=(x['u0']+x['u1'])/2; L=min(46.0,x['v1']-x['v0']); sg=-1 if x['blok']=='A' else 1; LWj=min(8.0,(x['u1']-x['u0'])-2.0); hw=LWj/2
        vs=x['v1'] if x['blok']=='A' else x['v0']; ve=vs+sg*L; vt=ve+sg*6.0
        dimline((x['u1']-1.0,vs),(x['u1']-1.0,ve),'46,00 maks',fs=2.6)
        dimline((x['u0'],vt+sg*1.2),(x['u1'],vt+sg*1.2),f"{x['u1']-x['u0']:.2f}".replace('.',','),fs=2.6)
        _sw=f"{(x['u1']-x['u0']-LWj)/2:.2f}".replace('.',',')
        dimline((x['u0'],vs+sg*8),(uc-hw,vs+sg*8),_sw,fs=1.9); dimline((uc-hw,vs+sg*8),(uc+hw,vs+sg*8),f'{LWj:.2f}'.replace('.',','),fs=2.4); dimline((uc+hw,vs+sg*8),(x['u1'],vs+sg*8),_sw,fs=1.9)
        for us_ in (x['u0']+0.5,x['u1']-0.5):
            ax.text(*l2p(us_,vs+sg*38),'SALURAN 1,00',fontsize=1.7,ha='center',va='center',rotation=90,zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.05))
        ax.text(*l2p(uc,ve+sg*1.2),'T PUTAR BALIK',fontsize=2.7,ha='center',va='center',weight='bold',zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.15))
        ax.text(*l2p(uc,vs+sg*12),f'JALUR DAMKAR\n{LWj:.0f} m',fontsize=2.4,ha='center',va='center',zorder=9.6,bbox=dict(fc='white',ec='none',pad=0.15))
        # manuver 3 titik: maju -> mundur ke lengan -> maju keluar
        p0=l2p(uc+1.2,ve+sg*5); p1=l2p(x['u1']-1.5,ve+sg*1.5); p2=l2p(uc-1.2,ve-sg*6)
        ax.annotate('',xy=p1,xytext=p0,arrowprops=dict(arrowstyle='-|>',mutation_scale=3,lw=PEN['h'],color=INK,connectionstyle='arc3,rad=%.2f'%(0.4*sg)),zorder=9.7)
        ax.annotate('',xy=p2,xytext=p1,arrowprops=dict(arrowstyle='-|>',mutation_scale=3,lw=PEN['h'],color=INK,ls=(0,(2,1)),connectionstyle='arc3,rad=%.2f'%(0.4*sg)),zorder=9.7)
    U4=P['U0']-1.0
    dimline((U4,0),(U4,P['V_SB0']),'2,5',fs=2.8); dimline((U4,P['V_SB0']),(U4,P['V_SB1']),f"{P['V_SB1']-P['V_SB0']:.2f}".replace('.',','))
    dimline((U4,P['V_R0']),(U4,P['V_R1']),'16,00'); _b1=[x for x in units if x['blok']=='B'][0]; dimline((P['U0']+1.5,P['V_NB0']),(P['U0']+1.5,_b1['v1']),f"{_b1['v1']-_b1['v0']:.2f}".replace('.',','))
    for x in [x for x in units if x['blok']=='A'][:6]:
        dimline((x['u0'],-9),(x['u1'],-9),f"{x['u1']-x['u0']:.2f}".replace('.',','))
    dimline((0,-9),(P['GSB'],-9),'12,00'); dimline((P['GSB'],-9),(P['U0'],-9),f"{P['U0']-P['GSB']:.2f}".replace('.',','))
    dimline((k[0],k[3]+1.5),(k[1],k[3]+1.5),f'{k[1]-k[0]:.2f}'.replace('.',','),fs=2.6); dimline((k[1],k[3]+1.5),(FU,k[3]+1.5),'2,00',fs=2.0); dimline((FU,k[3]+1.5),(P['U0'],k[3]+1.5),'2,00',fs=2.0)
    dimline((FU,30.0),(P['U0'],30.0),'2,00',fs=2.0)
    dimline((k[1]+1.0,k[2]),(k[1]+1.0,k[3]),f'{k[3]-k[2]:.2f}'.replace('.',','),fs=2.6)
    for a_,b_ in (AI,AO): dimline((a_,104.0+DV),(b_,104.0+DV),f'{b_-a_:.2f}'.replace('.',','),fs=2.2)
    for a_,b_,t_ in ((MOT_E[0],MOT_E[1],'2,00'),(MOT_A[0],MOT_A[1],'1,50'),(MOT_W[0],MOT_W[1],'2,00')): dimline((a_,94.0+DV),(b_,94.0+DV),t_,fs=1.5)
    if not WALK_M.is_empty: ax.text(*l2p((MOT_W[1]+AI[0])/2,110.0),'JALAN PEJALAN KAKI '+f'{AI[0]-MOT_W[1]:.2f}'.replace('.',','),fontsize=1.7,ha='center',va='center',rotation=90,zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.08))
    ax.text(*l2p((wcn_[1]+AI[0])/2+0.9,wcn_[2]+2.0),'JALAN\nDEPAN\nWC',fontsize=1.7,ha='center',va='center',zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.08))
    ax.text(*l2p((MOT_A[0]+MOT_A[1])/2,121.0),'LORONG MOTOR 1,5 m (searah)',fontsize=1.7,ha='center',va='center',rotation=90,zorder=9.4,bbox=dict(fc='white',ec='none',pad=0.08))
    _mk=sorted(set([round(c_,2) for g in MK_ROWS+MK_AIS[1:] for c_ in (g.bounds[0],g.bounds[2])]))
    for a_,b_ in zip(_mk[:-1],_mk[1:]): dimline((a_,MK_A[0]-0.25),(b_,MK_A[0]-0.25),f'{b_-a_:.2f}'.replace('.',','),fs=1.3)
    _ms=sorted(set([round(c_,2) for g in MS_ROWS+MS_AIS for c_ in (g.bounds[1],g.bounds[3])]))
    for a_,b_ in zip(_ms[:-1],_ms[1:]): dimline((MS_U[1]-1.0,a_),(MS_U[1]-1.0,b_),f'{b_-a_:.2f}'.replace('.',','),fs=1.3)
    dimline((KU1+0.9,PKN[0]),(KU1+0.9,PKN[1]),'5,00',fs=1.5); dimline((KU1+0.9,DL[0]),(KU1+0.9,DL[1]),'6,00',fs=1.5); dimline((KU1+0.9,PKN[1]),(KU1+0.9,KV0),'2,00',fs=1.3)
    # ---- ukuran WC / toilet / wudhu ----
    _f=lambda x: f'{x:.2f}'.replace('.',',')
    tb=other['toilet']
    _cut=[tb[2],16.8,19.0,21.2,tb[3]]
    for a_,b_ in zip(_cut[:-1],_cut[1:]): dimline((tb[1]+0.9,a_),(tb[1]+0.9,b_),_f(b_-a_),fs=1.8)
    dimline((tb[1]+2.2,tb[2]),(tb[1]+2.2,tb[3]),_f(tb[3]-tb[2]),fs=2.0)
    for (vv,tx) in [((tb[2]+16.8)/2,'WC PRIA\n2 bilik 1,50×1,80'),((16.8+19.0)/2,'WUDHU PRIA\n6,50×2,20'),((19.0+21.2)/2,'WUDHU WANITA\n6,50×2,20'),((21.2+tb[3])/2,'WC WANITA\n2 bilik 1,50×1,80')]:
        ax.text(*l2p((tb[0]+tb[1])/2,vv),tx,fontsize=1.6,ha='center',va='center',zorder=8.2,bbox=dict(fc='white',ec='none',pad=0.05))
    wb=other['wcn']; wm=(wb[2]+wb[3])/2; dimline((wb[1]+0.6,wb[2]),(wb[1]+0.6,wb[3]),_f(wb[3]-wb[2]),fs=1.9); dimline((wb[0],wb[2]-0.6),(wb[1],wb[2]-0.6),_f(wb[1]-wb[0]),fs=1.9)
    for (vv,tx) in [((wb[2]+wm)/2,'WC PRIA\n2 bilik\n1,50×1,80'),((wm+wb[3])/2,'WC WANITA\n2 bilik\n1,50×1,80')]:
        ax.text(*l2p((wb[0]+wb[1])/2,vv),tx,fontsize=1.5,ha='center',va='center',zorder=8.2,bbox=dict(fc='white',ec='none',pad=0.03))
    # ---- jalan servis ----
    dimline((P['GSB']-0.3,7.0),(P['GSB']-0.3,10.0),'3,00',fs=2.0)
    ax.text(*l2p(6.5,8.5),'JALAN SERVIS',fontsize=1.9,ha='center',va='center',zorder=8.3,bbox=dict(fc='white',ec='none',pad=0.05))
    _tb=other['tpsb3']; _tp=other['tps']
    ax.text(*l2p((_ub+west_inner(30.0))/2,35.0),'JALAN SERVIS TPS',fontsize=2.4,ha='center',va='center',rotation=90,zorder=8.3,bbox=dict(fc='white',ec='none',pad=0.1))
    dimline((_ub,_tb[2]-0.6),(_tb[0],_tb[2]-0.6),_f(_tb[0]-_ub),fs=1.8); dimline((_tb[0],_tb[2]-0.6),(_tb[1],_tb[2]-0.6),_f(_tb[1]-_tb[0]),fs=1.8)
    # ---- Rev-49: sisa belakang/samping gudang -> strip: highlight + luas + dimensi tepi (gudang->strip | strip) ----
    def _hl(g_,A_,rot=0,clip=None):
        for gg_ in geoms(g_):
            if gg_.area<0.5: continue
            ax.add_patch(PathPatch(S.holed(gg_,lambda a,b:l2p(a,b)),fc='#cfe8bf',ec='#3f7f2a',lw=PEN['hh'],alpha=0.8,zorder=5.6))
            S.lines(ax,[l2p(*c) for c in gg_.exterior.coords],angle=45,sp=0.75,lw=PEN['hh']*0.55,c='#5f9a48',z=5.65)          # arsir miring halftone
        from shapely.ops import polylabel as _pl
        gl_=g_.intersection(clip) if clip is not None and not g_.intersection(clip).is_empty else g_
        _gm=gl_ if gl_.geom_type=='Polygon' else max([q for q in getattr(gl_,'geoms',[gl_]) if q.geom_type=='Polygon'],key=lambda q:q.area); rp=_pl(_gm,tolerance=0.3)
        if A_<15 and rot==0:    # sisa kecil: tulis di strip (tidak menimpa dimensi)
            rx_=clip.bounds[2]-1.5 if clip is not None else rp.x-5.0; ax.text(*l2p(rx_,top_v(rx_)+1.25),f'sisa {A_:.0f} m²',fontsize=1.8,weight='bold',color='#2e5e1f',ha='center',va='center',zorder=10.2,bbox=dict(fc='white',ec='none',pad=0.05))
        else: ax.text(*l2p(rp.x,rp.y),f'{A_:.0f} m²'.replace(',','.'),fontsize=2.1,weight='bold',color='#2e5e1f',ha='center',va='center',rotation=rot,zorder=10.2,bbox=dict(fc='white',ec='none',pad=0.08))
    for x in units:
        if x['blok']!='B': continue
        if x.get('arsir'):
            uc=x['u0']+4.0; tv=top_v(uc); nv=north_v(uc); dimline((uc,tv),(uc,nv),_f(nv-tv),fs=2.1); continue
        lo_=INNER.intersection(R(x['u0'],x['u1'],x['v1'],x['v1']+80)); _Wd=x['u1']-x['u0']
        if lo_.area>=0.5: _hl(lo_,lo_.area,clip=R(x['u0']+0.25*_Wd,x['u1']-0.25*_Wd,x['v1'],x['v1']+80))
        _shared=any(abs(z['u1']-x['u0'])<0.05 and z['blok']=='B' and not z.get('arsir') for z in units)
        for uu_,on_ in ((x['u0']+0.9,not _shared),(x['u1']-0.9,True)):
            if not on_: continue
            tv=top_v(uu_); nv=north_v(uu_)
            if tv-x['v1']>0.5: dimline((uu_,x['v1']),(uu_,tv),_f(tv-x['v1']),fs=1.9)
            if x['v1']-tv>0.05:                                                       # Rev-65: unit masuk strip -> dimensi masuk + sisa strip
                dimline((uu_+1.4,tv),(uu_+1.4,x['v1']),'masuk '+_f(x['v1']-tv),fs=1.5); dimline((uu_,x['v1']),(uu_,nv),'sisa strip '+_f(nv-x['v1']),fs=1.5)
            else: dimline((uu_,max(tv,x['v1'])),(uu_,nv),_f(nv-max(tv,x['v1'])),fs=1.9)
        if any(x['v1']-top_v(uu_)>0.05 for uu_ in (x['u0']+0.9,x['u1']-0.9)):
            ax.text(*l2p((x['u0']+x['u1'])/2,x['v1']-4.0),f"{x['blok']}{x['no']} = {x['v1']-x['v0']:.2f} m".replace('.',',')+'\nMASUK STRIP',fontsize=2.2,weight='bold',color='#b22222',ha='center',va='center',zorder=10.3,bbox=dict(fc='white',ec='#b22222',lw=PEN['hh'],pad=0.25))
    for x in [max([x for x in units if x['blok']==b_],key=lambda z:z['u1']) for b_ in 'AB']:
        if x.get('arsir'): continue
        lo_=INNER.intersection(R(x['u1'],x['u1']+80,x['v0'],x['v1'])).difference(built); _Lv=x['v1']-x['v0']
        _cl=R(x['u1'],x['u1']+80,x['v0']+0.62*_Lv,x['v1']-0.1*_Lv) if x['blok']=='A' else R(x['u1'],x['u1']+80,x['v0']+0.3*_Lv,x['v1']-0.3*_Lv)
        _hl(lo_,lo_.area,rot=90,clip=_cl)
        for vv_ in ((14.5 if x['blok']=='A' else x['v0']+1.2),x['v1']-1.2):
            wi=west_inner(vv_); wb_=west_u(vv_)
            if wi-x['u1']>0.5: dimline((x['u1'],vv_),(wi,vv_),_f(wi-x['u1']),fs=1.9)
            dimline((max(wi,x['u1']),vv_),(wb_,vv_),_f(wb_-max(wi,x['u1'])),fs=1.9)
    for x in [x for x in units if x['blok']=='A' and not x.get('arsir')][::3]:
        uc=x['u1']-4.0; dimline((uc,0.0),(uc,x['v0']),_f(x['v0']),fs=2.3)
    # ---- Rev-53: jarak bangunan penunjang -> pagar batas (sisi <= 6 m dari batas) ----
    for g_,nm_ in [(musholla,'mus'),(toilet,'wc'),(tumum,'kantin'),(util_gwt,'pompa'),(genset,'genset'),(gardu,'gardu'),(mess,'mess'),(wcn,'wcn'),(util_ipal,'tps'),(tpsb3,'tpsb3')]:
        if g_.is_empty: continue
        b0,c0,b1,c1=g_.bounds; um_=(b0+b1)/2; vm_=(c0+c1)/2
        cand=[('E',b0-0.0,((0.0,vm_),(b0,vm_))),('S',c0,((um_,0.0),(um_,c0))),
              ('N',north_v(um_)-c1,((um_,c1),(um_,north_v(um_)))),('W',west_u(vm_)-b1,((b1,vm_),(west_u(vm_),vm_)))]
        _oth=unary_union([q for q in [musholla,toilet,tumum,util_gwt,genset,gardu,mess,wcn,util_ipal,tpsb3,kantor,pos] if q is not g_ and not q.is_empty])
        _pju=[(0.9,vv) for vv in list(np.arange(12,58,11))+[110.5,122,134]]
        for sd_,dd_,(p0_,p1_) in cand:
            if not (0.2<dd_<=6.0): continue
            best_=None
            for k_ in (0.35,-0.35,0.2,-0.2,0.0,0.42,-0.42):
                o_=k_*((b1-b0) if sd_ in 'SN' else (c1-c0))
                q0=(p0_[0]+o_,p0_[1]) if sd_ in 'SN' else (p0_[0],p0_[1]+o_); q1=(p1_[0]+o_,p1_[1]) if sd_ in 'SN' else (p1_[0],p1_[1]+o_)
                seg_=_LS([q0,q1])
                if seg_.intersects(_oth.buffer(0.3)): continue                                  # ada bangunan lain di antara -> bukan ke pagar
                if min(math.hypot((q0[0]+q1[0])/2-pu_,(q0[1]+q1[1])/2-pv_) for pu_,pv_ in _pju)<2.3: continue   # hindari lampu PJU
                best_=(q0,q1); break
            if best_: dimline(best_[0],best_[1],_f(dd_),fs=1.6)
    dimline((-11.5,G0-7),(-11.5,G0),'',fs=3) if False else None
    dimline((XS-0.9,JB0-MW-FR),(XS-0.9,JB1+MW+FR),f'{JW+2*MW+2*FR:.2f}'.replace('.',','),fs=2.6); dimline((-1.9,JB0-MW),(-1.9,JB1+MW),f'{JW+2*MW:.2f}'.replace('.',','),fs=2.2); dimline((GD+1.9,G0),(GD+1.9,GS),f"{P['GATE_SL']:.2f}".replace('.',','),fs=3.0); dimline((GD+1.9,SWV0),(GD+1.9,SWV1),'',fs=2.4); ax.text(*l2p(GD+3.1,(SWV0+SWV1)/2),f"{P['GATE_SW']:.2f}".replace('.',','),fontsize=2.4,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.05)); dimline((0,G0-3),(GD,G0-3),f'{GD:.2f}'.replace('.',','),fs=3); dimline((0,JB1-0.9),(CKS,JB1-0.9),f'{CKS:.2f}'.replace('.',','),fs=2.0)
    # ---- utara + skala ----
    nu=float(np.array([0,1])@ux); nv_=float(np.array([0,1])@vy); nd=np.array([-nu,nv_]); nd/=np.linalg.norm(nd)
    nx,ny=-12,168
    ax.add_patch(Circle((nx,ny),7,fill=False,ec=INK,lw=PEN['h'],zorder=9))
    tip=(nx+nd[0]*9,ny+nd[1]*9); bl=(nx-nd[0]*6+nd[1]*3,ny-nd[1]*6-nd[0]*3); br=(nx-nd[0]*6-nd[1]*3,ny-nd[1]*6+nd[0]*3)
    ax.add_patch(MPoly([tip,(nx,ny),bl],closed=True,fc=INK,ec=INK,lw=PEN['h'],zorder=9.5))
    ax.add_patch(MPoly([tip,(nx,ny),br],closed=True,fc='white',ec=INK,lw=PEN['h'],zorder=9.5))
    ax.text(nx+nd[0]*12,ny+nd[1]*12,'U',ha='center',va='center',fontsize=7,weight='bold',zorder=9.5)
    sx,sy=-80,155.8
    for i in (range(5) if legend else []):
        ax.add_patch(Rectangle((sx+i*10,sy),10,1.4,fc=INK if i%2==0 else 'white',ec=INK,lw=PEN['h'],zorder=9))
        ax.text(sx+i*10,sy+2.4,str(i*10),fontsize=3.6,ha='center')
    if legend: ax.text(sx+50,sy+2.4,'50 m',fontsize=3.6,ha='center')
    # ---- legenda material ----
    lx,ly=-365,-33
    items=([('roof','Atap metal gelombang (gudang)'),('rth','Grass block: jalur damkar jeda + parkir mobil'),('grass','Rumput / taman (RTH)'),
           ('pvh','Paving K-450 t=10 (truk, apron, damkar)'),('pvk','Paving K-350 t=8 (jalur karyawan)'),('ped','Paving K-300 t=6 (pedestrian)'),
           ('pmo','Paving t=6 diagonal (parkir motor)'),('small','Atap beton (kantor/utilitas)')] if MAT=='paving' else
           [('roof','Atap metal gelombang (gudang)'),('rth','Jeda api 12 m — grass block'),('grass','Rumput / taman'),
           ('conc','Rigid beton K-350 (truk, damkar)'),('asp','Aspal (jalur karyawan, jalan raya)'),('pav','Paving block (parkir mobil)'),
           ('pmo','Paving diagonal (parkir motor)'),('ped','Paving pedestrian / selasar'),('small','Atap beton (kantor/utilitas)')])
    for i,(k_,t_) in enumerate(items if legend else []):
        col=i//3; row=i%3; xx=lx+col*75; yy=ly+19-row*7; sq=[(xx,yy),(xx+8,yy),(xx+8,yy+4.5),(xx,yy+4.5)]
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
        if k_=='pvh': S.paving(ax,sq,w=3.0,h=1.5,z=9,c='#999')
        if k_=='pvk': S.paving(ax,sq,w=1.6,h=0.8,z=9,c='#999'); S.lines(ax,sq,45,2.4,lw=PEN['hh']*0.7,c='#bbb',z=9)
        ax.add_patch(MPoly(sq,closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=9.5))
        ax.text(xx+10,yy+2.2,t_,fontsize=4,va='center')
    xx=lx+207
    L2=[('line','Batas lahan (data ukur)'),('pagar','Pagar batas tembok (keliling)'),('sungai','Sungai / saluran (kali)'),('sumur','Sumur bor eksisting'),('gsb','Garis sempadan bangunan'),('door','Pintu loading + kanopi'),('pju','PJU tenaga surya INScom'),('swept',"Swept path trailer 40' / damkar"),
        ('fw','Firewall bata + parapet 1 m'),('hyd','Hidran halaman'),('trk','Sirkulasi truk (2 arah)'),('kry','Sirkulasi karyawan / motor')]
    for i,(k_,t_) in enumerate(L2 if legend else []):
        cx_=xx+(i//4)*55; cy_=ly+21-(i%4)*6
        if k_=='pagar': ax.plot([cx_,cx_+8],[cy_,cy_],c=INK,lw=PEN['xx']*1.6,solid_capstyle='butt')
        if k_=='sumur': ax.add_patch(Circle((cx_+4,cy_),1.3,fc='white',ec='#1f5fa8',lw=PEN['s'],zorder=9.6)); ax.add_patch(Circle((cx_+4,cy_),0.45,fc='#1f5fa8',ec='#1f5fa8',zorder=9.7))
        if k_=='sungai': _sq=[(cx_,cy_-1.4),(cx_+8,cy_-1.4),(cx_+8,cy_+1.4),(cx_,cy_+1.4)]; S.water(ax,_sq,sp=0.9,z=9); ax.add_patch(MPoly(_sq,closed=True,fill=False,ec=INK,lw=PEN['hh'],zorder=9.5))
        if k_=='line': ax.plot([cx_,cx_+8],[cy_,cy_],c=INK,lw=PEN['xx'],ls=(0,(16,2.5,2.5,2.5)))
        if k_=='gsb': ax.plot([cx_,cx_+8],[cy_,cy_],c=INK,lw=PEN['f'],ls=(0,(8,2,1.5,2,1.5,2)))
        if k_=='door': ax.plot([cx_+1,cx_+7],[cy_,cy_],c=INK,lw=PEN['xx']*2.2,solid_capstyle='butt')
        if k_=='pju': pju((cx_+4,cy_-0.5))
        if k_=='swept': ax.plot([cx_,cx_+8],[cy_,cy_],c='#5a5a5a',lw=PEN['hh'],ls=(0,(4,2)))
        if k_=='fw': ax.plot([cx_,cx_+8],[cy_,cy_],c=INK,lw=PEN['xx']*1.6,solid_capstyle='butt')
        if k_=='hyd': ax.add_patch(Circle((cx_+4,cy_),1.3,fc='white',ec=INK,lw=PEN['s'])); ax.text(cx_+4,cy_,'H',fontsize=3,ha='center',va='center',weight='bold')
        if k_=='trk': ax.annotate('',xy=(cx_+8,cy_),xytext=(cx_,cy_),arrowprops=dict(arrowstyle='-|>',lw=PEN['s'],color=INK))
        if k_=='kry': ax.annotate('',xy=(cx_+8,cy_),xytext=(cx_,cy_),arrowprops=dict(arrowstyle='-|>',lw=PEN['h'],color=INK,ls=(0,(3,1.5))))
        ax.text(cx_+10,cy_,t_,fontsize=4,va='center')
    # ---- data tapak + catatan ----
    tx,ty=-152,190
    rows=[('Luas lahan',f"{A_SITE:,.0f} m²"),('Gudang ('+str(len(gud))+' unit)',f"{A_GUD:,.0f} m²"),
          ('Total lantai dasar',f"{A_BLD:,.0f} m²"),(f"KDB (maks 60% = {0.6*A_SITE:,.0f} m²)",f"{A_BLD:,.0f} m² = {KDB*100:.1f} %"),
          (f"KDH efektif (min 20% = {0.2*A_SITE:,.0f} m²)",f"{KDH*A_SITE:,.0f} m² = {KDH*100:.1f} %"),
          ('Status KDB / KDH',('KDB ' + ('sesuai' if KDB<=0.6 else 'TIDAK SESUAI') + ' • KDH ' + ('sesuai' if KDH>=0.2 else 'TIDAK SESUAI'))),
          ('KLB  (maks 7)',f"{KLB:.2f}")]
    ax.text(tx,ty+3,'DATA TAPAK',fontsize=5,weight='bold')
    ax.plot([tx,tx+58],[ty+1.5,ty+1.5],c=INK,lw=PEN['s'])
    for i,(a_,b_) in enumerate(rows):
        yy=ty-i*4.2
        ax.text(tx,yy,a_,fontsize=4.4,va='top'); ax.text(tx+58,yy,b_.replace(',','#').replace('.',',').replace('#','.'),fontsize=4.4,va='top',ha='right',weight='bold')
        ax.plot([tx,tx+58],[yy-3.6,yy-3.6],c=S.LIGHT,lw=PEN['hh'])
    # ---- Rev-59: SUMUR BOR eksisting (data lapangan: ±133 m dari batas barat, ±119,4 m dari batas utara) ----
    _Wb=_LS([LOC[5],LOC[0]]); _Nb=_LS([LOC[2],LOC[3],LOC[4],LOC[5]])
    BOR=_Pc(*sumur_pt()); _dN=BOR.distance(_Nb)                                  # Rev-61: 133 m dari barat + 119,4 m dari utara
    for (_ln,_t,_lab) in ((_Wb,'133,00','ke batas barat'),(_Nb,'119,40','ke batas utara')):
        _q=_ln.interpolate(_ln.project(BOR)); a_=l2p(BOR.x,BOR.y); b_=l2p(_q.x,_q.y)
        ax.plot([a_[0],b_[0]],[a_[1],b_[1]],c='#1f5fa8',lw=PEN['h'],ls=(0,(4,1.5,1,1.5)),zorder=10.3)
        for q_ in (a_,b_): ax.plot([q_[0]-0.9,q_[0]+0.9],[q_[1]-0.9,q_[1]+0.9],c='#1f5fa8',lw=PEN['s'],zorder=10.3)
        ang_=math.degrees(math.atan2(b_[1]-a_[1],b_[0]-a_[0])); ang_=ang_-180 if ang_>90 else (ang_+180 if ang_<-90 else ang_)
        mt_=(a_[0]*0.55+b_[0]*0.45,a_[1]*0.55+b_[1]*0.45)
        ax.text(*mt_,_t+' ('+_lab+')',fontsize=3.6,color='#1f5fa8',weight='bold',rotation=ang_,ha='center',va='center',zorder=10.4,bbox=dict(fc='white',ec='none',pad=0.12))
    _bx=l2p(BOR.x,BOR.y)
    _rb=1.0 if SAL_INFO else 2.0
    ax.add_patch(Circle(_bx,_rb,fc='white',ec='#1f5fa8',lw=PEN['s'],zorder=10.6)); ax.add_patch(Circle(_bx,_rb*0.35,fc='#1f5fa8',ec='#1f5fa8',zorder=10.7))
    for d_ in ((1,0),(0,1)): ax.plot([_bx[0]-1.2*_rb*d_[0],_bx[0]+1.2*_rb*d_[0]],[_bx[1]-1.2*_rb*d_[1],_bx[1]+1.2*_rb*d_[1]],c='#1f5fa8',lw=PEN['hh'],zorder=10.65)
    for _si in SAL_INFO:                                                           # Rev-62: dimensi saluran belok
        _e0=_si['x']['u0'] if _si['side']=='T' else _si['x']['u1']; _e1=_si['uc2']-0.5 if _si['side']=='T' else _si['uc2']+0.5
        dimline((_e0,_si['v1']+1.2),(_e1,_si['v1']+1.2),f"{abs(_si['off']):.2f}".replace('.',','),fs=1.6)
    _inA=[x for x in units if not x.get('arsir') and R(x['u0'],x['u1'],x['v0'],x['v1']).contains(BOR)]
    _inJ=[x for x in units if x.get('arsir') and R(x['u0'],x['u1'],x['v0'],x['v1']).contains(BOR)]
    _tx=('SUMUR BOR (eksisting)\n133 m dr batas barat • 119,4 m dr batas utara'+
         (f"\n→ jeda api dipindah ke sini (tukar {P['JEDA_SUMUR'][0]}{P['JEDA_SUMUR'][1]})\n   saluran dibelokkan {abs(SAL_INFO[0]['off']) if SAL_INFO else 0:.2f} m — lihat detail E".replace('.',',') if _inJ else '')+
         (f"\n⚠ di dalam gudang {_inA[0]['blok']}{_inA[0]['no']}" if _inA else ''))
    _ty=P['V_SB0']+4.0 if _inJ else BOR.y+14.0
    ax.annotate(_tx,xy=_bx,xytext=l2p(BOR.x-1.6,_ty),fontsize=3.0,color='#1f5fa8',weight='bold',ha='left',va='bottom',zorder=10.8,linespacing=1.25,
                arrowprops=dict(arrowstyle='-|>',mutation_scale=4,lw=PEN['s'],color='#1f5fa8'),bbox=dict(fc='white',ec='#1f5fa8',lw=PEN['hh'],pad=0.35))
    # ---- CATATAN: tabel istilah + keterangan ----
    from matplotlib.patches import Wedge
    fm=lambda v: format(v,',.0f').replace(',','.')
    pc=lambda v: f'{v*100:.1f}'.replace('.',',')
    GRY='#9a9a9a'
    NOTES=[('Batas lahan','Batas & luas sesuai gambar ukur (koordinat UTM 49S).'),
           ('GSB','Garis Sempadan Bangunan 12 m dari batas persil (asumsi, ikut KRK).'),
           ('Jeda api',f"Celah {P['JEDA']:.0f} m tiap 4 unit = saluran 1 m + jalur damkar 8 m + saluran 1 m."),
           ('Proteksi','Firewall + parapet 1 m, sprinkler, hidran, GWT (tangki air bawah tanah).'),
           ('Gerbang',f'Jembatan {JW+2*MW:.0f} m ({JW+2*MW+2*FR:.0f} m di tepi jalan, R{FR:.0f}), corong {GD:.0f} m; pintu geser {P["GATE_SL"]:.2f} m + pintu samping {P["GATE_SW"]:.2f} m.'.replace('.',',')),
           ('Sirkulasi','Jalan pabrik buntu: truk & damkar berputar di apron depan.'),
           ('Peil ±0,00','Titik nol tinggi lantai gudang = elevasi +53,075 m (as jalan + 0,50 m).'),
           ('Zona GSB','Kantin, musholla, WC & pos di dalam GSB → perlu konfirmasi KRK.')]
    nx0,ny0,nw,rh=-88,193.2,64,3.6
    ax.text(nx0,193,'CATATAN',fontsize=5,weight='bold')
    ax.plot([nx0,nx0+nw],[191.5,191.5],c=INK,lw=PEN['s'])
    for k_,(t_,d_) in enumerate(NOTES):
        yy_=ny0-3.2-rh*(k_+0.5)
        ax.text(nx0,yy_,f'{k_+1}.',fontsize=3.1,weight='bold',va='center')
        ax.text(nx0+2.6,yy_,t_,fontsize=3.1,weight='bold',va='center')
        ax.text(nx0+15,yy_,d_,fontsize=3.0,va='center')
        ax.plot([nx0,nx0+nw],[ny0-3.2-rh*(k_+1)]*2,c=GRY,lw=PEN['hh']*0.6)
    # ---- KDH: donut + tabel ----
    A_PB=max(A_PAV-A_GB,0.0); A_LN=max(A_SITE-A_BLD-A_PAV-A_GRN,0.0)
    gx,gy=-258,191.5
    ax.text(gx,193,'KDH — KOEFISIEN DASAR HIJAU',fontsize=5,weight='bold')
    ax.plot([gx,gx+102.5],[191.5,191.5],c=INK,lw=PEN['s'])
    segs=[('Bangunan',A_BLD,'#3a3a3a',0.0),('Paving',A_PB,'#a9a9a9',0.0),('Grass block',A_GB,'#cfe2c0',0.6),('Rumput',A_GRN,'#86b86f',1.0),('Saluran/pagar',A_LN,'#e4e4e4',0.0)]
    pcx,pcy,pr=gx+7.0,gy-11.6,6.6; a0=90.0
    for nm_,a_,c_,w_ in segs:
        da=360*a_/A_SITE
        ax.add_patch(Wedge((pcx,pcy),pr,a0-da,a0,width=2.8,fc=c_,ec='white',lw=0.4,zorder=9)); a0-=da
    ax.text(pcx,pcy+0.8,pc(KDH)+' %',fontsize=3.6,weight='bold',ha='center',va='center',zorder=9.2)
    ax.text(pcx,pcy-1.6,'KDH',fontsize=2.4,ha='center',va='center',zorder=9.2)
    tx0=gx+17; cols=[tx0+2.8,tx0+33,tx0+43,tx0+57]
    hy=gy-5.2
    for x_,h_,ha_ in zip(cols,['Komponen','Luas m²','Bobot','Hijau m²'],['left','right','right','right']):
        ax.text(x_,hy,h_,fontsize=2.5,weight='bold',ha=ha_,va='center',color='#444')
    ax.plot([tx0,tx0+57],[hy-1.3]*2,c=GRY,lw=PEN['hh']*0.6)
    for k_,(nm_,a_,c_,w_) in enumerate(segs):
        yy_=hy-3.0-k_*2.5
        ax.add_patch(Rectangle((tx0,yy_-0.75),1.6,1.5,fc=c_,ec=INK,lw=0.2,zorder=9))
        ax.text(cols[0],yy_,f'{nm_} ({pc(a_/A_SITE)} %)',fontsize=2.5,va='center')
        ax.text(cols[1],yy_,fm(a_),fontsize=2.5,ha='right',va='center')
        ax.text(cols[2],yy_,f'× {w_:.1f}'.replace('.',','),fontsize=2.5,ha='right',va='center')
        ax.text(cols[3],yy_,fm(a_*w_),fontsize=2.5,ha='right',va='center')
    yt=hy-3.0-5*2.5+1.2
    ax.plot([tx0,tx0+57],[yt]*2,c=INK,lw=PEN['hh'])
    ax.text(cols[0],yt-1.6,f'KDH efektif  (min 20 % = {fm(0.2*A_SITE)} m²)',fontsize=2.6,weight='bold',va='center')
    ax.text(cols[3],yt-1.6,f'{fm(KDH*A_SITE)} = {pc(KDH)} %',fontsize=2.6,weight='bold',ha='right',va='center')
    k5=(A_GRN+0.6*A_GB+0.5*A_PB)/A_SITE; k10=(A_GRN+A_GB+A_PB)/A_SITE
    ax.text(cols[0],yt-4.2,f'Kurang {fm(max(0.2*A_SITE-KDH*A_SITE,0))} m² (paving × 0).  Simulasi paving berpori × 0,5 → {pc(k5)} % (belum sesuai).',fontsize=2.3,va='center',color='#b03030')
    # pernyataan skenario koefisien x1
    bx0,by1,bw,bh=gx+76,gy-3.2-1.2,26.5,18.5; ok_=k10>=0.2
    ax.add_patch(Rectangle((bx0,by1-bh),bw,bh,fc='#eef6ea' if ok_ else '#fbecec',ec='#2e7d32' if ok_ else '#b03030',lw=PEN['h'],zorder=8.9))
    ax.text(bx0+bw/2,by1-2.4,'SKENARIO KOEFISIEN × 1,0',fontsize=2.5,weight='bold',ha='center',va='center',zorder=9)
    ax.text(bx0+bw/2,by1-5.6,'bila paving dihitung bobot 1,0',fontsize=2.6,ha='center',va='center',zorder=9)
    ax.text(bx0+bw/2,by1-8.6,f'{fm(A_GRN)} + {fm(A_GB)} + {fm(A_PB)} m²',fontsize=2.6,ha='center',va='center',zorder=9)
    ax.text(bx0+bw/2,by1-11.8,f'KDH = {fm(k10*A_SITE)} m² = {pc(k10)} %',fontsize=3.0,weight='bold',ha='center',va='center',zorder=9)
    ax.text(bx0+bw/2,by1-15.4,('≥ 20 %  →  KDH SESUAI' if ok_ else '< 20 %  →  KDH BELUM SESUAI'),fontsize=3.0,weight='bold',ha='center',va='center',color='#2e7d32' if ok_ else '#b03030',zorder=9)
    clip_all(ax)
    if own: pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-01_preview.png',dpi=110); plt.close(fig)
    return ax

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
            ('3','Kantor 15×36 (3 lantai)','1 unit',540.0),('4','Musholla 8×6 + WC/wudhu 4×6 + WC 3×6 (terpisah, utara kantor)','3 unit',48.0+24.0+18.0),('5','Pos jaga 6×5','1 unit',30.0),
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
            '• GSB 12 m = parkir motor + pos jaga; kantor 15×36 (3 lt) 2 m dari gudang B1 (dinding tahan api); musholla/WC terpisah di utara.\n'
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
    for g in [kantor,pos,gardu,util_gwt,util_ipal,musholla,toilet,tumum,genset,tpsb3]: kax.add_patch(MPoly(sc(g),fc='#555',ec=INK,lw=0.3))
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
       '• Butir 2.3.4.2: akses >46 m wajib fasilitas belokan → hammerhead T 66×15 m di ujung jalan\n'
       '   pabrik + jalur damkar 8 m ≤46 m & T di jeda api 10 m (saluran 1 m kiri-kanan, tiap 4 unit).',fs=4.9)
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


def pos_geom():
    """Geometri pos satpam dalam koordinat lokal detail: x = timur dari muka barat pos (u=UW), y = utara dari CK1.
    SATU sumber untuk siteplan, gerbang dan denah LOD 400 -> massa selalu identik."""
    pu=[c[0] for c in pos.exterior.coords]; UW=max(pu); UE=min(pu)
    O=Polygon([(UW-u_,v_-CK1) for u_,v_ in pos.exterior.coords]).buffer(0)
    W_=UW-UE; H_=max(c[1] for c in O.exterior.coords)
    XK=max(UW-GD,0.0); XJ=min(UW-CKS,W_); SL=(JB1-CK1)/(GD-CKS); DY=SL*(XJ-XK)
    t=0.15; YM=round(DY+t+2.45+t/2,3)                       # ruang pos: kedalaman bersih 2,45 di sisi timur (lurus corong)
    th=math.atan(SL); L=(XJ-XK)/math.cos(th)
    return dict(UW=UW,UE=UE,O=O,W=W_,H=H_,XK=XK,XJ=XJ,SL=SL,DY=DY,t=t,YM=YM,th=th,L=L,v_part=CK1+YM)

def draw_sal_inset(pax,GL,PEN,S,title):
    """Rev-62: detail saluran jeda api yang dibelokkan mengitari sumur bor (hanya varian SUMUR_JEDA=1)."""
    if os.environ.get('SUMUR_JEDA')!='1' or 'Si' not in GL: return
    from shapely.geometry import Point as _Pt
    J=[x for x in units if x.get('arsir') and sal_jeda(x)[1]]
    if not J: return
    x=J[0]; sj,si=sal_jeda(x); B_=si['BOR']; sc=GL.get('Sisc',250.0); k=1000.0/sc
    cx,cy=GL['Si']; uc=(x['u0']+x['u1'])/2; vc=B_.y+0.4
    U0,U1,V0,V1=x['u0']-1.0,x['u1']+1.0,B_.y-4.0,B_.y+4.0; WIN=R(U0,U1,V0,V1)
    m=lambda u,v:(cx+(uc-u)*k, cy+(v-vc)*k)
    def P_(g): return [m(*q) for q in g.exterior.coords]
    def gp(g,**kw):
        for gg in (getattr(g,'geoms',None) or [g]):
            if not gg.is_empty and gg.geom_type=='Polygon': pax.add_patch(MPoly(P_(gg),closed=True,**kw))
    def ln(a,b,**kw): a_=m(*a);b_=m(*b); pax.plot([a_[0],b_[0]],[a_[1],b_[1]],**kw)
    def dm(a,b,txt,off=(0,0),fs=1.9,rot=0):
        a_=m(*a);b_=m(*b); pax.plot([a_[0],b_[0]],[a_[1],b_[1]],c=INK,lw=PEN['hh'],zorder=8)
        for q in (a_,b_): pax.plot([q[0]-0.7,q[0]+0.7],[q[1]-0.7,q[1]+0.7],c=INK,lw=PEN['h'],zorder=8)
        pax.text((a_[0]+b_[0])/2+off[0],(a_[1]+b_[1])/2+off[1],txt,fontsize=fs,ha='center',va='center',rotation=rot,zorder=8.1,bbox=dict(fc='white',ec='none',pad=0.05))
    # gudang tetangga (atap) + dinding
    for gx in [z for z in units if not z.get('arsir')]:
        g=R(gx['u0'],gx['u1'],gx['v0'],gx['v1']).intersection(WIN)
        if g.is_empty: continue
        gp(g,fc='white',ec='none',zorder=4); 
        for gg in (getattr(g,'geoms',None) or [g]): S.lines(pax,P_(gg),angle=0,sp=1.0,lw=PEN['hh'],c=S.LIGHT,z=4.1)
        gp(g,fill=False,ec=INK,lw=PEN['b'],zorder=6)
        ctr=g.centroid; pax.text(*m(ctr.x,ctr.y),f"{gx['blok']}{gx['no']}",fontsize=2.4,weight='bold',ha='center',va='center',rotation=90,zorder=7,bbox=dict(fc='white',ec='none',pad=0.1))
    Jg=R(x['u0'],x['u1'],x['v0'],x['v1']).intersection(WIN)
    gp(Jg,fc='white',ec='none',zorder=3.5)
    for lg in fire_lane(x):
        q=lg.intersection(WIN)
        for gg in (getattr(q,'geoms',None) or [q]):
            if not gg.is_empty and gg.geom_type=='Polygon': S.grassblock(pax,P_(gg),sp=2.0,z=3.7,seed=3)
    for g in sj:
        q=g.intersection(WIN); gp(q,fc='white',ec='none',zorder=6.05)
        for gg in (getattr(q,'geoms',None) or [q]):
            if not gg.is_empty and gg.geom_type=='Polygon': S.water(pax,P_(gg),sp=0.5,z=6.06,c='#9a9a9a')
        gp(q,fill=False,ec=INK,lw=PEN['s'],zorder=6.07)
    cv=si['cover'].intersection(WIN)
    gp(cv,fc='white',ec=INK,lw=PEN['s'],zorder=6.08)
    for gg in (getattr(cv,'geoms',None) or [cv]):
        if not gg.is_empty and gg.geom_type=='Polygon': S.lines(pax,P_(gg),angle=90,sp=0.45,lw=PEN['hh'],c='#444',z=6.09)
    # saluran lama (dibongkar) putus-putus
    e0=x['u0'] if si['side']=='T' else x['u1']-1.0
    gp(R(e0,e0+1.0,si['v0'],si['v1']),fill=False,ec='#888',lw=PEN['hh'],ls=(0,(3,2)),zorder=6.1)
    # bak sumur + casing
    gp(si['pad'],fc='#dfe8f3',ec='#1f5fa8',lw=PEN['m'],zorder=6.2); gp(si['pad'].buffer(-0.12,join_style=2),fill=False,ec='#1f5fa8',lw=PEN['hh'],zorder=6.2)
    bx=m(B_.x,B_.y); pax.add_patch(Circle(bx,0.20*k,fc='#1f5fa8',ec='#1f5fa8',zorder=6.3))
    for d_ in ((1,0),(0,1)): pax.plot([bx[0]-0.5*k*d_[0],bx[0]+0.5*k*d_[0]],[bx[1]-0.5*k*d_[1],bx[1]+0.5*k*d_[1]],c='#1f5fa8',lw=PEN['hh'],zorder=6.31)
    # bingkai
    gp(WIN,fill=False,ec=INK,lw=PEN['s'],zorder=9)
    # dimensi
    yt=V1+0.6
    dm((x['u0'],yt),(x['u0']+1.0,yt),'1,00',fs=1.6); dm((x['u0']+1.0,yt),(x['u1']-1.0,yt),'jalur damkar 8,00 (tetap) • jeda '+f"{x['u1']-x['u0']:.2f}".replace('.',','),fs=1.7); dm((x['u1']-1.0,yt),(x['u1'],yt),'1,00',fs=1.6)
    e_new=si['uc2']-0.5 if si['side']=='T' else si['uc2']+0.5
    dm((x['u0'],B_.y-1.25),(B_.x,B_.y-1.25),f"{abs(B_.x-x['u0']):.2f}".replace('.',','),off=(0,1.1),fs=1.5)
    dm((x['u0'],V0+0.7),(e_new,V0+0.7),f"geser {abs(si['off']):.2f}".replace('.',','),off=(0,1.1),fs=1.6)
    uL=e_new+(1.0 if si['side']=='T' else -1.0)+0.6
    dm((uL,si['v0']),(uL,si['v1']),f"{si['v1']-si['v0']:.2f}".replace('.',','),off=(-1.2,0),fs=1.6,rot=90)
    dm((si['pad'].bounds[0],B_.y+0.95),(si['pad'].bounds[2],B_.y+0.95),'1,20',off=(0,1.0),fs=1.4)
    # label (di jalur damkar, sisi barat)
    tx=x['u1']-3.4
    for i_,t_ in enumerate(['SALURAN DIBELOKKAN 45°','mengitari bak sumur (jarak bebas 30)','tutup grill beton heavy duty','→ bisa dilalui mobil damkar','bak sumur 120×120 + tutup besi','(rata paving, eks. sumur bor)']):
        pax.text(*m(tx,B_.y+2.2-i_*0.72),t_,fontsize=1.75,ha='center',va='center',weight='bold' if i_ in (0,4) else 'normal',color='#1f5fa8' if i_>=4 else INK,zorder=8.2,bbox=dict(fc='white',ec='none',pad=0.05,alpha=0.9))
    T_=GL['Sit']; title(T_[0],T_[1],'E','SALURAN BELOK SUMUR',f'1 : {sc:.0f}')

def draw_pos_lod400(pax,GL,PEN,S,title):
    """Denah pos satpam 2 ruang LOD 400 — outline = poligon massa siteplan (pos), orientasi siteplan (utara atas, timur kanan).
    Dinding = cincin 15 cm hasil offset massa; bukaan dipotong dari poché; semua posisi parametrik (berlaku jembatan 20 m & 24 m)."""
    import textwrap
    from shapely.geometry import LineString as LS_, Point as PT_
    G_=pos_geom(); O=G_['O']; W_=G_['W']; H_=G_['H']; XK=G_['XK']; XJ=G_['XJ']; SL=G_['SL']; DY=G_['DY']; t=G_['t']; YM=G_['YM']; th=G_['th']; L=G_['L']
    sc=GL.get('Csc',100.0); kk=1000.0/sc; cx,cy=GL['C']; ox,oy=W_/2,(H_+1.66-1.05)/2
    m=lambda x,y:(cx+(x-ox)*kk, cy+(y-oy)*kk)
    def gpoly(g,**kw):
        for gg in (getattr(g,'geoms',None) or [g]):
            if gg.is_empty or gg.geom_type!='Polygon': continue
            if len(gg.interiors): pax.add_patch(PathPatch(S.holed(gg,m),**kw))
            else: pax.add_patch(MPoly([m(*p) for p in gg.exterior.coords],closed=True,**kw))
    def poly(pts,**kw): q=[m(*p) for p in pts]; pax.add_patch(MPoly(q,closed=True,**kw)); return q
    def rc(x0,x1,y0,y1,**kw): return poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],**kw)
    def ln(p0,p1,**kw): a_=m(*p0);b_=m(*p1); pax.plot([a_[0],b_[0]],[a_[1],b_[1]],**kw)
    def gline(g,**kw):
        for gg in (getattr(g,'geoms',None) or [g]):
            if gg.is_empty or gg.geom_type!='LineString': continue
            q=[m(*p) for p in gg.coords]; pax.plot(*zip(*q),**kw)
    def arc(x,y,r,t1,t2,**kw): pax.add_patch(matplotlib.patches.Arc(m(x,y),2*r*kk,2*r*kk,theta1=t1,theta2=t2,**kw))
    T=lambda x,y,s_,fs=3.2,**kw: pax.text(*m(x,y),s_,fontsize=fs,ha=kw.pop('ha','center'),va=kw.pop('va','center'),zorder=kw.pop('zorder',7),**kw)
    TL=lambda x,y,s_,fs=1.7,**kw: pax.text(*m(x,y),s_,fontsize=fs,ha='center',va='center',zorder=kw.pop('zorder',7.2),bbox=dict(fc='white',ec='none',pad=0.12,alpha=0.92),**kw)
    FUR=dict(fc='white',ec=INK,lw=PEN['s'],zorder=6.1); FIN=dict(c=INK,lw=PEN['hh'],zorder=6.15)
    WK=dict(fc='#3c3c3c',ec=INK,lw=PEN['m'],zorder=6)
    C_POS,C_IST='#dfe8f3','#f4ecd9'; BLU='#1f5fa8'
    def chair(x,y):
        pax.add_patch(Circle(m(x,y),0.22*kk,fc='white',ec=INK,lw=PEN['hh'],zorder=6.12))
        pax.add_patch(Circle(m(x,y),0.45*kk,fill=False,ec='#9a9a9a',lw=PEN['hh']*0.7,ls=(0,(1.5,1.2)),zorder=6.05))
    # ---- geometri dasar ----
    I_=O.buffer(-t,join_style=2)                                   # muka dalam dinding
    d_=(math.cos(th),math.sin(th)); n_=(-math.sin(th),math.cos(th))  # arah & normal dalam dinding miring
    sp=lambda s,o=0.0:(XK+s*d_[0]+o*n_[0], s*d_[1]+o*n_[1])          # titik pada dinding miring (s dari pojok barat daya, o ke dalam)
    WIX=t; EIX=W_-t; HI=H_-t; yA=YM-t/2; yB=YM+t/2
    yW0=SL*WIX+t/math.cos(th)                                         # pojok dalam barat-daya (dinding barat x muka dalam miring)
    # bukaan (semua posisi bersih): dinding barat
    yd0=round(SL*(WIX+0.60)+t/math.cos(th)+0.10,2); yd1=yd0+1.80     # meja loket 60 x 180 (bebas dinding miring)
    J2=((yd0+yd1)/2-0.75,(yd0+yd1)/2+0.75)                            # loket geser 150
    P1=(yA-1.075,yA-0.175)                                            # pintu masuk 90 dari lajur motor
    yt0=round((yB+(HI-0.45))/2-0.45,2); J3=(yt0,yt0+0.90)             # jendela 90 di atas meja r. istirahat
    P2=(1.45,2.35)                                                    # pintu dalam 90 di sekat
    J5=(EIX-0.95,EIX-0.05)                                            # nako 90 dinding utara di atas kasur
    J1=(1.05,2.25); w6=max(0.6,min(1.20,L-0.30-(J1[1]+0.30))); J6=(L-0.30-w6,L-0.30)   # dinding miring
    # ---- konteks: lajur motor, gerbang, corong, pagar batas, akses motor utara ----
    for xx in (-0.30,-2.30): ln((xx,-1.0),(xx,H_+0.9),c='#9a9a9a',lw=PEN['hh'],ls=(0,(5,2)),zorder=4.6)
    pax.annotate('',xy=m(-0.90,H_+0.6),xytext=m(-0.90,H_-1.4),arrowprops=dict(arrowstyle='-|>',mutation_scale=4,lw=PEN['hh'],color='#777'),zorder=4.7)
    pax.annotate('',xy=m(-1.90,-1.0),xytext=m(-1.90,0.8),arrowprops=dict(arrowstyle='-|>',mutation_scale=4,lw=PEN['hh'],color='#777'),zorder=4.7)
    TL(-1.40,H_/2+0.6,'LAJUR MOTOR  2,00',fs=1.9,rotation=90,zorder=4.8); TL(-0.90,H_-1.9,'masuk',fs=1.3,rotation=90); TL(-1.90,1.25,'keluar',fs=1.3,rotation=90)
    # gerbang: tiang 40, pintu swing 108 (engsel selatan, buka ke dalam), tiang tengah, daun geser (terputus)
    rc(-0.20,0.20,-TP,0.0,fc=INK,ec=INK,lw=PEN['h'],zorder=6.3)
    ln((0,-TP),(0,-1.00),c=INK,lw=PEN['m'],zorder=6.3); ln((-0.12,-1.05),(0.12,-0.92),c=INK,lw=PEN['hh'],zorder=6.3)
    TL(-1.05,-0.62,'as gerbang: pintu swing 1,08 + pagar geser ↓',fs=1.3)
    # corong luar (lantai jalan) + garis tepi jembatan
    TL(2.6,SL*2.6-0.80/math.cos(th)-0.50,'CORONG MASUK (luar gerbang)',fs=1.5)
    # pagar batas timur (12 cm) — dinding timur pos menempel
    rc(W_,W_+0.12,DY,H_+0.9,fc='#8a8a8a',ec=INK,lw=PEN['h'],zorder=5.9)
    for yy in np.arange(DY+0.2,H_+0.9,0.35): ln((W_,yy),(W_+0.12,yy+0.12),c='white',lw=PEN['hh']*0.6,zorder=5.95)
    TL(W_+0.40,H_-1.6,'tembok pagar batas t=12',fs=1.4,rotation=90)
    # overstek dak 60 (tidak melewati pagar)
    ov=O.buffer(0.60,join_style=2).intersection(box(-5,-5,W_,H_+5)).difference(O)
    for gg in (getattr(ov.boundary,'geoms',None) or [ov.boundary]):
        q=[m(*p) for p in gg.coords]; pax.plot(*zip(*q),c='#666',lw=PEN['hh'],ls=(0,(4,2)),zorder=4.9)
    TL(1.2,H_+0.30,'overstek dak 60',fs=1.3,zorder=5)
    # trap masuk P1 (lantai +0,20 → paving ±0,00)
    rc(-0.30,0.0,P1[0]-0.15,P1[1]+0.15,fc='white',ec=INK,lw=PEN['hh'],zorder=5.5); TL(-0.15,P1[0]-0.42,'trap\n+0,10',fs=1.1)
    # ---- lantai: arsir zona + granit 60x60 (dipotong ke ruang) ----
    RP=I_.intersection(box(-1,-1,W_+1,yA)); RI=I_.intersection(box(-1,yB,W_+1,H_+1))
    gpoly(RP,fc=C_POS,ec='none',zorder=5.0); gpoly(RI,fc=C_IST,ec='none',zorder=5.0)
    grid=[LS_([(xx,-1),(xx,H_+1)]) for xx in np.arange(WIX+0.6,EIX,0.6)]+[LS_([(-1,yy),(W_+1,yy)]) for yy in np.arange(0.6,HI,0.6)]
    for g_ in grid:
        for R_ in (RP,RI): gline(g_.intersection(R_),c='#ffffff',lw=PEN['hh']*0.7,zorder=5.01)
    # ---- dinding: cincin massa - bukaan, sekat - pintu ----
    def cutv(x0,x1,a_,b_): return box(x0-0.01,a_,x1+0.01,b_)
    def cuth(y0,y1,a_,b_): return box(a_,y0-0.01,b_,y1+0.01)
    def cuts(sa,sb): return Polygon([sp(sa,-0.02),sp(sb,-0.02),sp(sb,t+0.02),sp(sa,t+0.02)])
    CUTS=[cutv(0,t,*J2),cutv(0,t,*P1),cutv(0,t,*J3),cuth(H_-t,H_,*J5),cuts(*J1),cuts(*J6)]
    WALL=O.difference(I_).difference(unary_union(CUTS))
    PART=box(WIX,yA,EIX,yB).difference(box(P2[0],yA-0.01,P2[1],yB+0.01))
    gpoly(WALL,**WK); gpoly(PART,**WK)
    # kolom 20/20 di sudut massa + ujung sekat (dipotong ke massa)
    cpts=list(O.exterior.coords)[:-1]+[(0,YM),(W_,YM)]
    for k_,(x0,y0) in enumerate(cpts):
        hy=0.1 if k_>=len(cpts)-2 else 0.2
        gpoly(O.intersection(box(x0-0.2,y0-hy,x0+0.2,y0+hy)),fc=INK,ec=INK,lw=PEN['h'],zorder=6.2)
    # ---- kusen + kaca ----
    def glass_v(a_,b_):
        for dd in (t/3,2*t/3): ln((dd,a_),(dd,b_),c=INK,lw=PEN['hh'],zorder=6.4)
        for yy in (a_,b_): ln((0,yy),(t,yy),c=INK,lw=PEN['s'],zorder=6.4)
    def glass_h(a_,b_):
        for dd in (t/3,2*t/3): ln((a_,H_-dd),(b_,H_-dd),c=INK,lw=PEN['hh'],zorder=6.4)
        for xx in (a_,b_): ln((xx,H_-t),(xx,H_),c=INK,lw=PEN['s'],zorder=6.4)
    def glass_s(sa,sb,mull=False):
        for dd in (t/3,2*t/3): ln(sp(sa,dd),sp(sb,dd),c=INK,lw=PEN['hh'],zorder=6.4)
        for ss in ((sa,(sa+sb)/2,sb) if mull else (sa,sb)): ln(sp(ss,0),sp(ss,t),c=INK,lw=PEN['s'],zorder=6.4)
        ln(sp(sa,-0.05),sp(sb,-0.05),c=INK,lw=PEN['hh']*0.8,zorder=6.4)                     # ambang luar (sill)
    glass_v(*J2); glass_v(*J3); glass_h(*J5); glass_s(*J1,mull=True); glass_s(*J6)
    ln((t/2,(J2[0]+J2[1])/2),(t/2,J2[1]),c=INK,lw=PEN['s'],zorder=6.45)                     # daun geser loket
    # ---- pintu (bersih 90) ----
    ln((t,P1[1]),(t+0.90,P1[1]),c=INK,lw=PEN['m'],zorder=6.45); arc(t,P1[1],0.90,270,360,lw=PEN['hh'],ls=(0,(2,1)),zorder=6.4)
    for yy in P1: ln((0,yy),(t,yy),c=INK,lw=PEN['s'],zorder=6.4)
    ln((P2[0],yA),(P2[0],yA-0.90),c=INK,lw=PEN['m'],zorder=6.45); arc(P2[0],yA,0.90,270,360,lw=PEN['hh'],ls=(0,(2,1)),zorder=6.4)
    for xx in P2: ln((xx,yA),(xx,yB),c=INK,lw=PEN['s'],zorder=6.4)
    # ---- R. POS / JAGA ----
    rc(WIX,WIX+0.60,yd0,yd1,**FUR); ln((WIX+0.45,yd0),(WIX+0.45,yd1),**FIN)                   # meja loket 60x180 + laci
    chair(WIX+1.00,(yd0+yd1)/2)
    yc0=DY+t+0.15; rc(EIX-0.60,EIX,yc0,yc0+1.20,**FUR)                                          # meja CCTV 60x120
    for k_ in range(3): rc(EIX-0.46,EIX-0.38,yc0+0.12+k_*0.36,yc0+0.40+k_*0.36,fc=INK,ec=INK,lw=PEN['hh'],zorder=6.2)
    chair(EIX-1.00,yc0+0.60)
    rk0,rk1=P2[1]+0.15,EIX-0.05; rc(rk0,rk1,yA-0.30,yA,**FUR); ln((rk0,yA-0.15),(rk1,yA-0.15),**FIN)   # rak HT/kunci/P3K 30
    pax.add_patch(Circle(m(WIX+0.20,P1[0]-0.35),0.10*kk,fc=INK,ec=INK,zorder=6.2))           # APAR
    # ---- R. ISTIRAHAT ----
    bx0,bx1,by0,by1=EIX-0.90,EIX,HI-2.00,HI
    rc(bx0,bx1,by0,by1,**FUR); rc(bx0+0.08,bx1-0.08,by1-0.50,by1-0.08,fc='white',ec=INK,lw=PEN['hh'],zorder=6.15)
    ln((bx0,by1-0.62),(bx1,by1-0.62),**FIN); ln((bx1,by1-0.62),(bx0,by0+0.25),c=INK,lw=PEN['hh']*0.8,zorder=6.15)
    rc(bx0-0.45,bx0,by1-0.45,by1,**FUR); pax.add_patch(Circle(m(bx0-0.225,by1-0.225),0.10*kk,fill=False,ec=INK,lw=PEN['hh'],zorder=6.2))
    lx0,lx1=WIX,WIX+1.20; rc(lx0,lx1,HI-0.45,HI,**FUR)                                       # loker 3 pintu @40
    for xx in np.linspace(lx0,lx1,4)[1:-1]: ln((xx,HI-0.45),(xx,HI),**FIN)
    rc(WIX,WIX+0.50,J3[0],J3[1],**FUR); chair(WIX+0.90,(J3[0]+J3[1])/2)                       # meja 50x90 di bawah J3
    # ---- sirkulasi bebas ----
    def walk(pts):
        P_=[m(*p) for p in pts]; pax.plot(*zip(*P_),c=BLU,lw=PEN['h'],ls=(0,(1,1.2)),zorder=6.6)
        a_,b_=P_[-2],P_[-1]; pax.annotate('',xy=b_,xytext=(a_[0]+(b_[0]-a_[0])*0.6,a_[1]+(b_[1]-a_[1])*0.6),arrowprops=dict(arrowstyle='-|>',mutation_scale=4,lw=PEN['h'],color=BLU),zorder=6.65)
    ym_=(P1[0]+P1[1])/2
    walk([(-0.9,ym_),(1.20,ym_),(1.90,ym_+0.30),(1.90,yB+0.60),(1.60,(J3[0]+J3[1])/2)])
    walk([(1.20,ym_),(WIX+1.00,(yd0+yd1)/2+0.35)]); walk([(1.90,ym_),(EIX-1.00,yc0+0.95)])
    def clr(p0,p1,txt,dx=0.8):
        a_,b_=m(*p0),m(*p1); pax.annotate('',xy=b_,xytext=a_,arrowprops=dict(arrowstyle='<|-|>',mutation_scale=3,lw=PEN['hh'],color=BLU),zorder=6.7)
        pax.text((a_[0]+b_[0])/2+dx,(a_[1]+b_[1])/2+0.9,txt,fontsize=1.6,color=BLU,ha='center',va='center',zorder=6.75,bbox=dict(fc='white',ec='none',pad=0.05,alpha=0.85))
    clr((WIX+1.45,yA-0.30),(EIX-0.60,yA-0.30),f'bebas {(EIX-0.60-WIX-1.45)*100:.0f}',dx=0)
    clr((WIX+0.50,(J3[0]+J3[1])/2-0.55),(bx0,(J3[0]+J3[1])/2-0.55),f'bebas {(bx0-WIX-0.50)*100:.0f}',dx=0)
    # ---- label ruang ----
    T(1.85,DY+0.85,'R. POS / JAGA',fs=2.7,weight='bold'); T(1.85,DY+0.63,f'{RP.area:.1f} m² • FL +0,20'.replace('.',',',1),fs=1.7)
    yI=(J3[1]+by0)/2+0.35 if by0-J3[1]>0.6 else (yB+by0)/2
    T(1.55,HI-0.85,'R. ISTIRAHAT',fs=2.7,weight='bold'); T(1.55,HI-1.07,f'{RI.area:.1f} m² • FL +0,20'.replace('.',',',1),fs=1.7)
    TL(WIX+0.30,(yd0+yd1)/2,'MEJA LOKET & REGISTRASI',rotation=90,fs=1.4)
    TL(EIX-0.30,yc0+0.60,'CCTV',rotation=90,fs=1.5); TL((rk0+rk1)/2,yA-0.15,'rak HT/kunci',fs=1.3); TL(WIX+0.48,P1[0]-0.35,'APAR',fs=1.3)
    TL((bx0+bx1)/2,by0+0.85,'KASUR 90×200',rotation=90,fs=1.5); TL((lx0+lx1)/2,HI-0.22,'LOKER',fs=1.4); TL(WIX+0.25,(J3[0]+J3[1])/2,'MEJA',rotation=90,fs=1.3); TL(bx0-0.225,by1-0.58,'nakas',fs=1.2)
    def tg(x,y,s_):
        p=m(x,y); pax.add_patch(MPoly([(p[0]-2.2,p[1]),(p[0]-1.3,p[1]+1.2),(p[0]+1.3,p[1]+1.2),(p[0]+2.2,p[1]),(p[0]+1.3,p[1]-1.2),(p[0]-1.3,p[1]-1.2)],closed=True,fc='white',ec=INK,lw=PEN['hh'],zorder=7.3))
        pax.text(*p,s_,fontsize=2.2,ha='center',va='center',zorder=7.4,weight='bold')
    tg(-0.75,(P1[0]+P1[1])/2+0.45,'P1'); tg((P2[0]+P2[1])/2+0.15,yB+0.30,'P2')
    tg(-0.75,(J2[0]+J2[1])/2,'J2'); tg(-0.75,(J3[0]+J3[1])/2,'J3'); tg((J5[0]+J5[1])/2,H_+0.40,'J5')
    tg(*sp((J1[0]+J1[1])/2,-0.50),'J1'); tg(*sp((J6[0]+J6[1])/2,-0.50),'J6')
    # ---- as kolom ----
    yb=H_+1.47
    for lab_,x in (('1',0.0),('2',W_)):
        ln((x,-0.2 if x==0 else DY-0.2),(x,yb-0.19),c='#888',lw=PEN['hh'],ls=(0,(8,2,1.5,2)),zorder=4.8); p=m(x,yb); pax.add_patch(Circle(p,1.9,fc='white',ec=INK,lw=PEN['hh'],zorder=7)); pax.text(*p,lab_,fontsize=3,ha='center',va='center',zorder=7.1)
    for lab_,y0 in (('A',DY),('B',YM),('C',H_)):
        x0=-2.75; ln((x0+0.19,y0),(W_+0.3,y0),c='#888',lw=PEN['hh'],ls=(0,(8,2,1.5,2)),zorder=4.75); p=m(x0,y0)
        pax.add_patch(Circle(p,1.9,fc='white',ec=INK,lw=PEN['hh'],zorder=7)); pax.text(*p,lab_,fontsize=3,ha='center',va='center',zorder=7.1)
    # ---- dimensi ----
    def dch(pts,y=None,x=None,fs=1.9):
        for a_,b_ in zip(pts[:-1],pts[1:]):
            p0,p1=(m(a_,y),m(b_,y)) if y is not None else (m(x,a_),m(x,b_))
            pax.plot([p0[0],p1[0]],[p0[1],p1[1]],c=INK,lw=PEN['hh'],zorder=7)
            for q_ in (p0,p1): pax.plot([q_[0]-0.7,q_[0]+0.7],[q_[1]-0.7,q_[1]+0.7],c=INK,lw=PEN['h'],zorder=7)
            vert=abs(p1[0]-p0[0])<1e-6; mm_=((p0[0]+p1[0])/2,(p0[1]+p1[1])/2)
            if abs(b_-a_)>0.26: pax.text(mm_[0]+(-1.2 if vert else 0),mm_[1]+(0 if vert else 1.1),f'{(b_-a_)*100:.0f}',fontsize=fs,ha='center',va='center',rotation=90 if vert else 0,zorder=7.1,bbox=dict(fc='white',ec='none',pad=0.02,alpha=0.8))
    def dal(s_pts,o=-0.80,fs=1.7):                                                            # dimensi sejajar dinding miring
        for a_,b_ in zip(s_pts[:-1],s_pts[1:]):
            p0,p1=m(*sp(a_,o)),m(*sp(b_,o)); pax.plot([p0[0],p1[0]],[p0[1],p1[1]],c=INK,lw=PEN['hh'],zorder=7)
            for q_ in (p0,p1): pax.plot([q_[0]-0.7,q_[0]+0.7],[q_[1]-0.7,q_[1]+0.7],c=INK,lw=PEN['h'],zorder=7)
            c_=m(*sp((a_+b_)/2,o-0.17)); pax.text(*c_,f'{(b_-a_)*100:.0f}',fontsize=fs,ha='center',va='center',rotation=math.degrees(th),zorder=7.1)
        for s_ in (0,L): ln(sp(s_,-0.05),sp(s_,o-0.08),c=INK,lw=PEN['hh']*0.7,zorder=7)
    dal([0,J1[0],J1[1],J6[0],J6[1],L])
    dch([round(XJ,3),round(W_,3)],y=DY-0.45)
    dch(sorted(set([0,round(yW0,3),J2[0],J2[1],P1[0],P1[1],round(YM,3),J3[0],J3[1],H_])),x=-0.55,fs=1.6)
    dch([round(DY,3),round(YM,3),H_],x=W_+0.75); dch([0,round(DY,3),H_],x=W_+1.40)
    dch([0,P2[0],P2[1],J5[0],J5[1],W_],y=H_+0.68,fs=1.6); dch([0,W_],y=H_+1.05)
    nx_,ny_=m(W_+2.3,H_+0.2); pax.annotate('',xy=(nx_,ny_+4.5),xytext=(nx_,ny_-1.5),arrowprops=dict(arrowstyle='-|>',lw=PEN['s'],color=INK)); pax.text(nx_,ny_+6.0,'U',fontsize=3.2,ha='center',va='center',weight='bold')
    title(*GL['Ct'],'C','DENAH POS SATPAM — LOD 400',f'1 : {sc:.0f}')
    # ---- jadwal + catatan + legenda ----
    sx_,sy_=GL.get('Csch',(None,None))
    if sx_ is None: return
    WR=GL.get('Cwrap',100); fs_=GL.get('Cnfs',2.4); lh=fs_*GL.get('fs',1.0)*0.62+0.5
    pax.text(sx_,sy_,'JADWAL PINTU & JENDELA',fontsize=3.3,weight='bold',va='top'); y_=sy_-4.2
    rows=[('P1','Pintu alum. 90×210 + closer, dinding barat (dari lajur motor), trap +0,10'),('P2','Pintu HPL 90×210, sekat pos ↔ istirahat'),
          ('J1','Jendela kaca geser 2 panel 120×120, dinding miring (hadap gerbang & pintu swing)'),
          ('J2','Jendela loket geser 150×110, dinding barat (hadap lajur motor)'),('J3','Jendela geser 90×120, dinding barat (atas meja)'),
          ('J5','Jendela nako 90×60, dinding utara (atas kasur)'),('J6',f'Jendela kaca mati {w6*100:.0f}×120, dinding miring: pantau corong & jembatan tanpa buka pagar')]
    for a_,b_ in rows:
        ls_=textwrap.wrap(b_,WR-4)
        pax.text(sx_,y_,a_,fontsize=fs_,va='top',weight='bold')
        for j_,l_ in enumerate(ls_): pax.text(sx_+5.0,y_-j_*lh,l_,fontsize=fs_,va='top')
        y_-=lh*len(ls_)+0.2
    y_-=1.4; pax.text(sx_,y_,'CATATAN',fontsize=3.3,weight='bold',va='top'); y_-=4.2
    pts=[f'Outline = massa pos di siteplan ({W_:.2f} × {H_:.2f} m); muka barat pos = as gerbang, dinding timur menempel tembok pagar batas.'.replace('.',',').replace(',  ','. '),
         f'Dinding miring = tembok corong ({XJ-XK:.2f} × {DY:.2f} m, panjang {L:.2f} m) + lurus corong {W_-XJ:.2f} m; sekat r. pos/istirahat di as B.'.replace('.',','),
         'Stasiun jaga: meja loket & registrasi di dinding barat; 1 kursi melihat lajur motor (J2), gerbang & pintu swing (J1), corong/jembatan (J6).',
         'Semua pintu bersih 90 cm; jalur sirkulasi bebas ≥ 90 cm (garis titik biru).',
         'Tanpa WC (WC terdekat: blok WC utara); tanpa AC, ventilasi silang J3–J5.',
         'Finishing: bata ringan 10 + plester-aci, cat emulsi; plafon gypsum +3,00; dak beton t=12 + waterproofing, overstek 60 (tidak melewati pagar); lantai granit 60×60.']
    for p_ in pts:
        ls_=textwrap.wrap(p_,WR-3)
        pax.text(sx_,y_,'•',fontsize=fs_,va='top')
        for j_,l_ in enumerate(ls_): pax.text(sx_+2.2,y_-j_*lh,l_,fontsize=fs_,va='top')
        y_-=lh*len(ls_)+0.25
    y_-=1.4; pax.text(sx_,y_,'LEGENDA ARSIR',fontsize=3.3,weight='bold',va='top'); y_-=4.6
    leg=[('pos',C_POS,'R. pos / jaga (granit 60×60)'),('ist',C_IST,'R. istirahat (granit 60×60)'),('fen','#8a8a8a','Tembok pagar batas (eks.)'),
         ('wall','#3c3c3c','Dinding bata ringan 15 cm'),('col',INK,'Kolom beton 20/20'),('walk',None,'Jalur sirkulasi bebas'),('chair',None,'Ruang gerak duduk Ø90')]
    NC_=GL.get('Clegcols',1); CW_=GL.get('Clegw',40); y0_=y_
    for i_,(k_,c_,tx_) in enumerate(leg):
        col_=i_//((len(leg)+NC_-1)//NC_); sx_=GL['Csch'][0]+col_*CW_
        if i_%((len(leg)+NC_-1)//NC_)==0: y_=y0_
        bx_=[(sx_,y_-2.0),(sx_+5,y_-2.0),(sx_+5,y_),(sx_,y_)]
        if k_=='walk': pax.plot([sx_,sx_+5],[y_-1,y_-1],c=BLU,lw=PEN['h'],ls=(0,(1,1.2)))
        elif k_=='chair': pax.add_patch(Circle((sx_+2.5,y_-1),1.1,fill=False,ec='#9a9a9a',lw=PEN['hh'],ls=(0,(1.5,1.2))))
        else: pax.add_patch(MPoly(bx_,closed=True,fc=c_,ec=INK,lw=PEN['hh']))
        pax.text(sx_+6.5,y_-1.0,tx_,fontsize=fs_,va='center'); y_-=2.7


GL_A3=dict(Bsc=150.0,W=420,H=297,A=(16,66),win=(-14.0,38.0,45.0+P['DV'],99.0+P['DV']),At=(16,58),nxy=(-30,49),B=(232,236),Bt=(230,214),C=(365,190),Ct=(232,145),Csc=100.0,Csch=(232,208),Cwrap=120,Cnfs=2.1,Clegcols=2,Clegw=40,
           E=(226,200),D=(232,118),Dt=(230,132),Dn=(232,71),Sn=(232,66),fs=1.0,E_on=False)
def sheet_gate(pdf, fig=None, GL=None):
    import style as S
    PEN=S.PEN
    GL=GL or GL_A3; own=fig is None
    if own:
        fig=plt.figure(figsize=A3)
        kop(fig,'DETAIL GERBANG, POS SATPAM\n& PERKERASAN','ARS-04','1:250 / 1:100 / 1:25','04 / 07')
    pax=fig.add_axes([0,0,1,1]); pax.set_xlim(0,GL['W']); pax.set_ylim(0,GL['H']); pax.axis('off')
    def _scale_txt(a__,k__):
        if k__==1.0: return
        _t=a__.text
        def _tx(*a_,**kw):
            if 'fontsize' in kw: kw['fontsize']=kw['fontsize']*k__
            return _t(*a_,**kw)
        a__.text=_tx
    _scale_txt(pax,GL['fs'])
    def title(x,y,code,txt,sc):
        pax.add_patch(Circle((x+4,y),4,fill=False,ec=INK,lw=PEN['s'])); pax.text(x+4,y,code,fontsize=7,ha='center',va='center',weight='bold')
        pax.text(x+11,y+1.2,txt,fontsize=7,weight='bold',va='center'); pax.plot([x+11,x+11+len(txt)*2.0],[y-1.3,y-1.3],c=INK,lw=PEN['s'])
        pax.text(x+11,y-4,f'SKALA {sc}',fontsize=4.8,va='center')

    # ================= A. DENAH GERBANG 1:250 =================
    SC=250.0; U0_,U1_,V0_,V1_=GL['win']
    W=(U1_-U0_)*1000/SC; H=(V1_-V0_)*1000/SC
    ax=fig.add_axes([GL['A'][0]/GL['W'],GL['A'][1]/GL['H'],W/GL['W'],H/GL['H']]); _scale_txt(ax,GL['fs']); ax.set_xlim(-U1_,-U0_); ax.set_ylim(V0_,V1_); ax.set_aspect('equal'); ax.axis('off')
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
    for key,rr,a_,b_ in (('jemb',FR,JB0-MW,JB1+MW),):
        for g in gs(CTX[key]):
            ax.add_patch(MPoly(P_(g),closed=True,fc='white',ec=INK,lw=PEN['m'],zorder=5)); S.lines(ax,P_(g),0,0.5,c=S.LIGHT,z=5.1)
        for vv in (a_,b_):
            p0=l2p(XS+rr,vv);p1=l2p(0,vv); ax.plot([p0[0],p1[0]],[p0[1],p1[1]],c=INK,lw=PEN['xx'],zorder=5.3,solid_capstyle='butt')
    # perkerasan + hijau
    for g in gs(green): S.grass(ax,P_(g) if not len(g.interiors) else holed(g),sp=1.6,seed=3)
    if MAT=='paving':
        for g in gs(RIGID.difference(built)): S.paving(ax,P_(g) if not len(g.interiors) else holed(g),w=1.2,h=0.6,c='#b5b5b5')
        for g in gs(ASPAL): S.paving(ax,P_(g),w=0.8,h=0.4,c='#a5a5a5'); ax.add_patch(MPoly(P_(g),closed=True,fill=False,ec=INK,lw=PEN['s'],zorder=5.5))
    else:
        for g in gs(RIGID.difference(built)): S.concrete(ax,P_(g) if not len(g.interiors) else holed(g),sp=1.3,seed=4)
        for g in gs(ASPAL): S.stipple(ax,P_(g),sp=0.22,s=0.22,seed=5); ax.add_patch(MPoly(P_(g),closed=True,fill=False,ec=INK,lw=PEN['s'],zorder=5.5))
    for g in gs(PEDW): S.paving(ax,P_(g),w=0.8,h=0.4)
    for g in gs(PAVM):
        if MAT=='paving': S.grassblock(ax,P_(g),sp=0.6)
        else: S.paving(ax,P_(g),w=0.8,h=0.4)
    # kanstin tepi jalur karyawan & apron
    for g in gs(ASPAL): ax.add_patch(MPoly(P_(g),closed=True,fill=False,ec=INK,lw=PEN['m'],zorder=5.6))
    # bangunan
    for g,lab in [(pos,'POS\n2 RUANG'),(tumum,'KANTIN')]:
        for gg in gs(g):
            ax.add_patch(MPoly(P_(gg),closed=True,fc='white',ec=INK,lw=PEN['b'],zorder=6)); S.lines(ax,P_(gg),45,0.5,c=S.LIGHT,z=6.1)
            ctr=gg.centroid; ax.text(*l2p(ctr.x,ctr.y),lab,fontsize=5.2,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    _pg=pos_geom(); ax.plot(*zip(l2p(_pg['UW'],_pg['v_part']),l2p(_pg['UE'],_pg['v_part'])),c=INK,lw=PEN['s'],zorder=6.5)
    # pagar
    for g in gs(PAGAR): ax.add_patch(MPoly(P_(g),closed=True,fc=INK,ec=INK,lw=PEN['h'],zorder=7))
    for q,w in [((GD,G0-TP/2),0.5),((GD,GS+TPM/2),0.6),((GD,SWV1+TP/2),0.4)]:
        p=l2p(*q); ax.add_patch(Rectangle((p[0]-w/2,p[1]-w/2),w,w,fc=INK,ec=INK,zorder=7.5))
    # parkir motor (stall) dalam jendela
    for g in gs(PAVMO):
        ax.add_patch(MPoly(P_(g),closed=True,fill=False,ec='#555',lw=PEN['hh'],zorder=5.7)); b_=g.bounds
        for vv in np.arange(b_[1],b_[3]+0.01,0.75):
            a_=l2p(b_[0],vv);b2_=l2p(b_[2],vv); ax.plot([a_[0],b2_[0]],[a_[1],b2_[1]],c='#999',lw=PEN['hh']*0.8,zorder=5.7)
    # PINTU GESER 11 m: daun tutup + REL V ±22 m + daun tersimpan (selatan)
    a=l2p(GD,G0);b=l2p(GD,GS); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['b'],ls=(0,(5,1.5)),zorder=7.2)
    RU=GD+0.35
    for du in (-0.06,0.06):
        r0=l2p(RU+du,RAIL0); r1=l2p(RU+du,GS+0.2); ax.plot([r0[0],r1[0]],[r0[1],r1[1]],c=INK,lw=PEN['hh'],zorder=7.3)
    for vv in np.arange(RAIL0+0.3,GS,0.6):
        p=l2p(RU,vv); ax.plot([p[0]-0.25,p[0]+0.25],[p[1],p[1]],c=INK,lw=PEN['hh']*0.8,zorder=7.3)
    p=l2p(RU,RAIL0); ax.add_patch(Rectangle((p[0]-0.3,p[1]-0.3),0.6,0.6,fc=INK,ec=INK,zorder=7.4))
    st=[l2p(GD+0.15,G0-P['GATE_SL']),l2p(GD+0.55,G0-P['GATE_SL']),l2p(GD+0.55,G0),l2p(GD+0.15,G0)]
    ax.add_patch(MPoly(st,closed=True,fill=False,ec=INK,lw=PEN['h'],ls=(0,(2,1)),zorder=7.3))
    ax.annotate('',xy=l2p(GD+1.4,G0-7.0),xytext=l2p(GD+1.4,G0-1.0),arrowprops=dict(arrowstyle='-|>',mutation_scale=7,lw=PEN['s'],color=INK),zorder=9)
    ax.text(*l2p(GD+4.6,G0-7.0),'daun DIGESER\nke selatan\n(tersimpan\ndi atas rel)',fontsize=3.8,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(GD+3.0,RAIL0+0.3),'stopper\nujung rel',fontsize=3.2,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.1))
    # PINTU SWING 1,10 m: engsel di tiang pojok, daun buka ke dalam
    g0=l2p(GD,SWV0);g1=l2p(GD,SWV1); ax.plot([g0[0],g1[0]],[g0[1],g1[1]],c='white',lw=PEN['xx']*2,zorder=7.35,solid_capstyle='butt')
    a=l2p(GD,SWV0);b=l2p(GD+P['GATE_SW'],SWV0); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['m'],zorder=7.4)
    ax.add_patch(matplotlib.patches.Arc(l2p(GD,SWV0),2*P['GATE_SW'],2*P['GATE_SW'],theta1=90,theta2=180,lw=PEN['h'],ls=(0,(1.5,1)),zorder=7.4))
    # trailer 40' contoh di area tunggu
    TV=TRUK_Y; tr=R(GD+1.0,GD+17.5,TV-1.25,TV+1.25)
    ax.add_patch(MPoly(P_(tr),closed=True,fill=False,ec=INK,lw=PEN['s'],ls=(0,(4,1.5)),zorder=8))
    ax.add_patch(MPoly(P_(R(GD+14.5,GD+17.5,TV-1.25,TV+1.25)),closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=8))
    ax.text(*l2p(GD+8.0,TV),'TRAILER 40\' ±16,5 m\nmenunggu di dalam gerbang',fontsize=4.2,ha='center',va='center',zorder=8.5,bbox=dict(fc='white',ec='none',pad=0.2))
    # sirkulasi
    def flow(pts,style,lw):
        P2=[l2p(*p) for p in pts]
        for p0,p1 in zip(P2[:-1],P2[1:]):
            ax.annotate('',xy=p1,xytext=p0,arrowprops=dict(arrowstyle='-|>,head_width=0.4,head_length=0.9',mutation_scale=5,lw=lw,color=INK,ls=style,shrinkA=0,shrinkB=0),zorder=9)
    _ai=(AI[0]+AI[1])/2; _ao=(AO[0]+AO[1])/2
    flow([(GD+0.8,66.6+DV),(_ai-3.0,66.6+DV),(_ai,70.0+DV),(_ai,98+DV)],(0,(3,1.5)),PEN['h'])                       # mobil masuk (lorong MASUK)
    flow([(U1_+2,FENCE_V-1.5),(U1_-4,73.6+DV),(GD+0.8,73.6+DV)],(0,(3,1.5)),PEN['h'])                          # mobil keluar (dari lorong KELUAR / jalur keluar)
    flow([(-9,67.3+DV),(-2,67.3+DV),(GD+2,67.3+DV),(30,67.3+DV)],'solid',PEN['s']); flow([(30,73.5+DV),(GD+2,73.5+DV),(-2,73.5+DV),(-9,73.5+DV)],'solid',PEN['s'])
    for seg in [[(-9,75.95+DV),(UPW+0.9,75.95+DV),(UPW+0.9,88.5+DV),(5.25,88.5+DV)],[(9.0,89.0+DV),(9.0,86.5+DV),(UPW+1.9,84.0+DV),(UPW+1.9,76.6+DV),(-9,76.6+DV)]]:
        flow(seg,(0,(1.5,1)),PEN['h'])                                                                      # motor (loop lewat muka loket POS)
    # dimensi
    def dim(p0,p1,txt,fs=5.4,off=0):
        a=l2p(*p0);b=l2p(*p1); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=9)
        ang=math.atan2(b[1]-a[1],b[0]-a[0])
        for q in (a,b): ax.plot([q[0]-0.6*math.cos(ang+math.pi/4),q[0]+0.6*math.cos(ang+math.pi/4)],[q[1]-0.6*math.sin(ang+math.pi/4),q[1]+0.6*math.sin(ang+math.pi/4)],c=INK,lw=PEN['f'],zorder=9)
        d=math.degrees(ang); d=d-180 if d>90 else (d+180 if d<-90 else d)
        ax.text((a[0]+b[0])/2,(a[1]+b[1])/2,txt,fontsize=fs,ha='center',va='center',rotation=d,zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    dim((XJ+1.4,JB0-MW-FR),(XJ+1.4,JB1+MW+FR),'TEPI JALAN '+f'{JW+2*MW+2*FR:.2f}'.replace('.',',')+' (jembatan '+f'{JW+2*MW:.2f}'.replace('.',',')+' + R1)',fs=4.4)
    dim((GD+2.2,G0),(GD+2.2,GS),'PINTU GESER '+f"{P['GATE_SL']:.2f}".replace('.',',')+' (truk & mobil)',fs=4.6)
    dim((GD+4.4,RAIL0),(GD+4.4,GS+0.2),'REL GESER '+f'{GS+0.2-RAIL0:.2f}'.replace('.',','),fs=4.2)
    dim((GD+2.2,SWV0),(GD+2.2,SWV1),f"{P['GATE_SW']:.2f}".replace('.',','),fs=3.6); dim((GD+2.2,GS),(GD+2.2,SWV0),'0,50',fs=3.0)
    dim((0,JB0-MW-1.5),(GD,JB0-MW-1.5),f'{GD:.2f} (corong)'.replace('.',','),fs=5); dim((0,JB1-1.0),(CKS,JB1-1.0),f'{CKS:.2f}'.replace('.',','),fs=3.6); dim((0,JB0+1.0),(CKS,JB0+1.0),f'{CKS:.2f}'.replace('.',','),fs=3.6)
    dim((0.6,JB0-MW),(0.6,JB1+MW),'',fs=3.6); ax.text(*l2p(1.25,VC-3.5),f'{JW+2*MW:.2f} (jembatan)'.replace('.',','),fontsize=3.4,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.1))
    dim((GD-1.0,CK0),(GD-1.0,CK1),f'{CK1-CK0:.2f}'.replace('.',','),fs=4.2)
    dim((XS,VC+4.5),(GD,VC+4.5),f'{GD-XS:.2f} (tepi jalan → pintu)'.replace('.',','),fs=5)
    dim((XS,52),(0,52),'3,00',fs=5)
    ax.text(*l2p(XS+0.5,JB0-MW-1.8),'R1',fontsize=5,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(XS+0.5,JB1+MW+1.8),'R1',fontsize=5,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(-4.5,SWV1+3.2),'PINTU SWING '+f"{P['GATE_SW']:.2f}".replace('.',',')+'\n(khusus motor, engsel\ndi selatan, buka ke dalam)',fontsize=4.0,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec=INK,lw=PEN['hh'],pad=0.4))
    ax.annotate('',xy=l2p(GD-0.3,(SWV0+SWV1)/2),xytext=l2p(-1.0,SWV1+2.2),arrowprops=dict(arrowstyle='-|>',mutation_scale=5,lw=PEN['hh'],color=INK),zorder=9.6)
    ax.text(*l2p(UPW+1.3,81.0+DV),'LAJUR MOTOR',fontsize=2.8,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(6.5,95),'PARKIR MOTOR',fontsize=4.0,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(GD/2,VC+2.5),'AREA TUNGGU\nKONTAINER',fontsize=5,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(CLX,V0_+5),'JALAN RAYA',fontsize=5.6,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(-1.35,V0_+5),'SALURAN',fontsize=4.2,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(20,VC),'JALAN AKSES PABRIK 16,00',fontsize=5.6,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(_ai,92+DV),'LORONG 6,00 (2 arah)',rotation=90,fontsize=4.6,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(_ao,92),'JALUR KELUAR 6,00',rotation=90,fontsize=4.6,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(GD+1.2,RAIL0+4.0),'dinding pemandu\n(simpan daun)',fontsize=3.2,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.1))
    ax.text(*l2p(25,max(56,V0_+1.6)),('APRON PAVING K-450 t=10' if MAT=='paving' else 'APRON RIGID K-350'),fontsize=5.2,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    # potongan perkerasan tanda
    for (uu,vv,cd) in [(25,52+DV,'1'),(_ai,86.5+DV,'2'),(1.25,95.0+DV,'3'),(AI[0]-2.5,98.0+DV,'4')]:
        p=l2p(uu,vv); ax.add_patch(Circle(p,1.1,fc='white',ec=INK,lw=PEN['h'],zorder=10)); ax.text(*p,cd,fontsize=4,ha='center',va='center',weight='bold',zorder=10.5)
    # utara
    nu=float(np.array([0,1])@ux); nv_=float(np.array([0,1])@vy); nd=np.array([-nu,nv_]); nd/=np.linalg.norm(nd)
    nx,ny=GL['nxy']
    ax.annotate('',xy=(nx+nd[0]*3,ny+nd[1]*3),xytext=(nx-nd[0]*2,ny-nd[1]*2),arrowprops=dict(arrowstyle='-|>',mutation_scale=6,lw=PEN['s'],color=INK))
    ax.text(nx+nd[0]*4.2,ny+nd[1]*4.2,'U',fontsize=6,ha='center',va='center',weight='bold')
    clip_all(ax)
    title(*GL['At'],'A','DENAH GERBANG, JEMBATAN & SIRKULASI','1 : 250')

    # ================= B. TAMPAK PINTU GESER 1:100 =================
    _bk=1000.0/GL.get('Bsc',100.0); f=lambda x,z:(GL['B'][0]+x*_bk,GL['B'][1]+z*_bk)    # origin kiri bawah tiang
    def rect(x0,z0,x1,z1): return [f(x0,z0),f(x1,z0),f(x1,z1),f(x0,z1)]
    _SL=P['GATE_SL']; _SW=P['GATE_SW']; _xa=0.4+_SL; _xb=_xa+0.5; _xc=_xb+_SW; _GW=_xc+0.4
    pax.plot([f(-0.6,0)[0],f(_GW+0.6,0)[0]],[f(0,0)[1]]*2,c=INK,lw=PEN['b'])
    S.lines(pax,rect(-0.6,-0.3,_GW+0.6,0),45,0.9,c=S.HAT,z=2)
    for x0,wp in ((0,0.4),(_xa,0.5),(_xc,0.4)):
        pax.add_patch(MPoly(rect(x0,0,x0+wp,2.6),closed=True,fc='white',ec=INK,lw=PEN['m'],zorder=4)); S.concrete(pax,rect(x0,0,x0+wp,2.6),sp=1.1,z=4.1)
        pax.add_patch(MPoly(rect(x0-0.05,2.6,x0+wp+0.05,2.7),closed=True,fc=INK,ec=INK,zorder=4.2))
    for d0,d1,wheel in ((0.4,_xa,True),(_xb,_xc,False)):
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
    pax.plot([f(0.4,0.02)[0],f(_xa,0.02)[0]],[f(0,0.02)[1]]*2,c=INK,lw=PEN['s'],zorder=5)
    _c=lambda v_: f'{v_:.2f}'.replace('.',',')
    for a_,b_,t in ((0.4,_xa,_c(_SL)+' geser (truk)'),(_xb,_xc,_c(_SW)),(_xa,_xb,'0,50'),(0,_GW,_c(_GW)+' (luar tiang)')):
        zz=(3.15 if t!='0,50' else 2.9) if 'luar' not in t else 3.6
        pax.plot([f(a_,zz)[0],f(b_,zz)[0]],[f(0,zz)[1]]*2,c=INK,lw=PEN['hh'])
        for q in (a_,b_): pax.plot([f(q,zz)[0]]*2,[f(0,zz-0.12)[1],f(0,zz+0.12)[1]],c=INK,lw=PEN['hh'])
        pax.text(f((a_+b_)/2,zz)[0],f(0,zz+0.15)[1],t,fontsize=4.2,ha='center',va='bottom')
    pax.plot([f(_GW+0.4,0)[0]]*2,[f(0,0)[1],f(0,2.4)[1]],c=INK,lw=PEN['hh']); pax.text(f(_GW+0.7,1.2)[0],f(0,1.2)[1],'2,40',fontsize=4.2,rotation=90,va='center')
    # label bernomor + tabel ringkas (2 kolom)
    def btag(x,z,n,lx=None,lz=None):
        p=f(x,z)
        if lx is not None:
            q=f(lx,lz); pax.plot([p[0],q[0]],[p[1],q[1]],c=INK,lw=PEN['hh'],zorder=6.9); p=q
        pax.add_patch(Circle(p,1.5,fc=INK,ec=INK,zorder=7)); pax.text(*p,n,fontsize=3.2,color='white',weight='bold',ha='center',va='center',zorder=7.1)
    btag(0.4+_SL/2,1.30,'1'); btag(2.0,0.04,'2',2.0,-0.55); btag((_xb+_xc)/2,1.30,'3'); btag(0.2,1.90,'4')
    _bk_=1000.0/GL.get('Bsc',100.0)
    LB=[('1',f'Daun geser {_c(_SL)} — hollow 50×100 + jeruji 40×40'),('2',f'Rel V ±{GS+0.2-RAIL0:.1f} m + 2 roda, motor otomatis'.replace('.',',')),
        ('3',f'Swing motor {_c(_SW)} — engsel + grendel, buka ke dalam'),('4','Tiang beton 40/40 (tengah 50/50), tinggi 2,60')]
    x0_,y0_=f(0.6,-0.9)[0],f(0,-0.9)[1]-1.2; cw_=f(7.0,0)[0]-f(0,0)[0]
    for k_,(n_,tx_) in enumerate(LB):
        xx_=x0_+(k_%2)*cw_; yy_=y0_-(k_//2)*3.4
        pax.add_patch(Circle((xx_+1.4,yy_),1.25,fc=INK,ec=INK)); pax.text(xx_+1.4,yy_,n_,fontsize=2.8,color='white',weight='bold',ha='center',va='center')
        pax.text(xx_+3.4,yy_,tx_,fontsize=3.0,va='center')
    title(*GL['Bt'],'B',f'TAMPAK PINTU GESER {_c(_SL)} m + SWING {_c(_SW)} m',f"1 : {GL.get('Bsc',100.0):.0f}")

    # ================= C. DENAH POS SATPAM — LOD 400 =================
    draw_pos_lod400(pax,GL,PEN,S,title)
    draw_sal_inset(pax,GL,PEN,S,title)

    # ================= E. bundaran dihapus =================
    if GL['E_on']: pax.text(*GL['E'],('E — UJUNG JALAN PABRIK: HAMMERHEAD T 66 × 15 m\n'
                      '• Disimulasikan: trailer 40\' putar balik 3 titik, damkar lolos.\n'
                      '• Permen PU 26/2008 butir 2.3.4.2: akses damkar >46 m\n'
                      '  wajib fasilitas belokan → terpenuhi (lengan 2 × 24 m).\n'
                      '• Trailer: maju ke lengan utara → mundur ke lengan selatan → maju keluar.\n'
                      '• Jalur damkar 8 m + saluran 1 m kiri-kanan di tiap jeda api 10 m.'),fontsize=4.2,va='top',linespacing=1.5)

    # ================= D. POTONGAN PERKERASAN 1:25 =================
    secs=[('1','PAVING K-450 (truk)',[('Paving heavy duty K-450 t=10 cm (interlock)','pav',0.10),('Pasir urug t=5 cm','sand',0.05),('Base kelas A t=25 cm','base',0.25),('Sirtu dipadatkan t=20 cm','sirtu',0.20)]),
          ('2','PAVING K-350 (karyawan)',[('Paving K-350 t=8 cm','pav',0.08),('Pasir urug t=5 cm','sand',0.05),('Base kelas A t=20 cm','base',0.20),('Sirtu t=15 cm','sirtu',0.15)]),
          ('3','PAVING K-300 (pedestrian)',[('Paving K-300 t=6 cm','pav',0.06),('Pasir urug t=5 cm','sand',0.05),('Sirtu dipadatkan t=15 cm','sirtu',0.15)]),
          ('4','GRASS BLOCK',[('Grass block K-300 t=10 cm + rumput','gb',0.10),('Pasir t=5 cm','sand',0.05),('Base kelas A t=20 cm','base',0.20)])] if MAT=='paving' else \
         [('1','RIGID K-350 (truk/apron)',[('Beton K-350 t=25 cm, wiremesh M8-150','conc',0.25),('Lantai kerja K-100 t=5 cm','lean',0.05),('Sirtu dipadatkan t=20 cm','sirtu',0.20)]),
          ('2','ASPAL (jalur karyawan)',[('AC-WC 4 cm','asp',0.04),('AC-BC 6 cm','asp2',0.06),('Base kelas A t=20 cm','base',0.20),('Sirtu t=15 cm','sirtu',0.15)]),
          ('3','PAVING (parkir & pedestrian)',[('Paving K-300 t=8 (mobil) / 6 cm (motor)','pav',0.08),('Pasir urug t=5 cm','sand',0.05),('Sirtu dipadatkan t=15 cm','sirtu',0.15)]),
          ('4','GRASS BLOCK (jeda api)',[('Grass block K-300 t=10 cm + rumput','gb',0.10),('Pasir t=5 cm','sand',0.05),('Base kelas A t=20 cm','base',0.20)])]
    for i,(cd,nm,lay) in enumerate(secs):
        ox=GL['D'][0]+i*44; oy=GL['D'][1]; sc=40.0   # 1:25 -> 1 m = 40 mm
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
    pax.text(*GL['Dn'],'Tanah dasar: urugan dipadatkan 95% SPD (lapis 20 cm), CBR ≥ 6%.',fontsize=4.2,va='center')
    title(*GL['Dt'],'D','POTONGAN TIPIKAL PERKERASAN','1 : 25')
    # catatan sirkulasi
    import textwrap as _tw
    _sn=[f'Truk & mobil: jembatan {JW+2*MW:.0f} m (R{FR:.0f} → {JW+2*MW+2*FR:.0f} m) → corong {GD:.0f} m (lurus {str(round(CKS,1)).replace('.',',')} + miring {str(round(GD-CKS,1)).replace('.',',')}) → pintu geser {str(P["GATE_SL"]).replace(".",",")} m → jalan pabrik 16 m.',
         f'Mobil: lorong 6 m → baris hadap utara di muka kantor ({sum(1 for g in _STALLS if abs(g.bounds[1]-PKN[0])<0.01 and g.bounds[0]>=KU0-0.01)}) + baris utara ({sum(1 for g in _STALLS if not (abs(g.bounds[1]-PKN[0])<0.01 and g.bounds[0]>=KU0-0.01))}); mundur ke drop-off 6 m (= hardstanding damkar) → jalur keluar 6 m.',
         f'Motor: swing {str(P["GATE_SW"]).replace(".",",")} m → loket → blok timur (lorong 1,5 searah) / blok selatan drop-off; parkir motor apron selatan lewat zebra; semua lorong blok 2,5 m 2 arah.',
         'Pos 2 ruang: r. pos/jaga (loket, registrasi, CCTV) + r. istirahat (kasur, loker); tanpa WC.']
    _ln=['SIRKULASI:']+[l_ for p_ in _sn for l_ in (lambda w: ['• '+w[0]]+['   '+x for x in w[1:]])(_tw.wrap(p_,GL.get('Snwrap',150)))]
    pax.text(*GL['Sn'],'\n'.join(_ln),fontsize=4.2,va='top',linespacing=1.5)
    if own: pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-04_preview.png',dpi=110); plt.close(fig)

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
    B=[('KONTAINER\nIMPOR CHINA',20,262),('RECEIVING\nA1',58,262),('INSPEKSI QC\nA2 (AQL, uji)',96,262),('GUDANG BAHAN\nA3–A7',134,262),
       ('REPACKING\nA8–A9',134,236),('BARANG JADI\nB3–B11',96,236),('DISPATCH B1\nE-COM B2',58,236),('TRUK / KURIR\nNASIONAL',20,236)]
    for t,x,y in B:
        ax.add_patch(Rectangle((x,y-7),32,14,fc='white',ec=INK,lw=PEN['m'])); ax.text(x+16,y,t,fontsize=5.0,ha='center',va='center',linespacing=1.25)
    def arr(a,b,ls='solid'): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',mutation_scale=6,lw=PEN['s'],color=INK,ls=ls))
    for (t1,x1,y1),(t2,x2,y2) in zip(B[:4],B[1:4]): arr((x1+32,y1),(x2,y2))
    arr((150,255),(150,243));
    for (t1,x1,y1),(t2,x2,y2) in zip(B[4:7],B[5:8]): arr((x1,y1),(x2+32,y2))
    # input kemasan, baterai, retur
    for t,x,y in [('KEMASAN, LABEL,\nLASER MARKING A11–A12',134,212),('PRODUK BERBATERAI\nA13 (kompartemen)',96,212),('RETUR / RMA\nB12',58,212)]:
        ax.add_patch(Rectangle((x,y-6),32,12,fc='white',ec=INK,lw=PEN['h'],ls=(0,(3,1.5)))); ax.text(x+16,y,t,fontsize=4.4,ha='center',va='center',linespacing=1.25)
    arr((150,218),(150,229),'dashed'); arr((112,218),(112,229),'dashed'); arr((74,229),(74,218),'dashed')
    ax.text(18,201,'Di lini repacking: buka kemasan asal → uji fungsi / burn-in (lampu 2–8 jam, PJU surya di area uji outdoor)\n'
                   '→ rebranding (laser marking / label logo INScom®, label SNI & Bahasa Indonesia, kartu garansi) → kemas ulang\n'
                   '→ QC akhir (sampling AQL) → barang jadi. Retur garansi masuk B12, suku cadang kembali ke lini.',fontsize=4.3,va='top',linespacing=1.5)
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
    for g,lab in [(kantor,'K'),(musholla,''),(toilet,''),(tumum,''),(pos,''),(genset,''),(tpsb3,''),(util_gwt,''),(util_ipal,'')]:
        kax.add_patch(MPoly(sc(g),fc='#444',ec=INK,lw=0.3))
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
    others=[('Kantor 3 lt (15×36)','—',1620.0,'L1 lobby + showroom, L2 kantor, L3 training dealer'),
            ('Musholla + WC + pos','—',115.0,'klaster di balik GSB sebelah pos'),
            ('Genset + TPS B3 + pompa','—',100.0,'B3: baterai, lampu & e-waste rusak'),
            ('RTH belakang','RTH',None,'kosong — cadangan / area uji tahap berikut')]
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

exec(open('/home/claude/work_e/sheets_b.py').read())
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
for g,lab in [(kantor,'KANTOR 15x36'),(musholla,'MUSHOLLA 8x6'),(toilet,'WC WUDHU 4x6'),(tumum,'WC 3x6'),(pos,'POS SATPAM'),(gardu,'GARDU PLN'),(util_gwt,'R.POMPA'),(util_ipal,'TPS'),(genset,'GENSET'),(tpsb3,'TPS B3')]:
    pl(g,'A-BANGUNAN'); c=g.centroid; tx(lab,(c.x,c.y),1.2,rot=math.degrees(math.atan2(ux[1],ux[0]))+180)
[pl(gg,'A-PARKIR') for gg in getattr(PAVM,'geoms',[PAVM])]; c=PAVM.centroid; tx(f'PARKIR MOBIL {len(_STALLS)} SLOT',(c.x,c.y),1.2,rot=math.degrees(math.atan2(ux[1],ux[0]))+180)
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
for s,(x,y),hh in [('PT SELARAS ADHI PERKASA',(4,24),2.6),('PROYEK:',(55,33),1.6),('PABRIK INSCOM',(55,28),2.4),('MOJOWIRYO, KEMLAGI',(55,24),2.4),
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
for g in [kantor,pos,gardu,util_gwt,util_ipal,musholla,toilet,tumum,genset,tpsb3]: H(g,'H-ATAP-BETON','ANSI31',0.6)
msp.add_line(l2u(GD+0.35,RAIL0),l2u(GD+0.35,GS+0.2),dxfattribs={'layer':'A-PAGAR'})   # rel geser
msp.add_line(l2u(GD,SWV0),l2u(GD+P['GATE_SW'],SWV0),dxfattribs={'layer':'A-PAGAR'})   # daun swing (buka)
msp.add_arc(l2u(GD,SWV1),P['GATE_SW'],0,360,dxfattribs={'layer':'A-PAGAR','linetype':'DASHED'}) if False else None
pl(GATE_APRON,'A-PERKERASAN')
c=motor.centroid; tx('PARKIR MOTOR +-120',(c.x,c.y),1.2,rot=math.degrees(math.atan2(ux[1],ux[0]))+180)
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
