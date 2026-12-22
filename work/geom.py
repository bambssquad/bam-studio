import os
"""Geometri lahan Mojowiryo + layout gudang (PARAMS terkunci dari sketsa Bam)."""
import math, json
import numpy as np
from shapely.geometry import Polygon, LineString, box
from shapely import affinity

# ---- batas lahan: titik PDF hal.2 (pt) ; UTM 49S dari label CAD (X=N, Y=E di gambar) ----
PDF = [(30.66,611.98),(860.9,669.4),(884.0,330.86),(261.45,232.31),(257.52,193.56),(81.9,166.87)]
KNOWN = {0:(649547.852,9179823.867), 1:(649896.201,9179799.777),
         2:(649905.893,9179941.817), 5:(649569.354,9180010.622)}
# similarity fit pdf->utm (y pdf ke bawah)
A=[];B=[]
for i,(E,N) in KNOWN.items():
    x,y=PDF[i]; A.append([x,-y,1,0]); A.append([y,x,0,1]); B+= [E,N]
# E = a*x - b*(-y)... use general: E = a x + b y' + c ; N = -b x + a y' + d with y'=-y
A=[];B=[]
for i,(E,N) in KNOWN.items():
    x,y=PDF[i]; yp=-y
    A.append([x, -yp, 1, 0]); B.append(E)
    A.append([yp, x, 0, 1]); B.append(N)
a,b,c,d=np.linalg.lstsq(np.array(A),np.array(B),rcond=None)[0]
def pdf2utm(x,y):
    yp=-y; return (a*x-b*yp+c, b*x+a*yp+d)
UTM=[pdf2utm(*p) for p in PDF]
for i,(E,N) in KNOWN.items():
    UTM[i]=(E,N)   # pakai angka CAD persis

ORIGIN=UTM[1]                       # SE corner
ux=np.array(UTM[0])-np.array(UTM[1]); ux/=np.linalg.norm(ux)   # arah barat sepanjang sisi selatan
vy=np.array([-ux[1],ux[0]])                                       # tegak lurus, ke utara
if vy[1]<0: vy=-vy
def l2u(u,v):  # lokal -> UTM
    p=np.array(ORIGIN)+u*ux+v*vy; return (float(p[0]),float(p[1]))
def u2l(E,N):
    q=np.array([E,N])-np.array(ORIGIN); return (float(q@ux), float(q@vy))
LOC=[u2l(*p) for p in UTM]
SITE=Polygon(LOC)

# ---- PARAMS (terkunci) ----
P=dict(B_MAX=102.0, GSB=12.0, PARKIR_D=20.0, KANTOR_D=12.0, KANTOR_W=15.0, U0=35.0, U0_MIN=40.0,
       STRIP_S=2.5, BLOK_S=60.0, JALAN=16.0, BLOK_N=66.0, STRIP_N=2.5,
       BAY=23.0, REAR=6.0, KANTOR_V0=123.0,
       JEMBATAN_W=18.0, POS=(4.0,6.0))
if os.environ.get('SHIFT6')=='1': P['BLOK_S']=66.0                 # Rev-64: gudang A 66 m, jalan/gerbang/jembatan geser 6 m ke utara, B mundur 6 m
P['V_SB0']=P['STRIP_S']; P['V_SB1']=P['V_SB0']+P['BLOK_S']
P['V_R0']=P['V_SB1']; P['V_R1']=P['V_R0']+P['JALAN']
P['V_NB0']=P['V_R1']; P['V_NB1']=P['V_NB0']+P['BLOK_N']
P['DV']=P['V_R0']-62.5

def north_v(u):
    """v batas utara pada posisi u (ambil max dari irisan garis u=konst dg polygon)."""
    ln=LineString([(u,-50),(u,400)]).intersection(SITE)
    ys=[c[1] for g in getattr(ln,'geoms',[ln]) for c in g.coords]
    return max(ys)
def west_u(v):
    ln=LineString([(-50,v),(500,v)]).intersection(SITE)
    xs=[c[0] for g in getattr(ln,'geoms',[ln]) for c in g.coords]
    return max(xs)

INNER = SITE.buffer(-2.5, join_style=2)      # strip keliling 2,5 m (pedestrian + saluran + pagar)
def top_v(u):
    ln=LineString([(u,-50),(u,400)]).intersection(INNER)
    ys=[c[1] for gg in getattr(ln,'geoms',[ln]) for c in gg.coords]
    return max(ys) if ys else -1
def west_inner(v):
    ln=LineString([(-50,v),(600,v)]).intersection(INNER); xs=[c[0] for g in getattr(ln,'geoms',[ln]) for c in g.coords]; return max(xs)
def build_back():
    """Unit dihitung dari BELAKANG: hammerhead T 15 m di batas barat, unit penuh (A 60 m, B s/d batas utara kelipatan 6),
    jeda api tiap 4 unit (dari belakang), sisa lebar masuk ke zona depan (U0 baru)."""
    VC_=(P['V_R0']+P['V_R1'])/2
    uw=min(west_inner(v) for v in np.linspace(P['V_SB0'],min(P['V_NB0']+P['B_MAX'],INNER.bounds[3]-0.05),200))   # sisi belakang lurus siku, unit B belakang 102 m    # Rev-29: tanpa hammerhead, massing mulai dari batas belakang
    u=uw; seq=[]; k=0
    while True:
        if u-P['BAY']<P['U0_MIN']-1e-6: break
        seq.append((u-P['BAY'],u,False)); u-=P['BAY']; k+=1
        if k%4==0:
            if u-P['JEDA']-P['BAY']<P['U0_MIN']-1e-6: break
            seq.append((u-P['JEDA'],u,True)); u-=P['JEDA']
    seq=seq[::-1]; P['U0']=seq[0][0]; P['B1_L']=66.0-P['DV']
    units=[]
    for bl in 'AB':
        ng=0; nj=0
        for (u0,u1,ar) in seq:
            if ar: nj+=1; no=100+nj
            else: ng+=1; no=ng
            if bl=='A': v0,v1=P['V_SB0'],P['V_SB1']
            else:
                v0=P['V_NB0']; tv=math.floor(max(top_v(u0+0.01),top_v(u1-0.01))*2)/2+0.5; v1=tv
                while v1-v0>=30 and not R_(u0,u1,v0,v1).within(INNER.buffer(0.15)): v1-=0.5
                if not ar:
                    L_=v1-v0
                    L_=P['B_MAX'] if L_>=P['B_MAX']-1.5 else 6*math.floor(L_/6+1e-9)   # unit belakang dipenuhkan 102 m (toleransi sudut ≤1,5 m ke strip tepi)
                    v1=v0+min(L_,P['B_MAX'])
                else: v1=min(v1,v0+P['B_MAX']+3.0)
            units.append(dict(blok=bl,no=no,u0=u0,u1=u1,v0=v0,v1=v1,arsir=ar))
    _b1=[x for x in units if x['blok']=='B' and not x['arsir']][0]; _b1['v1']=_b1['v0']+P['B1_L']   # B1 23x66 (masuk strip, didimensi)
    return units
def sumur_pt():
    """Sumur bor eksisting: ±133 m dari batas barat & ±119,4 m dari batas utara (data lapangan)."""
    from scipy.optimize import least_squares
    W=LineString([LOC[5],LOC[0]]); N=LineString([LOC[2],LOC[3],LOC[4],LOC[5]])
    from shapely.geometry import Point as _Pt
    r=least_squares(lambda p:[_Pt(*p).distance(W)-133.0,_Pt(*p).distance(N)-119.4],[216.0,41.0]); return tuple(r.x)
def jeda_ke_sumur(units):
    """VERSI: gudang yang kena sumur ditukar posisi dengan jeda api terdekat (jeda pindah ke lokasi sumur)."""
    su,sv=sumur_pt()
    for bl in 'AB':
        us=sorted([x for x in units if x['blok']==bl],key=lambda z:z['u0'])
        hit=[x for x in us if not x['arsir'] and x['u0']<=su<=x['u1'] and x['v0']<=sv<=x['v1']]
        if not hit: continue
        h=hit[0]; js=[x for x in us if x['arsir']]
        if not js: continue
        j=min(js,key=lambda z:abs((z['u0']+z['u1'])/2-su))
        W_=P['JEDA']; B_=h['u1']-h['u0']
        if abs(j['u0']-h['u1'])<0.01:                 # jeda di barat gudang
            j['u0'],j['u1']=h['u0'],h['u0']+W_; h['u0'],h['u1']=h['u0']+W_,h['u0']+W_+B_
        elif abs(j['u1']-h['u0'])<0.01:               # jeda di timur gudang
            h['u0'],h['u1']=j['u0'],j['u0']+B_; j['u0'],j['u1']=j['u0']+B_,j['u0']+B_+W_
        P['JEDA_SUMUR']=(bl,h['no'])
    units.sort(key=lambda z:(z['blok'],z['u0']))
    return units
def build():
    if os.environ.get('BACK','1')=='1':
        units=build_back()
        if os.environ.get('SUMUR_JEDA')=='1': units=jeda_ke_sumur(units)
        for x in units:                                              # Rev-65: B10 = 96 m (boleh masuk strip, sisa strip didimensi)
            if x['blok']=='B' and x['no']==10 and not x['arsir']: x['v1']=x['v0']+96.0
        for x in units: x['L']=x['u1']-x['u0']; x['W']=x['v1']-x['v0']; x['luas']=x['L']*x['W']
        return units, _other(units)
    units=[]
    # blok selatan: unit 23x60, jeda api 15 m di posisi ARSIR, sampai offset 2,5 m batas barat
    u=P['U0']; i=1
    while True:
        w=P['JEDA'] if i in ARSIR['A'] else P['BAY']
        if not R_(u,u+w,P['V_SB0'],P['V_SB1']).within(INNER.buffer(1e-6)): break
        units.append(dict(blok='A',no=i,u0=u,u1=u+w,v0=P['V_SB0'],v1=P['V_SB1'],arsir=i in ARSIR['A'])); u+=w; i+=1
    # blok utara: persegi bertangga, panjang sampai offset 2,5 m batas utara/barat
    u=P['U0']; i=1
    while True:
        w=P['JEDA'] if i in ARSIR['B'] else P['BAY']
        tv=math.floor(max(top_v(u+0.01),top_v(u+w-0.01))*2)/2
        v1=tv
        while v1-P['V_NB0']>=30 and not R_(u,u+w,P['V_NB0'],v1).within(INNER.buffer(1e-6)): v1-=0.5
        if v1-P['V_NB0']<30: break
        if i not in ARSIR['B']: v1=P['V_NB0']+6*math.floor((v1-P['V_NB0'])/6+1e-9)   # panjang kelipatan 6 (grid kolom 6 m)
        units.append(dict(blok='B',no=i,u0=u,u1=u+w,v0=P['V_NB0'],v1=v1,arsir=i in ARSIR['B'])); u+=w; i+=1
    # pengaman KDB <= 59,8 %: lepas unit paling belakang (blok B dulu) sampai lolos
    SMALL = 540 + 30 + 24 + 48 + 18 + 0 + 40 + 48 + 20 + 12 + 20      # kantor 15x36, pos, WC/wudhu, musholla, WC, mess, gardu, genset, pompa, tps, tps B3
    def kdb(): return (sum((x['u1']-x['u0'])*(x['v1']-x['v0']) for x in units if not x['arsir'])+SMALL)/SITE.area
    def trim():
        for bl in 'AB':
            while units and [x for x in units if x['blok']==bl][-1]['arsir']:
                units.remove([x for x in units if x['blok']==bl][-1])
    trim()
    while kdb() > 0.598:
        bl = 'B' if len([x for x in units if x['blok']=='B'])>=len([x for x in units if x['blok']=='A']) else 'A'
        units.remove([x for x in units if x['blok']==bl][-1]); trim()
    # isi sisa KDB s/d ±59,8 % dengan unit B parsial (panjang kelipatan 6, min 30 m)
    lastB=[x for x in units if x['blok']=='B'][-1]; i=lastB['no']+1; u=lastB['u1']
    room=0.598*SITE.area-(sum((x['u1']-x['u0'])*(x['v1']-x['v0']) for x in units if not x['arsir'])+SMALL)
    L6=6*math.floor(room/P['BAY']/6)
    if L6>=30 and i not in ARSIR['B']:
        tv=math.floor(max(top_v(u+0.01),top_v(u+P['BAY']-0.01))*2)/2; v1=tv
        while v1-P['V_NB0']>=30 and not R_(u,u+P['BAY'],P['V_NB0'],v1).within(INNER.buffer(1e-6)): v1-=0.5
        Lfit=6*math.floor((v1-P['V_NB0'])/6+1e-9)
        if min(L6,Lfit)>=30:
            units.append(dict(blok='B',no=i,u0=u,u1=u+P['BAY'],v0=P['V_NB0'],v1=P['V_NB0']+min(L6,Lfit),arsir=False))
    if os.environ.get('FULLB')=='1':                                # varian: unit B terakhir dipenuhkan sampai batas utara (abaikan batas KDB)
        xb=[x for x in units if x['blok']=='B' and not x['arsir']][-1]; u=xb['u0']
        tv=math.floor(max(top_v(u+0.01),top_v(u+P['BAY']-0.01))*2)/2; v1=tv
        v1=tv+0.5
        while v1-P['V_NB0']>=30 and not R_(u,u+P['BAY'],P['V_NB0'],v1).within(INNER.buffer(0.15)): v1-=0.5   # toleransi 15 cm ke strip tepi
        xb['v1']=P['V_NB0']+6*math.floor((v1-P['V_NB0'])/6+1e-9)
    for x in units:                                                  # Rev-65: B10 dipanjangkan 96 m (boleh masuk strip, sisa strip didimensi)
        if x['blok']=='B' and x['no']==10 and not x['arsir']: x['v1']=x['v0']+96.0
    for x in units:
        x['L']=x['u1']-x['u0']; x['W']=x['v1']-x['v0']; x['luas']=x['L']*x['W']
    return units, _other(units)
def _other(units):
    um=max(x['u1'] for x in units if x['blok']=='B'); ua=max(x['u1'] for x in units if x['blok']=='A')
    VC_=(P['V_R0']+P['V_R1'])/2; G1_=VC_+P['GATE_SL']/2+P['GATE_SW']; GD_=P['GATE_D']
    ux_=max(um,ua); HH0=ux_+1.0                                   # hammerhead T di ujung jalan pabrik
    other=dict(
        kantor=(18.0, 33.0, 94.4, 130.4),           # 15x36 x 3 lantai, 2 m dari gudang B1 (dinding tahan api tanpa bukaan)
        pos=[(12.0,79.5),(18.0,79.5),(18.0,84.5),(12.0,84.5)],   # pos jaga 6x5 ujung selatan klaster (di luar GSB)
        toilet=(21.0, 25.0, 133.4, 139.4),          # WC + tempat wudhu 4x6 (bangunan terpisah utara kantor)
        musholla=(25.0, 33.0, 133.4, 139.4),        # 8x6
        tumum=(18.0, 21.0, 133.4, 139.4),           # WC karyawan 3x6
        motor=(2.0, 8.5, 79.0, 125.5),              # parkir motor zona GSB (termasuk bekas pos): stall 2 m kiri-kanan lorong 2,5 m
        parkir=(24.0, 29.0, 82.0, 102.0),           # parkir mobil sejajar jalur karyawan
        lane_in=(29.0, 35.0, P['V_R1'], 83.5),      # jalur MASUK plaza 6 m (sisi B1)
        lane_out=None,
        mess=None,                                  # mess dihapus
        truk=(12.0, 26.0, 22.0, 42.0),              # parkir truk antre 4 x (3,5 x 20)
        gardu=(0.5, 5.5, 3.0, 7.0),                 # gardu PLN + LVMDP 5x4
        genset=(5.5, 11.5, 3.0, 7.0),               # genset 6x4 (bersebelahan gardu)
        hh=(HH0, HH0+15.0, VC_-32.0, VC_+34.0),     # hammerhead T 15 x 66 m (trailer 40' putar 3 titik, hasil simulasi)
        pompa=(HH0+2.0, HH0+7.0, VC_+37.5, VC_+41.5),
        tps=(HH0+8.5, HH0+12.5, VC_+37.5, VC_+40.5),
        gwt=(HH0+16.0, HH0+24.0, P['V_R1']+2.0, P['V_R1']+8.0),
        ipal=(12.5, 17.5, 110.0, 114.5),            # IPAL biotech bawah tanah (di bawah jalan timur kantor)
        tpsb3=(HH0+2.0, HH0+7.0, VC_+43.5, VC_+47.5),
    )
    if os.environ.get('BACK','1')=='1':                       # Rev-28: kantor 15x25 mundur utara, parkir timur kantor, pos 2 ruang, klaster selatan
        _ck1=VC_+(2*0.4+P['TP_MID']+P['GATE_SL']+P['GATE_SW'])/2; _jb1=VC_+P['JEMB_W']/2
        _vw=lambda u_: _ck1+(_jb1-_ck1)*(P['GATE_D']-u_)/(P['GATE_D']-P['CK_ST'])
        _ub=max(x['u1'] for x in units)
        _K2030='K2030' in os.environ.get('VERSI','').split(',')                   # Rev-63: versi kantor 20 x 30
        U0=P['U0']; KU1=U0-4.0; KU0=KU1-(20.0 if _K2030 else 15.0)
        kv1=math.floor(min(top_v(KU0+0.01),top_v(KU1-0.01))*2)/2; kv0=kv1-(30.0 if _K2030 else 25.0)
        other.update(
            kantor=(KU0,KU1,kv0,kv1),                              # 15x25 x 3 lt, 2 m dari pagar pembatas (4 m dari B1)
            pos=[(P['GATE_D'],_ck1),(P['CK_ST'],_jb1),(0.12,_jb1),(0.12,85.8+P['DV']),(P['GATE_D'],85.8+P['DV'])],   # Rev-61: pos dari tembok pagar timur, gerbang mulai dari muka barat pos (4 m)   # Rev-60: dinding timur pos = tembok pagar (muka dalam 0,12)   # Rev-55: dinding selatan = seluruh tembok corong miring, dinding timur = tembok lurus corong (terluar)   # Rev-47: pos 2 ruang 4 m, pojok tenggara miring = tembok corong
            toilet=(2.5,9.0,13.5,24.5),                             # WC + wudhu pria/wanita terpisah 6,5x11
            wcn=(3.0,7.0,math.floor(top_v(3.0)*2)/2-7.0,math.floor(top_v(3.0)*2)/2),   # WC utara 4x7 di ujung baris parkir timur: 2 bilik pria + 2 bilik wanita
            musholla=(2.5,9.0,25.0,35.0),                           # 6,5x10
            tumum=(2.5,9.0,36.0,51.0),                              # KANTIN 6,5x15
            mess=(14.0,29.0,3.0,6.0),                               # mess 15x3: 5 kamar @3x3 (bangunan sendiri, selatan)
            motor=(2.0,6.5,90.5+P['DV'],math.floor(top_v(4.0))),            # parkir motor GSB: stall 2 m + lorong 2,5 m
            ipal=(KU1-5.5,KU1-0.5,87.0+P['DV'],94.0+P['DV']),                       # IPAL bawah jalur keluar
            lane_in=(0,0.01,0,0.01), parkir=(0,0.01,0,0.01),
            gwt=(31.0,39.0,15.0,21.0),                              # GWT hidran bawah apron depan
            pompa=(2.5,6.5,10.0,13.0),                              # R.pompa 4x3 selatan WC pria (jalan servis 3 m di depan genset/gardu)
            tps=(_ub+1.0,_ub+5.0,9.0,12.0), tpsb3=(_ub+1.0,_ub+6.0,4.0,8.0),   # TPS 4x3 & TPS B3 5x4 di barat gudang A12 (belakang)
            hh=None)
        if os.environ.get('EAST_ATTACH')=='1':                 # VARIAN: semua bangunan sisi timur menempel pagar (muka dalam tembok 0,12)
            EA=0.12
            for k_ in ('toilet','musholla','tumum','pompa'):
                a0,a1,b0,b1=other[k_]; other[k_]=(EA,EA+(a1-a0),b0,b1)
            a0,a1,b0,b1=other['wcn']; other['wcn']=(EA,EA+(a1-a0),b0,b1)
            a0,a1,b0,b1=other['gardu']; other['gardu']=(EA,EA+(a1-a0),b0,b1)
            c0,c1,d0,d1=other['genset']; other['genset']=(EA+(a1-a0),EA+(a1-a0)+(c1-c0),d0,d1)
        if 'TUKAR' in os.environ.get('VERSI','').split(','):                   # VERSI: musholla & kantin ke selatan (bekas mess), mess 3x15 ke slot musholla timur
            m0=other['musholla']
            other['mess']=(m0[0],m0[0]+3.0,25.0,40.0)
            other['musholla']=(14.0,24.0,3.0,9.5); other['tumum']=(24.5,39.5,3.0,9.5)   # Rev-58: musholla timur, kantin barat
    return other
def R_(u0,u1,v0,v1): return box(u0,v0,u1,v1)
ARSIR={'A':[5,10,15,20,25],'B':[5,10,15,20,25]}
P['JEDA']=float(os.environ.get('JEDA','10'))      # jeda api tiap 4 unit (versi 8 / 10 m)
# gerbang: jembatan 16 m, pagar menjorok GATE_D m ke dalam, sayap miring 45 derajat
P['JEMB_W']=18.66; P['GATE_D']=4.0; P['FLARE_R']=1.0; P['GATE_SL']=11.08; P['GATE_SW']=1.08; P['TP_MID']=0.5; P['CK_ST']=1.0   # tiang tengah 50, swing 1,10, corong lurus 2 m di pagar
if 'JEMB24' in os.environ.get('VERSI','').split(','): P['JEMB_W']=20.0; P['FLARE_R']=2.0   # VERSI: jembatan lurus 20 + R2 kiri-kanan = 24 di tepi jalan
_G1=(P['V_R0']+P['V_R1'])/2+P['JEMB_W']/2
P['EGATE']=None   # gerbang karyawan terpisah dihapus (gabung gerbang utama)

if __name__=='__main__':
    print('fit resid check:', [ (round(pdf2utm(*PDF[i])[0]-E,2), round(pdf2utm(*PDF[i])[1]-N,2)) for i,(E,N) in KNOWN.items()])
    print('LOC', [tuple(round(c,2) for c in p) for p in LOC])
    print('luas site', round(SITE.area,1))
    units,other=build()
    for x in units: print(x['blok'],x['no'],round(x['u0'],1),round(x['L'],1),'x',round(x['W'],2),'arsir' if x.get('arsir') else '')
    print('north_v(44)',round(north_v(44),2),'west_u(2.5)',round(west_u(2.5),1),'west_u(143)',round(west_u(143),1))

# ---- zonasi fungsi INScom (repacking & rebranding produk impor) ----
FUNC={'A1':'RECEIVING & INSPEKSI MASUK','A2':'QC LAB & UJI FUNGSI','A3':'GUDANG BAHAN IMPOR','A4':'GUDANG BAHAN IMPOR',
      'A6':'GUDANG BAHAN IMPOR','A7':'GUDANG BAHAN IMPOR','A8':'LINI REPACKING 1 — LAMPU & PJU','A9':'LINI REPACKING 2 — AKSESORIS',
      'A11':'GUDANG KEMASAN & LABEL','A12':'LASER MARKING & PRINTING','A13':'GUDANG PRODUK BERBATERAI (LiFePO4)',
      'B1':'DISPATCH & STAGING','B2':'E-COMMERCE FULFILLMENT','B3':'GUDANG BARANG JADI','B4':'GUDANG BARANG JADI',
      'B6':'GUDANG BARANG JADI','B7':'GUDANG BARANG JADI','B8':'BARANG JADI PROYEK (PJU/TIANG)','B9':'BARANG JADI PROYEK (PJU/TIANG)',
      'B11':'GUDANG BARANG JADI','B12':'RETUR / RMA & SERVIS GARANSI','B13':'CADANGAN EKSPANSI'}
ZONE={'A1':'IN','A2':'QC','A3':'RM','A4':'RM','A6':'RM','A7':'RM','A8':'RP','A9':'RP','A11':'PK','A12':'PK','A13':'BAT',
      'B1':'OUT','B2':'OUT','B3':'FG','B4':'FG','B6':'FG','B7':'FG','B8':'FG','B9':'FG','B11':'FG','B12':'RMA','B13':'EXP'}
