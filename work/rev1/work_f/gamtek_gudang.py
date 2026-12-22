"""Set gambar kerja LOD 400 gudang Mojowiryo (Pabrik INScom) — A1. python gamtek_gudang.py [ARS-02 ...]"""
import sys, os, math, textwrap, numpy as np
import draftkit as D
from draftkit import V, poly, rect, line, txt, dim, chain, level, lead, labels_col, brkmark, cutmark, vtitle, panel, table, north, INK, RED, BLU, STEEL, GRY, PEN, CADL
from gparams import *
import gdraw as GD
OUT='/home/claude/work_f/out/gamtek'; os.makedirs(OUT,exist_ok=True)
TOT=10
NAMA={'ARS-02':('DENAH GUDANG TIPIKAL\nGAMBAR KERJA LOD 400','02'),'ARS-03':('TAMPAK GUDANG\nGAMBAR KERJA LOD 400','03'),
      'ARS-04':('POTONGAN GUDANG\nGAMBAR KERJA LOD 400','04'),'ARS-05':('DETAIL ARSITEKTUR\nGAMBAR KERJA LOD 400','05'),
      'STR-01':('RENCANA PONDASI & SLOOF\nGAMBAR KERJA LOD 400','06'),'STR-02':('DETAIL PONDASI & BETON\nGAMBAR KERJA LOD 400','07'),
      'STR-03':('RENCANA KOLOM & ATAP\nGAMBAR KERJA LOD 400','08'),'STR-04':('DETAIL SAMBUNGAN BAJA\nGAMBAR KERJA LOD 400','09')}
BL=blocks()
def U_(b,ns): return [g for g in BL if g[0]['blok']==b][0]
def newsheet(no):
    j,l=NAMA[no]; return D.sheet(j,no,f'{l} / {TOT}')
def finish(no):
    n=D.save(f'{OUT}/{no}.pdf',dxf=f'{OUT}/{no}.dxf' if os.environ.get('DXF','1')=='1' else None,png=f'/tmp/{no}.png'); return n
def notes(x,y,title,items,wrap=92,fs=3.7,lh=4.4,tfs=4.8):
    with CADL.layer('TABEL'):
        D.ax.text(x,y,title,fontsize=tfs,weight='bold',va='top',zorder=10); y-=5.4
        for n_ in items:
            for j,l_ in enumerate(textwrap.wrap(n_,wrap)):
                D.ax.text(x+(0 if j==0 else 2.2),y,('• ' if j==0 else '')+l_,fontsize=fs,va='top',zorder=10,color=RED if n_.startswith('!') else INK); y-=lh
    return y
def keyplan(x0,y0,w,hl=None,fs=2.6):
    """miniatur kompleks lembar 4, blok hl disorot."""
    u,o,G=units(); LOC=G.LOC; umax=max(c[0] for c in LOC); vmax=max(c[1] for c in LOC)
    ks=w/(umax+12); kx0=x0+w-10.2*ks; kp=lambda uu,vv:(kx0-uu*ks,y0+vv*ks)
    with CADL.layer('KEYPLAN'):
        poly([kp(a,b) for a,b in LOC],fc='#f7f7f7',ec=INK,lw=PEN['s'],z=5)
        VR0,VR1=G.P['V_R0'],G.P['V_R1']
        poly([kp(0.12,VR0),kp(umax-6,VR0),kp(umax-6,VR1),kp(0.12,VR1)],fc='#e0e0e0',ec='none',z=5.1)
        poly([kp(0,-6),kp(-2.7,-6),kp(-2.7,vmax+6),kp(0,vmax+6)],fc='#cfe2f5',ec='none',z=5.05)
        for x in u:
            on=hl and x['blok']==hl[0] and x['no'] in hl[1]
            poly([kp(x['u0'],x['v0']),kp(x['u1'],x['v0']),kp(x['u1'],x['v1']),kp(x['u0'],x['v1'])],fc=(RED if on else ('#eeeeee' if x.get('arsir') else '#cfcfcf')),ec='#555',lw=0.25,z=5.2)
            if not x.get('arsir'): D.ax.text(*kp((x['u0']+x['u1'])/2,(x['v0']+x['v1'])/2),f"{x['blok']}{x['no']}",fontsize=fs,ha='center',va='center',zorder=5.3,color='white' if on else INK)
        b=o.get('kantor'); poly([kp(b[0],b[2]),kp(b[1],b[2]),kp(b[1],b[3]),kp(b[0],b[3])],fc='#bdbdbd',ec='#555',lw=0.25,z=5.25)
    north(x0+6,y0+vmax*ks-4)
    return ks

# =====================================================================
def ARS02():
    newsheet('ARS-02')
    g=[x for x in BL if x[0]['blok']=='A' and x[0]['no']==1][0]; ns=len(g); L=66.0
    v=V(80,104,5.0)
    names=[f"GUDANG A{x['no']}" for x in sorted(g,key=lambda x:-x['u0'])]
    xs,ys=GD.plan_block(v,ns,L,door='top',names=names,lab_fs=7.5)
    GD.gridlines(v,xs,ys,[str(i+1) for i in range(len(xs))],[AX_LET[j] for j in range(len(ys))],ext=7,r=3.6,fs=5.6)
    chain(v,ys,ns*SPAN+1.8,off=3,fs=4.0,vert=True); dim(v.p(ns*SPAN+5.6,0),v.p(ns*SPAN+5.6,L),f'{L:.2f}'.replace('.',','),fs=4.6)
    chain(v,xs,L+4.6,off=3,fs=4.6); dim(v.p(0,L+8.6),v.p(ns*SPAN,L+8.6),f'{ns*SPAN:.2f}'.replace('.',','),fs=4.8)
    for i in range(ns):
        cx=i*SPAN+SPAN/2; dim(v.p(cx-DOOR['w']/2,L+1.4),v.p(cx+DOOR['w']/2,L+1.4),'5,00',fs=3.8)
    cutmark(v,(-7,15),(ns*SPAN+3.2,15),'A',(0,-1)); cutmark(v,(SPAN*2.5,-8),(SPAN*2.5,L+3),'B',(-1,0))
    txt(*v.p(ns*SPAN/2,L+13.5),'J A L A N   A K S E S   P A B R I K   (utara)',fs=6.0,bg=False)
    north(*v.p(-13,L+10))
    with CADL.layer('A-TEKS'):
        for (p_,q_,t_) in [((SPAN*3,BAY*7),(SPAN*3+3,BAY*7.6),'K1 — WF 250×125×6×9'),((SPAN*3+0.3,BAY*5-0.2),(SPAN*3+3,BAY*4.4),'pedestal 40×60'),
                           ((ns*SPAN+0.2,BAY*3.5),(ns*SPAN-9,BAY*3.0),'bata ringan t 10 + seng 0,35'),((SPAN*1,BAY*9+0.45),(SPAN*1+3,BAY*9.6),'RD PVC Ø4" + talang lembah'),
                           ((SPAN*3.5-2.4,L+0.33),(SPAN*3.5-9,L-3.6),'pintu geser plat baja 2 daun 5,00×6,00')]:
            lead(v.p(*p_),v.p(*q_),t_,fs=5.4)
        txt(*v.p(SPAN*2,BAY*1.5),'lantai beton K-300 t 15 + wiremesh M8-150  •  ±0,00',fs=4.6,bg=True)
    D.ax.text(26,74,'Blok lain (A5–A12, B1–B12) sama dengan tipikal ini; jumlah bentang & panjang sesuai tabel tipe.',fontsize=4.4,zorder=21)
    vtitle(26,64,'1','DENAH BLOK A1–A4 (TIPIKAL BENTANG GANDA)','1 : 200',sc_mm=5,bar=(20,5))
    panel(22,52,560,582)
    # kanan atas: key plan
    panel(560,404,829,582); keyplan(566,414,256,hl=('A',[1,2,3,4]),fs=3.2); vtitle(564,411,'2','KEY PLAN KOMPLEKS','± 1 : 1.800')
    # kanan tengah: detail pojok + pintu 1:50
    panel(560,236,829,404)
    with D.inset(561,252,828,403):
        vd=V(800-(ns*SPAN)*20,250-(L-6.2)*20,20.0)
        GD.plan_block(vd,ns,L,door='top',names=None,detail=True)
        GD.gridlines(vd,[ns*SPAN-SPAN,ns*SPAN],[L-BAY,L],['4','5'],['K','L'],ext=3,r=3.2,fs=5.0)
        dim(vd.p(ns*SPAN-SPAN/2-DOOR['w']/2,L+0.95),vd.p(ns*SPAN-SPAN/2+DOOR['w']/2,L+0.95),'5,00 bukaan pintu',fs=4.0)
        dim(vd.p(ns*SPAN-SPAN/2+DOOR['w']/2,L+0.95),vd.p(ns*SPAN,L+0.95),'9,00',fs=4.0)
        dim(vd.p(ns*SPAN+0.6,L-BAY),vd.p(ns*SPAN+0.6,L),'6,00',fs=4.0)
        dim(vd.p(ns*SPAN-0.125,L-1.2),vd.p(ns*SPAN+0.25,L-1.2),'',fs=3.0)
        for (p_,q_,t_) in [((ns*SPAN,L),(ns*SPAN-3.2,L-1.6),'kolom WF 250 + pedestal 40×60'),((ns*SPAN+0.19,L-3),(ns*SPAN-3.2,L-3.6),'bata ringan t 10 (luar as 0,13–0,25)'),
                           ((ns*SPAN-SPAN/2+1.2,L+0.33),(ns*SPAN-SPAN/2+4.6,L-1.0),'daun pintu geser 2×2,60 + rel atas/bawah'),
                           ((ns*SPAN+0.45,L-0.45),(ns*SPAN-3.2,L-4.8),'RD PVC Ø4" ke saluran keliling')]:
            lead(vd.p(*p_),vd.p(*q_),t_,fs=4.8,ha='right')
    vtitle(564,245,'3','DETAIL PO JOK & PINTU (GRID 4–5 / K–L)'.replace('PO JOK','POJOK'),'1 : 50',sc_mm=20,bar=(2,0.5))
    # kanan bawah: tabel + catatan
    panel(560,52,829,236)
    rows=[('Blok','Unit','B × L (m)','As','Luas m²','Kolom')]
    tot=0; nk=0
    for g_ in BL:
        ns_=len(g_); L_=round(g_[0]['v1']-g_[0]['v0']); nb=int(L_/BAY)
        nm=f"{g_[0]['blok']}{g_[0]['no']}"+(f"–{g_[0]['blok']}{g_[-1]['no']}" if ns_>1 else '')
        a=ns_*SPAN*L_; tot+=a; k=(ns_+1)*(nb+1); nk+=k
        rows.append((g_[0]['blok'],nm,f'{ns_}×23 × {L_}',f'1–{ns_+1} / A–{AX_LET[nb]}',f'{a:,.0f}'.replace(',','.'),str(k)))
    rows.append(('','TOTAL 24 unit','','',f'{tot:,.0f}'.replace(',','.'),str(nk)))
    y=table(566,231,'TABEL TIPE BLOK GUDANG (seluruh kompleks)',rows,[16,42,46,40,36,28],fs=5.2,rh=6.0,tfs=6.0)
    y=notes(566,y-2.5,'CATATAN ARSITEKTUR',[
        'Satuan meter; as kolom 23,00 × 6,00. Unit bersebelahan berbagi kolom tengah & talang lembah.',
        'Lantai beton K-300 t 15 + wiremesh M8-150, urug pasir t 10, tanah dipadatkan 95 % Proctor (STD).',
        'Bata ringan t 10 ±0,00 s/d +3,00 di atas sloof; seng 0,35 pada leger CNP s/d +7,50.',
        'Pintu geser plat baja 2 daun 5,00 × 6,00 menghadap jalan akses; kanopi 8,00 × 1,20 di +6,30.',
        'Talang BJLS 0,5; RD PVC Ø4" AW tiap 12 m & tiap kolom tengah ke saluran keliling.',
        '!Profil baja ikut CAD; cek SNI 1727:2020 menunjukkan kapasitas kurang — lihat STR-03.'],wrap=64,fs=4.9,lh=5.4,tfs=6.0)
    return finish('ARS-02')


def ARS04():
    newsheet('ARS-04')
    # ---- 1. POTONGAN A-A (melintang, 2 bentang) 1:100
    v=V(118,442,10.0,brk=(-2.6,-5.4))
    W=GD.section_x(v,2)
    for e,t in ((E_RIDGE,'+10,83 bubungan'),(E_EAVE,'+7,50 atas kolom'),(E_BATA,'+3,00 atas bata'),(E_PED,'+1,50 atas pedestal'),(0,'±0,00 lantai'),(E_FT,'-1,50'),(E_FB,'-1,90'),(E_PB,'-5,90 ujung strauss')):
        level(v.p(W+2.2,e)[0],v.y(e),t,fs=4.2,L=18)
    chain(v,[E_FB,E_FT,0,E_PED,E_BATA,E_EAVE,E_RIDGE],-2.4,fs=3.8,vert=True,off=0)
    chain(v,[0,SPAN/2,SPAN,SPAN*1.5,SPAN*2],E_PB-0.9,fs=4.2); dim(v.p(0,E_PB-1.8),v.p(W,E_PB-1.8),'46,00 (2 bentang tipikal)',fs=4.4)
    dim(v.p(-OVH,E_EAVE+1.0),v.p(0,E_EAVE+1.0),'0,60',fs=3.6)
    labels_col([(v.p(2.2,E_EAVE+SLOPE*2.2+0.42),'atap galvalume 0,40 mm'),(v.p(1.4,E_EAVE+SLOPE*1.4+0.2),'gording CNP 125×50×20×2,0 @1,20'),
                (v.p(3.0,E_EAVE+SLOPE*3.0),'kuda-kuda WF 250×125×6×9'),(v.p(0.9,E_EAVE-0.2),'haunch 1,50 m (det. D2/STR-04)'),
                (v.p(-0.25,5.2),'seng 0,35 mm pada leger CNP 125'),(v.p(0,4.8),'kolom WF 250×125×6×9'),(v.p(-0.2,1.6),'bata ringan t 10, ±0,00 s/d +3,00'),
                (v.p(0.3,1.0),'pedestal 40×60'),(v.p(-0.1,-0.25),'sloof 20×40'),(v.p(0.6,-1.7),'pondasi plat 1,50×1,50×0,40'),
                (v.p(0.45,-3.0),'2 strauss Ø30 P 4 m'),(v.p(1.4,-0.07),'lantai beton K-300 t 15 + wiremesh M8')],40,560,360,wrap=24,fs=4.6)
    lead(v.p(SPAN,E_EAVE+0.45),v.p(SPAN+4,E_EAVE-1.4),'talang lembah BJLS 0,5 lebar 60 + RD Ø4" (det. 2)',fs=4.4)
    lead(v.p(W+0.5,E_EAVE+0.2),v.p(W-3,E_EAVE-2.4),'talang luar + lisplang (det. 1)',fs=4.4,ha='right')
    vtitle(26,342,'1','POTONGAN A-A (MELINTANG)','1 : 100',sc_mm=10,bar=(5,1))
    panel(22,332,630,582)
    # ---- detail 1 talang luar 1:10
    panel(630,457,829,582)
    with D.inset(631,458,828,581):
        vd=V(745,505,100.0)
        rect(vd,-0.125,0.125,-0.45,0.0,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
        for dx in (-0.116,0.116): line([vd.p(dx,-0.45),vd.p(dx,0.0)],c=STEEL,lw=PEN['hh'],z=6.05)
        tp=lambda x: SLOPE*x+0.26
        poly(vd.pts([(-0.125,SLOPE*-0.125),(0.85,SLOPE*0.85),(0.85,tp(0.85)),(-0.125,tp(-0.125))]),fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6.1)
        poly(vd.pts([(0.125,0.0),(0.6,SLOPE*0.6),(0.125,-0.22)]),fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6.12)
        rect(vd,-0.135,-0.125,-0.35,tp(-0.13),fc=INK,ec=INK,lw=0.2,z=6.15)
        for xx in (-0.07,0.55):
            rect(vd,xx-0.025,xx+0.025,tp(xx),tp(xx)+0.125,fc='white',ec=INK,lw=PEN['hh'],z=6.3)
        line([vd.p(-0.62,tp(-0.62)+0.13),vd.p(0.9,tp(0.9)+0.13)],lw=PEN['b'],z=6.4)
        rect(vd,-0.25,-0.135,-0.15,-0.025,fc='white',ec=INK,lw=PEN['hh'],z=6.2)
        line([vd.p(-0.27,-0.45),vd.p(-0.27,tp(-0.27)+0.10)],lw=PEN['m'],z=6.3)
        poly(vd.pts([(-0.60,tp(-0.6)+0.10),(-0.60,tp(-0.6)-0.12),(-0.84,tp(-0.6)-0.12),(-0.88,tp(-0.6)+0.14)]),fc='#e6f0fa',ec=INK,lw=PEN['s'],z=6.5,closed=False)
        line([vd.p(-0.62,tp(-0.62)+0.13),vd.p(-0.62,tp(-0.62)-0.05)],lw=PEN['s'],z=6.45)
        dim(vd.p(-0.6,tp(-0.6)+0.35),vd.p(0.0,tp(-0.6)+0.35),'600 overstek',fs=3.6)
        labels_col([(vd.p(0.3,tp(0.3)+0.13),'atap galvalume 0,40 + sekrup roofing'),(vd.p(0.55,tp(0.55)+0.06),'gording CNP 125 @1,20'),
                    (vd.p(0.7,SLOPE*0.7+0.1),'kuda-kuda WF 250 + haunch'),(vd.p(-0.75,tp(-0.6)-0.10),'talang BJLS 0,5, bracket @1,0 m'),
                    (vd.p(-0.27,-0.3),'seng 0,35 + leger CNP 125'),(vd.p(0.0,-0.35),'kolom WF 250')],
                   818,576,468,wrap=18,fs=4.0,ha='right')
    vtitle(634,466,'D1','TALANG LUAR','1 : 10') if False else None
    D.ax.text(634,463,'1  TALANG LUAR & LISPLANG  1 : 10',fontsize=5.6,weight='bold',zorder=21)
    # ---- detail 2 talang lembah 1:10
    panel(630,332,829,457)
    with D.inset(631,333,828,456):
        vd=V(730,368,100.0)
        rect(vd,-0.125,0.125,-0.30,0.0,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
        for sg in (-1,1):
            poly(vd.pts([(0,0.0),(sg*0.95,SLOPE*0.95),(sg*0.95,SLOPE*0.95+0.26),(0,0.26)]),fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6.1)
            line([vd.p(sg*0.32,0.42),vd.p(sg*0.95,0.42+SLOPE*0.63)],lw=PEN['m'],z=6.4)
        poly(vd.pts([(-0.30,0.46),(-0.30,0.30),(0.30,0.30),(0.30,0.46)]),fc='#e6f0fa',ec=BLU,lw=PEN['m'],z=6.5,closed=False)
        rect(vd,-0.05,0.05,-0.30,0.30,fc='white',ec=BLU,lw=PEN['s'],z=6.45)
        dim(vd.p(-0.30,0.52),vd.p(0.30,0.52),'600',fs=3.6)
        labels_col([(vd.p(0.2,0.42),'talang lembah BJLS 0,5 lebar 60, kemiringan 0,5 %'),(vd.p(0.0,0.0),'RD PVC Ø4" AW di tiap kolom tengah'),
                    (vd.p(0.6,0.26+SLOPE*0.6+0.05),'kuda-kuda WF 250 kiri-kanan, end plate ke kolom'),(vd.p(0.0,-0.2),'kolom tengah WF 250')],
                   770,450,345,wrap=16,fs=4.0)
    D.ax.text(634,338,'2  TALANG LEMBAH (KOLOM TENGAH)  1 : 10',fontsize=5.6,weight='bold',zorder=21)
    # ---- 3. POTONGAN B-B (memanjang) 1:100 dengan putus
    vb=V(132,176,10.0,brk=(-2.6,-5.4))
    segs=[(0,24),(54,66)]; shift={0:0.0,54:-27.0}
    def X(x): return x+(0.0 if x<=30 else -27.0)
    D.h_earth(vb.pts([(-1.5,E_FB-0.6),(X(66)+1.5,E_FB-0.6),(X(66)+1.5,-0.15),(-1.5,-0.15)]),sp=1.6)
    D.h_earth(vb.pts([(-1.5,E_PB-0.4),(X(66)+1.5,E_PB-0.4),(X(66)+1.5,vb.brk[1]),(-1.5,vb.brk[1])]),sp=1.6)
    D.h_concrete(vb.pts([(0,-0.15),(X(66),-0.15),(X(66),0),(0,0)]),seed=5,sp=1.0)
    with CADL.layer('A-DINDING'):
        for (a_,b_) in segs:
            P=vb.pts([(X(a_),0),(X(b_),0),(X(b_),E_BATA),(X(a_),E_BATA)]); D.h_brick(P,h=4,w=8,bg='#eceae4'); poly(P,ec=INK,lw=PEN['s'],z=5)
            GD.corrug(vb,X(a_),X(b_),E_BATA,E_EAVE,sp=0.5)
    for (a_,b_) in segs:
        for x in np.arange(a_,b_+0.1,BAY):
            xx=X(x)
            D.h_concrete(vb.pts([(xx-0.75,E_FB),(xx+0.75,E_FB),(xx+0.75,E_FT),(xx-0.75,E_FT)]),seed=int(x)+3,sp=1.0)
            D.h_concrete(vb.pts([(xx-0.20,E_FT),(xx+0.20,E_FT),(xx+0.20,E_PED),(xx-0.20,E_PED)]),seed=int(x)+7,sp=1.0)
            for (e0,e1) in ((E_FB,vb.brk[0]),(vb.brk[1],E_PB)): rect(vb,xx-0.15,xx+0.15,e1,e0,fc='white',ec=INK,lw=PEN['s'],z=5.4)
            brkmark(vb,xx-0.4,xx+0.4,vb.brk[0]); brkmark(vb,xx-0.4,xx+0.4,vb.brk[1])
            with CADL.layer('S-KOLOM'): rect(vb,xx-0.0625,xx+0.0625,E_PED,E_EAVE,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
            with CADL.layer('S-KUDA'): GD.D.ax.add_patch(GD.D.Rectangle(vb.p(xx-0.0625,E_RIDGE-0.13),1.25,2.5,fc=STEEL,ec=STEEL,zorder=6.2))
        with CADL.layer('S-LEGER'):
            for e in LEGER_E+[E_EAVE-0.06]: rect(vb,X(a_),X(b_),e-0.0625,e+0.0625,fc='white',ec=INK,lw=PEN['hh'],z=5.8)
            rect(vb,X(a_),X(b_),-SLOOF[1],0,fc='#ccc',ec=INK,lw=PEN['hh'],z=5.8)
        with CADL.layer('S-ANGIN'):
            if a_==0:
                for e0,e1 in ((E_PED+0.3,E_EAVE-0.2),):
                    line([vb.p(0,e0),vb.p(BAY,e1)],c=STEEL,lw=PEN['s'],ls=(0,(4,2)),z=6.1); line([vb.p(0,e1),vb.p(BAY,e0)],c=STEEL,lw=PEN['s'],ls=(0,(4,2)),z=6.1)
        with CADL.layer('A-ATAP'):
            line([vb.p(X(a_)-(OVH if a_==0 else 0),E_RIDGE+0.42),vb.p(X(b_)+(OVH if b_==66 else 0),E_RIDGE+0.42)],lw=PEN['m'],z=6.4)
            for x in np.arange(a_,b_+0.01,0.5): pass
    for e in (E_BATA,E_EAVE): pass
    xb=X(24)+1.5; GD.D.ax.text(vb.p(25.5,4)[0],vb.y(4),'≈',fontsize=12,ha='center',va='center',zorder=7)
    for k in (24,54):
        line([vb.p(X(k)+(0.4 if k==24 else -0.4),-6),vb.p(X(k)+(0.4 if k==24 else -0.4),11.5)],c=GRY,lw=PEN['hh'],ls=(0,(6,2)),z=7)
    # pintu di ujung utara (x=66) potongan
    with CADL.layer('A-PINTU'):
        rect(vb,X(66)+0.25,X(66)+0.31,0,DOOR['h'],fc='#9aa0aa',ec=INK,lw=PEN['hh'],z=6.5)
        rect(vb,X(66)+0.25,X(66)+0.25+DOOR['canopy'][1],DOOR['canopy'][2],DOOR['canopy'][2]+0.2,fc='#666',ec=INK,lw=PEN['hh'],z=6.5)
    GD.gridlines(vb,[X(x) for x in list(np.arange(0,24.1,6))+list(np.arange(54,66.1,6))],[E_PB-0.2],[AX_LET[int(x//6)] for x in list(np.arange(0,24.1,6))+list(np.arange(54,66.1,6))],['_'],ext=2,r=3.2,fs=4.6) if False else None
    for x in list(np.arange(0,24.1,6))+list(np.arange(54,66.1,6)):
        GD.grid_bubble(vb.p(X(x),0)[0],vb.y(E_PB)-14,AX_LET[int(round(x/6))],r=3.2,fs=4.6)
    for e,t in ((E_RIDGE,'+10,83'),(E_EAVE,'+7,50'),(E_BATA,'+3,00'),(E_PED,'+1,50'),(0,'±0,00'),(E_FT,'-1,50'),(E_FB,'-1,90'),(E_PB,'-5,90')):
        level(vb.p(X(66)+2.6,e)[0],vb.y(e),t,fs=4.2,L=12)
    chain(vb,[X(x) for x in np.arange(0,24.1,6)],E_PB-0.9,fs=4.0); chain(vb,[X(x) for x in np.arange(54,66.1,6)],E_PB-0.9,fs=4.0)
    labels_col([(vb.p(0,E_RIDGE),'kuda-kuda terpotong di bubungan'),(vb.p(0.8,E_EAVE-0.6),'ikatan angin Ø16 + turnbuckle (bentang ujung)'),
                (vb.p(0,4.5),'leger CNP 125 @+3,00 / +4,50 / +6,00 (STD)'),(vb.p(0.2,1.5),'bata ringan t 10'),
                (vb.p(0.3,-0.2),'sloof 20×40 menerus')],40,300,150,wrap=22,fs=4.6)
    lead(vb.p(X(66)+0.28,3),vb.p(X(66)+4,1.2),'pintu geser plat baja 5,00×6,00 (ujung utara)',fs=4.6)
    vtitle(26,62,'3','POTONGAN B-B (MEMANJANG, DIPUTUS)','1 : 100',sc_mm=10,bar=(5,1))
    panel(22,52,630,332)
    # ---- detail 4 dinding 1:20
    panel(630,52,829,332)
    with D.inset(631,64,828,331):
        vw=V(700,200,20.0,brk=(-2.6,-5.2))
        D.h_earth(vw.pts([(-1.6,E_FB-0.3),(1.6,E_FB-0.3),(1.6,-0.15),(-1.6,-0.15)]),sp=1.4)
        D.h_concrete(vw.pts([(-0.75,E_FB),(0.75,E_FB),(0.75,E_FT),(-0.75,E_FT)]),seed=40,sp=1.6)
        D.h_concrete(vw.pts([(-0.30,E_FT),(0.30,E_FT),(0.30,E_PED),(-0.30,E_PED)]),seed=41,sp=1.6)
        D.h_concrete(vw.pts([(0.13,-0.15),(2.6,-0.15),(2.6,0.0),(0.13,0.0)]),seed=42,sp=1.6)
        rect(vw,0.30,0.50,-0.40,0.0,fc='#ccc',ec=INK,lw=PEN['s'],z=5.5)
        P=vw.pts([(0.13,0),(0.23,0),(0.23,E_BATA),(0.13,E_BATA)]); D.h_brick(P,h=4,w=6,bg='#eceae4'); poly(P,ec=INK,lw=PEN['s'],z=5.2)
        rect(vw,-0.125,0.125,E_PED,5.6,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
        rect(vw,-0.18,0.18,E_PED,E_PED+0.016,fc=INK,ec=INK,lw=0.2,z=6.1)
        for e in (E_BATA,4.5): rect(vw,0.125,0.25,e-0.0625,e+0.0625,fc='white',ec=INK,lw=PEN['hh'],z=6.2)
        line([vw.p(0.27,E_BATA-0.1),vw.p(0.27,5.6)],lw=PEN['m'],z=6.3)
        poly(vw.pts([(0.24,E_BATA+0.05),(0.36,E_BATA-0.10),(0.36,E_BATA-0.16)]),fc='none',ec=INK,lw=PEN['s'],z=6.4,closed=False)
        brkmark(vw,-0.4,0.6,5.6)
        for e,t in ((E_BATA,'+3,00'),(E_PED,'+1,50'),(0,'±0,00'),(E_FT,'-1,50'),(E_FB,'-1,90')): level(vw.p(1.5,e)[0],vw.y(e),t,fs=4.0,L=10)
        labels_col([(vw.p(0.27,4.8),'seng 0,35 mm, sekrup roofing @30'),(vw.p(0.25,4.5),'leger CNP 125 + isian Ø10'),
                    (vw.p(0.32,E_BATA-0.12),'flashing BJLS 0,4 penutup bata'),(vw.p(0.18,1.6),'bata ringan t 10, plester+aci 2 sisi'),
                    (vw.p(0.0,3.5),'kolom WF 250'),(vw.p(0.4,-0.2),'sloof 20×40, 4D13 / Ø8-150'),(vw.p(1.6,-0.07),'lantai K-300 t 15, dilatasi @6 m'),
                    (vw.p(0.0,0.6),'pedestal 40×60'),(vw.p(0.5,-1.7),'pondasi plat t 40')],
                   640,322,140,wrap=22,fs=4.0)
    D.ax.text(634,57,'4  DETAIL DINDING (SLOOF–BATA–SENG)  1 : 20',fontsize=5.6,weight='bold',zorder=21)
    return finish('ARS-04')


def ARS03():
    newsheet('ARS-03'); ns=4; L=66.0
    # 1 tampak utara (pintu) 1:200 ; 2 tampak selatan ; 3 timur ; 4 barat
    def end(vx,doors,t,num,y0):
        W=GD.elev_end(vx,ns,doors=doors,sp=0.5)
        for e,tt in ((E_RIDGE,'+10,83'),(E_EAVE,'+7,50'),(E_BATA,'+3,00'),(0,'±0,00')): level(vx.p(W+2,e)[0],vx.y(e),tt,fs=4.0,L=9)
        chain(vx,[i*SPAN for i in range(ns+1)],-1.6,fs=4.0); 
        for i in range(ns): GD.grid_bubble(vx.p(i*SPAN,0)[0],vx.y(-1.6)-9,str(i+1),r=3.0,fs=4.6)
        GD.grid_bubble(vx.p(ns*SPAN,0)[0],vx.y(-1.6)-9,str(ns+1),r=3.0,fs=4.6)
        vtitle(vx.p(0,0)[0]-4,y0,num,t,'1 : 200',sc_mm=5,bar=(20,5))
    end(V(36,488,5.0),True,'TAMPAK UTARA (SISI PINTU / JALAN AKSES)','1',452)
    end(V(36,380,5.0),False,'TAMPAK SELATAN (SISI BELAKANG)','2',342)
    lead(V(36,488,5.0).p(SPAN/2+1.2,3.2),V(36,488,5.0).p(SPAN/2+5,8.9),'pintu geser plat baja 2 daun 5,00×6,00 + kanopi 8,00',fs=4.6)
    lead(V(36,488,5.0).p(SPAN*1.5+4,5.5),V(36,488,5.0).p(SPAN*1.5+8,9.6),'seng 0,35 mm vertikal',fs=4.6)
    lead(V(36,488,5.0).p(SPAN*2.5+6,1.5),V(36,488,5.0).p(SPAN*2.5+9,-3.8),'bata ringan t 10 plester+aci, cat eksterior abu',fs=4.6)
    lead(V(36,488,5.0).p(SPAN*3+0.3,7.6),V(36,488,5.0).p(SPAN*3+4,11.6),'talang lembah + RD PVC Ø4"',fs=4.6)
    def side(vx,t,num,y0):
        GD.elev_side(vx,L,sp=0.5)
        for e,tt in ((E_RIDGE,'+10,83'),(E_EAVE,'+7,50'),(E_BATA,'+3,00'),(0,'±0,00')): level(vx.p(L+2,e)[0],vx.y(e),tt,fs=4.0,L=9)
        chain(vx,list(np.arange(0,L+0.1,BAY)),-1.6,fs=3.6)
        for j in range(int(L/BAY)+1): GD.grid_bubble(vx.p(j*BAY,0)[0],vx.y(-1.6)-9,AX_LET[j],r=2.8,fs=4.2)
        vtitle(vx.p(0,0)[0]-4,y0,num,t,'1 : 200',sc_mm=5,bar=(20,5))
    side(V(36,210,5.0),'TAMPAK TIMUR','3',174)
    side(V(436,210,5.0),'TAMPAK BARAT','4',174)
    lead(V(36,210,5.0).p(10,E_RIDGE+0.1),V(36,210,5.0).p(14,E_RIDGE+3.4),'atap galvalume 0,40 + nok',fs=4.6)
    lead(V(36,210,5.0).p(12,E_EAVE+0.15),V(36,210,5.0).p(18,E_EAVE+3.0),'talang luar BJLS 0,5 + RD tiap 12 m',fs=4.6)
    panel(22,330,520,582); panel(520,330,829,582); panel(22,166,829,330)
    # kanan: tampak 1 unit 1:100 + perspektif bahan
    vu=V(556,420,10.0)
    GD.elev_end(vu,1,doors=True,sp=0.25)
    for e,tt in ((E_RIDGE,'+10,83'),(E_EAVE,'+7,50'),(DOOR['canopy'][2],'+6,30 kanopi'),(DOOR['h'],'+6,00'),(E_BATA,'+3,00'),(0,'±0,00')): level(vu.p(SPAN+2,e)[0],vu.y(e),tt,fs=4.0,L=12)
    chain(vu,[0,SPAN/2-DOOR['w']/2,SPAN/2+DOOR['w']/2,SPAN],-1.2,fs=4.0); dim(vu.p(0,-2.8),vu.p(SPAN,-2.8),'23,00',fs=4.2)
    chain(vu,[SPAN/2-4,SPAN/2+4],DOOR['canopy'][2]+0.9,fs=4.0)
    vtitle(524,342,'5','TAMPAK UJUNG 1 UNIT (DETAIL)','1 : 100',sc_mm=10,bar=(5,1))
    rows=[('Elemen','Bahan / finishing','Warna'),('Atap','galvalume 0,40 TCT, nok & flashing','alami'),('Dinding atas','seng gelombang 0,35 vertikal','abu muda'),
          ('Dinding bawah','bata ringan t 10, plester-aci, cat eksterior','abu RAL 7035'),('Pintu','plat baja 2 mm + rangka hollow 50×100, geser','abu RAL 7016'),
          ('Kanopi','rangka hollow + galvalume 0,40','abu RAL 7016'),('Talang/RD','BJLS 0,5 / PVC Ø4" AW','putih'),('Baja','cat dasar zinc chromate + finish 2 lapis','merah oksida')]
    y=table(560,160,'JADWAL BAHAN & FINISHING FASAD',rows,[30,120,46],fs=4.6,rh=5.6,tfs=5.6)
    notes(560,y-2,'CATATAN',['Blok lain sama dengan tipikal A1–A4 (lihat ARS-02).','±0,00 = muka lantai gudang (+0,30 dari jalan akses). RD maks. @12 m ke saluran keliling 40×40.'],wrap=80,fs=4.4,lh=5.0,tfs=5.4)
    # bawah: tabel tampak per blok (mini elevasi) 
    panel(22,52,829,166)
    for bk,yb in (('A',118),('B',66)):
        x=30
        for g_ in [q for q in BL if q[0]['blok']==bk]:
            ns_=len(g_); L_=round(g_[0]['v1']-g_[0]['v0']); sc=1.45
            vm=V(x,yb,sc); GD.elev_end(vm,ns_,doors=True,hatch=False)
            nm=f"{g_[0]['blok']}{g_[0]['no']}–{g_[0]['blok']}{g_[-1]['no']}" if ns_>1 else f"{g_[0]['blok']}{g_[0]['no']}"
            D.ax.text(x,yb-6,f'{nm}  ({ns_}×23 × {L_} m)',fontsize=4.6,weight='bold',zorder=21)
            x+=ns_*SPAN*sc+10
    D.ax.text(30,158,'6  TAMPAK UJUNG SEMUA BLOK (skematik, ± 1 : 700)',fontsize=5.6,weight='bold',zorder=21)
    panel(22,52,552,166); panel(552,52,829,166)
    return finish('ARS-03')

def STR01():
    newsheet('STR-01'); ns=4; L=66.0
    v=V(80,104,5.0)
    xs=[i*SPAN for i in range(ns+1)]; ys=[j*BAY for j in range(int(L/BAY)+1)]
    GD.gridlines(v,xs,ys,[str(i+1) for i in range(len(xs))],[AX_LET[j] for j in range(len(ys))],ext=7,r=3.6,fs=5.6)
    with CADL.layer('S-SLOOF'):
        for x in xs: rect(v,x-0.10,x+0.10,0,L,fc='#d8d8d8',ec=INK,lw=PEN['hh'],z=5)
        for y in (0,L): rect(v,0,ns*SPAN,y-0.10,y+0.10,fc='#d8d8d8',ec=INK,lw=PEN['hh'],z=5)
        for y in ys[1:-1]: rect(v,0,ns*SPAN,y-0.10,y+0.10,fc='none',ec=INK,lw=PEN['hh'],ls=(0,(4,2)),z=5)
    for x in xs:
        for y in ys:
            with CADL.layer('S-PONDASI'):
                rect(v,x-0.75,x+0.75,y-0.75,y+0.75,fc='white',ec=INK,lw=PEN['s'],z=6)
                rect(v,x-0.30,x+0.30,y-0.20,y+0.20,fc='#bbb',ec=INK,lw=PEN['hh'],z=6.1)
                for k in (-1,1): D.ax.add_patch(D.Circle(v.p(x+k*0.45,y),0.75,fill=False,ec=INK,lw=PEN['hh'],zorder=6.2))
    for y in ys[::2]:
        txt(*v.p(xs[1]+2.6,y+1.0),'P1',fs=4.6,bg=True,weight='bold')
    txt(*v.p(SPAN/2,BAY*0.5),'S1 20×40',fs=4.6,bg=True,weight='bold'); txt(*v.p(SPAN*1.5,BAY*1.5),'S2 20×40 (dalam, di bawah lantai)',fs=4.4,bg=True)
    chain(v,ys,ns*SPAN+1.8,off=3,fs=4.0,vert=True); chain(v,xs,L+4.6,off=3,fs=4.6); dim(v.p(0,L+8.6),v.p(ns*SPAN,L+8.6),'92,00',fs=4.8)
    dim(v.p(-4.6,0),v.p(-4.6,L),'66,00',fs=4.6) if False else None
    north(*v.p(-13,L+10))
    with CADL.layer('A-TEKS'):
        for (p_,q_,t_) in [((SPAN*3+0.75,BAY*7+0.75),(SPAN*3+3,BAY*7.8),'P1 pondasi plat 1,50×1,50×0,40 + 2 strauss Ø30'),((SPAN*2,BAY*5),(SPAN*2+3,BAY*4.3),'pedestal 40×60'),
                           ((ns*SPAN,BAY*3.4),(ns*SPAN-10,BAY*2.6),'S1 sloof keliling 20×40'),((SPAN,BAY*9),(SPAN+3,BAY*9.6),'S1 sloof as kolom tengah')]:
            lead(v.p(*p_),v.p(*q_),t_,fs=5.0)
    vtitle(26,64,'1','RENCANA PONDASI & SLOOF BLOK A1–A4 (TIPIKAL)','1 : 200',sc_mm=5,bar=(20,5))
    panel(22,52,560,582)
    # kanan: tabel jumlah per blok + volume
    panel(560,52,829,582)
    rows=[('Blok','Titik P1','Strauss','Sloof m\'','Beton m³')]
    tp=ts=tsl=tb=0
    for g_ in BL:
        ns_=len(g_); L_=round(g_[0]['v1']-g_[0]['v0']); nb=int(L_/BAY); n=(ns_+1)*(nb+1)
        sl=(ns_+1)*L_+2*ns_*SPAN+ (nb-1)*ns_*SPAN*0  # sloof keliling + as kolom
        vb=n*(FOOT[0]*FOOT[1]*FOOT[2]+PED[0]*PED[1]*(E_PED-E_FT)+2*math.pi*0.15**2*4.0)+sl*SLOOF[0]*SLOOF[1]
        nm=f"{g_[0]['blok']}{g_[0]['no']}"+(f"–{g_[0]['blok']}{g_[-1]['no']}" if ns_>1 else '')
        rows.append((nm,str(n),str(2*n),f'{sl:,.0f}'.replace(',','.'),f'{vb:,.1f}'.replace('.',','))); tp+=n; ts+=2*n; tsl+=sl; tb+=vb
    rows.append(('TOTAL',str(tp),str(ts),f'{tsl:,.0f}'.replace(',','.'),f'{tb:,.0f}'.replace(',','.')))
    y=table(566,576,'TABEL PONDASI SELURUH KOMPLEKS (perkiraan)',rows,[44,42,42,46,46],fs=5.0,rh=6.2,tfs=6.0)
    rows2=[('Kode','Ukuran','Tulangan (STD — verifikasi)'),('P1','1,50×1,50×0,40, -1,50 s/d -1,90','D13-150 bawah 2 arah, D10-200 atas'),
           ('ST','2 × Ø30, P 4,00 m, s/d -5,90','6D12, spiral Ø8-150 (Ø8-75 1 m atas)'),('PD','40×60, -1,50 s/d +1,50','8D16, Ø10-100 tumpuan / Ø10-150'),
           ('S1/S2','20×40, atas ±0,00','4D13 + 2D10 pinggang, Ø8-150'),('LT','lantai t 15, K-300','wiremesh M8-150, dilatasi @6,00')]
    y=table(566,y-8,'TABEL TIPE PONDASI & BETON',rows2,[22,92,140],fs=4.8,rh=6.2,tfs=6.0)
    notes(566,y-4,'CATATAN PONDASI',['Mutu beton K-300 (fc\' 25) untuk pondasi, pedestal, sloof; strauss K-250 (fc\' 20). Tulangan BJTS 420 (D), BJTP 280 (Ø).',
        'Selimut beton: pondasi 75 mm, pedestal/sloof 40 mm, strauss 50 mm. Lantai kerja K-100 t 5 cm di bawah P1.',
        'Daya dukung tanah & panjang strauss WAJIB dicek dengan sondir (min. 2 titik per blok) sebelum pelaksanaan.',
        'Angkur kolom dipasang dengan mal baja sebelum cor pedestal; toleransi posisi ±3 mm, elevasi ±5 mm.',
        'Detail penulangan lihat STR-02; jumlah titik per blok lihat tabel di atas (blok lain = tipikal).'],wrap=60,fs=4.8,lh=5.6,tfs=6.0)
    # detail P1 tipikal: denah 1:25 + potongan 1:50
    panel(560,52,829,250)
    vp=V(628,150,40.0)
    with CADL.layer('S-PONDASI'):
        rect(vp,-0.75,0.75,-0.75,0.75,fc='#eee',ec=INK,lw=PEN['m'],z=5)
        for t_ in np.arange(-0.675,0.7,0.15): line([vp.p(t_,-0.69),vp.p(t_,0.69)],c=STEEL,lw=PEN['hh'],z=5.2); line([vp.p(-0.69,t_),vp.p(0.69,t_)],c=STEEL,lw=PEN['hh'],z=5.2)
        D.h_concrete(vp.pts([(-0.30,-0.20),(0.30,-0.20),(0.30,0.20),(-0.30,0.20)]),seed=7,sp=1.6)
        for k in (-1,1): D.ax.add_patch(D.Circle(vp.p(k*0.45,0),0.15*40,fill=False,ec=INK,lw=PEN['s'],ls=(0,(3,1.5)),zorder=5.5))
        GD.wf_plan(vp,0,0)
        for ax_,ay_ in ((-0.12,-0.10),(0.12,-0.10),(-0.12,0.10),(0.12,0.10)): D.ax.add_patch(D.Circle(vp.p(ax_,ay_),0.8,fc=INK,zorder=7.5))
    dim(vp.p(-0.75,-0.95),vp.p(0.75,-0.95),'1,50',fs=4.2); dim(vp.p(-0.95,-0.75),vp.p(-0.95,0.75),'1,50',fs=4.2)
    dim(vp.p(-0.45,0.95),vp.p(0.45,0.95),'0,90 as strauss',fs=4.0)
    lead(vp.p(0.6,-0.5),vp.p(0.9,-1.25),'D13-150 bawah 2 arah',fs=4.2); lead(vp.p(0.3,0.15),vp.p(0.95,0.55),'pedestal 40×60, 4 angkur M19',fs=4.2)
    D.ax.text(566,236,'2  DETAIL P1 — DENAH 1 : 25 & POTONGAN 1 : 50',fontsize=5.6,weight='bold',zorder=21)
    vs=V(770,124,13.0,brk=(-2.4,-5.4))
    D.h_earth(vs.pts([(-1.6,E_FB-0.3),(1.6,E_FB-0.3),(1.6,-0.15),(-1.6,-0.15)]),sp=1.2)
    D.h_concrete(vs.pts([(-0.75,E_FB),(0.75,E_FB),(0.75,E_FT),(-0.75,E_FT)]),seed=11,sp=1.0)
    D.h_concrete(vs.pts([(-0.30,E_FT),(0.30,E_FT),(0.30,E_PED),(-0.30,E_PED)]),seed=12,sp=1.0)
    for k in (-1,1):
        for (e0,e1) in ((E_FB,vs.brk[0]),(vs.brk[1],E_PB)): rect(vs,k*0.45-0.15,k*0.45+0.15,e1,e0,fc='white',ec=INK,lw=PEN['s'],z=5.4)
        brkmark(vs,k*0.45-0.35,k*0.45+0.35,vs.brk[0]); brkmark(vs,k*0.45-0.35,k*0.45+0.35,vs.brk[1])
    rect(vs,-0.125,0.125,E_PED,E_PED+1.2,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
    for e,t in ((E_PED,'+1,50'),(0,'±0,00'),(E_FT,'-1,50'),(E_FB,'-1,90'),(E_PB,'-5,90')): level(vs.p(1.7,e)[0],vs.y(e),t,fs=3.8,L=8)
    return finish('STR-01')


def bubble_ref(x,y,t,r=3.6,fs=4.6,c=RED):
    with CADL.layer('SIMBOL-DETAIL'):
        D.ax.add_patch(D.Circle((x,y),r,fc='white',ec=c,lw=PEN['m'],zorder=9)); line([(x-r,y),(x+r,y)],c=c,lw=PEN['hh'],z=9.1)
        D.ax.text(x,y+1.5,t,fontsize=fs,ha='center',va='center',weight='bold',color=c,zorder=9.2); D.ax.text(x,y-1.7,'STR-04',fontsize=2.4,ha='center',va='center',color=c,zorder=9.2)

def STR03():
    newsheet('STR-03'); ns=4; L=66.0; nb=int(L/BAY)
    xs=[i*SPAN for i in range(ns+1)]; ys=[j*BAY for j in range(nb+1)]
    # ---- 1 rencana atap 1:250
    va=V(54,342,10/3)
    with CADL.layer('A-ATAP'): poly(va.pts([(-OVH,-OVH),(ns*SPAN+OVH,-OVH),(ns*SPAN+OVH,L+OVH),(-OVH,L+OVH)]),fc='#fafafa',ec=INK,lw=PEN['m'],z=3)
    for s_ in range(ns):
        x0=s_*SPAN; xm=x0+SPAN/2
        with CADL.layer('S-GORDING'):
            n=int((SPAN/2/math.cos(math.atan(SLOPE)))//PROF['gjar'])
            for k in range(n+1):
                d_=k*PROF['gjar']*math.cos(math.atan(SLOPE))
                for xx in (xm-d_,xm+d_): line([va.p(xx,-OVH*0.6),va.p(xx,L+OVH*0.6)],c='#888',lw=PEN['hh']*0.7,z=4)
        with CADL.layer('A-ATAP'): line([va.p(xm,-OVH),va.p(xm,L+OVH)],c=INK,lw=PEN['s'],ls=(0,(10,2,2,2)),z=4.5)
        with CADL.layer('S-TREKSTANG'):
            for y in ys[:-1]:
                for f in (1/3,2/3): line([va.p(x0+0.3,y+BAY*f),va.p(x0+SPAN-0.3,y+BAY*f)],c=BLU,lw=PEN['hh'],ls=(0,(3,1.5)),z=4.6)
        with CADL.layer('S-ANGIN'):
            for j in (0,int(nb/2),nb-1):
                for (a_,b_) in ((x0,xm),(xm,x0+SPAN)):
                    line([va.p(a_,ys[j]),va.p(b_,ys[j+1])],c=STEEL,lw=PEN['s'],z=4.8); line([va.p(a_,ys[j+1]),va.p(b_,ys[j])],c=STEEL,lw=PEN['s'],z=4.8)
        for sg in (-1,1): D.ax.annotate('',xy=va.p(xm+sg*7,L*0.42),xytext=va.p(xm+sg*2,L*0.42),arrowprops=dict(arrowstyle='->',lw=0.5),zorder=6)
        txt(*va.p(xm+4.5,L*0.42+2.4),'i = 29 %',fs=3.8,bg=True)
    with CADL.layer('S-KUDA'):
        for y in ys:
            for s_ in range(ns): line([va.p(s_*SPAN,y),va.p((s_+1)*SPAN,y)],c=STEEL,lw=PEN['m'],z=5)
    with CADL.layer('A-TALANG'):
        for x in xs: line([va.p(x+(-OVH if x==0 else (OVH if x==ns*SPAN else 0)),-OVH),va.p(x+(-OVH if x==0 else (OVH if x==ns*SPAN else 0)),L+OVH)],c=BLU,lw=PEN['m'],z=5.2)
    GD.gridlines(va,xs,ys,[str(i+1) for i in range(len(xs))],[AX_LET[j] for j in range(len(ys))],ext=4,r=2.8,fs=4.2)
    chain(va,xs,L+2.6,off=2,fs=3.8)
    for (p_,q_,t_) in [((SPAN*0.5+1.2,BAY*4.5),(SPAN*0.5+3,BAY*5.3),'gording CNP 125×50×20×2,0 @1,20'),((SPAN*1.25,BAY*3+2),(SPAN*1.25+2,BAY*3.6),'trekstang Ø12 2 baris'),
                       ((SPAN*0.25,BAY*0.5),(SPAN*0.25+2,BAY*1.4),'ikatan angin Ø16 + turnbuckle'),((SPAN*2,BAY*8),(SPAN*2+2,BAY*8.6),'talang lembah + RD'),((SPAN*3.5,BAY*9),(SPAN*3.5+2,BAY*9.6),'kuda-kuda WF 250 @6,00')]:
        lead(va.p(*p_),va.p(*q_),t_,fs=4.4)
    vtitle(26,318,'1','RENCANA ATAP BLOK A1–A4','1 : 300',sc_mm=10/3,bar=(30,10))
    panel(22,312,476,582)
    # ---- 2 rencana kolom 1:250
    vk=V(510,342,10/3)
    GD.gridlines(vk,xs,ys,[str(i+1) for i in range(len(xs))],[AX_LET[j] for j in range(len(ys))],ext=4,r=2.8,fs=4.2)
    with CADL.layer('S-LEGER'):
        poly(vk.pts([(0,0),(ns*SPAN,0),(ns*SPAN,L),(0,L)]),fc='none',ec=INK,lw=PEN['s'],ls=(0,(4,2)),z=4.5)
    with CADL.layer('S-ANGIN'):
        for (x_,) in ((0,),(ns*SPAN,)):
            for j in (0,nb-1):
                line([vk.p(x_-0.6,ys[j]),vk.p(x_+0.6,ys[j+1])],c=STEEL,lw=PEN['s'],z=4.8); line([vk.p(x_-0.6,ys[j+1]),vk.p(x_+0.6,ys[j])],c=STEEL,lw=PEN['s'],z=4.8)
    for x in xs:
        for y in ys:
            with CADL.layer('S-KOLOM'): rect(vk,x-0.6,x+0.6,y-0.35,y+0.35,fc=STEEL,ec=INK,lw=PEN['hh'],z=6)
    for j in range(0,nb+1,2): txt(*vk.p(xs[1]+2.2,ys[j]+1.4),'K1',fs=4.0,bg=True,weight='bold')
    chain(vk,xs,L+2.6,off=2,fs=3.8)
    lead(vk.p(xs[2],ys[5]),vk.p(xs[2]+3,ys[5]-3.5),'K1 WF 250×125×6×9, badan searah bentang',fs=4.2)
    lead(vk.p(0,ys[0]+3),vk.p(5,ys[1]+1),'ikatan angin dinding Ø16 (bentang ujung)',fs=4.2)
    lead(vk.p(ns*SPAN,ys[4]),vk.p(ns*SPAN-14,ys[3]+2),'leger CNP 125 keliling',fs=4.2)
    vtitle(486,318,'2','RENCANA KOLOM BLOK A1–A4','1 : 300',sc_mm=10/3,bar=(30,10))
    panel(476,312,829,582)
    # ---- 3 portal tipikal 1:125
    vp=V(52,190,8.6)
    W=2*SPAN
    for x in (0,SPAN,W):
        with CADL.layer('S-KOLOM'): rect(vp,x-0.125,x+0.125,E_PED,E_EAVE,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
        rect(vp,x-0.3,x+0.3,E_PED-1.0,E_PED,fc='#ddd',ec=INK,lw=PEN['hh'],z=5.5)
    for s_ in range(2):
        x0=s_*SPAN; xm=x0+SPAN/2; x1=x0+SPAN
        with CADL.layer('S-KUDA'):
            for (a_,b_) in ((x0,xm),(x1,xm)):
                poly(vp.pts([(a_,E_EAVE),(b_,E_RIDGE),(b_,E_RIDGE+0.3),(a_,E_EAVE+0.3)]),fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
                sg=1 if b_>a_ else -1
                poly(vp.pts([(a_,E_EAVE),(a_+sg*1.5,E_EAVE+SLOPE*1.5),(a_,E_EAVE-0.25)]),fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
    line([vp.p(-2,E_PED-1.0),vp.p(W+2,E_PED-1.0)],lw=PEN['hh'],z=5)
    for (x,e,t) in ((0,E_PED,'D1'),(0,E_EAVE,'D2'),(SPAN/2,E_RIDGE,'D3'),(SPAN,E_EAVE,'D4'),(SPAN*0.75,E_EAVE+SLOPE*SPAN*0.25+0.3,'D5'),(SPAN*1.25,E_EAVE+SLOPE*SPAN*0.25,'D6')):
        px,py=vp.p(x,e); line([(px,py),(px,py+9 if t!='D1' else py-9)],c=RED,lw=PEN['hh'],z=8.8); bubble_ref(px,py+(12.6 if t!='D1' else -12.6),t)
    for e,t in ((E_RIDGE,'+10,83'),(E_EAVE,'+7,50'),(E_PED,'+1,50')): level(vp.p(W+2,e)[0],vp.y(e),t,fs=4.0,L=9)
    chain(vp,[0,SPAN/2,SPAN,1.5*SPAN,W],E_PED-1.8,fs=4.0)
    labels_col([(vp.p(4,E_EAVE+SLOPE*4+0.15),'kuda-kuda WF 250×125×6×9'),(vp.p(0,4.5),'kolom WF 250×125×6×9, sendi di pedestal'),(vp.p(0.6,E_EAVE+0.1),'haunch 1,50 × 0,45 (D2)')],
               28,250,200,wrap=18,fs=4.4)
    # diagram momen 1,2D+1,6Lr (hasil analisis matriks, profil CAD)
    import calc_gudang as CG
    pr='WF 250×125×6×9'; Lr=0.96*0.6; D_=0.14
    def ld(typ,g,xm,ie,el,L,dx,dy):
        if typ=='raf': return 0.0,-(1.2*D_+1.6*Lr)*BAY*abs(dx)/L-29.6*9.81/1000*1.2
        return 0.0,0.0
    res,_,_=CG.frame(pr,pr,2,ld)
    vm=V(52,74,8.6); ms=0.06   # mm kertas per kNm
    with CADL.layer('S-DIAGRAM'):
        for r_ in res:
            (x1,y1),(x2,y2)=r_['p1'],r_['p2']; a1=vm.p(x1,y1-E_PED); a2=vm.p(x2,y2-E_PED)
            line([a1,a2],c=GRY,lw=PEN['hh'],z=5)
            dx,dy=a2[0]-a1[0],a2[1]-a1[1]; Ln=math.hypot(dx,dy); nx,ny=-dy/Ln,dx/Ln
            P=[a1,a2,(a2[0]+nx*r_['Mj']*ms,a2[1]+ny*r_['Mj']*ms),(a1[0]-nx*r_['Mi']*ms*-1,a1[1]-ny*r_['Mi']*ms*-1)]
            P=[a1,a2,(a2[0]-nx*r_['Mj']*ms,a2[1]-ny*r_['Mj']*ms),(a1[0]-nx*r_['Mi']*ms,a1[1]-ny*r_['Mi']*ms)]
            poly(P,fc='#f6d0cc',ec=RED,lw=PEN['hh'],z=5.2)
        mk=max(res,key=lambda r_:abs(r_['Mi']) if r_['typ']=='raf' else 0)
        kx,ky=vm.p(*[mk['p1'][0],mk['p1'][1]-E_PED])
        D.ax.text(kx+6,ky+8,f"M maks ≈ {abs(mk['Mi']):.0f} kNm (φMn WF250 = {CJ['gambar']['phMr']:.0f})".replace('.',','),fontsize=4.6,color=RED,zorder=9)
    D.ax.text(250,60,'4  DIAGRAM MOMEN 1,2D+1,6Lr — profil CAD (1 mm ≈ 17 kNm)',fontsize=5.4,weight='bold',zorder=21)
    vtitle(26,64,'3','PORTAL TIPIKAL 2 BENTANG + KODE DETAIL','± 1 : 115',sc_mm=8.6,bar=(5,1))
    panel(22,52,476,312)
    # ---- 4 cek struktur
    panel(476,52,829,312)
    C=CJ; g=C['gambar']; u=C.get('usul'); up=C.get(u,{}) if u else {}
    f=lambda v: f'{v}'.replace('.',',')
    rows=[('Item','Profil gambar (CAD)','Usulan minimum')]
    rows+=[('Profil kolom/kuda',g['prof_c'],u or '-'),('φMn kuda (kNm)',f(g['phMr']),f(up.get('phMr','-'))),
           ('Mu kuda 1,2D+1,6Lr (kNm)',f(g['combos']['1,2D+1,6Lr']['Mr']),f(up.get('combos',{}).get('1,2D+1,6Lr',{}).get('Mr','-'))),
           ('Rasio kuda (≤1,0)',f(g['r_raf'])+'  TIDAK OK',f(up.get('r_raf','-'))+'  OK'),('Rasio kolom P-M (≤1,0)',f(g['r_col'])+'  TIDAK OK',f(up.get('r_col','-'))+'  OK'),
           ('Lendutan bubungan Lr (mm)',f(g['sagLr_mm'])+f' > {f(g["sag_lim_mm"])}',f(up.get('sagLr_mm','-'))+f' ≤ {f(g["sag_lim_mm"])}'),
           ('Simpangan atas kolom W (mm)',f(g['combos']['0,9D+1,0W']['drift_mm']),f(up.get('combos',{}).get('0,9D+1,0W',{}).get('drift_mm','-'))),
           ('Gording',f"CNP 125×2,0 rasio {f(C['gording']['CNP 125×50×20×2,0']['ratio'])}",f"{C.get('gording_usul')} rasio {f(C['gording'][C['gording_usul']]['ratio'])}" if C.get('gording_usul') else '-')]
    y=table(482,306,'CEK STRUKTUR PENDAHULUAN (SNI 1727:2020 / SNI 1729:2020 LRFD)',rows,[70,130,130],fs=4.4,rh=5.9,tfs=5.4)
    y=notes(482,y-3,'DASAR & CATATAN BAJA',[
        f"Beban: D atap {f(g['D'])} kN/m² + berat sendiri; Lr 0,96×0,6 = {f(g['Lr'])} kN/m²; angin V 30 m/s, qz·G = {f(g['qz'])} kN/m²; portal sendi, as 6,00 m.",
        '!Profil CAD (WF 250, CNP 125×2,0) TIDAK memenuhi cek pendahuluan; gambar tetap ikut CAD sampai ada keputusan ahli struktur. Usulan: WF 400×200×8×13 (atau WF 350×175 + haunch ber-analisis) dan gording CNP 150×65×20×3,2.',
        'Baja BJ37 (fy 240 MPa); baut A325 (HTB) kencang penuh; las E70xx, tebal sesuai detail; cat zinc chromate 2 lapis + finish.',
        'Ikatan angin atap Ø16 di bentang ujung & tengah; trekstang Ø12 dua baris per bentang portal; fly-brace L50×5 tiap gording ke-2 di daerah haunch.',
        'Verifikasi akhir wajib oleh ahli struktur bersertifikat (SKK) sebelum pengajuan PBG.'],wrap=82,fs=4.4,lh=5.1,tfs=5.4)
    # tabel berat baja kompleks
    rows=[('Blok','Kolom','Kuda m\'','Gording m\'','Berat CAD (t)','Berat usulan (t)')]
    T1=T2=0
    for g_ in BL:
        ns_=len(g_); L_=round(g_[0]['v1']-g_[0]['v0']); nb=int(L_/BAY)
        nk=(ns_+1)*(nb+1); hk=E_EAVE-E_PED; lk=ns_*SPAN/math.cos(math.atan(SLOPE))*(nb+1)
        ng=ns_*2*(int((SPAN/2/math.cos(math.atan(SLOPE)))//PROF['gjar'])+1); lg=ng*L_
        w1=(nk*hk+lk)*29.6/1000+lg*4.03/1000; w2=(nk*hk+lk)*66.0/1000+lg*7.72/1000
        T1+=w1; T2+=w2
        nm=f"{g_[0]['blok']}{g_[0]['no']}"+(f"–{g_[0]['blok']}{g_[-1]['no']}" if ns_>1 else '')
        rows.append((nm,str(nk),f'{lk:,.0f}'.replace(',','.'),f'{lg:,.0f}'.replace(',','.'),f'{w1:,.1f}'.replace('.',','),f'{w2:,.1f}'.replace('.',',')))
    rows.append(('TOTAL','','','',f'{T1:,.0f}'.replace(',','.'),f'{T2:,.0f}'.replace(',','.')))
    table(482,y-4,'PERKIRAAN BERAT BAJA UTAMA SELURUH KOMPLEKS (+10 % sambungan belum termasuk)',rows,[44,30,46,50,64,70],fs=4.4,rh=5.6,tfs=5.0)
    return finish('STR-03')


def rc_section(cx,cy,w,h,sc,cover,bars,stir='Ø10-150',lab=None,layer='S-TULANGAN'):
    """penampang beton bertulang: bars = list (x,y,d) dalam m relatif pusat."""
    P=[(cx-w/2*sc,cy-h/2*sc),(cx+w/2*sc,cy-h/2*sc),(cx+w/2*sc,cy+h/2*sc),(cx-w/2*sc,cy+h/2*sc)]
    D.h_concrete(P,seed=int(cx+cy),sp=max(1.2,sc*0.02))
    c=cover*sc; r_=0.02*sc
    with CADL.layer(layer):
        D.ax.add_patch(D.FancyBboxPatch((cx-w/2*sc+c,cy-h/2*sc+c),w*sc-2*c,h*sc-2*c,boxstyle=f'round,pad=0,rounding_size={r_}',fill=False,ec=STEEL,lw=PEN['m'],zorder=6))
        for (bx,by,d) in bars: D.ax.add_patch(D.Circle((cx+bx*sc,cy+by*sc),max(0.7,d/2*sc),fc=STEEL,ec=STEEL,zorder=6.2))
    return P
D.FancyBboxPatch=__import__('matplotlib.patches',fromlist=['FancyBboxPatch']).FancyBboxPatch

def STR02():
    newsheet('STR-02')
    # ---- 1 denah penulangan P1 1:20
    v=V(100,470,50.0)
    with CADL.layer('S-PONDASI'): rect(v,-0.75,0.75,-0.75,0.75,fc='#f1f1f1',ec=INK,lw=PEN['b'],z=5)
    with CADL.layer('S-TULANGAN'):
        for t_ in np.arange(-0.675,0.70,0.15):
            line([v.p(t_,-0.675),v.p(t_,0.675)],c=STEEL,lw=PEN['s'],z=5.5); line([v.p(-0.675,t_),v.p(0.675,t_)],c=STEEL,lw=PEN['s'],z=5.5)
    D.h_concrete(v.pts([(-0.30,-0.20),(0.30,-0.20),(0.30,0.20),(-0.30,0.20)]),seed=5,sp=2.0)
    for k in (-1,1): D.ax.add_patch(D.Circle(v.p(k*0.45,0),0.15*50,fill=False,ec=INK,lw=PEN['s'],ls=(0,(4,2)),zorder=6))
    dim(v.p(-0.75,-0.9),v.p(0.75,-0.9),'1.500',fs=4.4); dim(v.p(-0.9,-0.75),v.p(-0.9,0.75),'1.500',fs=4.4)
    chain(v,[-0.75,-0.30,0.30,0.75],0.92,fs=4.0); dim(v.p(-0.45,-0.55),v.p(0.45,-0.55),'900 as strauss',fs=4.0)
    lead(v.p(0.6,0.5),v.p(0.95,0.95),'D13-150 bawah 2 arah',fs=4.6); lead(v.p(0.2,0.1),v.p(0.95,0.25),'pedestal 400×600',fs=4.6)
    lead(v.p(0.45,-0.12),v.p(0.95,-0.4),'strauss Ø300 (2 bh)',fs=4.6)
    vtitle(26,322+150,'1','DENAH PENULANGAN P1','1 : 20',sc_mm=50,bar=(1,0.25)) if False else None
    D.ax.text(30,575,'1  DENAH PENULANGAN P1  1 : 20',fontsize=5.8,weight='bold',zorder=21)
    # ---- 2 potongan P1 + strauss + pedestal 1:20
    vs=V(330,477,40.0,brk=(-2.5,-5.2))
    D.h_earth(vs.pts([(-1.3,E_FB-0.25),(1.3,E_FB-0.25),(1.3,-0.15),(-1.3,-0.15)]),sp=1.6)
    D.h_earth(vs.pts([(-1.0,E_PB-0.25),(1.0,E_PB-0.25),(1.0,vs.brk[1]-0.02),(-1.0,vs.brk[1]-0.02)]),sp=1.6)
    rect(vs,-0.80,0.80,E_FB-0.05,E_FB,fc='#ddd',ec=INK,lw=PEN['hh'],z=5)
    D.h_concrete(vs.pts([(-0.75,E_FB),(0.75,E_FB),(0.75,E_FT),(-0.75,E_FT)]),seed=21,sp=2.0)
    D.h_concrete(vs.pts([(-0.30,E_FT),(0.30,E_FT),(0.30,E_PED),(-0.30,E_PED)]),seed=22,sp=2.0)
    D.h_concrete(vs.pts([(0.30,-0.40),(1.2,-0.40),(1.2,0.0),(0.30,0.0)]),seed=23,sp=2.0)
    D.h_concrete(vs.pts([(-1.2,-0.15),(-0.30,-0.15),(-0.30,0.0),(-1.2,0.0)]),seed=24,sp=2.0)
    with CADL.layer('S-TULANGAN'):
        line([vs.p(-0.675,E_FB+0.075),vs.p(0.675,E_FB+0.075)],c=STEEL,lw=PEN['m'],z=6); line([vs.p(-0.675,E_FT-0.05),vs.p(0.675,E_FT-0.05)],c=STEEL,lw=PEN['s'],z=6)
        for x_ in np.arange(-0.675,0.7,0.15): D.ax.add_patch(D.Circle(vs.p(x_,E_FB+0.09),0.6,fc=STEEL,zorder=6.1))
        for dx in (-0.24,-0.08,0.08,0.24): line([vs.p(dx,E_FB+0.08),vs.p(dx,E_PED-0.04)],c=STEEL,lw=PEN['s'],z=6.2); line([vs.p(dx,E_FB+0.08),vs.p(dx+(0.15 if dx>0 else -0.15),E_FB+0.08)],c=STEEL,lw=PEN['s'],z=6.2)
        for e in np.arange(E_FT+0.05,E_PED,0.15): line([vs.p(-0.26,e),vs.p(0.26,e)],c=STEEL,lw=PEN['hh'],z=6.25)
        for dx in (-0.06,0.06): line([vs.p(dx,E_PED-0.5),vs.p(dx,E_PED+0.05)],c=INK,lw=PEN['m'],z=6.3)
    for k in (-1,1):
        xp=k*0.45
        for (e0,e1) in ((E_FB,vs.brk[0]),(vs.brk[1],E_PB)):
            rect(vs,xp-0.15,xp+0.15,e1,e0,fc='white',ec=INK,lw=PEN['s'],z=5.4)
            for dx in (-0.09,0.09): line([vs.p(xp+dx,e1+0.05),vs.p(xp+dx,e0)],c=STEEL,lw=PEN['s'],z=5.5)
        for dx in (-0.09,0.09): line([vs.p(xp+dx,E_FB),vs.p(xp+dx,E_FB+0.35)],c=STEEL,lw=PEN['s'],z=6.3)
        brkmark(vs,xp-0.35,xp+0.35,vs.brk[0]); brkmark(vs,xp-0.35,xp+0.35,vs.brk[1])
        poly([vs.p(xp-0.15,E_PB),vs.p(xp+0.15,E_PB),vs.p(xp,E_PB-0.2)],fc='white',ec=INK,lw=PEN['s'],z=5.5)
    rect(vs,-0.125,0.125,E_PED+0.03,E_PED+0.9,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6.4); rect(vs,-0.175,0.175,E_PED,E_PED+0.016,fc=INK,ec=INK,lw=0.2,z=6.5)
    rect(vs,-0.18,0.18,E_PED-0.03,E_PED,fc='#999',ec=INK,lw=PEN['hh'],z=6.45)
    for e,t in ((E_PED,'+1,50'),(0,'±0,00'),(E_FT,'-1,50'),(E_FB,'-1,90'),(E_PB,'-5,90')): level(vs.p(1.35,e)[0],vs.y(e),t,fs=4.4,L=10)
    chain(vs,[E_FB,E_FT,0,E_PED],-1.0,fs=4.2,vert=True)
    labels_col([(vs.p(0,E_PED+0.5),'kolom WF 250 + base plate 350×250×16'),(vs.p(0.0,E_PED-0.015),'grout non-susut t 30'),(vs.p(0.06,E_PED-0.3),'angkur 4 M19 L 500 + mur ganda'),
                (vs.p(0.24,0.6),'pedestal 400×600: 8D16, Ø10-100/150'),(vs.p(0.8,-0.2),'sloof S1 200×400'),(vs.p(-0.8,-0.07),'lantai K-300 t 150'),
                (vs.p(0.5,E_FB+0.09),'P1: D13-150 bawah, D10-200 atas'),(vs.p(0,E_FB-0.03),'lantai kerja K-100 t 50'),(vs.p(0.54,-2.2),'strauss Ø300: 6D12, spiral Ø8-150'),(vs.p(0.45,E_PB-0.1),'ujung -5,90 (P 4 m), cek sondir')],
               420,575,330,wrap=24,fs=4.4)
    D.ax.text(232,575,'2  POTONGAN P1 / PEDESTAL / STRAUSS  1 : 25',fontsize=5.8,weight='bold',zorder=21)
    panel(22,317,226,582); panel(226,317,560,582)
    # ---- 3 penampang pedestal 1:10 & 4 base plate 1:10
    panel(560,317,829,582)
    rc_section(620,500,0.60,0.40,100,0.04,[(x_,y_,0.016) for x_ in (-0.25,-0.083,0.083,0.25) for y_ in (-0.15,0.15)])
    dim((590,470),(650,470),'600',fs=4.2); dim((582,480),(582,520),'400',fs=4.2)
    lead((645,515),(668,560),'8D16',fs=4.6); lead((604,483),(668,550),'sengkang Ø10-100 (tumpuan) / Ø10-150',fs=4.6)
    D.ax.text(566,575,'3  PEDESTAL PD 400×600  1 : 10',fontsize=5.8,weight='bold',zorder=21)
    vb=V(735,400,100.0)
    rect(vb,-0.30,0.30,-0.20,0.20,fc='#eee',ec=INK,lw=PEN['s'],z=5); rect(vb,-0.175,0.175,-0.125,0.125,fc='#bbb',ec=INK,lw=PEN['m'],z=5.5)
    GD.wf_plan(vb,0,0)
    for ax_,ay_ in ((-0.12,-0.075),(0.12,-0.075),(-0.12,0.075),(0.12,0.075)): D.ax.add_patch(D.Circle(vb.p(ax_,ay_),1.0,fc='white',ec=INK,lw=PEN['s'],zorder=7.5))
    dim(vb.p(-0.175,-0.25),vb.p(0.175,-0.25),'350',fs=4.0); dim(vb.p(0.36,-0.125),vb.p(0.36,0.125),'250',fs=4.0); dim(vb.p(-0.12,0.24),vb.p(0.12,0.24),'240',fs=4.0)
    lead(vb.p(0.12,0.075),vb.p(0.22,0.33),'4 angkur M19, lubang Ø22',fs=4.4); lead(vb.p(-0.17,-0.1),vb.p(-0.35,-0.30),'base plate t 16, las sudut 6 keliling',fs=4.4,ha='right')
    D.ax.text(566,348,'4  BASE PLATE & ANGKUR (DENAH)  1 : 10',fontsize=5.8,weight='bold',zorder=21)
    # ---- baris 2: sloof, strauss, lantai
    rc_section(80,250,0.20,0.40,200,0.04,[(-0.06,0.16,0.013),(0.06,0.16,0.013),(-0.06,-0.16,0.013),(0.06,-0.16,0.013),(-0.06,0,0.010),(0.06,0,0.010)])
    dim((60,205),(100,205),'200',fs=4.2); dim((52,210),(52,290),'400',fs=4.2)
    lead((92,282),(120,300),'2D13 atas',fs=4.6); lead((92,218),(120,206),'2D13 bawah',fs=4.6); lead((92,250),(120,255),'2D10 pinggang',fs=4.6); lead((66,230),(120,232),'sengkang Ø8-150 (Ø8-100 tumpuan)',fs=4.6)
    D.ax.text(30,309,'5  SLOOF S1/S2 200×400  1 : 5',fontsize=5.8,weight='bold',zorder=21)
    cx,cy,r=(250,245),None,None
    sc=200; R=0.15*sc
    D.h_concrete([(250+R*math.cos(t),245+R*math.sin(t)) for t in np.linspace(0,2*math.pi,40)],seed=30,sp=3.0)
    with CADL.layer('S-TULANGAN'):
        D.ax.add_patch(D.Circle((250,245),R-0.05*sc,fill=False,ec=STEEL,lw=PEN['m'],zorder=6))
        for k in range(6): D.ax.add_patch(D.Circle((250+(R-0.06*sc)*math.cos(k*math.pi/3),245+(R-0.06*sc)*math.sin(k*math.pi/3)),1.2,fc=STEEL,zorder=6.2))
    dim((220,208),(280,208),'Ø300',fs=4.2)
    lead((250+R-12,245+3),(292,290),'6D12',fs=4.6); lead((250,245-R+10),(292,215),'spiral Ø8-150 (Ø8-75 1 m atas), selimut 50',fs=4.6)
    D.ax.text(212,309,'6  PENAMPANG STRAUSS  1 : 5',fontsize=5.8,weight='bold',zorder=21)
    vl=V(420,240,100.0)
    D.h_earth(vl.pts([(-0.9,-0.45),(0.9,-0.45),(0.9,-0.25),(-0.9,-0.25)]),sp=1.4)
    rect(vl,-0.9,0.9,-0.25,-0.15,fc='#f4eccc',ec=INK,lw=PEN['hh'],z=5)
    D.h_concrete(vl.pts([(-0.9,-0.15),(-0.005,-0.15),(-0.005,0),(-0.9,0)]),seed=31,sp=2.0); D.h_concrete(vl.pts([(0.005,-0.15),(0.9,-0.15),(0.9,0),(0.005,0)]),seed=32,sp=2.0)
    with CADL.layer('S-TULANGAN'): line([vl.p(-0.88,-0.10),vl.p(-0.02,-0.10)],c=STEEL,lw=PEN['s'],z=6); line([vl.p(0.02,-0.10),vl.p(0.88,-0.10)],c=STEEL,lw=PEN['s'],z=6); line([vl.p(-0.4,-0.075),vl.p(0.4,-0.075)],c=INK,lw=PEN['m'],z=6.1)
    rect(vl,-0.004,0.004,-0.05,0,fc='#333',ec=INK,lw=0.2,z=6.2)
    dim(vl.p(-0.9,0.08),vl.p(0.9,0.08),'dilatasi @6,00 (gergaji t 5, dalam 50, isi sealant)',fs=4.0) if False else None
    lead(vl.p(0,0),vl.p(0.25,0.2),'potong gergaji 5×50 + sealant PU',fs=4.4); lead(vl.p(0.3,-0.075),vl.p(0.55,-0.32),'dowel Ø16-300 L 600 (½ dilumasi)',fs=4.4)
    lead(vl.p(-0.6,-0.10),vl.p(-0.9,0.2),'wiremesh M8-150',fs=4.4); lead(vl.p(-0.5,-0.2),vl.p(-0.95,-0.5),'urug pasir t 100 + plastik',fs=4.4)
    D.ax.text(330,309,'7  LANTAI & DILATASI  1 : 10',fontsize=5.8,weight='bold',zorder=21)
    panel(22,180,200,317); panel(200,180,320,317); panel(320,180,560,317)
    # ---- tabel bar & catatan
    rows=[('Kode','Elemen','Tulangan','Panjang/bh','Jumlah/titik'),('a','P1 bawah','D13-150','1.350 + kait','2×10'),('b','P1 atas','D10-200','1.350','2×8'),
          ('c','Pedestal','D16','3.400 + kait 300','8'),('d','Sengkang PD','Ø10-100/150','1.900','24'),('e','Strauss','D12','4.500 (+500 stek)','2×6'),
          ('f','Spiral','Ø8-150','spiral Ø200','2×1'),('g','Sloof','D13 / D10','menerus, lewatan 40d','4 + 2'),('h','Sengkang S','Ø8-150','1.100','tiap 6,00 m: 40')]
    y=table(26,172,'DAFTAR TULANGAN TIPIKAL (per titik pondasi)',rows,[18,50,52,74,60],fs=4.6,rh=5.8,tfs=5.6)
    notes(300,172,'CATATAN BETON',['Mutu: K-300 (fc\' 25) pondasi/pedestal/sloof/lantai; K-250 (fc\' 20) strauss; K-100 lantai kerja.',
        'Baja tulangan BJTS 420 (D) & BJTP 280 (Ø); lewatan 40d, kait 135° pada sengkang.',
        'Selimut: P1 75, strauss 50, pedestal & sloof 40, lantai 25 mm.',
        'Bekisting rapat, pemadatan vibrator; perawatan basah min. 7 hari.',
        'Angkur dipasang dengan mal baja, dicek ulang sebelum cor; grout non-susut setelah kolom tegak & diluruskan.',
        '!Tulangan bertanda STD = standar praktik, wajib diverifikasi ahli struktur bersama hasil sondir.'],wrap=95,fs=4.6,lh=5.4,tfs=5.6)
    panel(22,52,560,180)
    # kanan bawah: pondasi kolom tengah vs tepi + kebutuhan sondir
    rows=[('Uji / pekerjaan','Ketentuan'),('Sondir (CPT)','min. 2 titik per blok, sampai qc ≥ 150 kg/cm²'),('Uji beton','silinder per 5 m³ / min. 1 set per hari cor'),
          ('Uji tarik baja','per 25 t tiap diameter'),('Toleransi angkur','posisi ±3 mm, elevasi ±5 mm'),('Kepadatan tanah','95 % Proctor standar, per 500 m²')]
    table(566,310,'PENGUJIAN & TOLERANSI',rows,[80,170],fs=4.6,rh=6.0,tfs=5.6)
    va=V(640,95,200.0)
    D.h_concrete(va.pts([(-0.30,0),(0.30,0),(0.30,0.62),(-0.30,0.62)]),seed=61,sp=3.0)
    rect(va,-0.20,0.20,0.62,0.65,fc='#999',ec=INK,lw=PEN['hh'],z=6); rect(va,-0.175,0.175,0.65,0.666,fc=INK,ec=INK,lw=0.2,z=6.1)
    rect(va,-0.125,0.125,0.666,0.76,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6.05)
    with CADL.layer('S-ANGKUR'):
        for dx in (-0.12,0.12):
            line([va.p(dx,0.73),va.p(dx,0.15),va.p(dx+(0.08 if dx>0 else -0.08),0.15)],c=INK,lw=PEN['b'],z=6.3)
            rect(va,dx-0.02,dx+0.02,0.666,0.69,fc='#555',ec=INK,lw=0.2,z=6.4); rect(va,dx-0.02,dx+0.02,0.69,0.71,fc='#555',ec=INK,lw=0.2,z=6.4)
            rect(va,dx-0.03,dx+0.03,0.40,0.41,fc='#777',ec=INK,lw=0.2,z=6.35)
    dim(va.p(0.34,0.15),va.p(0.34,0.65),'500',fs=4.0); dim(va.p(-0.30,-0.04),va.p(0.30,-0.04),'600 pedestal',fs=4.0)
    lead(va.p(0.12,0.5),va.p(0.45,0.55),'angkur M19 L 500, kait 80, ulir 100',fs=4.4); lead(va.p(0.12,0.70),va.p(0.45,0.78),'mur ganda + ring',fs=4.4)
    lead(va.p(0.0,0.635),va.p(0.45,0.66),'grout non-susut t 30',fs=4.4); lead(va.p(0.12,0.405),va.p(0.45,0.36),'mal plat t 6 (posisi angkur)',fs=4.4)
    D.ax.text(566,250,'8  DETAIL ANGKUR KOLOM  1 : 5',fontsize=5.8,weight='bold',zorder=21)
    panel(560,52,829,317)
    return finish('STR-02')


def member(v,p1,p2,d,tf=0.009,fc='#f2c4bd',layer='S-BAJA',z=6):
    (x1,y1),(x2,y2)=p1,p2; L=math.hypot(x2-x1,y2-y1); ux,uy=(x2-x1)/L,(y2-y1)/L; nx,ny=-uy,ux
    with CADL.layer(layer):
        P=[(x1+nx*d/2,y1+ny*d/2),(x2+nx*d/2,y2+ny*d/2),(x2-nx*d/2,y2-ny*d/2),(x1-nx*d/2,y1-ny*d/2)]
        poly(v.pts(P),fc=fc,ec=STEEL,lw=PEN['s'],z=z)
        for o in (d/2-tf,-d/2+tf): line([v.p(x1+nx*o,y1+ny*o),v.p(x2+nx*o,y2+ny*o)],c=STEEL,lw=PEN['hh'],z=z+0.05)
def plate(v,c,w,t,ang=0,fc='#888',z=6.5):
    cx,cy=c; a=math.radians(ang); ux,uy=math.cos(a),math.sin(a); nx,ny=-uy,ux
    P=[(cx-ux*w/2-nx*t/2,cy-uy*w/2-ny*t/2),(cx+ux*w/2-nx*t/2,cy+uy*w/2-ny*t/2),(cx+ux*w/2+nx*t/2,cy+uy*w/2+ny*t/2),(cx-ux*w/2+nx*t/2,cy-uy*w/2+ny*t/2)]
    with CADL.layer('S-PLAT'): poly(v.pts(P),fc=fc,ec=INK,lw=PEN['hh'],z=z)
def bolt(v,x,y,d=0.02):
    with CADL.layer('S-BAUT'):
        px,py=v.p(x,y); r=max(0.8,d/2*v.sc)
        D.ax.add_patch(D.Circle((px,py),r,fc='white',ec=INK,lw=PEN['s'],zorder=7)); line([(px-r*1.3,py),(px+r*1.3,py)],lw=PEN['hh'],z=7.1); line([(px,py-r*1.3),(px,py+r*1.3)],lw=PEN['hh'],z=7.1)
def weld(px,py,ang=45,s=1.6):
    with CADL.layer('S-LAS'): poly([(px,py),(px+s,py),(px,py+s)],fc=INK,ec=INK,lw=0.2,z=7.2)
def dtitle(x,y,code,t,sc):
    with CADL.layer('JUDUL'):
        D.ax.add_patch(D.Circle((x+4.2,y),4.2,fc='white',ec=RED,lw=PEN['m'],zorder=21)); D.ax.text(x+4.2,y,code,fontsize=5.4,ha='center',va='center',weight='bold',color=RED,zorder=21.1)
        D.ax.text(x+10.5,y+1.2,t,fontsize=5.6,weight='bold',va='center',zorder=21); D.ax.text(x+10.5,y-3.0,f'SKALA {sc}',fontsize=4.2,va='center',zorder=21)

def STR04():
    newsheet('STR-04')
    cols=[(22,224),(224,426),(426,628),(628,829)]; rows=[(317,582),(52,317)]
    for (a,b) in cols:
        for (c,d) in rows: panel(a,c,b,d)
    ang=math.degrees(math.atan(SLOPE))
    # D1 base plate elevasi
    v=V(80,420,100.0)
    D.h_concrete(v.pts([(-0.30,-0.70),(0.30,-0.70),(0.30,-0.03),(-0.30,-0.03)]),seed=71,sp=3.0)
    rect(v,-0.20,0.20,-0.03,0.0,fc='#999',ec=INK,lw=PEN['hh'],z=6); plate(v,(0,0.008),0.35,0.016,fc=INK)
    member(v,(0,0.016),(0,0.95),0.25)
    for dx in (-0.12,0.12): line([v.p(dx,0.06),v.p(dx,-0.55),v.p(dx+(0.06 if dx>0 else -0.06),-0.55)],c=INK,lw=PEN['b'],z=6.6); rect(v,dx-0.02,dx+0.02,0.016,0.05,fc='#555',ec=INK,lw=0.2,z=6.7)
    for dx in (-0.125,0.125): weld(*v.p(dx,0.016))
    dim(v.p(-0.175,-0.78),v.p(0.175,-0.78),'350',fs=4.0); dim(v.p(0.36,0),v.p(0.36,0.25),'',fs=3.6) if False else None
    labels_col([(v.p(0,0.6),'kolom WF 250×125×6×9'),(v.p(0.1,0.008),'base plate 350×250×16'),(v.p(0.12,0.04),'mur ganda + ring M19'),(v.p(0.12,-0.35),'angkur 4 M19 L 500'),(v.p(0.15,-0.015),'grout non-susut 30'),(v.p(0.125,0.03),'las sudut 6 keliling')],
               150,560,380,wrap=14,fs=4.4)
    dtitle(26,330,'D1','BASE PLATE (SENDI)','1 : 10')
    # D2 haunch kolom luar - kuda
    v=V(268,410,100.0)
    member(v,(0,-0.75),(0,0.30),0.25)
    a=math.radians(ang)
    x0=0.135; y0=0.0
    member(v,(x0,y0+0.125/math.cos(a)),(x0+1.05,y0+0.125/math.cos(a)+1.05*SLOPE),0.25)
    poly(v.pts([(x0,y0),(x0+0.95,y0+0.95*SLOPE),(x0,y0-0.22)]),fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
    plate(v,(0.13,0.02),0.55,0.016,ang=90,fc='#888')
    for yy in (0.20,0.10,-0.0,-0.12,-0.20): bolt(v,0.13,yy,0.02) if yy not in (-0.0,) else None
    for yy in (0.20,0.08,-0.06,-0.18): bolt(v,0.13,yy,0.02)
    for yy in (0.25,-0.22): plate(v,(0.0,yy),0.24,0.010,fc='#bbb')
    weld(*v.p(0.14,-0.22)); weld(*v.p(0.14,0.25))
    labels_col([(v.p(0.13,0.2),'end plate 16 mm, 8 baut M20 A325'),(v.p(0.5,0.0+0.5*SLOPE-0.08),'haunch WF 250 dipotong, L 1.500'),(v.p(0.0,0.25),'pengaku kolom PL 10 (2 sisi)'),
                (v.p(0.0,-0.5),'kolom WF 250'),(v.p(0.8,0.25+0.8*SLOPE),'kuda-kuda WF 250')],330,560,370,wrap=14,fs=4.4)
    dim(v.p(0.14,-0.35),v.p(1.09,-0.35),'950 haunch',fs=3.8)
    dtitle(228,330,'D2','HAUNCH KOLOM–KUDA','1 : 10')
    # D3 bubungan
    v=V(527,470,100.0)
    for sg in (-1,1):
        member(v,(sg*0.008,0),(sg*0.85,-0.85*SLOPE),0.25)
        plate(v,(sg*0.008,0.0),0.30,0.012,ang=90+(-sg*0.0),fc='#888')
    for yy in (0.08,-0.08): bolt(v,0,yy,0.016)
    plate(v,(0,0.15),0.10,0.01,fc='#bbb')
    for sg in (-1,1):
        for k in range(3):
            xx=sg*(0.15+k*0.3); yy=-abs(xx)*SLOPE+0.13; rect(v,xx-0.025,xx+0.025,yy,yy+0.125,fc='white',ec=INK,lw=PEN['hh'],z=6.3)
    line([v.p(-0.9,-0.9*SLOPE+0.27),v.p(0,0.27),v.p(0.9,-0.9*SLOPE+0.27)],lw=PEN['m'],z=6.4)
    poly(v.pts([(-0.18,0.27-0.18*SLOPE+0.02),(0,0.33),(0.18,0.27-0.18*SLOPE+0.02)]),fc='none',ec=INK,lw=PEN['s'],z=6.5,closed=False)
    labels_col([(v.p(0.0,0.08),'end plate 2×12 mm, 4 baut M16 A325'),(v.p(0.0,0.31),'nok galvalume + seal'),(v.p(0.45,0.15-0.45*SLOPE+0.1),'gording CNP 125 (pertama 150 dari as)'),
                (v.p(0.6,-0.6*SLOPE),'kuda-kuda WF 250')],440,410,345,wrap=34,fs=4.4)
    dtitle(430,330,'D3','SAMBUNGAN BUBUNGAN','1 : 10')
    # D4 kolom tengah - 2 kuda
    v=V(728,430,100.0)
    member(v,(0,-0.8),(0,0.0),0.25)
    plate(v,(0,0.006),0.30,0.012,fc='#888')
    for sg in (-1,1):
        member(v,(sg*0.14,0.125/math.cos(a)),(sg*0.95,0.125/math.cos(a)+0.81*SLOPE),0.25)
        plate(v,(sg*0.133,0.13),0.30,0.014,ang=90,fc='#888')
        for yy in (0.22,0.06): bolt(v,sg*0.133,yy,0.02)
        poly(v.pts([(sg*0.14,0.0),(sg*0.7,0.56*SLOPE),(sg*0.14,-0.16)]),fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
    poly(v.pts([(-0.30,0.55),(-0.30,0.38),(0.30,0.38),(0.30,0.55)]),fc='#e6f0fa',ec=BLU,lw=PEN['m'],z=6.6,closed=False)
    rect(v,-0.05,0.05,-0.8,0.38,fc='none',ec=BLU,lw=PEN['s'],ls=(0,(3,1.5)),z=6.55)
    labels_col([(v.p(0.13,0.22),'end plate 14 mm, 4 M20 tiap sisi'),(v.p(0.0,0.006),'cap plate 300×250×12'),(v.p(0.2,0.46),'talang lembah BJLS 0,5 lebar 600'),
                (v.p(0.05,-0.4),'RD PVC Ø4" menempel kolom (klem @1,5 m)'),(v.p(0.0,-0.7),'kolom tengah WF 250')],640,560,370,wrap=34,fs=4.4)
    dtitle(632,330,'D4','KOLOM TENGAH – 2 KUDA','1 : 10')
    # D5 gording cleat 1:5
    v=V(110,150,200.0)
    member(v,(-0.40,0),(0.40,0),0.25,layer='S-KUDA')
    rect(v,-0.0025,0.0025,0.125,0.185,fc=INK,ec=INK,lw=0.2,z=6.6); rect(v,-0.05,0.0,0.125,0.13,fc='#888',ec=INK,lw=PEN['hh'],z=6.55)
    with CADL.layer('S-GORDING'): poly(v.pts([(0.0025,0.13),(0.05,0.13),(0.05,0.135),(0.0045,0.135),(0.0045,0.25),(0.05,0.25),(0.05,0.255),(0.0025,0.255)]),fc='#ddd',ec=INK,lw=PEN['s'],z=6.7)
    for yy in (0.165,0.215): bolt(v,0.003,yy,0.012)
    weld(*v.p(-0.05,0.13))
    line([v.p(-0.30,0.27),v.p(0.30,0.27)],lw=PEN['m'],z=6.8)
    labels_col([(v.p(-0.025,0.16),'siku L 50×50×5 L 120, las 4 ke flens'),(v.p(0.003,0.19),'2 baut M12'),(v.p(0.04,0.25),'gording CNP 125×50×20×2,0'),(v.p(0.2,0.27),'atap galvalume 0,40'),(v.p(-0.2,0.0),'kuda-kuda WF 250')],
               150,300,200,wrap=16,fs=4.4)
    dtitle(26,64,'D5','DUDUKAN GORDING','1 : 5')
    # D6 ikatan angin + turnbuckle 1:10
    v=V(300,180,100.0)
    member(v,(-0.20,-0.7),(-0.20,0.6),0.25)
    plate(v,(-0.02,0.0),0.22,0.010,ang=35,fc='#bbb')
    with CADL.layer('S-ANGIN'):
        line([v.p(-0.02,0.0),v.p(0.85,0.6)],c=INK,lw=PEN['b'],z=6.6)
        rect(v,0.40,0.56,0.28,0.32,fc='#666',ec=INK,lw=PEN['hh'],z=6.7)
    bolt(v,0.05,0.05,0.016)
    labels_col([(v.p(-0.02,0.0),'plat buhul 8 mm, las 6 ke badan'),(v.p(0.3,0.21),'ikatan angin Ø16 (ulir 2 ujung)'),(v.p(0.48,0.30),'turnbuckle M16 — kencangkan sampai lurus'),(v.p(0.05,0.05),'mur + ring miring')],
               330,300,90,wrap=16,fs=4.4)
    dtitle(228,64,'D6','IKATAN ANGIN & TURNBUCKLE','1 : 10')
    # D7 trekstang
    v=V(500,180,200.0)
    for xx in (-0.30,0.30):
        with CADL.layer('S-GORDING'): poly(v.pts([(xx-0.025,-0.0625),(xx+0.025,-0.0625),(xx+0.025,-0.058),(xx-0.021,-0.058),(xx-0.021,0.058),(xx+0.025,0.058),(xx+0.025,0.0625),(xx-0.025,0.0625)]),fc='#ddd',ec=INK,lw=PEN['s'],z=6.5)
    with CADL.layer('S-TREKSTANG'):
        line([v.p(-0.40,0.0),v.p(0.40,0.0)],c=INK,lw=PEN['b'],z=6.6)
        for xx in (-0.30,0.30):
            for sg in (-1,1): rect(v,xx+sg*0.032-0.006,xx+sg*0.032+0.006,-0.012,0.012,fc='#555',ec=INK,lw=0.2,z=6.7)
    labels_col([(v.p(0.0,0.0),'trekstang Ø12, ulir & mur 2 sisi'),(v.p(0.3,0.06),'gording CNP 125, lubang Ø14 di badan'),(v.p(0.33,-0.012),'mur + ring tiap gording')],
               535,290,230,wrap=16,fs=4.4)
    dtitle(430,64,'D7','TREKSTANG','1 : 5')
    # D8 leger ke kolom
    v=V(720,180,200.0)
    member(v,(0,-0.40),(0,0.40),0.125,layer='S-KOLOM')
    rect(v,0.0625,0.10,-0.05,0.05,fc='#888',ec=INK,lw=PEN['hh'],z=6.5)
    with CADL.layer('S-LEGER'): rect(v,0.10,0.40,-0.0625,0.0625,fc='#ddd',ec=INK,lw=PEN['s'],z=6.4)
    for yy in (-0.025,0.025): bolt(v,0.12,yy,0.012)
    weld(*v.p(0.0625,0.05))
    line([v.p(0.42,-0.40),v.p(0.42,0.40)],lw=PEN['m'],z=6.6)
    labels_col([(v.p(0.08,0.0),'siku L 60×60×6 las ke flens kolom'),(v.p(0.12,0.025),'2 baut M12'),(v.p(0.3,0.06),'leger CNP 125 + isian Ø10'),(v.p(0.42,0.2),'seng 0,35 sekrup roofing')],
               760,300,230,wrap=14,fs=4.4)
    dtitle(632,64,'D8','LEGER / GIRT KE KOLOM','1 : 5')
    # tabel baut & las di D1 panel bawah
    rows=[('Detail','Baut','Plat','Las'),('D1','4 M19 angkur','350×250×16','sudut 6'),('D2','8 M20 A325','end 16, pengaku 10','sudut 8 / tumpul'),('D3','4 M16 A325','end 2×12','sudut 6'),
          ('D4','8 M20 A325','end 14, cap 12','sudut 6'),('D5','2 M12','L 50×50×5','sudut 4'),('D6','1 M16','buhul 8','sudut 6'),('D8','2 M12','L 60×60×6','sudut 4')]
    table(26,312,'TABEL BAUT, PLAT & LAS',rows,[22,48,60,52],fs=4.2,rh=5.4,tfs=5.2) if False else None
    return finish('STR-04')


def ARS05():
    newsheet('ARS-05')
    for (a,b,c,d) in ((22,317,300,582),(300,317,560,582),(560,317,829,582),(22,52,300,317),(300,52,560,317),(560,52,829,317)): panel(a,b,c,d)
    # 1 tampak pintu geser 1:50 (dari dalam/luar)
    v=V(92,372,20.0)
    with CADL.layer('A-DINDING'):
        P=v.pts([(-1.5,0),(0,0),(0,E_BATA),(-1.5,E_BATA)]); D.h_brick(P,h=4,w=8,bg='#eceae4'); poly(P,ec=INK,lw=PEN['s'],z=5)
        P=v.pts([(5,0),(9.0,0),(9.0,E_BATA),(5,E_BATA)]); D.h_brick(P,h=4,w=8,bg='#eceae4'); poly(P,ec=INK,lw=PEN['s'],z=5)
        GD.corrug(v,-1.5,11.5,6.6 if False else E_BATA,7.5,sp=0.25) if False else None
        GD.corrug(v,-1.5,0,E_BATA,7.5,sp=0.25); GD.corrug(v,5,9.0,E_BATA,7.5,sp=0.25); GD.corrug(v,0,5,6.5,7.5,sp=0.25)
    with CADL.layer('A-PINTU'):
        for (p0,p1) in ((0,2.5),(2.5,5.0)):
            P=v.pts([(p0,0.02),(p1,0.02),(p1,6.0),(p0,6.0)]); D.h_solid(P,'#b8bcc4',z=5.6,layer='HATCH-PINTU'); poly(P,ec=INK,lw=PEN['m'],z=5.7)
            for e in (1.0,2.0,3.0,4.0,5.0): line([v.p(p0+0.05,e),v.p(p1-0.05,e)],c='#555',lw=PEN['hh'],z=5.8)
            line([v.p(p0+0.05,0.05),v.p(p1-0.05,5.95)],c='#777',lw=PEN['hh'],ls=(0,(4,2)),z=5.8)
            rect(v,(p0+p1)/2-0.15,(p0+p1)/2+0.15,1.0,1.1,fc=INK,ec=INK,lw=0.2,z=5.9)
        rect(v,-2.7,7.7,6.05,6.25,fc='#666',ec=INK,lw=PEN['s'],z=5.9)
        rect(v,-1.0,6.0,6.3,6.55,fc='#888',ec=INK,lw=PEN['s'],z=5.95)
        line([v.p(-2.7,0.02),v.p(7.7,0.02)],c=INK,lw=PEN['b'],z=6)
    for e,t in ((7.5,'+7,50'),(6.3,'+6,30 kanopi'),(6.0,'+6,00 rel atas'),(E_BATA,'+3,00'),(0,'±0,00')): level(v.p(9.3,e)[0],v.y(e),t,fs=3.8,L=6)
    chain(v,[-2.7,0,2.5,5.0,7.7],-0.8,fs=4.0)
    lead(v.p(1.2,3.5),v.p(-1.0,8.6),'daun plat baja 2 mm + rangka hollow 50×100×2,3',fs=4.4); lead(v.p(6.5,6.15),v.p(7.0,9.0),'rel atas C 100 + roller 4 roda',fs=4.4)
    lead(v.p(2.5,1.05),v.p(6.0,-1.6),'handle + gembok baja',fs=4.4)
    D.ax.text(26,575,'1  TAMPAK PINTU GESER P1 (5,00 × 6,00)  1 : 50',fontsize=5.6,weight='bold',zorder=21)
    # 2 potongan rel atas & bawah 1:5
    v=V(410,480,200.0)
    rect(v,-0.05,0.05,-0.10,0.05,fc='#ccc',ec=INK,lw=PEN['s'],z=6)       # rel atas
    rect(v,-0.10,0.10,0.05,0.06,fc='#888',ec=INK,lw=PEN['hh'],z=6)
    D.ax.add_patch(D.Circle(v.p(0,-0.05),0.025*200,fc='white',ec=INK,lw=PEN['s'],zorder=6.2))
    rect(v,-0.004,0.004,-0.25,-0.06,fc=INK,ec=INK,lw=0.2,z=6.3)
    rect(v,-0.03,0.03,-0.45,-0.25,fc='#b8bcc4',ec=INK,lw=PEN['s'],z=6.1)
    D.ax.text(*v.p(0.20,-0.02),'POT. REL ATAS',fontsize=4.6,weight='bold',zorder=7)
    v2=V(410,370,200.0)
    D.h_concrete(v2.pts([(-0.25,-0.20),(0.25,-0.20),(0.25,0.0),(-0.25,0.0)]),seed=81,sp=3)
    rect(v2,-0.012,0.012,0.0,0.03,fc='#555',ec=INK,lw=PEN['hh'],z=6.2); D.ax.add_patch(D.Circle(v2.p(0,0.04),0.02*200,fc='white',ec=INK,lw=PEN['s'],zorder=6.3))
    rect(v2,-0.03,0.03,0.05,0.25,fc='#b8bcc4',ec=INK,lw=PEN['s'],z=6.1)
    D.ax.text(*v2.p(0.20,0.15),'POT. REL BAWAH',fontsize=4.6,weight='bold',zorder=7)
    labels_col([(v.p(0.05,0.0),'rel C 100×50 galvanis, angkur ke kolom/balok'),(v.p(0.0,-0.05),'roller 4 roda kapasitas 500 kg'),(v.p(0.03,-0.35),'daun pintu plat 2 mm'),
                (v2.p(0.012,0.02),'rel bawah siku/pipa Ø25 tanam'),(v2.p(0.0,0.04),'roda pemandu V-groove'),(v2.p(0.2,-0.1),'balok rel beton K-300')],
               470,565,330,wrap=20,fs=4.4)
    D.ax.text(304,575,'2  DETAIL REL PINTU  1 : 5',fontsize=5.6,weight='bold',zorder=21)
    # 3 denah pintu + kanopi 1:50 & potongan kanopi 1:20
    v=V(600,480,20.0)
    for x0_,x1_ in ((-1.5,0),(5,6.5)): rect(v,x0_,x1_,0,0.12,fc='#999',ec=INK,lw=PEN['s'],z=5)
    rect(v,-2.6,2.5,0.18,0.24,fc='#b8bcc4',ec=INK,lw=PEN['s'],z=5.2); rect(v,2.5,7.6,0.26,0.32,fc='#b8bcc4',ec=INK,lw=PEN['s'],z=5.2)
    rect(v,-1.5,6.5,0.12,1.32,fc='none',ec=INK,lw=PEN['hh'],ls=(0,(4,2)),z=5.1)
    chain(v,[-1.5,0,5,6.5],1.6,fs=4.0); dim(v.p(7.0,0.12),v.p(7.0,1.32),'1,20 kanopi',fs=4.0)
    D.ax.annotate('',xy=v.p(-2.4,0.7),xytext=v.p(1.0,0.7),arrowprops=dict(arrowstyle='->',lw=0.5),zorder=6); D.ax.annotate('',xy=v.p(7.4,0.7),xytext=v.p(4.0,0.7),arrowprops=dict(arrowstyle='->',lw=0.5),zorder=6)
    D.ax.text(566,575,'3  DENAH PINTU & KANOPI  1 : 50',fontsize=5.6,weight='bold',zorder=21)
    v=V(650,360,40.0)
    rect(v,-0.25,-0.13,-1.0,0.6,fc='#eceae4',ec=INK,lw=PEN['s'],z=5)
    with CADL.layer('A-KANOPI'):
        poly(v.pts([(-0.13,0.25),(1.20,0.13),(1.20,0.05),(-0.13,0.15)]),fc='#888',ec=INK,lw=PEN['s'],z=5.5)
        line([v.p(-0.13,0.55),v.p(1.15,0.15)],c=INK,lw=PEN['s'],z=5.5)
        line([v.p(-0.15,0.30),v.p(1.25,0.17)],lw=PEN['m'],z=5.6)
    labels_col([(v.p(0.6,0.20),'galvalume 0,40 di rangka hollow 40×40'),(v.p(0.5,0.38),'penggantung pipa Ø1" ke kolom'),(v.p(-0.19,-0.5),'dinding seng / bata')],
               720,410,330,wrap=18,fs=4.4)
    D.ax.text(566,425,'4  POTONGAN KANOPI  1 : 20',fontsize=5.6,weight='bold',zorder=21)
    # 5 saluran keliling & bak kontrol 1:20
    v=V(120,200,40.0)
    D.h_earth(v.pts([(-1.4,-0.9),(1.6,-0.9),(1.6,-0.05),(-1.4,-0.05)]),sp=1.4)
    D.h_concrete(v.pts([(-0.30,-0.60),(0.30,-0.60),(0.30,-0.05),(0.20,-0.05),(0.20,-0.50),(-0.20,-0.50),(-0.20,-0.05),(-0.30,-0.05)]),seed=91,sp=2)
    rect(v,-0.22,0.22,-0.05,0.0,fc='#555',ec=INK,lw=PEN['hh'],z=6)
    D.h_water(v.pts([(-0.2,-0.5),(0.2,-0.5),(0.2,-0.4),(-0.2,-0.4)]),z=5.6,sp=0.5)
    D.h_concrete(v.pts([(0.60,-0.15),(1.6,-0.15),(1.6,0.0),(0.60,0.0)]),seed=92,sp=2)
    rect(v,0.4,0.52,-0.4,1.2,fc='#eceae4',ec=INK,lw=PEN['s'],z=5.2)
    rect(v,0.1,0.16,-0.05,1.2,fc='white',ec=BLU,lw=PEN['s'],z=5.3)
    dim(v.p(-0.2,-0.7),v.p(0.2,-0.7),'400',fs=4.0); dim(v.p(-0.4,-0.5),v.p(-0.4,-0.05),'450',fs=4.0)
    labels_col([(v.p(0.13,0.8),'RD PVC Ø4" AW'),(v.p(0.0,-0.02),'grating baja 30×5 / tutup beton'),(v.p(0.25,-0.3),'saluran beton K-225 40×45, kemiringan 0,5 %'),(v.p(0.46,0.5),'dinding gudang'),(v.p(1.2,-0.07),'lantai gudang ±0,00')],
               190,300,140,wrap=18,fs=4.4)
    D.ax.text(26,309,'5  SALURAN KELILING & RD  1 : 20',fontsize=5.6,weight='bold',zorder=21)
    # 6 tabel pintu & finishing
    rows=[('Kode','Tipe','Ukuran','Jml','Keterangan'),('P1','pintu geser plat baja 2 daun','5,00 × 6,00','24','1 per unit gudang, sisi jalan akses'),
          ('P2','pintu darurat baja 1 daun','1,00 × 2,20','24','sisi belakang tiap unit (STD keselamatan)'),('V1','jalusi ventilasi galvalume','2,40 × 0,60','8/unit','di seng atas, sisi panjang')]
    y=table(304,309,'JADWAL PINTU & VENTILASI',rows,[18,70,36,18,110],fs=4.4,rh=6.0,tfs=5.6)
    rows=[('Ruang','Lantai','Dinding','Plafon / atap'),('Gudang','beton K-300 floor hardener','bata ringan plester-aci cat + seng','galvalume + insulasi alu-foil (opsi)'),
          ('Kanopi','—','—','galvalume 0,40'),('Saluran','beton K-225','—','grating baja')]
    table(304,y-6,'JADWAL FINISHING',rows,[30,72,90,60],fs=4.4,rh=6.0,tfs=5.6)
    notes(566,309,'CATATAN ARSITEKTUR',['Pintu darurat (P2) & jalusi (V1) adalah tambahan standar keselamatan/ventilasi — mohon konfirmasi pemilik.',
          'Seluruh besi diberi cat dasar zinc chromate + finish; galvalume tidak boleh kontak langsung dengan tembaga/beton basah.',
          'Floor hardener & dilatasi lantai @6,00 sesuai STR-02 det. 7.','Warna fasad sesuai ARS-03.','Ukuran pintu diverifikasi di lapangan sebelum fabrikasi.'],wrap=64,fs=4.6,lh=5.4,tfs=5.6)
    # 6 jalusi V1 tampak 1:20 + potongan 1:5
    v=V(330,150,40.0)
    with CADL.layer('A-JALUSI'):
        rect(v,0,2.4,0,0.6,fc='#eee',ec=INK,lw=PEN['m'],z=5)
        for e in np.arange(0.06,0.6,0.08): line([v.p(0.05,e),v.p(2.35,e)],c='#555',lw=PEN['s'],z=5.2)
    dim(v.p(0,-0.15),v.p(2.4,-0.15),'2.400',fs=4.0); dim(v.p(-0.15,0),v.p(-0.15,0.6),'600',fs=4.0)
    vj=V(470,140,200.0)
    with CADL.layer('A-JALUSI'):
        for k in range(5):
            e=k*0.08; poly(vj.pts([(0,e),(0.05,e+0.03),(0.05,e+0.035),(0,e+0.005)]),fc='#888',ec=INK,lw=PEN['hh'],z=5.5)
        rect(vj,-0.012,0.0,-0.02,0.36,fc='#ddd',ec=INK,lw=PEN['hh'],z=5.4)
    lead(vj.p(0.05,0.17),vj.p(0.15,0.30),'bilah galvalume 0,40 miring 35°',fs=4.2); lead(vj.p(-0.006,0.0),vj.p(0.15,-0.04),'rangka siku 30×30 + kasa nyamuk',fs=4.2)
    D.ax.text(304,200,'6  JALUSI VENTILASI V1 — TAMPAK 1 : 20 & POTONGAN 1 : 5',fontsize=5.6,weight='bold',zorder=21)
    # 7 pintu darurat P2 1:25
    v=V(640,85,40.0)
    with CADL.layer('A-PINTU'):
        P=v.pts([(-0.4,0),(1.4,0),(1.4,2.6),(-0.4,2.6)]); D.h_brick(P,h=4,w=8,bg='#eceae4'); poly(P,ec=INK,lw=PEN['s'],z=5)
        P=v.pts([(0,0),(1.0,0),(1.0,2.2),(0,2.2)]); D.h_solid(P,'#b8bcc4',z=5.6,layer='HATCH-PINTU'); poly(P,ec=INK,lw=PEN['m'],z=5.7)
        line([v.p(0,0),v.p(1.0,1.1),v.p(0,2.2)],c='#555',lw=PEN['hh'],ls=(0,(4,2)),z=5.8)
        rect(v,0.1,0.9,1.0,1.06,fc=INK,ec=INK,lw=0.2,z=5.9)
    dim(v.p(0,-0.2),v.p(1.0,-0.2),'1.000',fs=4.0); dim(v.p(1.6,0),v.p(1.6,2.2),'2.200',fs=4.0)
    lead(v.p(0.5,1.03),v.p(1.9,1.6),'panic bar + door closer',fs=4.2); lead(v.p(0.3,1.8),v.p(1.9,2.4),'pintu baja tahan api 1 daun, buka keluar',fs=4.2)
    D.ax.text(566,200,'7  PINTU DARURAT P2  1 : 25',fontsize=5.6,weight='bold',zorder=21)
    return finish('ARS-05')

if __name__=='__main__':
    want=sys.argv[1:] or list(NAMA)
    F={'ARS-02':ARS02,'ARS-03':ARS03,'ARS-04':ARS04,'ARS-05':ARS05,'STR-01':STR01,'STR-02':STR02,'STR-03':STR03,'STR-04':STR04}
    for w in want:
        if w in F: F[w]()
