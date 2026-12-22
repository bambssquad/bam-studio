"""Set struktur gudang Mojowiryo Rev.1 (A1): python gamtek_str.py [STR-01 STR-02 STR-03 STR-04]. Data: gparams/geom/calc_gudang.json."""
import sys, os, math, json, numpy as np
from strkit import *
import strkit as K
import gparams as GP
from matplotlib.patches import FancyBboxPatch as FBP
from gparams import SPAN,BAY,E_PB,E_FB,E_FT,E_PED,E_LT,E_BATA,E_EAVE,E_RIDGE,OVH,SLOPE,PED,FOOT,STRAUSS,SLOOF,DOOR,PROF,WF,LEGER_E,CJ,AX_LET
ANG=math.atan(SLOPE); CA=math.cos(ANG); SA=math.sin(ANG)
U,O,G=GP.units()
UN=[x for x in U if not x.get('arsir')]
def grup():
    """kelompok fisik (dipisah jeda api) per baris."""
    out=[]
    for b in 'AB':
        g=[]
        for x in sorted([x for x in UN if x['blok']==b],key=lambda x:x['u0']):
            if g and abs(g[-1]['u1']-x['u0'])<0.05: g.append(x)
            else:
                if g: out.append(g)
                g=[x]
        out.append(g)
    return out
GR=grup()
def hitung(g):
    """titik pondasi, sloof, dst. dari geom; as bersama dihitung sekali."""
    lin={}
    for x in g:
        Lx=x['v1']-x['v0']
        for u in (round(x['u0'],2),round(x['u1'],2)): lin[u]=max(lin.get(u,0),Lx)
    nb=lambda Lx:int(round(Lx/BAY))
    pts=[(u,g[0]['v0']+j*BAY) for u,Lx in lin.items() for j in range(nb(Lx)+1)]
    s1m=sum(lin.values())+2*len(g)*SPAN; s2m=sum((nb(x['v1']-x['v0'])-1)*SPAN for x in g)
    s1n=sum(nb(Lx)*(BAY-PED[1]) for Lx in lin.values())+2*len(g)*(SPAN-PED[0]); s2n=sum((nb(x['v1']-x['v0'])-1)*(SPAN-PED[0]) for x in g)
    fw=sum(min(a['v1']-a['v0'],b['v1']-b['v0']) for a,b in zip(g[:-1],g[1:]))
    return dict(nm=f"{g[0]['blok']}{g[0]['no']}–{g[0]['blok']}{g[-1]['no']}",n=len(pts),pts=pts,lin=lin,s1m=s1m,s2m=s2m,s1n=s1n,s2n=s2n,fw=fw,luas=sum(x['luas'] for x in g),g=g,
                nk=sum(nb(x['v1']-x['v0'])+1 for x in g))
HG=[hitung(g) for g in GR]
VP1=FOOT[0]*FOOT[1]*FOOT[2]; VPD=PED[0]*PED[1]*(E_PED-E_FT); VST=2*math.pi*0.15**2*STRAUSS['L']; ASL=SLOOF[0]*SLOOF[1]
def wfplan(v,x,y,s=1.0,fc=INK,z=8,rot=0):
    d,b,t,w=WF['d']*s,WF['bf']*s,WF['tf']*s,WF['tw']*s
    P=[(-d/2,-b/2),(-d/2+t,-b/2),(-d/2+t,-w/2),(d/2-t,-w/2),(d/2-t,-b/2),(d/2,-b/2),(d/2,b/2),(d/2-t,b/2),(d/2-t,w/2),(-d/2+t,w/2),(-d/2+t,b/2),(-d/2,b/2)]
    if rot: P=[(q,p) for p,q in P]
    return P_(v.pts([(x+p,y+q) for p,q in P]),fc=fc,ec=INK,lw=P13,z=z,lay='S-KOLOM')

def keyplan(x0,y0,w,titik=True,hl=('A',(1,2,3,4))):
    """miniatur 24 unit, utara ke atas, barat di kiri; titik P1 sebenarnya."""
    LOC=G.LOC; um=max(c[0] for c in LOC); vm=max(c[1] for c in LOC); ks=w/(um+8); kp=lambda u,v:(x0+w-(u+6)*ks,y0+v*ks)
    with CADL.layer('KEYPLAN'):
        P_([kp(a,b) for a,b in LOC],fc='#f7f7f5',lw=P25,z=4); a,b=G.P['V_R0'],G.P['V_R1']
        fill([kp(0,a),kp(um-8,a),kp(um-8,b),kp(0,b)],'#dcdcdc',z=4.1,lay='KEYPLAN'); fill([kp(-1,-4),kp(-5,-4),kp(-5,vm*0.76+4),kp(-1,vm*0.76+4)],'#cfe2f5',z=4.1,lay='KEYPLAN')
        for x in UN:
            on=hl and x['blok']==hl[0] and x['no'] in hl[1]
            P_([kp(x['u0'],x['v0']),kp(x['u1'],x['v0']),kp(x['u1'],x['v1']),kp(x['u0'],x['v1'])],fc='#f0b9a8' if on else '#ececec',ec='#666',lw=P13,z=4.3)
            q=kp((x['u0']+x['u1'])/2,(x['v0']+x['v1'])/2); T(q[0],q[1],f"{x['blok']}{x['no']}",f=F22,ha='center',bold=on,z=6,rot=0)
        for h in HG:
            for f_ in [a['u1'] for a in h['g'][:-1]]: L([kp(f_,h['g'][0]['v0']),kp(f_,h['g'][0]['v0']+min(h['lin'][round(f_,2)],1e9))],c='#9a5b1e',lw=P5,z=5)
            if titik:
                for u,v in h['pts']: q=kp(u,v); fill([(q[0]-.32,q[1]-.32),(q[0]+.32,q[1]-.32),(q[0]+.32,q[1]+.32),(q[0]-.32,q[1]+.32)],INK,z=5.2,lay='KEYPLAN')
            uc=(h['g'][0]['u0']+h['g'][-1]['u1'])/2
            if h['nm'][0]=='A': q=kp(uc,0); T(q[0],q[1]-3.2,f"{h['nm']}: {h['n']}",f=F25,ha='center',bold=True,z=6)
            else: q=kp(uc,max(x['v1'] for x in h['g'])); T(q[0],q[1]+(3.4 if h['nm']!='B1–B4' else 9.5),f"{h['nm']}: {h['n']}",f=F25,ha='center',bold=True,z=6)
        q=kp(um/2,(a+b)/2); T(q[0],q[1],'JALAN AKSES PABRIK',f=F22,ha='center',z=6)
        k_=O['kantor']; P_([kp(k_[0],k_[2]),kp(k_[1],k_[2]),kp(k_[1],k_[3]),kp(k_[0],k_[3])],fc='#d5d5d5',ec='#666',lw=P13,z=4.3)
    return ks,kp

# =====================================================================  STR-01
def STR01():
    sheet('RENCANA PONDASI & SLOOF\nBLOK A1–A4 + REKAP 24 UNIT','STR-01','09'); ns=4; Lb=66.0; W=ns*SPAN; nb=11
    XR=694; panel(22,52,XR,582); panel(XR,52,829,582)
    v=V(49,98,1000/150); xs=[i*SPAN for i in range(ns+1)]; ys=[j*BAY for j in range(nb+1)]
    # tanah di luar + lantai
    fill(v.pts([(-1.6,-1.6),(W+1.6,-1.6),(W+1.6,Lb+1.6),(-1.6,Lb+1.6)]),'#f4eee2',z=1,lay='HATCH-TANAH-ISIAN')
    for i in range(ns):
        for j in range(nb): fill(v.pts([(i*SPAN,ys[j]),((i+1)*SPAN,ys[j]),((i+1)*SPAN,ys[j+1]),(i*SPAN,ys[j+1])]),'#fbfbf9' if (i+j)%2 else '#f3f4f3',z=1.5,lay='HATCH-LANTAI')
        for k in (1,2,3): L([v.p(i*SPAN+k*SPAN/4,0),v.p(i*SPAN+k*SPAN/4,Lb)],c='#8e98a4',lw=P13,ls=(0,(6,3)),z=2,lay='A-DILATASI')
    # as
    with CADL.layer('A-GRID'):
        for i,x in enumerate(xs):
            a,b=v.p(x,0),v.p(x,Lb); L([(a[0],a[1]-17),(b[0],b[1]+8)],c='#777',lw=P13,ls=DOT,z=3); bubble(a[0],a[1]-22,str(i+1))
        for j,y in enumerate(ys):
            a,b=v.p(0,y),v.p(W,y); L([(a[0]-9,a[1]),(b[0]+7,b[1])],c='#777',lw=P13,ls=DOT,z=3); bubble(a[0]-14.5,a[1],AX_LET[j],r=4.6)
    # sloof
    for i in range(ns):
        for y in ys[1:-1]: R_(v,i*SPAN+0.3,(i+1)*SPAN-0.3,y-0.1,y+0.1,fc='#ffffff',lw=P18,ls=DASH,z=4,lay='S-SLOOF-S2')
        for y in (0,Lb): R_(v,i*SPAN+0.3,(i+1)*SPAN-0.3,y-0.1,y+0.1,fc='#c9cac6',lw=P35,z=4.2,lay='S-SLOOF-S1')
    for i,x in enumerate(xs):
        fw=0<i<ns
        for y in ys[:-1]:
            R_(v,x-0.1,x+0.1,y+0.2,y+BAY-0.2,fc='#c9cac6',lw=P35,z=4.2,lay='S-SLOOF-S1')
            if fw:
                q=v.pts([(x-0.17,y+0.2),(x+0.17,y+0.2),(x+0.17,y+BAY-0.2),(x-0.17,y+BAY-0.2)]); fill(q,'#e9b77e',z=4.3,lay='HATCH-BATA-ISIAN'); arsir(q,45,1.3,c='#8a5a1e',lw=P13,z=4.35,layer='HATCH-BATA'); P_(q,lw=P25,ec='#6b4312',z=4.4,lay='A-FIREWALL')
    # pondasi P1 (bayangan tipis + plat + strauss + pedestal + kolom)
    for i,x in enumerate(xs):
        for j,y in enumerate(ys):
            fill(v.pts([(x-0.75+0.13,y-0.75-0.13),(x+0.75+0.13,y-0.75-0.13),(x+0.75+0.13,y+0.75-0.13),(x-0.75+0.13,y+0.75-0.13)]),'#c8c1b2',z=4.45,lay='HATCH-BAYANGAN')
            R_(v,x-0.75,x+0.75,y-0.75,y+0.75,fc='#e2e3df',lw=P35,z=4.5,lay='S-PONDASI-P1')
            if 0<i<ns:                                     # sloof & firewall lewat di atas plat (garis tampak)
                for s in (-1,1):
                    q=v.pts([(x-0.17,y+s*0.2),(x+0.17,y+s*0.2),(x+0.17,y+s*0.75),(x-0.17,y+s*0.75)]); fill(q,'#e9b77e',z=4.6,lay='HATCH-BATA-ISIAN'); P_(q,lw=P18,ec='#6b4312',z=4.65,lay='A-FIREWALL') if 0<=y+s*0.4<=Lb else None
                    if not 0<=y+s*0.4<=Lb: fill(q,'#e2e3df',z=4.7,lay='HATCH-LANTAI')
            for s in (-1,1): c=v.p(x+s*0.45,y); C_(c[0],c[1],1.0,lw=P18,ls=(0,(3,1.4)),z=5,lay='S-STRAUSS')
            R_(v,x-0.3,x+0.3,y-0.2,y+0.2,fc='#8f918d',lw=P35,z=5.2,lay='S-PEDESTAL'); wfplan(v,x,y,s=1.25,fc=INK,z=5.4)
            q=v.p(x,y); right=i<ns; T(q[0]+(6.2 if right else -6.2),q[1]+3.6,'P1',f=F25,bold=True,ha='left' if right else 'right',z=9,lay='TEKS-TAG')
    # nama unit & keterangan lantai
    for i in range(ns):
        nm=f'A{4-i}'; q=v.p(i*SPAN+SPAN/2,BAY*5.5)
        T(q[0],q[1]+7.0,f'GUDANG {nm}',f=F5,ha='center',bold=True,bg='#f8f8f7'); T(q[0],q[1]-0.8,'23,00 × 66,00 m',f=F3,ha='center',bg='#f8f8f7'); T(q[0],q[1]-7.4,'lantai beton t 15 cm  ±0,00',f=F25,ha='center',c='#444',bg='#f8f8f7')
        for j in (1,3,5,7,9): T(*v.p(i*SPAN+SPAN*0.375,ys[j]+0.55),'S2  20/40',f=F25,ha='center',c='#333',lay='TEKS-TAG')
        for j in (2,4,6,8,10): T(*v.p(i*SPAN+SPAN*0.625,ys[j]+0.55),'S2  20/40',f=F25,ha='center',c='#333',lay='TEKS-TAG')
        T(*v.p(i*SPAN+SPAN*0.5,0.55),'S1  20/40',f=F25,ha='center',bold=True,lay='TEKS-TAG'); T(*v.p(i*SPAN+SPAN*0.17,Lb-0.7),'S1  20/40',f=F25,ha='center',bold=True,lay='TEKS-TAG')
        a,b=i*SPAN+SPAN/2-DOOR['w']/2,i*SPAN+SPAN/2+DOOR['w']/2                       # bukaan pintu
        for x in (a,b): L([v.p(x,Lb-0.35),v.p(x,Lb+0.55)],lw=P35,z=6,lay='A-PINTU')
        L([v.p(a,Lb+0.33),v.p(b,Lb+0.33)],lw=P25,ls=(0,(4,2)),z=6,lay='A-PINTU'); T(*v.p((a+b)/2,Lb-0.85),'pintu 5,00',f=F25,ha='center',c='#444',bg='#f8f8f7')
    for i in range(1,ns):
        x=xs[i]
        for j0 in (2.5,8.5): T(v.p(x,0)[0]-3.6,v.p(0,BAY*j0)[1],'FIREWALL',f=F25,ha='center',rot=90,bold=True,c='#7a430c',bg='#fbfbf9')
        T(v.p(x,0)[0]-3.6,v.p(0,BAY*0.5)[1]+3,'S1  20/40',f=F25,ha='center',rot=90,bold=True)
    T(v.p(0,0)[0]+4.0,v.p(0,BAY*2.5)[1],'S1  20/40',f=F25,ha='center',rot=90,bold=True); T(v.p(W,0)[0]-3.8,v.p(0,BAY*2.5)[1],'S1  20/40',f=F25,ha='center',rot=90,bold=True)
    # keterangan besar (leader pendek di petak kosong)
    lead(v.p(xs[2]+0.10,BAY*8.72),v.p(xs[2]+2.2,BAY*8.72),'firewall sesuai ARS-01, bata penuh + parapet 1,00 m;\nduduk di S1 as kolom: (asumsi) sloof 20/40 menerus',c='#7a430c',bold=True)
    lead(v.p(xs[1]+0.72,BAY*3-0.55),v.p(xs[1]+3.0,BAY*3-2.2),'P1  1,50 × 1,50 × 0,40  (-1,50 / -1,90)\n+ 2 strauss Ø30, L 4,00 m  (ujung -5,90)')
    lead(v.p(xs[3]+0.28,BAY*3-0.12),v.p(xs[3]+3.0,BAY*3-2.2),'pedestal 40/60 s/d +1,50\nkolom WF 250×125×6×9')
    lead(v.p(xs[3]+SPAN*0.25,BAY*8.6),v.p(xs[3]+SPAN*0.25+2.2,BAY*8.6),'dilatasi lantai ≤ 6,00 [STD]\ncor lajur selang-seling (petak kelabu)')
    # rujukan detail
    for (x,y,n) in ((xs[1],ys[7],'1'),(xs[3],ys[7],'1')):
        q=v.p(x,y); C_(q[0],q[1],8.6,ec=RED,lw=P35,ls=(0,(5,2.5)),z=12,lay='SIMBOL-DETAIL'); L([(q[0]+6.1,q[1]-6.1),(q[0]+10.4,q[1]-10.4)],c=RED,lw=P25,z=12,lay='SIMBOL-DETAIL'); callout(q[0]+15.2,q[1]-15.0,n,'STR-02')
    q=v.p(xs[0]+SPAN*0.30,ys[4]); L([(q[0],q[1]-1),(q[0],q[1]-8)],c=RED,lw=P25,z=12,lay='SIMBOL-DETAIL'); callout(q[0],q[1]-14.4,'6','STR-02')
    q=v.p(xs[2],ys[4]+3.0); L([(q[0]+1.4,q[1]),(q[0]+9,q[1])],c=RED,lw=P25,z=12,lay='SIMBOL-DETAIL'); callout(q[0]+14.6,q[1],'6','STR-02')
    # dimensi
    a=v.p(W,0)[0]; rantai(v,ys,W,off=-11.5,vert=True); dim(v.p(W,0),v.p(W,Lb),'66,00',off=-19.5,f=F3)
    b=v.p(0,Lb)[1]; rantai(v,xs,Lb,off=11.5,f=F3); dim(v.p(0,Lb),v.p(W,Lb),'92,00',off=20.5,f=F3)
    T(*v.p(W/2,Lb+5.35),'UTARA — sisi jalan akses pabrik',f=F3,ha='center',c='#444')
    utara(673,565,r=7)
    judul(26,61.5,'1','RENCANA PONDASI & SLOOF BLOK A1–A4 (TIPIKAL)','1 : 150',1000/150,(20,5))
    # titik ikat
    for nm,x,y,dx,dy in (('T1',0,Lb,0,0),('T2',W,Lb,0,0),('T3',0,0,0,0),('T4',W,0,0,0)):
        q=v.p(x,y); s=-1 if x==0 else 1; k=1 if y>0 else -1
        C_(q[0],q[1],1.6,fc='white',ec=BLU,lw=P35,z=9.5,lay='A-TITIK-IKAT'); L([(q[0]-2.6,q[1]),(q[0]+2.6,q[1])],c=BLU,lw=P18,z=9.6,lay='A-TITIK-IKAT'); L([(q[0],q[1]-2.6),(q[0],q[1]+2.6)],c=BLU,lw=P18,z=9.6,lay='A-TITIK-IKAT')
        T(q[0]-s*8.4,q[1]-k*8.0 if y>0 else q[1]+8.6,nm,f=F3,bold=True,c=BLU,ha='center',bg=True)
    # ---------------- kolom kanan
    X=XR+4; WX=127; tot=lambda k:sum(h[k] for h in HG); n=tot('n')
    ks,_=keyplan(X-1,509,WX+2)
    judul(X,496,'2','KEY PLAN — TITIK P1 PER BLOK','± 1 : '+num(round(1000/ks,-1)),f=F4)
    rows=[('Blok','P1\n(titik)','Strauss\n(bh)','Strauss\n(m\')','S1\n(m\')','S2\n(m\')','Beton\n(m³)')]
    vb=lambda h:h['n']*(VP1+VPD+VST)+(h['s1n']+h['s2n'])*ASL
    for h in HG: rows.append((h['nm'],h['n'],2*h['n'],num(2*h['n']*4.0),num(h['s1m']),num(h['s2m']),num(vb(h),1)))
    rows.append(('TOTAL',n,2*n,num(8*n),num(tot('s1m')),num(tot('s2m')),num(sum(vb(h) for h in HG),1)))
    y=tabel(X,486.5,'REKAP PONDASI 24 UNIT',rows,[20,13,17,18,17,18,24],al='lrrrrrr',foot=True)
    s1,s2=tot('s1n'),tot('s2n'); A_=sum(x['luas'] for x in UN)
    rows=[('Beton','Rumus (m)','m³'),('P1',f'{n} × 1,50 × 1,50 × 0,40',num(n*VP1,1)),('Pedestal',f'{n} × 0,40 × 0,60 × 3,00',num(n*VPD,1)),('Strauss',f'{2*n} × ¼π × 0,30² × 4,00',num(n*VST,1)),
          ('Sloof S1',f'{num(s1,1)} × 0,20 × 0,40',num(s1*ASL,1)),('Sloof S2',f'{num(s2,1)} × 0,20 × 0,40',num(s2*ASL,1)),('Jumlah struktur','',num(n*(VP1+VPD+VST)+(s1+s2)*ASL,1)),
          ('Lantai kerja',f'{n} × 1,60 × 1,60 × 0,05',num(n*1.6*1.6*0.05,1)),('Lantai t 15',f'{num(A_)} × 0,15',num(A_*0.15,1))]
    y=tabel(X,y-5,'VOLUME BETON (hitungan kode dari geom)',rows,[36,65,26],al='llr',colr={(6,0):INK,(6,2):INK})
    T(X,y-3.0,'S1, S2 pada rumus = panjang bersih di antara pedestal.',f=F22,c='#444')
    rows=[('Titik','As','E (UTM 49S)','N')]
    uw,ue=134.24,42.24
    for nm,as_,u,v_ in (('T1','1 / L',uw,68.5),('T2','5 / L',ue,68.5),('T3','1 / A',uw,2.5),('T4','5 / A',ue,2.5)):
        e,n_=G.l2u(u,v_); rows.append((nm,as_,num(e,3),num(n_,3)))
    y=tabel(X,y-9,'TITIK IKAT PENGUKURAN',rows,[17,24,40,46],al='ccrr')
    # legenda
    y-=5; T(X,y-2,'LEGENDA',f=F35,bold=True); y-=6
    def ikon(k,x,y):
        q=[(x,y-2.4),(x+13,y-2.4),(x+13,y+2.4),(x,y+2.4)]
        if k=='p1': P_([(x+3.5,y-3),(x+9.5,y-3),(x+9.5,y+3),(x+3.5,y+3)],fc='#e2e3df',lw=P35); fill([(x+5.3,y-0.8),(x+7.7,y-0.8),(x+7.7,y+0.8),(x+5.3,y+0.8)],'#8f918d',z=6)
        if k=='st': C_(x+6.5,y,2.2,lw=P18,ls=(0,(3,1.4)))
        if k=='s1': P_([(x,y-0.8),(x+13,y-0.8),(x+13,y+0.8),(x,y+0.8)],fc='#c9cac6',lw=P35)
        if k=='s2': P_([(x,y-0.8),(x+13,y-0.8),(x+13,y+0.8),(x,y+0.8)],fc='white',lw=P18,ls=DASH)
        if k=='fw': q=[(x,y-1.2),(x+13,y-1.2),(x+13,y+1.2),(x,y+1.2)]; fill(q,'#e9b77e',z=5); arsir(q,45,1.3,c='#8a5a1e',z=5.1); P_(q,lw=P25,ec='#6b4312',z=5.2)
        if k=='dl': L([(x,y),(x+13,y)],c='#9aa3ad',lw=P13,ls=(0,(6,3)))
        if k=='ti': C_(x+6.5,y,1.6,ec=BLU,lw=P35); L([(x+3.6,y),(x+9.4,y)],c=BLU,lw=P18); L([(x+6.5,y-2.9),(x+6.5,y+2.9)],c=BLU,lw=P18)
        if k=='dt': C_(x+6.5,y,2.6,ec=RED,lw=P35,ls=(0,(5,2.5)))
    it=[('p1','P1 plat + pedestal'),('st','strauss Ø30'),('s1','S1 sloof as & tepi'),('s2','S2 sloof pengikat'),('fw','firewall di atas S1'),('dl','dilatasi lantai'),('ti','titik ikat ukur'),('dt','rujukan detail')]
    with CADL.layer('LEGENDA'):
        for i,(k,t) in enumerate(it): xx=X+(i%2)*63; yy=y-3.4-(i//2)*7.4; ikon(k,xx,yy); T(xx+15.5,yy,t)
    y-=4*7.4+3
    catatan(X,y,'CATATAN',['Beton K-300 (fc\' 25) untuk P1, pedestal, sloof, lantai; strauss K-250 (fc\' 20); lantai kerja K-100 t 5 cm. Penulangan lihat STR-02 [STD].',
        f"As bersama B6|B7 dan B9|B10 dihitung satu kali; jumlah titik nyata = {n}.",
        '!Beban firewall di atas S1 belum masuk cek struktur; ukuran dan tulangan S1 di bawah firewall wajib dihitung ahli struktur (SKK).',
        '!Daya dukung dan panjang strauss wajib dibuktikan sondir, min. 2 titik per blok, sebelum pelaksanaan.'],WX)
    # potongan memanjang as kolom (firewall di atas S1)
    w=V(XR+67.5,176,20.0,brk=(-2.55,-5.25)); a1=3.18; xk=2.35; r_=0.20
    tanah(w.pts([(-a1,-2.4),(a1,-2.4),(a1,0),(-a1,0)]),n=14)
    for x in (-xk,xk):
        for e0,e1 in ((E_FB,w.brk[0]),(w.brk[1],E_PB)): R_(w,x-0.15,x+0.15,e1,e0,fc=C_BTN,lw=P25,z=4.5,lay='S-STRAUSS')
        for e in w.brk: putus(w.p(x-0.4,0)[0],w.p(x+0.4,0)[0],w.y(e),amp=1.5)
        R_(w,x-0.75,x+0.75,E_FB,E_FT,fc=C_BTN,lw=P35,z=5,lay='S-PONDASI'); R_(w,x-r_,x+r_,E_FT,E_PED,fc=C_BTN,lw=P35,z=5.6,lay='S-PEDESTAL')
        R_(w,x-0.0625,x+0.0625,E_PED,2.25,fc=C_BJ,ec=C_BJE,lw=P25,z=5.7,lay='S-KOLOM'); putus(w.p(x-0.3,0)[0],w.p(x+0.3,0)[0],w.y(2.25),amp=1.5)
    for x0,x1 in ((-a1,-xk-r_),(-xk+r_,xk-r_),(xk+r_,a1)):
        bata(w.pts([(x0,0),(x1,0),(x1,1.95),(x0,1.95)]),h=4,w=12,z=4.8,lw=P35); beton(w.pts([(x0,-0.4),(x1,-0.4),(x1,0),(x0,0)]),seed=int(20+x0),sp=1.9,lw=P5,z=5.2)
        for e in (-0.06,-0.34): L([w.p(x0,e),w.p(x1,e)],c=C_RB,lw=P35,z=5.9,lay='S-TULANGAN')
    fill(w.pts([(-0.13,-0.55),(0.13,-0.55),(0.13,2.1),(-0.13,2.1)]),'white',z=6.2,lay='PANEL')
    for s in (-1,1): putusv(w.p(s*0.13,0)[0],w.y(-0.6),w.y(2.15),z=9,amp=1.6)
    T(*w.p(-1.13,1.15),'firewall\nbata penuh',f=F25,ha='center',bg=C_BATA,c='#6b3a08',bold=True); T(*w.p(1.13,1.15),'(asumsi)\nsloof 20/40\nmenerus',f=F25,ha='center',bg=C_BATA,c='#6b3a08',bold=True)
    T(*w.p(0,-0.80),'S1 20/40, atas ±0,00',f=F25,ha='center'); T(*w.p(0,-1.70),'P1  -1,50 / -1,90',f=F25,ha='center')
    dim(w.p(-xk,E_PB),w.p(xk,E_PB),'6,00 (as kolom)',off=-5.5,side=1); T(*w.p(0,-5.55),'2 strauss Ø30, ujung -5,90',f=F25,ha='center')
    judul(X,62,'3','POTONGAN AS FIREWALL','1 : 50',20,(1,0.25),f=F4,xb=X+92)
    return save('STR-01','Rencana Pondasi & Sloof')
# =====================================================================  STR-02
KB,KT,KS,KD=1.042,0.617,1.578,0.888        # kg/m D13, D10, D16, D12
BTN='#e6e6e1'; RB_='#c23b22'; RBO='#5e160c'
ANGK=(0.12,0.085)                          # angkur 240 x 170 c/c
def bar(P,w=0.6,c=C_RB,z=7): L(P,c=c,lw=w*MM,z=z,lay='S-TULANGAN',cap='round')
def dot(x,y,r,z=7.2): C_(x,y,r,fc=C_RB,ec='#5e160c',lw=P09,z=z,lay='S-TULANGAN')
def ax_pondasi(cx,cy,sc):
    """aksonometri pondasi terpotong: kuadran x>0,y<0 dibuka, tulangan utuh."""
    import iso3d
    S=iso3d.Scene(az=-52,el=27); B=1.25; ZS=-2.70; SH=0.95     # SH: pemendekan strauss (garis putus)
    Lp=lambda b,q=0.0:[(-b,-b),(q,-b),(q,q),(b,q),(b,b),(-b,b)]
    fr=lambda z:((0,0,z),(1,0,0),(0,1,0)); bt=('beton',2.0)
    # tanah berlapis
    tn=['#cdb387','#d6bf96','#dfcba6','#e7d7b8','#efe3cb']; zz=np.linspace(-0.25,ZS,6)
    EX=0.92
    Ls=[(-B,-B),(-EX,-B),(-EX,EX),(B,EX),(B,B),(-B,B)]
    for k in range(5): S.prism(Ls,fr(zz[k+1]),zz[k]-zz[k+1],tn[k],tex=('tanah',3.2),ec='#9c855a',lw=0.09,hvy=0.18,lay='S-TANAH')
    S.prism(Ls,fr(-0.25),0.10,'#f1e2b4',ec='#9c855a',lw=0.09,hvy=0.18,lay='S-PASIR')
    # lantai: utuh di kiri, dikupas di kanan belakang -> wiremesh
    S.prism([(-B,-B),(-0.11,-B),(-0.11,-0.2),(-0.31,-0.2),(-0.31,0.2),(-0.11,0.2),(-0.11,B),(-B,B)],fr(-0.15),0.15,BTN,tex=bt,lay='S-LANTAI')
    S.prism([(0.11,0.21),(0.31,0.21),(0.31,0.11),(0.72,0.11),(0.72,B),(0.11,B)],fr(-0.15),0.15,BTN,tex=bt,lay='S-LANTAI')
    for q in np.arange(0.15,B,0.15):
        if q>0.10: S.seg((0.72,q,-0.09),(B-0.02,q,-0.09),RB_,0.35,ol=RBO)
        if q>0.72: S.seg((q,0.12,-0.082),(q,B-0.02,-0.082),RB_,0.35,ol=RBO)
    # lantai kerja, P1, pedestal
    S.prism(Lp(0.80),fr(E_FB-0.05),0.05,'#cfcfc8',lay='S-LKERJA')
    S.prism(Lp(0.75),fr(E_FB),0.40,BTN,tex=bt,lay='S-PONDASI',hvy=0.5)
    pd=[(-0.3,-0.2),(0,-0.2),(0,0),(0.3,0),(0.3,0.2),(-0.3,0.2)]
    S.prism(pd,fr(E_FT),E_PED-E_FT,BTN,tex=bt,lay='S-PEDESTAL',hvy=0.5)
    # tulangan P1
    for k in range(10):
        q=-0.675+0.15*k
        S.path([(-0.675,q,-1.68),(-0.675,q,-1.82),(0.675,q,-1.82),(0.675,q,-1.68)],RB_,0.62,ol=RBO); S.path([(q,-0.675,-1.665),(q,-0.675,-1.805),(q,0.675,-1.805),(q,0.675,-1.665)],RB_,0.62,ol=RBO)
    for k in range(8):
        q=-0.675+1.35/7*k; S.seg((-0.675,q,-1.560),(0.675,q,-1.560),RB_,0.48,ol=RBO); S.seg((q,-0.675,-1.548),(q,0.675,-1.548),RB_,0.48,ol=RBO)
    # tulangan pedestal
    for x in (-0.25,-0.083,0.083,0.25):
        for y in (-0.15,0.15): S.path([(x+(0.2 if x>0 else -0.2),y,-1.79),(x,y,-1.79),(x,y,E_PED-0.04)],RB_,0.8,ol=RBO)
    zs=[-1.45+0.1*k for k in range(6)]+[-0.80+0.15*k for k in range(13)]+[1.08+0.1*k for k in range(4)]
    for z in zs: S.path([(-0.258,-0.158,z),(0.258,-0.158,z),(0.258,0.158,z),(-0.258,0.158,z),(-0.258,-0.158,z)],RB_,0.42,ol=RBO)
    # sloof S1 (sejajar y) & S2 (sejajar x)
    S.box(-0.1,0.1,0.2,B,-0.4,0,BTN,tex=bt,lay='S-SLOOF'); S.box(-0.1,0,-B,-0.2,-0.4,0,BTN,tex=bt,lay='S-SLOOF')
    S.box(0.3,B,0,0.1,-0.4,0,BTN,tex=bt,lay='S-SLOOF'); S.box(-B,-0.3,-0.1,0.1,-0.4,-0.151,BTN,tex=bt,lay='S-SLOOF')
    for z,w in ((-0.05,0.62),(-0.35,0.62),(-0.20,0.48)):
        S.seg((0.055,-B-0.10,z),(0.055,0.1,z),RB_,w,ol=RBO); S.seg((-0.055,-B-0.10,z),(-0.055,-B,z),RB_,w,ol=RBO)
        S.seg((-0.1,-0.055,z),(B+0.10,-0.055,z),RB_,w,ol=RBO); S.seg((B,0.055,z),(B+0.10,0.055,z),RB_,w,ol=RBO)
    for q in np.arange(0.28,B-0.02,0.15):
        S.path([(-0.062,-q,-0.042),(0.062,-q,-0.042),(0.062,-q,-0.358),(-0.062,-q,-0.358)],RB_,0.40,ol=RBO)
        S.path([(q+0.08,0.062,-0.042),(q+0.08,-0.062,-0.042),(q+0.08,-0.062,-0.358),(q+0.08,0.062,-0.358)],RB_,0.40,ol=RBO)
    # firewall bertangga di atas S1 (y>0)
    h=0.10; n=10
    for k in range(n):
        y1=B-0.0-max(0,k-2)*0.115; S.box(-0.075,0.075,0.2,y1,k*h,(k+1)*h,'#efd9ae',lw=0.13,ec='#8a6a35',hvy=0.25,lay='A-FIREWALL')
        for y in np.arange(0.2+(0.1 if k%2 else 0.2),y1-0.02,0.2):
            S.seg((0.0752,y,k*h),(0.0752,y,(k+1)*h),'#8a6a35',0.13,lay='A-FIREWALL')
    # strauss
    def cage(x,z0,z1,off=0):
        for k in range(6): a=math.radians(60*k+15); S.seg((x+0.093*math.cos(a),0.093*math.sin(a),z0+off),(x+0.093*math.cos(a),0.093*math.sin(a),z1+off),RB_,0.55,ol=RBO)
    def spiral(x,z0,z1,p,off=0):
        m=int(abs(z1-z0)/p*16); S.path([(x+0.1*math.cos(2*math.pi*i/16),0.1*math.sin(2*math.pi*i/16),z0+(z1-z0)*i/m+off) for i in range(m+1)],RB_,0.38,ol=RBO)
    for x in (-0.45,0.45):
        cage(x,-1.95,-1.55)
        if x>0:
            S.cyl((x,0,-2.35),(0,0,1),0.15,0.40,BTN,a0=0,a1=180,tex=bt,n=14,lay='S-STRAUSS')
            cage(x,-3.45,-1.95); spiral(x,-1.97,-2.95,0.075); spiral(x,-2.95,-3.5,0.15)
            S.cyl((x,0,-3.95),(0,0,1),0.15,0.55,BTN,tex=bt,lay='S-STRAUSS')
        else: S.cyl((x,0,-3.95),(0,0,1),0.15,2.0,BTN,tex=bt,lay='S-STRAUSS')
        S.cyl((x,0,-5.9+SH),(0,0,1),0.15,0.80,BTN,tex=bt,lay='S-STRAUSS')
    # grout, pelat, angkur, kolom
    S.prism([(-0.2,-0.14),(0,-0.14),(0,0),(0.2,0),(0.2,0.14),(-0.2,0.14)],fr(E_PED),0.03,'#a8a8a2',lay='S-GROUT'); zp=E_PED+0.03
    S.box(-0.175,0.175,-0.125,0.125,zp,zp+0.016,'#aab4c2',lay='S-PLAT')
    S.wf((0,0,zp+0.016),(0,0,2.16),(1,0,0),0.25,0.125,0.006,0.009,'#f0b5a5',lay='S-KOLOM')
    for x in (-ANGK[0],ANGK[0]):
        for y in (-ANGK[1],ANGK[1]):
            S.bolt((x,y,zp+0.016),(0,0,1),0.019,L=0.0); S.bolt((x,y,zp+0.016+0.0157),(0,0,1),0.019,L=0.03,wash=False)
            S.path([(x,y,zp),(x,y,zp-0.46),(x+(0.08 if x>0 else -0.08),y,zp-0.46)],'#3c4654',0.95,lay='S-ANGKUR')
    S.draw(cx,cy,sc); M=S.M
    for x in (-0.45,0.45):                                       # tanda putus strauss
        for z in (-3.95,-5.1+SH): a,b=M((x-0.0,0,z)),0; putus(a[0]-11,a[0]+11,a[1]-(1.5 if z>-4 else -1.0),z=12)
    return M
def STR02():
    sheet('DETAIL PONDASI & BETON\nPENULANGAN + AKSONOMETRI','STR-02','10')
    XA,XB=262,560; Y3=184; YC1,YC2=300,164
    panel(22,52,XA,582); panel(XA,Y3,XB,582); panel(XA,52,XB,Y3); panel(XB,YC1,829,582); panel(XB,YC2,829,YC1); panel(XB,52,829,YC2)
    c40=0.04
    # ------------------------------------------------ 1 potongan
    v=V(118,464,50.0,brk=(-3.05,-5.10)); b=1.30
    tanah(v.pts([(-b,-2.45),(b,-2.45),(b,-0.40),(-b,-0.40)]),n=16); L([v.p(-b,-2.45),v.p(b,-2.45)],lw=P09,c='#b9a57e',ls=DASH,z=3.4)
    R_(v,-0.80,0.80,E_FB-0.05,E_FB,fc='#c9c9c2',lw=P25,z=4.8,lay='S-LKERJA')
    for s in (-1,1):
        xp=s*0.45
        for e0,e1 in ((E_FB-0.05,v.brk[0]),(v.brk[1],E_PB)):
            beton(v.pts([(xp-0.15,e1),(xp+0.15,e1),(xp+0.15,e0),(xp-0.15,e0)]),seed=40+s,sp=2.0,lw=P5,z=5,edge=False)
            for x in (xp-0.15,xp+0.15): L([v.p(x,e0),v.p(x,e1)],lw=P5,z=5.5,lay='S-STRAUSS')
            for dx in (-0.093,0.0,0.093): bar([v.p(xp+dx,e0+(0.40 if e0>-3 else 0)),v.p(xp+dx,e1+(0.06 if e1<-5 else 0))],0.6)
            sp_=0.075 if e0>-3 else 0.15; es=np.arange(e0,e1,-0.075) if e0>-3 else np.arange(e0-0.03,e1,-0.15)
            for k,e in enumerate(es):
                if e0>-3 and e<-2.95 and k%2: continue
                bar([v.p(xp-0.10,e),v.p(xp+0.10,max(e-sp_*0.5,e1))],0.35)
        y0,y1=v.y(v.brk[0]),v.y(v.brk[1]); putus(v.p(xp-0.30,0)[0],v.p(xp+0.30,0)[0],y0); putus(v.p(xp-0.30,0)[0],v.p(xp+0.30,0)[0],y1)
        P_([v.p(xp-0.15,E_PB),v.p(xp,E_PB-0.16),v.p(xp+0.15,E_PB)],fc=C_BTN,lw=P5,z=5.2,lay='S-STRAUSS',)
    beton(v.pts([(-0.75,E_FB),(0.75,E_FB),(0.75,E_FT),(0.30,E_FT),(0.30,-0.40),(b,-0.40),(b,0),(0.30,0),(0.30,E_PED),(-0.30,E_PED),(-0.30,0),(-b,0),(-b,-0.40),(-0.30,-0.40),(-0.30,E_FT),(-0.75,E_FT)]),seed=21,sp=2.1)
    fill([v.p(b,-0.42),(v.p(b,0)[0]+1.0,v.y(-0.42)),(v.p(b,0)[0]+1.0,v.y(0.02)),v.p(b,0.02)],'white',z=5.9,lay='PANEL')
    for s in (-1,1): putusv(v.p(s*b,0)[0],v.y(-0.46),v.y(0.06),z=9)
    for e in (E_FT,-0.40,0.0): L([v.p(-0.30,e),v.p(0.30,e)],c='#777',lw=P13,ls=(0,(5,3)),z=6)        # siar cor
    bar([v.p(-0.675,E_FB+0.22),v.p(-0.675,E_FB+0.08),v.p(0.675,E_FB+0.08),v.p(0.675,E_FB+0.22)],0.7); bar([v.p(-0.675,E_FT-0.055),v.p(0.675,E_FT-0.055)],0.55)
    for k in range(10): dot(*v.p(-0.675+0.15*k,E_FB+0.098),0.62)
    for k in range(8): dot(*v.p(-0.675+1.35/7*k,E_FT-0.072),0.5)
    for x in (-0.25,-0.083,0.083,0.25): bar([v.p(x+(0.2 if x>0 else -0.2),E_FB+0.115),v.p(x,E_FB+0.115),v.p(x,E_PED-0.04)],0.8)
    zs=[-1.45+0.1*k for k in range(6)]+[-0.80+0.15*k for k in range(13)]+[1.08+0.1*k for k in range(4)]
    for e in zs: bar([v.p(-0.258,e),v.p(0.258,e)],0.42,z=7.1)
    for s in (-1,1):
        for e,w in ((-0.05,0.65),(-0.35,0.65),(-0.20,0.5)): bar([v.p(s*0.16,e),v.p(s*(b-0.02),e)],w,z=6.9)
        for x in np.arange(0.36,b-0.02,0.15): bar([v.p(s*x,-0.042),v.p(s*x,-0.358)],0.4,z=6.95)
    # kolom + pelat + angkur
    zp=E_PED+0.03; R_(v,-0.2,0.2,E_PED,zp,fc='#8f8f8a',lw=P18,z=7.4,lay='S-GROUT'); R_(v,-0.175,0.175,zp,zp+0.016,fc=INK,lw=P13,z=7.5,lay='S-PLAT')
    R_(v,-0.125,0.125,zp+0.016,2.12,fc=C_BJ,ec=C_BJE,lw=P35,z=7.4,lay='S-KOLOM')
    for s in (-1,1): L([v.p(s*0.116,zp+0.016),v.p(s*0.116,2.12)],c=C_BJE,lw=P18,z=7.45,lay='S-KOLOM'); L([v.p(s*0.12,zp+0.06),v.p(s*0.12,zp-0.46),v.p(s*0.20,zp-0.46)],c='#2f3947',lw=P5,z=7.6,lay='S-ANGKUR'); R_(v,s*0.12-0.015,s*0.12+0.015,zp+0.016,zp+0.044,fc='#59626f',lw=P09,z=7.7,lay='S-BAUT')
    putus(v.p(-0.19,0)[0],v.p(0.19,0)[0],v.y(2.12),z=9)
    L([v.p(0,2.2),v.p(0,-2.35)],c='#888',lw=P13,ls=DOT,z=9.2,lay='A-GRID')
    # dimensi & elevasi
    xl=v.p(-b,0)[0]
    for a_,b_,t in ((E_PED,0,'1.500'),(0,E_FT,'1.500'),(E_FT,E_FB,'400'),(E_FB,E_PB,'4.000 strauss')): dim((xl-4,v.y(b_)),(xl-4,v.y(a_)),t,side=1)
    for e,t in ((E_PED,'+1,50'),(0,'±0,00'),(E_FT,'-1,50'),(E_FB,'-1,90'),(E_PB,'-5,90')): level(xl-9.5,v.y(e),t,side='l',w=13)
    rantai(v,[-0.75,-0.45,0.45,0.75],E_PB-0.16,off=-6,u='mm')
    labels([(v.p(0.06,1.95),'kolom WF 250×125×6×9'),(v.p(0.17,zp+0.008),'base plate 350×250×16 + grout 30, lihat 4'),(v.p(0.12,1.20),'angkur 4 M19, L 500 [STD]'),
            (v.p(0.25,0.75),'pedestal 40/60: 8 D16 [STD]'),(v.p(0.20,0.28),'sengkang Ø10-100 ujung, Ø10-150 tengah [STD]'),(v.p(0.95,-0.05),'S2 20/40: 2 D13 atas, 2 D13 bawah, 2 D10 pinggang [STD]'),
            (v.p(0.96,-0.28),'sengkang Ø8-150 [STD]'),(v.p(0.60,E_FT-0.055),'P1 atas D10-200 dua arah [STD]'),(v.p(0.675,E_FB+0.16),'P1 bawah D13-150 dua arah, kait 150 [STD]'),
            (v.p(0.77,E_FB-0.025),'lantai kerja K-100 t 50'),(v.p(0.55,-2.45),'spiral Ø8-75 (1 m atas), Ø8-150 [STD]'),(v.p(0.543,-2.95),'strauss Ø300: 6 D12 [STD]'),(v.p(0.55,E_PB-0.05),'ujung -5,90; panjang dibuktikan sondir')],
           195,232,574,w=64)
    judul(26,214,'1','POTONGAN P1','1 : 20',50,(1,0.25))
    # ------------------------------------------------ 2 denah
    p=V(118,138,50.0); R_(p,-0.80,0.80,-0.80,0.80,fc='#ecece6',lw=P13,z=3.5,ls=DASH,lay='S-LKERJA'); R_(p,-0.75,0.75,-0.75,0.75,fc='#f4f4f1',lw=P5,z=4,lay='S-PONDASI')
    for k in range(10):
        q=-0.675+0.15*k; bar([p.p(-0.675,q),p.p(0.0 if abs(q)>0.2 else -0.3,q)],0.6,z=5)
        if q<0: bar([p.p(q,-0.675),p.p(q,0.675)],0.6,z=5.05)
    for k in range(8):
        q=-0.675+1.35/7*k; bar([p.p(0.0 if abs(q)>0.2 else 0.3,q),p.p(0.675,q)],0.4,z=5)
        if q>0: bar([p.p(q,-0.675),p.p(q,0.675)],0.4,z=5.05)
    L([p.p(0,-0.86),p.p(0,0.86)],c='#777',lw=P13,ls=DOT,z=8); L([p.p(-0.9,0),p.p(0.9,0)],c='#777',lw=P13,ls=DOT,z=8)
    for s in (-1,1): c=p.p(s*0.45,0); C_(c[0],c[1],7.5,lw=P25,ls=(0,(4,2)),z=6,lay='S-STRAUSS')
    beton(p.pts([(-0.3,-0.2),(0.3,-0.2),(0.3,0.2),(-0.3,0.2)]),seed=5,sp=2.0,z=6.4)
    P_(p.pts([(-0.258,-0.158),(0.258,-0.158),(0.258,0.158),(-0.258,0.158)]),ec=C_RB,lw=0.42*MM,z=7,lay='S-TULANGAN')
    for x in (-0.25,-0.083,0.083,0.25):
        for y in (-0.15,0.15): dot(*p.p(x,y),0.75)
    wfplan(p,0,0,z=7.4)
    for x in (-1,1):
        for y in (-1,1): c=p.p(x*ANGK[0],y*ANGK[1]); C_(c[0],c[1],0.55,fc='white',lw=P18,z=7.6,lay='S-ANGKUR')
    rantai(p,[-0.75,-0.30,0.30,0.75],0.75,off=6.5,u='mm'); dim(p.p(-0.75,0.75),p.p(0.75,0.75),'1.500',off=13); rantai(p,[-0.75,-0.20,0.20,0.75],-0.75,off=6.5,u='mm',vert=True); dim(p.p(-0.75,-0.75),p.p(-0.75,0.75),'1.500',off=13)
    dim(p.p(-0.45,-0.75),p.p(0.45,-0.75),'900 as strauss',off=-6.5,side=-1)
    labels([(p.p(-0.40,0.525),'paruh kiri: tulangan bawah D13-150'),(p.p(0.55,0.482),'paruh kanan: tulangan atas D10-200'),(p.p(0.28,0.10),'pedestal 40/60'),(p.p(0.57,-0.07),'strauss Ø300, 2 bh'),(p.p(0.78,-0.70),'lantai kerja 1.600 × 1.600')],
           168,100,180,w=88)
    judul(26,64,'2','DENAH P1 (pada -1,40)','1 : 20')
    # ------------------------------------------------ 3 aksonometri
    M=ax_pondasi(411,460,50.0)
    left=[(M((-0.125,-0.0625,2.0)),'kolom WF 250×125×6×9'),(M((-0.175,-0.10,1.54)),'base plate t 16 + grout 30'),(M((-0.3,-0.1,0.9)),'pedestal 40/60, K-300'),(M((-0.7,-0.8,0.0)),'lantai K-300 t 150, ±0,00'),
          (M((-1.05,-1.25,-0.20)),'urug pasir t 100'),(M((0.055,-1.05,-0.05)),'S1 20/40: 4 D13 + 2 D10'),(M((-1.08,-1.25,-1.0)),'tanah asli / urugan padat'),(M((-0.45,-0.75,-1.70)),'plat P1 1,50 × 1,50 × 0,40'),(M((0.10,-0.675,-1.80)),'D13-150 bawah, dua arah'),(M((-0.45-0.10,-0.11,-3.2)),'strauss Ø300, L 4,00 m')]
    right=[(M((0.12,-0.085,1.62)),'mur ganda + ring M19'),(M((0.12,-0.085,1.25)),'angkur M19 L 500'),(M((0.075,0.75,0.55)),'firewall bata di atas S1\n(sesuai ARS-01)'),(M((0.25,-0.158,0.55)),'8 D16 + sengkang Ø10'),(M((1.0,0.70,-0.085)),'wiremesh M8-150'),
           (M((0.95,-0.06,-0.05)),'S2 20/40'),(M((0.55,-0.45,-1.55)),'D10-200 atas'),(M((0.8,-0.0,-1.93)),'lantai kerja t 50'),(M((0.45+0.093,-0.03,-2.9)),'6 D12 + spiral Ø8'),(M((0.52,-0.13,-3.7)),'K-250, selimut 50')]
    labels(left,322,226,574,w=54,side='l'); labels(right,503,226,574,w=55)
    judul(XA+4,Y3+12,'3','AKSONOMETRI PONDASI TERPOTONG','1 : 20',sub='kuadran depan dibuka, strauss diperpendek')
    # ------------------------------------------------ 4 base plate 1:5
    q=V(636,533,200.0); beton(q.pts([(-0.3,-0.545),(0.3,-0.545),(0.3,0),(-0.3,0)]),seed=61,sp=2.6,edge=False)
    for a_,b_ in (((-0.3,-0.545),(-0.3,0)),((-0.3,0),(0.3,0)),((0.3,0),(0.3,-0.545))): L([q.p(*a_),q.p(*b_)],lw=P7,z=5.6,lay='S-PEDESTAL')
    putus(q.p(-0.33,0)[0],q.p(0.33,0)[0],q.y(-0.545))
    for x in (-0.25,-0.083,0.083,0.25): bar([q.p(x,-0.54),q.p(x,-0.045)],1.6,z=6)
    for e in (-0.06,-0.16,-0.26,-0.36,-0.46): bar([q.p(-0.262,e),q.p(0.262,e)],1.0,z=6.1)
    P_(q.pts([(-0.215,0),(0.215,0),(0.195,0.03),(-0.195,0.03)]),fc='#c4c4be',lw=P35,z=6.4,lay='S-GROUT')
    baja(q.pts([(-0.175,0.03),(0.175,0.03),(0.175,0.046),(-0.175,0.046)]),z=6.6,sp=1.1)
    R_(q,-0.125,0.125,0.046,0.215,fc=C_BJ,ec=C_BJE,lw=P35,z=6.5,lay='S-KOLOM'); putus(q.p(-0.15,0)[0],q.p(0.15,0)[0],q.y(0.215))
    for s in (-1,1):
        L([q.p(s*0.116,0.046),q.p(s*0.116,0.215)],c=C_BJE,lw=P25,z=6.55,lay='S-KOLOM'); x=s*0.12
        R_(q,x-0.0095,x+0.0095,-0.42,0.108,fc='#77818f',lw=P25,z=7,lay='S-ANGKUR'); P_(q.pts([(x-0.0095,-0.42),(x+0.0095,-0.42),(x+0.0095 if s>0 else x+0.0095,-0.451),(x+s*0.08,-0.451),(x+s*0.08,-0.432),(x,-0.432)]) ,fc='#77818f',lw=P25,z=6.95,lay='S-ANGKUR')
        R_(q,x-0.022,x+0.022,0.046,0.050,fc='#c5cbd4',lw=P18,z=7.1,lay='S-BAUT')
        for e in (0.050,0.070): R_(q,x-0.0165,x+0.0165,e,e+0.017,fc='#59626f',lw=P18,z=7.1,lay='S-BAUT'); [L([q.p(x+k*0.0075,e),q.p(x+k*0.0075,e+0.017)],c='#222',lw=P09,z=7.2) for k in (-1,1)]
        P_(q.pts([(s*0.125,0.046),(s*0.131,0.046),(s*0.125,0.052)]),fc=INK,lw=P09,z=7.05,lay='S-LAS')
        R_(q,x-0.03,x+0.03,-0.256,-0.250,fc='#444',lw=P13,z=7.05,lay='S-MAL')
    L([q.p(0,0.235),q.p(0,-0.57)],c='#888',lw=P13,ls=DOT,z=8,lay='A-GRID')
    dim(q.p(-0.3,-0.451),q.p(-0.3,0.046),'500 angkur',off=5.0); level(q.p(-0.3,0)[0]-2.5,q.y(0)-0.0,'+1,50',side='l',w=13) if False else None
    r=V(636,362.5,200.0); beton(r.pts([(-0.3,-0.2),(0.3,-0.2),(0.3,0.2),(-0.3,0.2)]),seed=62,sp=3.0,lw=P5); R_(r,-0.215,0.215,-0.165,0.165,fc='#d5d5cf',lw=P18,z=5.8,lay='S-GROUT')
    R_(r,-0.175,0.175,-0.125,0.125,fc='#e8ebf0',lw=P5,z=6,lay='S-PLAT')
    d_,b_,t_,w_=0.125,0.0625,0.009,0.003; Wp=[(-d_,-b_),(-d_+t_,-b_),(-d_+t_,-w_),(d_-t_,-w_),(d_-t_,-b_),(d_,-b_),(d_,b_),(d_-t_,b_),(d_-t_,w_),(-d_+t_,w_),(-d_+t_,b_),(-d_,b_)]
    ow=list(Polygon(Wp).buffer(0.006,join_style=2).exterior.coords)[:-1]; P_(r.pts(ow),fc='#3a3a3a',lw=P09,z=6.3,lay='S-LAS'); baja(r.pts(Wp),z=6.5,sp=0.9)
    for x in (-1,1):
        for y in (-1,1):
            c=r.p(x*ANGK[0],y*ANGK[1]); C_(c[0],c[1],4.4,fc='#cfd5dd',lw=P18,z=6.6,lay='S-BAUT'); P_([(c[0]+3.6*math.cos(math.radians(60*k)),c[1]+3.6*math.sin(math.radians(60*k))) for k in range(6)],fc='#8b95a3',lw=P25,z=6.7,lay='S-BAUT'); C_(c[0],c[1],1.9,fc='#59626f',lw=P18,z=6.8,lay='S-ANGKUR')
    L([r.p(-0.33,0),r.p(0.33,0)],c='#888',lw=P13,ls=DOT,z=8,lay='A-GRID'); L([r.p(0,-0.22),r.p(0,0.22)],c='#888',lw=P13,ls=DOT,z=8,lay='A-GRID')
    rantai(r,[-0.175,-0.12,0.12,0.175],0.2,off=4.5,u='mm'); dim(r.p(-0.175,0.2),r.p(0.175,0.2),'350',off=10.8)
    rantai(r,[-0.125,-0.085,0.085,0.125],-0.3,off=5.0,u='mm',vert=True); dim(r.p(-0.3,-0.125),r.p(-0.3,0.125),'250',off=11.5)
    labels([(q.p(0.06,0.17),'kolom WF 250×125×6×9'),(q.p(0.137,0.078),'mur ganda + ring M19'),(q.p(0.131,0.049),'las sudut 6 keliling profil'),(q.p(0.165,0.038),'base plate 350×250×16'),(q.p(0.19,0.014),'grout non-susut t 30'),
            (q.p(0.25,-0.10),'8 D16 [STD]'),(q.p(0.146,-0.253),'mal plat t 6 penjaga posisi [STD]'),(q.p(0.127,-0.34),'angkur 4 M19 L 500 [STD]'),(q.p(0.19,-0.441),'kait 80')],706,424,576,w=118)
    labels([(r.p(0.137,0.085),'lubang Ø22; jarak angkur 240 × 170'),(r.p(0.128,0.03),'las sudut 6 keliling'),(r.p(0.175,-0.10),'tepi base plate'),(r.p(0.29,-0.17),'pedestal 400 × 600')],706,326,408,w=118)
    judul(XB+4,YC1+9.5,'4','BASE PLATE & ANGKUR','1 : 5',200,(0.4,0.1))
    # ------------------------------------------------ 5,6,7
    X5,X6=XB+83,XB+199; L([(X5,YC2),(X5,YC1)],lw=P18,z=18,lay='PANEL'); L([(X6,YC2),(X6,YC1)],lw=P18,z=18,lay='PANEL')
    a=V(605,246,100.0); beton(a.pts([(-0.3,-0.2),(0.3,-0.2),(0.3,0.2),(-0.3,0.2)]),seed=71,sp=2.4)
    with CADL.layer('S-TULANGAN'): D.ax.add_patch(FBP((a.p(-0.26,0)[0],a.p(0,-0.16)[1]),52,32,boxstyle='round,pad=0,rounding_size=2',fill=False,ec=C_RB,lw=1.0*MM,zorder=7))
    bar([a.p(-0.25,0.158),a.p(-0.195,0.105)],1.0); bar([a.p(-0.258,0.15),a.p(-0.205,0.097)],1.0)
    for x in (-0.25,-0.083,0.083,0.25):
        for y in (-0.15,0.15): dot(*a.p(x,y),1.0)
    dim(a.p(-0.3,-0.2),a.p(0.3,-0.2),'600',off=-5.5,side=-1); dim(a.p(-0.3,-0.2),a.p(-0.3,0.2),'400',off=5)
    lead(a.p(-0.083,0.15),(a.p(-0.02,0)[0],283),'8 D16 [STD]'); T(XB+5,205,'sengkang Ø10-100 / Ø10-150\nselimut 40 mm [STD]',f=F25)
    judul(XB+4,YC2+11.5,'5','PEDESTAL PD','1 : 10',f=F4)
    o=V(X5+42,272.5,200.0); xs_=0.205
    tanah(o.pts([(-xs_,-0.43),(xs_,-0.43),(xs_,-0.25),(-xs_,-0.25)]),n=10); R_(o,-xs_,xs_,-0.25,-0.15,fc='#f1e2b4',ec='#9c855a',lw=P13,z=4,lay='S-PASIR')
    for s in (-1,1):
        P=o.pts([(s*0.11,-0.15),(s*xs_,-0.15),(s*xs_,0),(s*0.11,0)]); beton(P,seed=72,sp=2.4,lw=P5); R_(o,min(s*0.10,s*0.11),max(s*0.10,s*0.11),-0.15,0,fc='#b98b4e',lw=P09,z=6,lay='S-ISOLASI'); bar([o.p(s*0.12,-0.06),o.p(s*xs_,-0.06)],1.0,z=6.5)
    bata(o.pts([(-0.075,0),(0.075,0),(0.075,0.115),(-0.075,0.115)]),h=10,w=30,z=5.2); putus(o.p(-0.12,0)[0],o.p(0.12,0)[0],o.y(0.115))
    beton(o.pts([(-0.1,-0.4),(0.1,-0.4),(0.1,0),(-0.1,0)]),seed=73,sp=2.6,z=5.3)
    with CADL.layer('S-TULANGAN'): D.ax.add_patch(FBP((o.p(-0.06,0)[0],o.p(0,-0.36)[1]),24,64,boxstyle='round,pad=0,rounding_size=2.4',fill=False,ec=C_RB,lw=1.5*MM,zorder=7))
    for x in (-0.049,0.049):
        for e,rr in ((-0.051,1.45),(-0.349,1.45),(-0.2,1.05)): dot(*o.p(x,e),rr)
    dim(o.p(-0.1,-0.4),o.p(0.1,-0.4),'200',off=-3.6,side=1); dim(o.p(-0.1,-0.4),o.p(-0.1,-0.15),'250',off=5); 
    labels([(o.p(0.06,0.09),'firewall bata (ARS-01)',RED),(o.p(0.105,-0.02),'filler t 10'),(o.p(0.049,-0.051),'2 D13 atas'),(o.p(0.049,-0.2),'2 D10 tengah'),(o.p(0.06,-0.27),'Ø8-150'),(o.p(0.049,-0.349),'2 D13 bawah')],X5+88,192,297,w=26,sh=2.0)
    judul(X5+3,YC2+11.5,'6','SLOOF S1 / S2 20/40','1 : 5',f=F4)
    cx,cy=X6+35,252; R=30; beton([(cx+R*math.cos(t),cy+R*math.sin(t)) for t in np.linspace(0,2*math.pi,49)[:-1]],seed=75,sp=2.6)
    C_(cx,cy,20.8,ec=C_RB,lw=1.4*MM,z=7,lay='S-TULANGAN')
    for k in range(6): dot(cx+18.7*math.cos(math.radians(60*k+30)),cy+18.7*math.sin(math.radians(60*k+30)),1.35)
    dim((cx-R,cy-R),(cx+R,cy-R),'Ø300',off=-5,side=-1); T(cx,cy+3,'6 D12',f=F3,ha='center',bg='#ecece8',bold=True); T(cx,cy-3.2,'spiral Ø8',f=F25,ha='center',bg='#ecece8')
    T(X6+4,206,'Ø8-75 (1 m atas) / Ø8-150\nselimut 50 mm [STD]',f=F25)
    judul(X6+3,YC2+11.5,'7','STRAUSS','1 : 5',f=F4)
    # ------------------------------------------------ 8 lantai
    w0=(XB-XA)/3
    for i in range(1,3): L([(XA+w0*i,Y3),(XA+w0*i,74)],lw=P18,z=18,lay='PANEL')
    cap=['a  DILATASI GERGAJI','b  SAMBUNGAN COR + DOWEL','c  ISOLASI PEDESTAL']
    ket=[['potong 5 × 50, isi sealant PU','jarak ≤ 6,00 m [STD]'],['dowel Ø16-300 L 600 [STD],','separuh panjang dilumasi'],['filler kompresibel t 10 +','sealant PU keliling [STD]']]
    for i in range(3):
        o=V(XA+w0*(i+0.5),143,100.0); x0,x1=-0.44,0.44
        tanah(o.pts([(x0,-0.50),(x1,-0.50),(x1,-0.25),(x0,-0.25)]),n=8)
        R_(o,x0,x1,-0.25,-0.15,fc='#f1e2b4',ec='#9c855a',lw=P13,z=4,lay='S-PASIR'); L([o.p(x0,-0.152),o.p(x1,-0.152)],c=BLU,lw=P35,z=6.6,lay='S-PLASTIK')
        if i==0: SL=[[(x0,-0.15),(x1,-0.15),(x1,0),(0.0025,0),(0.0025,-0.05),(-0.0025,-0.05),(-0.0025,0),(x0,0)]]
        elif i==1: SL=[[(x0,-0.15),(0,-0.15),(0,0),(x0,0)],[(0,-0.15),(x1,-0.15),(x1,0),(0,0)]]
        else: SL=[[(x0,-0.15),(-0.01,-0.15),(-0.01,0),(x0,0)]]
        for k,S_ in enumerate(SL): beton(o.pts(S_),seed=80+3*i+k,sp=2.2,lw=P5)
        if i<2:
            for a_,b_ in ((x0+0.01,-0.025),(0.025,x1-0.01)): bar([o.p(a_,-0.06),o.p(b_,-0.06)],0.8); [dot(*o.p(x,-0.069),0.55) for x in np.arange(a_+0.05,b_,0.15)]
        else: bar([o.p(x0+0.01,-0.06),o.p(-0.05,-0.06)],0.8); [dot(*o.p(x,-0.069),0.55) for x in np.arange(x0+0.05,-0.06,0.15)]
        if i==0: R_(o,-0.004,0.004,-0.05,0,fc='#222',lw=P09,z=7.4,lay='S-SEALANT'); L([o.p(0,-0.05),o.p(0.008,-0.09),o.p(-0.006,-0.12),o.p(0.0,-0.15)],lw=P13,z=7,lay='S-RETAK')
        if i==1: R_(o,-0.30,0.30,-0.083,-0.067,fc='#77818f',lw=P25,z=7.3,lay='S-DOWEL'); R_(o,0.0,0.31,-0.086,-0.064,fc='none',ec=BLU,lw=P18,z=7.35,lay='S-DOWEL'); R_(o,-0.004,0.004,-0.03,0,fc='#222',lw=P09,z=7.4,lay='S-SEALANT')
        if i==2:
            beton(o.pts([(0,-0.50),(0.38,-0.50),(0.38,0.13),(0,0.13)]),seed=90,sp=2.4,z=6.7,edge=False); R_(o,-0.01,0,-0.15,-0.02,fc='#b98b4e',lw=P09,z=7,lay='S-ISOLASI'); R_(o,-0.01,0,-0.02,0,fc='#222',lw=P09,z=7,lay='S-SEALANT')
            for a_,b_ in (((0,-0.5),(0,0.13)),((0.38,-0.5),(0.38,0.13))): L([o.p(*a_),o.p(*b_)],lw=P7,z=7.2,lay='S-PEDESTAL')
            putus(o.p(-0.03,0)[0],o.p(0.41,0)[0],o.y(0.13)); T(*o.p(0.19,-0.20),'pedestal',f=F25,ha='center',bg='#f1f1ee')
        T(XA+w0*i+3,Y3-6,cap[i],f=F3,bold=True)
        if i==0: dim(o.p(x0,-0.15),o.p(x0,0),'150',off=-1.0 if False else 0,ext=False,side=1) if False else None
        for k,t in enumerate(ket[i]): T(XA+w0*(i+0.5),o.y(-0.50)-3.5-k*4.4,t,f=F25,ha='center')
    o=V(XA+w0*0.5,143,100.0); lead(o.p(-0.25,-0.06),(o.p(-0.30,0)[0],o.y(0)+20),'wiremesh M8-150 [STD]',side='r'); lead(o.p(0.30,-0.152),(o.p(-0.02,0)[0],o.y(0)+11),'plastik cor') if False else None
    o=V(XA+w0*1.5,143,100.0); lead(o.p(-0.30,-0.152),(o.p(-0.34,0)[0],o.y(0)+20),'lembar plastik di atas pasir t 100'); T(XA+w0*0.5,o.y(-0.32),'tanah padat 95 % Proctor',f=F25,ha='center')
    for i in (0,1):
        o=V(XA+w0*(i+0.5),143,100.0); dim(o.p(0.44,-0.15),o.p(0.44,0),'150',off=0 if False else -2.2,ext=False,side=-1) if False else None
    o=V(XA+w0*2.5,143,100.0); T(*o.p(-0.24,-0.20),'pasir t 100',f=F25,ha='center'); T(*o.p(-0.24,-0.36),'tanah padat',f=F25,ha='center')
    judul(XA+4,62,'8','LANTAI K-300 t 150 & SAMBUNGAN','1 : 10',100,(0.5,0.1))
    # ------------------------------------------------ tabel tulangan
    n=sum(h['n'] for h in HG); sl=sum(h['s1n']+h['s2n'] for h in HG)
    hel=math.hypot(math.pi*0.2,0.075)*1.0/0.075+math.hypot(math.pi*0.2,0.15)*3.0/0.15
    it=[('a','P1 bawah','D13-150',1.65,20,KB),('b','P1 atas','D10-200',1.35,16,KT),('c','Pedestal','8 D16',3.70,8,KS),('d','Sengkang PD','Ø10-100/150',1.90,len(zs),KT),('e','Strauss','6 D12',4.50,12,KD),('f','Spiral ST','Ø8-75/150',hel,2,0.395)]
    rows=[('','Bagian','Tulangan [STD]','Panjang (m)','Bh','kg/titik','Kompleks (t)')]; tk=0
    for k,nm,tl,pj,jm,w in it: g_=pj*jm*w; tk+=g_; rows.append((k,nm,tl,num(pj,2),jm,num(g_,1),num(g_*n/1000,1)))
    gs=4*KB+2*KT; gg=1.10*0.395/0.15; rows.append(('g','Sloof S1+S2','4 D13 + 2 D10','per m\'','6',num(gs,1)+' /m\'',num(gs*sl/1000,1))); rows.append(('h','Sengkang sloof','Ø8-150',num(1.10,2),'6,7/m\'',num(gg,1)+' /m\'',num(gg*sl/1000,1)))
    tt=(tk*n+(gs+gg)*sl)/1000; rows.append(('','JUMLAH','','','',num(tk,1),num(tt,1)))
    y=tabel(XB+4,YC2-3.5,f'DAFTAR TULANGAN — {n} titik P1, sloof {num(sl)} m\' bersih',rows,[8,47,50,40,24,43,49],al='cllrrrr',foot=True,rh=6.0)
    catatan(XB+4,y-2.5,None,['Mutu: K-300 (fc\' 25), strauss K-250 (fc\' 20); BJTS 420 (D), BJTP 280 (Ø). Selimut: P1 75, strauss 50, pedestal & sloof 40, lantai 25 mm. Lewatan 40d, kait sengkang 135°.',
        'Angkur disetel dengan mal sebelum cor: posisi ±3 mm, elevasi ±5 mm. Grout setelah kolom tegak lurus.',
        '!Semua tulangan [STD] = standar praktik, belum dihitung; wajib diverifikasi ahli struktur (SKK) bersama hasil sondir.'],261)
    return save('STR-02','Detail Pondasi & Beton')
# =====================================================================  STR-03
import calc_gudang as CG, inspect
_s=inspect.getsource(CG.frame).replace('def frame(','def frame_u(').replace('return res,drift,sag','return res,drift,sag,nodes,els,u')
exec(_s,CG.__dict__)
def analisis(pr,combo='1,2D+1,6Lr'):
    D_,Lr=0.14,0.96*0.6; g1,g2={'1,2D+1,6Lr':(1.2,1.6),'Lr':(0,1.0)}[combo]
    def ld(typ,g_,xm,ie,el,L_,dx,dy):
        if typ=='raf': return 0.0,-(g1*D_+g2*Lr)*BAY*abs(dx)/L_-g1*CG.WF[pr]['kg']*9.81/1000
        return 0.0,0.0
    q=(g1*D_+g2*Lr)*BAY*CA+g1*CG.WF[pr]['kg']*9.81/1000             # gaya vertikal per m batang
    return CG.frame_u(pr,pr,2,ld)+(q,)
PA,PU='WF 250×125×6×9',CJ['usul']; GA,GU='CNP 125×50×20×2,0',CJ['gording_usul']
def berat():
    """daftar profil & berat 24 unit (t)."""
    n=sum(h['n'] for h in HG); nk=sum(h['nk'] for h in HG); sl=SPAN/CA; ngs=2*(int((SPAN/2/CA)//PROF['gjar'])+1); nbx=lambda x:int(round((x['v1']-x['v0'])/BAY))
    lg=sum(ngs*(x['v1']-x['v0']) for x in UN); lt=sum(2*nbx(x)*sl for x in UN); la=len(UN)*3*4*math.hypot(SPAN/2/CA,BAY); ld_=len(HG)*2*2*2*math.hypot(E_EAVE-E_PED,BAY)
    ll=sum(4*(list(h['lin'].values())[0]+list(h['lin'].values())[-1]) for h in HG)+sum(4*2*SPAN-2*DOOR['w'] for x in UN)
    kg=lambda p:CG.WF[p]['kg']; cg=lambda p:CJ['gording'][p]['kg']; hz=(0.22*1.5/2*0.006+0.125*1.516*0.009)*7850
    R=[('K1','Kolom',PA,f'{n} × 6,00',n*6.0,kg(PA),PU,kg(PU)),('KK1','Kuda-kuda',PA,f'{nk} × {num(sl,2)}',nk*sl,kg(PA),PU,kg(PU)),('HC','Haunch L 1,50 [STD]','potongan WF 250',f'{nk} × 2 bh',2*nk,hz,'potongan WF 400',hz*kg(PU)/kg(PA)),
       ('GD','Gording @1,20',GA,f'{ngs} baris / unit',lg,cg(GA),GU,cg(GU)),('TS','Trekstang','Ø12','2 baris / petak',lt,0.888,'Ø12',0.888),
       ('IA','Ikatan angin atap','Ø16','3 petak / unit',la,1.578,'Ø16',1.578),('ID','Ikatan angin dinding','Ø16','2 petak / sisi luar',ld_,1.578,'Ø16',1.578),('LG','Leger dinding',GA,'4 baris keliling',ll,cg(GA),GA,cg(GA))]
    return R,n,nk
def STR03():
    sheet('RENCANA KOLOM & RANGKA ATAP\nANALISIS PORTAL + BERAT BAJA','STR-03','11'); ns=4; Lb=66.0; W=ns*SPAN; nb=11
    XA=530; YA=200; panel(22,YA,XA,582); panel(22,52,XA,YA); xs=[i*SPAN for i in range(ns+1)]; ys=[j*BAY for j in range(nb+1)]
    # ---------------- 1 denah
    v=V(48,223,5.0); fill(v.pts([(-OVH,-OVH),(W+OVH,-OVH),(W+OVH,Lb+OVH),(-OVH,Lb+OVH)]),'#fbfaf8',z=1,lay='HATCH-ATAP'); ng=int((SPAN/2/CA)//PROF['gjar'])
    fill(v.pts([(-OVH+0.7,-OVH-0.7),(W+OVH+0.7,-OVH-0.7),(W+OVH+0.7,Lb+OVH-0.7),(W+OVH,Lb+OVH-0.7),(W+OVH,-OVH),(-OVH+0.7,-OVH)]),'#d9d6cf',z=0.9,lay='HATCH-BAYANGAN')
    for s in range(ns):
        x0=s*SPAN; xm=x0+SPAN/2
        fill(v.pts([(xm,-OVH),(x0+SPAN,-OVH),(x0+SPAN,Lb+OVH),(xm,Lb+OVH)]),'#f1efea',z=1.1,lay='HATCH-ATAP')
        for k in range(ng+1):
            d_=max(0.10,k*PROF['gjar']*CA)
            for x in (xm-d_,xm+d_): L([v.p(x,-OVH),v.p(x,Lb+OVH)],c='#6f6f6f',lw=P13,z=3,lay='S-GORDING')
        L([v.p(xm,-OVH-1.2),v.p(xm,Lb+OVH+1.0)],lw=P25,ls=DOT,z=3.5,lay='A-BUBUNGAN')
        for y in ys[:-1]:
            for f in (1/3,2/3): L([v.p(x0+0.45,y+BAY*f),v.p(x0+SPAN-0.45,y+BAY*f)],c='#3d7a4f',lw=P18,ls=(0,(6,2.5)),z=3.6,lay='S-TREKSTANG')
        for j in (0,nb//2,nb-1):
            for a,b in ((x0,xm),(xm,x0+SPAN)):
                L([v.p(a,ys[j]),v.p(b,ys[j+1])],c=BLU,lw=P35,z=5.5,lay='S-IKATAN-ANGIN'); L([v.p(a,ys[j+1]),v.p(b,ys[j])],c=BLU,lw=P35,z=5.5,lay='S-IKATAN-ANGIN')
        for y in ys: R_(v,x0+0.12,x0+SPAN-0.12,y-0.0625,y+0.0625,fc='#d9735c',ec=C_BJE,lw=P13,z=5,lay='S-KUDA-KUDA')
    # penutup atap digambar sebagian (sudut kanan bawah)
    y1=BAY*2.55; x0=3*SPAN+SPAN/2; zz=[(x0,-OVH),(W+OVH,-OVH),(W+OVH,y1)]+[(W+OVH-(W+OVH-x0)*t,y1+(0.55 if i%2 else -0.55)) for i,t in enumerate(np.linspace(0.08,1,15))]
    fill(v.pts(zz),'#e4e8ec',z=6,lay='HATCH-ATAP'); arsir(v.pts(zz),0,1.25,c='#8c97a3',lw=P13,z=6.1,layer='HATCH-ATAP'); P_(v.pts(zz),lw=P25,z=6.2,lay='A-ATAP')
    T(*v.p(x0+6.0,BAY*1.55),'galvalume 0,40 mm\n(digambar sebagian)',f=F25,ha='center',bg='#e4e8ec',z=12)
    # talang, firewall, kolom
    for i,x in enumerate(xs):
        if 0<i<ns:
            R_(v,x-0.30,x+0.30,-OVH,Lb+OVH,fc='#d6e6f5',ec=BLU,lw=P13,z=5.2,lay='A-TALANG'); q=v.pts([(x-0.13,-0.1),(x+0.13,-0.1),(x+0.13,Lb+0.1),(x-0.13,Lb+0.1)]); fill(q,'#e9b77e',z=5.7,lay='HATCH-BATA-ISIAN'); P_(q,ec='#6b4312',lw=P25,z=5.8,lay='A-FIREWALL')
        else: s=-1 if i==0 else 1; R_(v,x+min(s*OVH,s*(OVH+0.22)),x+max(s*OVH,s*(OVH+0.22)),-OVH,Lb+OVH,fc='#d6e6f5',ec=BLU,lw=P13,z=5.2,lay='A-TALANG')
        for y in ys: R_(v,x-0.3,x+0.3,y-0.2,y+0.2,fc='white',lw=P13,z=6.4,lay='S-PEDESTAL'); wfplan(v,x,y,s=1.5,z=6.6)
        if i in (0,ns):
            for j in (0,nb-1):
                s=-1 if i==0 else 1; xx=x+s*0.0
                for a,b in ((ys[j],ys[j+1]),): L([v.p(xx,a+0.2),v.p(xx,b-0.2)],c=BLU,lw=P7,z=6.2,ls=(0,(2.5,1.2)),lay='S-IKATAN-ANGIN')
    with CADL.layer('A-GRID'):
        for i,x in enumerate(xs): b=v.p(x,Lb); L([(b[0],b[1]+3.5),(b[0],b[1]+16)],c='#777',lw=P13,ls=DOT,z=3); bubble(b[0],b[1]+20.5,str(i+1),r=4.5)
        for j,y in enumerate(ys): a=v.p(0,y); b=v.p(W,y); L([(a[0]-10,a[1]),(b[0]+5,b[1])],c='#777',lw=P13,ls=DOT,z=2.5); bubble(a[0]-14.5,a[1],AX_LET[j],r=4.4)
    rantai(v,xs,Lb,off=8.2,f=F25); rantai(v,ys,W,off=-10,vert=True); dim(v.p(W,0),v.p(W,Lb),'66,00',off=-17,f=F3)
    for s in range(ns):
        nm=f'A{4-s}'; q=v.p(s*SPAN+SPAN/2,BAY*3.5); xm=s*SPAN+SPAN/2
        T(q[0],q[1]+5.2,f'GUDANG {nm}',f=F4,ha='center',bold=True,bg=True,z=13); T(q[0],q[1]-0.6,'bubungan +10,83',f=F25,ha='center',bg=True,z=13)
        for g_ in (-1,1):
            p1,p2=v.p(xm+g_*3.0,BAY*8.5),v.p(xm+g_*8.6,BAY*8.5); L([p1,p2],lw=P35,z=12,lay='SIMBOL'); P_([p2,(p2[0]-g_*3.4,p2[1]+1.2),(p2[0]-g_*3.4,p2[1]-1.2)],fc=INK,lw=P09,z=12,lay='SIMBOL')
        T(*v.p(xm,BAY*8.5),'i = 29 % (16°)',f=F25,ha='center',bg=True,z=13)
        for j in (2,4,7,9):
            if not (s==3 and j==2): tag(*v.p(s*SPAN+4.6,ys[j]),'KK1',z=12)
        if s<3: T(*v.p((s+1)*SPAN+1.35,BAY*7.5),'firewall + talang',f=F25,ha='center',rot=90,bg=True,c='#7a430c',bold=True,z=13)
        for j in (0,nb//2,nb-1):
            if not (s==3 and j==0): tag(*v.p(xm-SPAN/4,ys[j]+BAY/2),'IA',fc='#e8f1fa',ec=BLU,c=BLU,z=12)
    for x_,y_ in ((xs[1],ys[3]),(xs[3],ys[5]),(xs[2],ys[10])): tag(v.p(x_,y_)[0]+6.2,v.p(x_,y_)[1]+3.6,'K1',z=12)
    lead(v.p(SPAN*0.5+4.6,BAY*4.45),v.p(SPAN*0.5+6.0,BAY*4.45),'GD gording\n@1,20 m',w=None); lead(v.p(SPAN*1.5+3,BAY*4+BAY/3),v.p(SPAN*1.5+4.4,BAY*4+BAY/2),'TS trekstang\n2 baris',c='#2c5f3b')
    lead(v.p(0,BAY*10.5),v.p(2.4,BAY*10.05),'ID',c=BLU,bold=True); lead(v.p(SPAN*3.18,BAY*4),v.p(SPAN*3.18+2.2,BAY*4.5),'kuda-kuda\n@6,00 m')
    utara(490,209.5,r=6)
    judul(26,210,'1','RENCANA KOLOM & RANGKA ATAP BLOK A1–A4','1 : 200',5,(20,5))
    # ---------------- 2 portal melintang 1:100
    p=V(37,84,10.0); W2=2*SPAN; dv=WF['d']/2/CA; rf=lambda x,s: E_EAVE+SLOPE*(SPAN/2-abs(x-(s*SPAN+SPAN/2)))
    tanah(p.pts([(-1.2,-0.55),(W2+0.8,-0.55),(W2+0.8,-0.02),(-1.2,-0.02)]),n=6); R_(p,0,W2,-0.15,0,fc=C_BTN,lw=P25,z=4,lay='S-LANTAI'); L([p.p(-1.2,0),p.p(W2+0.8,0)],lw=P5,z=4.5,lay='A-TANAH')
    # dinding belakang tipis (kedalaman)
    for s in range(2):
        a,m,b=s*SPAN,s*SPAN+SPAN/2,(s+1)*SPAN; fill(p.pts([(a,0),(b,0),(b,E_BATA),(a,E_BATA)]),'#f4eee1',z=1.6,lay='HATCH-LATAR'); fill(p.pts([(a,E_BATA),(b,E_BATA),(b,E_EAVE),(m,E_RIDGE),(a,E_EAVE)]),'#f6f7f8',z=1.5,lay='HATCH-LATAR')
        P=p.pts([(a,E_BATA),(b,E_BATA),(b,E_EAVE),(m,E_RIDGE),(a,E_EAVE)]); arsir(P,90,2.5,c='#d3d7db',lw=P09,z=1.7,layer='HATCH-SENG'); L([p.p(a,E_BATA),p.p(b,E_BATA)],c='#9a9a9a',lw=P13,z=1.8,lay='A-LATAR')
        R_(p,m-2.5,m+2.5,0,6.0,fc='#eceff2',ec='#9a9a9a',lw=P13,z=1.9,lay='A-LATAR'); L([p.p(m,0),p.p(m,6)],c='#9a9a9a',lw=P13,z=2,lay='A-LATAR')
    # orang + truk siluet sebagai skala
    def orang(x,h=1.7,z=3):
        s=h*10/17.0; q=lambda a,b:(p.p(x,0)[0]+a*s,p.p(x,0)[1]+b*s)
        C_(*q(0,15.6),1.25*s,fc='#b9bdc2',ec='none',z=z,lay='SIMBOL-ORANG'); fill([q(-2.0,13.6),q(2.0,13.6),q(2.3,8.0),q(1.6,7.6),q(1.5,0),q(0.3,0),q(0,6.5),q(-0.3,0),q(-1.5,0),q(-1.6,7.6),q(-2.3,8.0)],'#b9bdc2',z=z,lay='SIMBOL-ORANG')
    for x in (15.6,16.5,33.0): orang(x)
    for x0_,sg in ((4.6,1),(43.6,-1)):                              # rak palet latar
        for k in range(3):
            for e in (0.15,1.65,3.15): R_(p,x0_+sg*k*1.35,x0_+sg*(k*1.35+1.15),e,e+1.1,fc='#e9e2d2',ec='#b3a98f',lw=P13,z=2.2,lay='A-RAK')
        for k in range(4): L([p.p(x0_+sg*(k*1.35-0.1),0),p.p(x0_+sg*(k*1.35-0.1),4.6)],c='#a9adb3',lw=P25,z=2.3,lay='A-RAK')
    for i,x in enumerate((0,SPAN,W2)):
        R_(p,x-0.3,x+0.3,-0.5,E_PED,fc=C_BTN,lw=P35,z=5,lay='S-PEDESTAL'); R_(p,x-0.125,x+0.125,E_PED+0.05,E_EAVE+(0.2 if i==1 else dv*0.6),fc=C_CUT,ec=C_BJE,lw=P35,z=5.5,lay='S-KOLOM'); R_(p,x-0.2,x+0.2,E_PED,E_PED+0.05,fc=INK,lw=P09,z=5.6,lay='S-PLAT')
        if i==1: q=p.pts([(x-0.075,-0.4),(x+0.075,-0.4),(x+0.075,E_EAVE+dv+0.125+1.0),(x-0.075,E_EAVE+dv+0.125+1.0)]); fill(q,'#e9b77e',z=6.8,lay='HATCH-BATA-ISIAN'); arsir(q,45,1.1,c='#7a4a12',lw=P13,z=6.85,layer='HATCH-BATA'); P_(q,lw=P35,z=6.9,lay='A-FIREWALL'); R_(p,x-0.12,x+0.12,E_EAVE+dv+1.125,E_EAVE+dv+1.185,fc='#888',lw=P18,z=6.95,lay='A-FIREWALL')
        else:
            s=-1 if i==0 else 1; q=p.pts([(x+s*0.13,0),(x+s*0.25,0),(x+s*0.25,E_BATA),(x+s*0.13,E_BATA)]); fill(q,C_BATA,z=5,lay='HATCH-BATA-ISIAN'); arsir(q,45,1.1,c='#7a4a12',lw=P13,z=5.1,layer='HATCH-BATA'); P_(q,lw=P35,z=5.2,lay='A-DINDING'); L([p.p(x+s*0.25,E_BATA),p.p(x+s*0.25,E_EAVE)],lw=P35,z=5.2,lay='A-DINDING')
            for e in LEGER_E+[E_EAVE-0.1]: R_(p,x+min(s*0.125,s*0.24),x+max(s*0.125,s*0.24),e-0.0625,e+0.0625,fc='white',lw=P13,z=5.3,lay='S-LEGER')
    for s in range(2):
        a,m,b=s*SPAN,s*SPAN+SPAN/2,(s+1)*SPAN
        for xa,sg in ((a,1),(b,-1)):
            xe=xa+sg*0.13; P_(p.pts([(xe,rf(xe,s)+dv),(m,E_RIDGE+dv),(m,E_RIDGE-dv),(xe,rf(xe,s)-dv)]),fc=C_CUT,ec=C_BJE,lw=P35,z=6,lay='S-KUDA-KUDA'); P_(p.pts([(xe,rf(xe,s)-dv),(xe+sg*1.5,rf(xe+sg*1.5,s)-dv),(xe,rf(xe,s)-dv-0.22)]),fc=C_CUT,ec=C_BJE,lw=P25,z=5.95,lay='S-HAUNCH')
            for k in range(ng+1): x=m-sg*max(0.12,k*PROF['gjar']*CA); e=rf(x,s)+dv; R_(p,x-0.025,x+0.025,e,e+0.125,fc='white',lw=P13,z=6.2,lay='S-GORDING')
            xo=xa-sg*(OVH if (s==0)==(sg>0) else -0.32); L([p.p(xo,E_EAVE+dv+0.14-SLOPE*(xa-xo)*sg),p.p(m,E_RIDGE+dv+0.14)],lw=P35,z=6.3,lay='A-ATAP')
            if (s==0)==(sg>0): x=xo-sg*0.0; e=E_EAVE+dv-SLOPE*OVH; P_(p.pts([(xo,e+0.12),(xo,e-0.08),(xo-sg*0.22,e-0.08),(xo-sg*0.22,e+0.14)]),fc='#d6e6f5',ec=INK,lw=P25,z=6.3,lay='A-TALANG')
        L([p.p(m,E_RIDGE-dv-0.02),p.p(m,E_RIDGE+dv)],lw=P5,z=6.4,lay='S-PLAT')
    for s in (-1,1): P_(p.pts([(SPAN+s*0.08,E_EAVE+dv+0.12),(SPAN+s*0.08,E_EAVE+dv+0.0),(SPAN+s*0.32,E_EAVE+dv+0.0),(SPAN+s*0.32,E_EAVE+dv+0.16)]),fc='#d6e6f5',ec=BLU,lw=P25,z=6.5,lay='A-TALANG')
    for e,t in ((E_RIDGE,'+10,83'),(E_EAVE,'+7,50'),(E_BATA,'+3,00'),(E_PED,'+1,50'),(0,'±0,00')): level(p.p(W2+1.15,0)[0],p.y(e),t,side='r',w=14)
    rantai(p,[0,SPAN/2,SPAN,1.5*SPAN,W2],-0.55,off=-3.4,f=F25)
    def rj(x,e,n,tx,ty): a=p.p(x,e); c=(p.p(tx,0)[0],p.y(ty)); L([a,c],c=RED,lw=P18,z=12.5,lay='SIMBOL-DETAIL'); callout(c[0],c[1],n,'STR-04',r=6.2)
    rj(0.05,E_PED+0.05,'D1',2.0,2.75); rj(0.3,E_EAVE,'D2',2.2,6.35); rj(SPAN/2,E_RIDGE,'D3',SPAN/2,9.25); rj(SPAN+0.25,E_EAVE,'D4',SPAN+2.0,6.15); rj(SPAN*1.27,rf(SPAN*1.27,1)-0.05,'D5',SPAN*1.27+0.6,7.25); rj(SPAN*0.73,rf(SPAN*0.73,0)-0.05,'D7',SPAN*0.73-0.6,7.25); rj(W2+0.2,4.5,'D8',W2-2.0,4.5); rj(SPAN*1.72,rf(SPAN*1.72,1)-0.1,'D6',SPAN*1.72-0.6,7.25)
    lead(p.p(SPAN*0.27,rf(SPAN*0.27,0)-0.1),p.p(SPAN*0.27+0.8,7.55),'KK1 kuda-kuda WF 250×125×6×9'); lead(p.p(SPAN+0.075,8.45),p.p(SPAN+1.5,10.35),'firewall sesuai ARS-01,\nparapet 1,00 m di atas atap',c='#7a430c',bold=True); lead(p.p(0.10,5.2),p.p(1.3,5.2),'K1 kolom WF 250×125×6×9')
    T(*p.p(SPAN*0.5,3.6),'pintu 5,00 × 6,00',f=F25,ha='center',c='#777'); T(*p.p(SPAN*1.5,3.6),'pintu 5,00 × 6,00',f=F25,ha='center',c='#777')
    judul(26,62,'2','PORTAL MELINTANG TIPIKAL (2 dari 4 bentang)','1 : 100',10,(10,2))
    # ---------------- kolom kanan: momen, lendutan, cek, berat
    Y1,Y2,Y3=452,346,190; panel(XA,Y1,829,582); panel(XA,Y2,829,Y1); panel(XA,Y3,829,Y2); panel(XA,52,829,Y3)
    m=V(564,486-E_PED*5,5.0); K_=0.104; res,dr,sg_,nodes,els,u,q=analisis(PA); cap=CJ['gambar']['phMr']; capU=CJ[PU]['phMr']
    def garis(res,q):
        out=[]
        for r in res:
            (x1,y1),(x2,y2)=r['p1'],r['p2']; Ln=math.hypot(x2-x1,y2-y1); qt=-(q*(x2-x1)/Ln if r['typ']=='raf' else 0); ux,uy=(x2-x1)/Ln,(y2-y1)/Ln; n_=(0,1) if r['typ']=='raf' else (-1,0); S_=[]
            for t in np.linspace(0,1,7): S_.append(((x1+(x2-x1)*t,y1+(y2-y1)*t),r['Mi']+(r['Mj']-r['Mi'])*t-qt*Ln*Ln*t*(1-t)/2,n_))
            out.append((r,S_))
        return out
    GM=garis(res,q); mx=max(abs(M_) for _,S_ in GM for _,M_,_ in S_); print('  M maks rafter',round(max(abs(M_) for r,S_ in GM if r['typ']=='raf' for _,M_,_ in S_),1),'json',CJ['gambar']['combos']['1,2D+1,6Lr'])
    pt=lambda P,n_,M_:(m.p(*P)[0]-n_[0]*M_*K_,m.p(*P)[1]-n_[1]*M_*K_)
    dl,dm=[],[]
    for r,S_ in GM:
        for (P1,M1,n1),(P2,M2,_) in zip(S_[:-1],S_[1:]):
            seg=[(P1,M1),(P2,M2)]
            cl=lambda M_:max(-cap,min(cap,M_))
            P_([m.p(*P1),m.p(*P2),pt(P2,n1,cl(M2)),pt(P1,n1,cl(M1))],fc='#d9dee5',ec='#d9dee5',lw=0.3,z=4,lay='HATCH-MOMEN') if abs(M1)+abs(M2)>1 else None
            if abs(M1)>cap or abs(M2)>cap: P_([pt(P1,n1,cl(M1)),pt(P2,n1,cl(M2)),pt(P2,n1,M2),pt(P1,n1,M1)],fc='#ef9d8f',ec='#ef9d8f',lw=0.3,z=4.1,lay='HATCH-MOMEN-LEBIH')
            L([pt(P1,n1,M1),pt(P2,n1,M2)],c=RED if min(abs(M1),abs(M2))>cap*0.98 else '#333',lw=P25,z=5,lay='S-DIAGRAM')
        L([m.p(*S_[0][0]),m.p(*S_[-1][0])],lw=P5,z=6,lay='S-PORTAL')
        A,B=S_[0],S_[-1]                                     # kapasitas WF 400 (hijau) hanya di daerah momen tumpuan
        if (r['typ']=='col' and abs(B[1])>1) or (r['typ']=='raf' and A[1]+B[1]<-60): sg=np.sign(A[1]+B[1]); L([pt(A[0],A[2],sg*capU),pt(B[0],B[2],sg*capU)],c='#2c6e49',lw=P25,ls=(0,(4,2)),z=5.5,lay='S-DIAGRAM')
    for r,S_ in GM:
        if r['typ']=='col' and abs(S_[-1][1])>1: a=pt(S_[-1][0],S_[-1][2],S_[-1][1]); s=-1 if S_[-1][0][0]<1 else 1; T(a[0]+s*1.5,a[1]+3.2,num(abs(S_[-1][1]),0)+' kNm',f=F25,bold=True,c=RED,ha='right' if s>0 else 'left')
    rl=[(P,M_,n_) for r,S_ in GM if r['typ']=='raf' for P,M_,n_ in S_]; va=min(rl,key=lambda k:abs(k[0][0]-SPAN)+(0 if k[0][0]<=SPAN else 9)); a=pt(*[va[0],va[2],va[1]]); T(a[0]+4.5,a[1]-1.0,num(abs(va[1]),0)+' kNm',f=F3,bold=True,c=RED,ha='left')
    ps=max((k for k in rl if k[0][0]<SPAN/2),key=lambda k:k[1]); a=pt(ps[0],ps[2],ps[1]); T(a[0]+1,a[1]-4.4,'+'+num(ps[1],0)+' kNm',f=F3,bold=True,c=RED if ps[1]>cap else INK,ha='center',bg=True)
    for x in (0,SPAN,W2): a=m.p(x,E_PED); P_([a,(a[0]-2.2,a[1]-3.4),(a[0]+2.2,a[1]-3.4)],fc='white',lw=P25,z=6.1,lay='S-PORTAL')
    X=XA+4; fill([(X,574.5),(X+8,574.5),(X+8,578),(X,578)],'#ef9d8f',z=9,lay='LEGENDA'); T(X+10,576.2,'momen melewati φMn WF 250 = 76,0 kNm',f=F25,c=RED,bold=True); fill([(X,568.5),(X+8,568.5),(X+8,572),(X,572)],'#d9dee5',z=9,lay='LEGENDA'); T(X+10,570.2,'momen dalam batas φMn WF 250',f=F25)
    L([(X+150,576.2),(X+160,576.2)],c='#2c6e49',lw=P25,ls=(0,(4,2)),z=9,lay='LEGENDA'); T(X+162,576.2,'φMn WF 400 = 278,6 kNm (usulan)',f=F25)
    judul(X,Y1+9,'3','DIAGRAM MOMEN  1,2D + 1,6Lr','1 : 200',f=F4,sub='gravitasi terfaktor, portal sendi, as 6,00 m')
    # lendutan
    h=V(564,381-E_PED*5,5.0); fk=20; 
    for pr,c_,lw in ((PA,RED,P5),(PU,'#2c6e49',P5)):
        rs,_,sg2,nd,el,uu,_=analisis(pr,'Lr'); 
        for i,j,p_,typ,g_ in el:
            if pr==PA: L([h.p(*nd[i]),h.p(*nd[j])],c='#9a9a9a',lw=P25,ls=(0,(6,3)),z=5,lay='S-PORTAL')
            (x1,y1),(x2,y2)=nd[i],nd[j]; Le=math.hypot(x2-x1,y2-y1); c0,s0=(x2-x1)/Le,(y2-y1)/Le; loc=lambda k:(uu[3*k]*c0+uu[3*k+1]*s0,-uu[3*k]*s0+uu[3*k+1]*c0,uu[3*k+2]); (a1,w1,t1_),(a2,w2_,t2_)=loc(i),loc(j); Q_=[]
            for t in np.linspace(0,1,7):
                a_=a1+(a2-a1)*t; w_=(1-3*t*t+2*t**3)*w1+(t-2*t*t+t**3)*Le*t1_+(3*t*t-2*t**3)*w2_+(t**3-t*t)*Le*t2_; Q_.append(h.p(x1+(x2-x1)*t+fk*(a_*c0-w_*s0),y1+(y2-y1)*t+fk*(a_*s0+w_*c0)))
            L(Q_,c=c_,lw=lw,z=6,lay='S-LENDUTAN')
        k=nd.index((SPAN/2,E_RIDGE)) if (SPAN/2,E_RIDGE) in nd else min(range(len(nd)),key=lambda i:abs(nd[i][0]-SPAN/2)+abs(nd[i][1]-E_RIDGE)); print('  lendutan',pr,round(-uu[3*k+1]*1000,1))
        x_=SPAN/2 if pr==PA else SPAN*1.5; k=min(range(len(nd)),key=lambda i:abs(nd[i][0]-x_)+abs(nd[i][1]-E_RIDGE)); a=h.p(*nd[k]); b=h.p(nd[k][0]+uu[3*k]*fk,nd[k][1]+uu[3*k+1]*fk); L([a,b],c=c_,lw=P18,z=7,lay='S-LENDUTAN')
        tx_,ty_=h.p(x_,0)[0],h.y(4.7); T(tx_,ty_,f"{num(-uu[3*k+1]*1000,1)} mm {'>' if pr==PA else '≤'} L/240 = 95,8 mm",f=F25,c=c_,bold=True,ha='center'); T(tx_,ty_-5.0,f"{pr[:6]}: {'TIDAK MEMENUHI' if pr==PA else 'memenuhi'}",f=F25,c=c_,bold=True,ha='center')
    for x in (0,SPAN,W2): a=h.p(x,E_PED); P_([a,(a[0]-2.2,a[1]-3.4),(a[0]+2.2,a[1]-3.4)],fc='white',lw=P25,z=6.1,lay='S-PORTAL')
    judul(X,Y2+9,'4','LENDUTAN LAYAN AKIBAT Lr','1 : 200',f=F4,sub='perpindahan dibesarkan 20×')
    # tabel cek
    g_,up=CJ['gambar'],CJ[PU]; c1='1,2D+1,6Lr'; d2=lambda v_:num(v_,2); d1=lambda v_:num(v_,1); Gg,Gu=CJ['gording'][GA],CJ['gording'][GU]
    rows=[('Pemeriksaan','Batas','GAMBAR (pilihan pemilik)\nWF 250×125×6×9','USULAN minimum\nWF 400×200×8×13'),
          ('Kuat lentur φMn (kNm)','≥ Mu',d1(g_['phMr']),d1(up['phMr'])),('Mu kuda-kuda 1,2D+1,6Lr (kNm)','—',d1(g_['combos'][c1]['Mr']),d1(up['combos'][c1]['Mr'])),('Rasio kuda-kuda','≤ 1,00',d2(g_['r_raf'])+'  TIDAK MEMENUHI',d2(up['r_raf'])+'  memenuhi'),
          ('Rasio kolom P–M','≤ 1,00',d2(g_['r_col'])+'  TIDAK MEMENUHI',d2(up['r_col'])+'  memenuhi'),('Lendutan bubungan Lr (mm)','≤ '+d1(g_['sag_lim_mm']),d1(g_['sagLr_mm'])+'  TIDAK MEMENUHI',d1(up['sagLr_mm'])+'  memenuhi'),
          ('Gording','','CNP 125×50×20×2,0','CNP 150×65×20×3,2'),('Rasio lentur gording','≤ 1,00',d2(Gg['ratio'])+'  TIDAK MEMENUHI',d2(Gu['ratio'])+'  memenuhi'),('Lendutan gording Lr (mm)','≤ '+d1(6000/180),d1(Gg['lend_mm'])+'  TIDAK MEMENUHI',d1(Gu['lend_mm'])+'  memenuhi')]
    bad={(i,2):RED for i in (1,3,4,5,7,8)}; ok={(i,3):'#2c6e49' for i in (1,3,4,5,7,8)}
    y=tabel(X,Y2-3,'CEK STRUKTUR PENDAHULUAN (SNI 1727:2020, SNI 1729:2020 LRFD)',rows,[87,32,87,85],al='lccc',colr={**bad,**ok},rh=6.1)
    y=catatan(X,y-2.5,None,['!Profil gambar tidak memenuhi cek pendahuluan. Gambar tetap memakai WF 250 dan CNP 125 (pilihan pemilik); usulan WF 400×200×8×13 dan CNP 150×65×20×3,2. Keputusan akhir pada ahli struktur bersertifikat (SKK).',
        f"Beban: D atap {num(g_['D'],2)} + berat sendiri; Lr {num(g_['Lr'],3)} kN/m²; angin 30 m/s, q {num(g_['qz'],3)} kN/m². Haunch dan beban firewall belum masuk model."],291)
    # grafik pemanfaatan
    y-=3; T(X,y-1.5,'PEMANFAATAN KAPASITAS (kebutuhan / batas)',f=F3,bold=True); y-=6.5; x0=X+62; kx=62.0
    dat=[('Kuda-kuda',g_['r_raf'],up['r_raf']),('Kolom P–M',g_['r_col'],up['r_col']),('Lendutan bubungan',g_['sagLr_mm']/g_['sag_lim_mm'],up['sagLr_mm']/up['sag_lim_mm']),('Lentur gording',Gg['ratio'],Gu['ratio']),('Lendutan gording',Gg['lend_mm']/(6000/180),Gu['lend_mm']/(6000/180))]
    ya=y
    for nm,r1,r2 in dat:
        T(X,y-3.4,nm,f=F25)
        with CADL.layer('GRAFIK'):
            fill([(x0,y-3.2),(x0+min(r1,1)*kx,y-3.2),(x0+min(r1,1)*kx,y-0.4),(x0,y-0.4)],'#e7a79b',z=8,lay='GRAFIK'); fill([(x0+kx,y-3.2),(x0+r1*kx,y-3.2),(x0+r1*kx,y-0.4),(x0+kx,y-0.4)],RED,z=8,lay='GRAFIK'); fill([(x0,y-6.4),(x0+r2*kx,y-6.4),(x0+r2*kx,y-3.6),(x0,y-3.6)],'#5b9a76',z=8,lay='GRAFIK')
        T(x0+r1*kx+1.5,y-1.8,d2(r1),f=F25,bold=True,c=RED); T(x0+kx+2,y-5.2,d2(r2),f=F25,bold=True,c='#2c6e49'); y-=7.6
    L([(x0+kx,ya+1),(x0+kx,y+0.5)],lw=P35,z=9,lay='GRAFIK'); T(x0+kx,ya+3.2,'batas 1,00',f=F25,ha='center',bold=True); L([(x0,ya+1),(x0,y+0.5)],lw=P18,z=9,lay='GRAFIK')
    # tabel berat
    R,n,nk=berat(); rows=[('Kode','Bagian','Profil gambar','Jumlah','Panjang\n(m\')','kg/m','Berat\n(t)','Berat\nusulan (t)')]; t1=t2=0
    for k,nm,p1_,jm,ln,w1,p2_,w2 in R:
        t1+=ln*w1/1000; t2+=ln*w2/1000; rows.append((k,nm,p1_.replace('CNP ','C ') if 0 else p1_,jm,num(ln) if k!='HC' else num(ln)+' bh',num(w1,2) if w1<20 or 1 else '',num(ln*w1/1000,1),num(ln*w2/1000,1)))
    rows.append(('','Jumlah profil','','','','',num(t1,1),num(t2,1))); rows.append(('','Pelat, baut, las 10 % (asumsi)','','','','',num(t1*0.1,1),num(t2*0.1,1))); A_=sum(x['luas'] for x in UN)
    rows.append(('','TOTAL 24 UNIT','',f'{num(A_)} m²','',f'',num(t1*1.1,1),num(t2*1.1,1)))
    y=tabel(X,Y3-3,'DAFTAR PROFIL & BERAT BAJA 24 UNIT (dihitung dari geom)',rows,[14,64,54,45,30,20,29,35],al='cllrrrrr',foot=True,rh=5.7)
    T(X,y-3.2,f'Rata-rata {num(t1*1100/A_,1)} kg/m² (gambar) dan {num(t2*1100/A_,1)} kg/m² (usulan). Kolom as bersama dihitung satu kali.',f=F25)
    y=catatan(X,y-7,'CATATAN BAJA',['Baja BJ 37 (fy 240 MPa); baut A325 kencang penuh; las E70xx; cat dasar zinc chromate 2 lapis + cat akhir.','Fly-brace L 50×50×5 tiap gording ke-2 di daerah haunch [STD]. Trekstang dan ikatan angin dikencangkan setelah portal lurus.','Usulan hanya mengganti K1, KK1 dan GD; profil lain tetap. Sambungan lihat STR-04.'],291)
    return save('STR-03','Rencana Kolom & Rangka Atap')
# =====================================================================  STR-04
PL='#5d6b7c'; PLT='#cfd6de'
def bal(p,q,n,c=INK):
    """balon nomor bagian."""
    with CADL.layer('NOMOR-BAGIAN'):
        a=math.atan2(p[1]-q[1],p[0]-q[0]); L([p,(q[0]+2.7*math.cos(a),q[1]+2.7*math.sin(a))],c=c,lw=P13,z=14); C_(p[0],p[1],0.6,fc=c,ec='white',lw=P09,z=14.1); C_(q[0],q[1],2.8,fc='white',ec=c,lw=P25,z=14.2)
        D.ax.text(q[0],q[1]-0.05,str(n),fontsize=F22,ha='center',va='center',weight='bold',color=c,zorder=14.3)
def daftar(x,y,items,w,cols=1,gap=1.1):
    """daftar bagian bernomor."""
    cw=w/cols; per=math.ceil(len(items)/cols); ym=y
    for c in range(cols):
        yy=y
        for i in range(c*per,min(len(items),(c+1)*per)):
            b=wrapmm(items[i],cw-9,F25); C_(x+c*cw+2.6,yy-lhm(F25)/2,2.5,fc='white',lw=P18,z=12,lay='NOMOR-BAGIAN'); T(x+c*cw+2.6,yy-lhm(F25)/2-0.05,str(i+1),f=F22,ha='center',bold=True,lay='NOMOR-BAGIAN')
            for l in b: T(x+c*cw+6.6,yy-lhm(F25)/2,l,lay='NOMOR-BAGIAN'); yy-=lhm(F25)
            yy-=gap+(0.6 if len(b)==1 else 0)
        ym=min(ym,yy)
    return ym
def ket(x,y,t): T(x,y,t,f=F25,ha='center',c='#444',bold=True)
def baut_sisi(v,x0,x1,y,d=0.02,ax='x'):
    """baut tampak samping menembus x0..x1."""
    s=v.sc; k=d*0.92
    def R(a,b,c,e,fc,z,lw=P13):
        if ax=='x': R_(v,a,b,y+c,y+e,fc=fc,lw=lw,z=z,lay='S-BAUT')
        else: R_(v,y+c,y+e,a,b,fc=fc,lw=lw,z=z,lay='S-BAUT')
    R(x0-d*0.12,x0,-d,d,'#c5cbd4',9); R(x0-d*0.75,x0-d*0.12,-k,k,'#59626f',9.1); R(x1,x1+d*0.12,-d,d,'#c5cbd4',9); R(x1+d*0.12,x1+d*0.85,-k,k,'#59626f',9.1); R(x1+d*0.85,x1+d*1.35,-d/2,d/2,'#8d95a1',9); R(x0,x1,-d/2,d/2,'#8d95a1',8.6)
def baut_muka(v,x,y,d=0.02):
    c=v.p(x,y); s=v.sc; C_(c[0],c[1],max(d*1.05*s,0.9),fc='#c5cbd4',lw=P13,z=9,lay='S-BAUT'); r=max(d*0.92*s,0.75); P_([(c[0]+r*math.cos(math.radians(60*k)),c[1]+r*math.sin(math.radians(60*k))) for k in range(6)],fc='#6d7785',lw=P18,z=9.1,lay='S-BAUT'); C_(c[0],c[1],max(d*0.5*s,0.4),fc='#a4acb8',lw=P09,z=9.2,lay='S-BAUT')
def rafel(v,xa,xb,sg=1,y0=0,d=0.25,tf=0.009,fc=C_BJ,z=6,haunch=None):
    """kuda-kuda tampak samping dari xa..xb (sg arah naik), ujung tegak."""
    dv_=d/2/CA; e=lambda x:y0+SLOPE*abs(x)*sg
    P_(v.pts([(xa,e(xa)-dv_),(xb,e(xb)-dv_),(xb,e(xb)+dv_),(xa,e(xa)+dv_)]),fc=fc,ec=C_BJE,lw=P35,z=z,lay='S-KUDA-KUDA')
    for o in (dv_-tf/CA,-dv_+tf/CA): L([v.p(xa,e(xa)+o),v.p(xb,e(xb)+o)],c=C_BJE,lw=P18,z=z+0.1,lay='S-KUDA-KUDA')
    if haunch:
        s=1 if xb>xa else -1; xh=xa+s*haunch[0]; h=haunch[1]; q=[(xa,e(xa)-dv_),(xh,e(xh)-dv_),(xa,e(xa)-dv_-h)]; P_(v.pts(q),fc=fc,ec=C_BJE,lw=P35,z=z,lay='S-HAUNCH')
        L([v.p(xa,e(xa)-dv_-h+tf*1.1),v.p(xh-s*0.05,e(xh)-dv_-0.006)],c=C_BJE,lw=P18,z=z+0.1,lay='S-HAUNCH')
def cnp(v,x,y,ang=0,h=0.125,b=0.05,c=0.02,t=0.002,k=1.5,sg=1,z=8):
    """penampang CNP; (x,y) = kaki badan bawah, badan tegak lurus ang."""
    t=t*k; P=[(0,0),(b,0),(b,c),(b-t,c),(b-t,t),(t,t),(t,h-t),(b-t,h-t),(b-t,h-c),(b,h-c),(b,h),(0,h)]; ca,sa=math.cos(ang),math.sin(ang)
    Q=[(x+sg*p*ca-q*sa,y+sg*p*sa+q*ca) for p,q in P]; return P_(v.pts(Q),fc='#3b434d',lw=P13,z=z,lay='S-GORDING')
def iso_sc(az=-55,el=24):
    import iso3d; S=iso3d.Scene(az=az,el=el)
    def sweep(P3,vec,col,**k):
        P3=[np.array(p,float) for p in P3]; vec=np.array(vec,float); n=np.zeros(3)
        for i in range(len(P3)): n+=np.cross(P3[i],P3[(i+1)%len(P3)])
        if n@vec<0: P3=P3[::-1]
        B=[p+vec for p in P3]; m=len(P3); S.solid([P3[::-1],B]+[[P3[i],P3[(i+1)%m],B[(i+1)%m],B[i]] for i in range(m)],col,**k)
    S.sweep=sweep
    def raf(xa,xb,y=0,z0=0,d=0.25,b=0.125,tw=0.006,tf=0.009,col='#f0b5a5',sg=1):
        dv_=d/2/CA; t=tf/CA; h=b/2; w=tw/2; e=lambda x:z0+SLOPE*abs(x)*sg; Q=[(-h,-dv_),(h,-dv_),(h,-dv_+t),(w,-dv_+t),(w,dv_-t),(h,dv_-t),(h,dv_),(-h,dv_),(-h,dv_-t),(-w,dv_-t),(-w,-dv_+t),(-h,-dv_+t)]
        sweep([(xa,y+p,e(xa)+q) for p,q in Q],(xb-xa,0,e(xb)-e(xa)),col,lay='S-KUDA-KUDA')
    S.raf=raf
    def hau(xa,L_,h,s=1,z0=0,col='#f0b5a5'):
        dv_=0.125/CA; e=lambda x:z0+SLOPE*abs(x); xh=xa+s*L_; A=(xa,e(xa)-dv_); B=(xh,e(xh)-dv_); C=(xa,e(xa)-dv_-h)
        sweep([(A[0],-0.003,A[1]),(B[0],-0.003,B[1]),(C[0],-0.003,C[1])],(0,0.006,0),col,lay='S-HAUNCH'); sweep([(C[0],-0.0625,C[1]),(B[0],-0.0625,B[1]),(B[0]-s*0.03,-0.0625,B[1]-0.002),(C[0],-0.0625,C[1]-0.010)],(0,0.125,0),col,lay='S-HAUNCH')
    S.hau=hau
    def c_(o,ea,eb,L_,col='#c9d0d8',h=0.125,b=0.05,c=0.02,t=0.0025,ln=(0,1,0)):
        """CNP: o = kaki badan; ea arah sayap, eb arah tinggi, memanjang ln."""
        o,ea,eb,ln=[np.array(q,float) for q in (o,ea,eb,ln)]; P=[(0,0),(b,0),(b,c),(b-t,c),(b-t,t),(t,t),(t,h-t),(b-t,h-t),(b-t,h-c),(b,h-c),(b,h),(0,h)]
        sweep([o+ea*p+eb*q for p,q in P],ln*L_,col,lay='S-GORDING',hvy=0.25,lw=0.13)
    S.cnp=c_
    return S
KOL='#f0b5a5'
def STR04():
    sheet('DETAIL SAMBUNGAN BAJA\nTAMPAK DEPAN, SAMPING, ISOMETRI','STR-04','12')
    Y1,Y2=328,188; A1,A2=352,612; B=[22,226,428,630,829]
    panel(22,Y1,A1,582); panel(A1,Y1,A2,582); panel(A2,Y1,829,582)
    for a,b in zip(B[:-1],B[1:]): panel(a,Y2,b,Y1)
    panel(22,52,A1,Y2); panel(A1,52,A2,Y2); panel(A2,52,829,Y2)
    dv=0.125/CA; e=lambda x:SLOPE*abs(x)
    RW=[0.105,0.025,-0.150,-0.245]; PT,PB=0.185,-0.345          # baris baut & tepi pelat ujung (relatif +7,50)
    def atap(v,xa,xb,s=1,z=7):                                  # gording + penutup atap di atas kuda-kuda
        L([v.p(xa,SLOPE*xa+dv+0.135),v.p(xb,SLOPE*xb+dv+0.135)],lw=P5,z=z+1.4,lay='A-ATAP')
    # ------------------------------------------------ D2
    v=V(73,487,100.0); xE=1.80
    P_(v.pts([(-0.125,-0.90),(0.125,-0.90),(0.125,e(0.125)+dv),(-0.125,dv-e(0.125))]),fc=C_BJ,ec=C_BJE,lw=P35,z=5,lay='S-KOLOM')
    for x in (-0.116,0.116): L([v.p(x,-0.90),v.p(x,dv+SLOPE*x)],c=C_BJE,lw=P18,z=5.1,lay='S-KOLOM')
    P_(v.pts([(-0.135,dv-SLOPE*0.135),(0.125,dv+SLOPE*0.125),(0.125,dv+SLOPE*0.125+0.011),(-0.135,dv-SLOPE*0.135+0.011)]),fc=PL,lw=P18,z=6,lay='S-PLAT')
    for y in (-0.305,): R_(v,-0.116,0.116,y-0.005,y+0.005,fc=PL,lw=P13,z=6,lay='S-PLAT')
    putus(v.p(-0.17,0)[0],v.p(0.17,0)[0],v.y(-0.90)); rafel(v,0.141,xE,haunch=(1.5,0.22)); R_(v,0.125,0.141,PB,PT,fc=PL,lw=P25,z=7,lay='S-PLAT')
    for y in RW: baut_sisi(v,0.116,0.141,y)
    putusv(v.p(xE,0)[0],v.y(e(xE)-dv-0.05),v.y(e(xE)+dv+0.05)); atap(v,-0.60*0+0.0-0.32,xE)
    for k in range(9):
        x=(SPAN/2-k*1.2*CA)
        if 0.05<x<xE:
            a=v.p(x,e(x)+dv); cnp(v,x,e(x)+dv,ang=ANG,sg=1)
    x=0.72; cnp(v,x,e(x)+dv,ang=ANG); 
    for x in (0.72,): P_(v.pts([(x-0.05*CA,e(x-0.05*CA)+dv),(x,e(x)+dv),(x-0.004,e(x)+dv+0.05)]),fc=PL,lw=P13,z=7.9,lay='S-PLAT')
    x=-0.02; cnp(v,x-0.05,dv-SLOPE*0.05+0.011,ang=ANG)
    L([v.p(0,-0.98),v.p(0,0.30)],c='#888',lw=P13,ls=DOT,z=8.5,lay='A-GRID'); L([v.p(-0.2,-SLOPE*0.2),v.p(xE+0.05,e(xE+0.05))],c='#888',lw=P13,ls=DOT,z=8.5,lay='A-GRID')
    level(v.p(-0.16,0)[0],v.y(0),'+7,50',side='l',w=14)
    dim(v.p(0.141,PB),v.p(1.641,PB),'1.500 haunch',off=-6.5,side=-1)
    dim(v.p(-0.125,-0.90),v.p(0.125,-0.90),'250',off=-5,side=-1)
    las(*v.p(0.141,0.150),v.p(0.17,0)[0],v.y(0.68),'8',ket='sayap, 2 sisi',both=True)
    c=v.p(1.641,PB); 
    bal(v.p(-0.05,-0.62),(v.p(-0.23,0)[0],v.y(-0.62)),1); bal(v.p(1.25,e(1.25)-0.02),(v.p(1.25,0)[0]-8,v.y(0.90)-6),2); bal(v.p(0.55,e(0.55)-dv-0.07),(v.p(0.62,0)[0],v.y(-0.26)),3); bal(v.p(0.133,-0.32),(v.p(0.24,0)[0]+2,v.y(-0.50)),4); bal(v.p(0.10,-0.15),(v.p(-0.23,0)[0],v.y(-0.17)),5); bal(v.p(-0.06,-0.305),(v.p(-0.23,0)[0],v.y(-0.42)),6); bal(v.p(-0.09,0.115),(v.p(-0.20,0)[0],v.y(0.36)),7); bal(v.p(0.74,e(0.74)+dv+0.09),(v.p(0.62,0)[0]-1,v.y(0.90)-10),8)
    # tampak A-A
    q=V(315,520,200.0); R_(q,-0.0875,0.0875,PB-0.03,PT+0.01,fc='white',ec='none',z=4); R_(q,-0.075,0.075,PB,PT,fc=PLT,lw=P35,z=5,lay='S-PLAT'); zt=e(0.141)+dv; zb=e(0.141)-dv
    for a,b in ((zt-0.0095,zt),(zb,zb+0.0095),(zb-0.22,zb-0.2105)): baja(q.pts([(-0.0625,a),(0.0625,a),(0.0625,b),(-0.0625,b)]),z=6,sp=0.9,lw=P25)
    for a,b in ((zb+0.0095,zt-0.0095),(zb-0.2105,zb)): R_(q,-0.003,0.003,a,b,fc='#a5503f',lw=P18,z=6.1,lay='S-BAJA')
    for y in RW:
        for x in (-0.04,0.04): baut_muka(q,x,y)
    rantai(q,[PB]+RW[::-1]+[PT],-0.075,off=6,u='mm',vert=True); dim(q.p(-0.04,PT),q.p(0.04,PT),'80',off=4.5); dim(q.p(-0.075,PB),q.p(0.075,PB),'150',off=-5,side=-1); ket(q.p(0,0)[0],q.y(PT)+13,'A–A pelat ujung 1 : 5')
    S=iso_sc(az=-62,el=22); S.wf((0,0,-0.62),(0,0,0.095),(1,0,0),0.25,0.125,0.006,0.009,KOL,lay='S-KOLOM')
    S.sweep([(-0.135,-0.07,dv-SLOPE*0.135),(0.125,-0.07,dv+SLOPE*0.125),(0.125,-0.07,dv+SLOPE*0.125+0.011),(-0.135,-0.07,dv-SLOPE*0.135+0.011)],(0,0.14,0),PL,lay='S-PLAT')
    S.sweep([(-0.125,-0.0625,0.095),(-0.116,-0.0625,0.095),(-0.116,-0.0625,dv-SLOPE*0.116),(-0.125,-0.0625,dv-SLOPE*0.125)],(0,0.125,0),KOL,lay='S-KOLOM'); S.sweep([(0.116,-0.0625,0.095),(0.125,-0.0625,0.095),(0.125,-0.0625,dv+SLOPE*0.125),(0.116,-0.0625,dv+SLOPE*0.116)],(0,0.125,0),KOL,lay='S-KOLOM'); S.sweep([(-0.116,-0.003,0.095),(0.116,-0.003,0.095),(0.116,-0.003,dv+SLOPE*0.116),(-0.116,-0.003,dv-SLOPE*0.116)],(0,0.006,0),KOL,lay='S-KOLOM')
    for s in (-1,1): S.box(-0.116,0.116,min(s*0.003,s*0.06),max(s*0.003,s*0.06),-0.31,-0.30,PL,lay='S-PLAT')
    S.box(0.125,0.141,-0.075,0.075,PB,PT,'#93a0b0',lay='S-PLAT'); S.raf(0.141,1.12); S.hau(0.141,1.5*0.62,0.22)
    for y in RW:
        for w in (-0.04,0.04): S.bolt((0.141,w,y),(1,0,0),0.02,L=0.012); S.bolt((0.116,w,y),(-1,0,0),0.02)
    x=0.72; oa=np.array((x,-0.30,e(x)+dv)); ea=(CA,0,SA); eb=(-SA,0,CA); S.cnp(oa,ea,eb,0.60); S.sweep([(x-0.05*CA,-0.06,e(x-0.05*CA)+dv+0.0005),(x,-0.06,e(x)+dv+0.0005),(x-0.005*SA,-0.06,e(x)+dv+0.005),(x-0.05*CA,-0.06,e(x-0.05*CA)+dv+0.005)],(0,0.12,0),PL,lay='S-PLAT'); S.sweep([(x-0.005,-0.06,e(x)+dv),(x,-0.06,e(x)+dv),(x-0.05*SA,-0.06,e(x)+dv+0.05*CA),(x-0.05*SA-0.005,-0.06,e(x)+dv+0.05*CA)],(0,0.12,0),PL,lay='S-PLAT')
    S.draw(141,396,80); ket(222,362,'isometri')
    daftar(251,430,['K1 kolom WF 250×125×6×9','KK1 kuda-kuda WF 250×125×6×9','haunch: WF 250 dibelah, L 1.500 [STD]','pelat ujung 530×150×16','8 baut M20 A325 [STD]','pengaku kolom PL 10, 2 sisi','pelat tutup PL 10 [STD]','gording + siku, lihat D5'],99)
    judul(26,Y1+10.5,'D2','SAMBUNGAN TEPI (EAVE) + HAUNCH','1 : 10',100,(0.5,0.1),f=F4,xb=250)
    # ------------------------------------------------ D4
    v=V(482,487,100.0); xE=1.16
    P_(v.pts([(-0.125,-0.78),(0.125,-0.78),(0.125,0.172),(-0.125,0.172)]),fc=C_BJ,ec=C_BJE,lw=P35,z=5,lay='S-KOLOM')
    for x in (-0.116,0.116): L([v.p(x,-0.78),v.p(x,0.172)],c=C_BJE,lw=P18,z=5.1,lay='S-KOLOM')
    R_(v,-0.15,0.15,0.172,0.184,fc=PL,lw=P18,z=7,lay='S-PLAT'); R_(v,-0.116,0.116,-0.31,-0.30,fc=PL,lw=P13,z=6,lay='S-PLAT'); putus(v.p(-0.17,0)[0],v.p(0.17,0)[0],v.y(-0.78))
    for s in (-1,1):
        rafel(v,s*0.139,s*xE,haunch=(0.97,0.22*0.97/1.5*1.545)); R_(v,min(s*0.125,s*0.139),max(s*0.125,s*0.139),PB,0.166,fc=PL,lw=P25,z=7,lay='S-PLAT')
        for y in (0.095,-0.245): baut_sisi(v,min(s*0.116,s*0.139),max(s*0.116,s*0.139),y) if s>0 else baut_sisi(v,-0.139,-0.116,y)
        putusv(v.p(s*xE,0)[0],v.y(e(xE)-dv-0.05),v.y(e(xE)+dv+0.05)); L([v.p(s*0.30,e(0.30)+dv+0.135),v.p(s*xE,e(xE)+dv+0.135)],lw=P5,z=8.4,lay='A-ATAP')
        for x in (0.46,): a=ANG if s>0 else -ANG; cnp(v,s*x,e(x)+dv,ang=a,sg=s)
        P_(v.pts([(s*0.085,0.40),(s*0.085,0.20),(s*0.36,0.20),(s*0.36,0.42),(s*0.44,0.44)]),fc='none',ec=BLU,lw=P5,z=8.3,lay='A-TALANG') if 0 else L(v.pts([(s*0.080,0.42),(s*0.080,0.215),(s*0.33,0.215),(s*0.33,0.385),(s*0.42,0.41)]),c=BLU,lw=P5,z=8.3,lay='A-TALANG'); fill(v.pts([(s*0.082,0.217),(s*0.328,0.217),(s*0.328,0.26),(s*0.082,0.26)]),'#d6e6f5',z=8.1,lay='HATCH-AIR')
    bata(v.pts([(-0.075,0.184),(0.075,0.184),(0.075,0.72),(-0.075,0.72)]),h=5,w=15,z=8.5,lw=P35); putus(v.p(-0.12,0)[0],v.p(0.12,0)[0],v.y(0.72),z=10)
    for x in (0.165,0.225): L([v.p(x,-0.60),v.p(x,0.215)],c=BLU,lw=P18,ls=(0,(4,2)),z=7.6,lay='A-TALANG')
    L([v.p(0,-0.86),v.p(0,0.80)],c='#888',lw=P13,ls=DOT,z=10,lay='A-GRID'); level(v.p(-0.20,0)[0],v.y(-0.42),'+7,50',side='l',w=14) if False else None
    dim(v.p(-0.125,-0.78),v.p(0.125,-0.78),'250',off=-5,side=-1); dim(v.p(0.139,PB),v.p(1.109,PB),'970*',off=-6.5,side=-1) if False else None
    bal(v.p(0.05,-0.55),(v.p(0.36,0)[0],v.y(-0.62)),1); bal(v.p(-0.85,e(0.85)),(v.p(-0.80,0)[0],v.y(-0.08)),2); bal(v.p(0.132,-0.32),(v.p(0.36,0)[0],v.y(-0.42)),3); bal(v.p(0.15,-0.245),(v.p(0.60,0)[0],v.y(-0.27)),4); bal(v.p(0.10,0.178),(v.p(0.78,0)[0],v.y(0.66)),5) if False else bal(v.p(-0.14,0.178),(v.p(-0.55,0)[0],v.y(0.62)),5); bal(v.p(0.31,0.24),(v.p(0.42,0)[0],v.y(0.80)),6); bal(v.p(0.04,0.60),(v.p(0.24,0)[0],v.y(0.80)),7); bal(v.p(-0.06,-0.305),(v.p(-0.30,0)[0],v.y(-0.42)),8)
    las(*v.p(0.139,e(0.139)+dv-0.005),v.p(0.60,0)[0],v.y(0.80),'6',ket='keliling',both=True,keliling=False) if False else None
    S=iso_sc(az=-58,el=24); S.wf((0,0,-0.60),(0,0,0.172),(1,0,0),0.25,0.125,0.006,0.009,KOL,lay='S-KOLOM'); S.box(-0.15,0.15,-0.075,0.075,0.172,0.184,'#93a0b0',lay='S-PLAT')
    for s in (-1,1):
        S.box(min(s*0.125,s*0.139),max(s*0.125,s*0.139),-0.075,0.075,PB,0.166,'#93a0b0',lay='S-PLAT'); S.raf(s*0.139,s*0.80); S.hau(s*0.139,0.62,0.22,s=s)
        for y in (0.095,-0.245):
            for w in (-0.04,0.04): S.bolt((s*0.139,w,y),(s,0,0),0.02,L=0.012)
        for t in (-1,1): S.box(-0.116,0.116,min(t*0.003,t*0.06),max(t*0.003,t*0.06),-0.31,-0.30,PL,lay='S-PLAT') if s>0 else None
    S.box(-0.075,0.075,0.10,0.42,-0.60,0.55,'#efd9ae',lw=0.13,ec='#8a6a35',hvy=0.25,lay='A-FIREWALL')
    for k in range(12):
        z=-0.60+0.1*k; 
        if k: S.seg((0.0752,0.10,z),(0.0752,0.42,z),'#8a6a35',0.13,lay='A-FIREWALL'); S.seg((-0.075,0.0998,z),(0.075,0.0998,z),'#8a6a35',0.13,lay='A-FIREWALL')
        for w in (0.16,0.32) if k%2 else (0.24,): S.seg((0.0752,w,z),(0.0752,w,min(z+0.1,0.55)),'#8a6a35',0.13,lay='A-FIREWALL') if z<0.5 else None
    S.draw(411,394,74); ket(452,352,'isometri')
    daftar(508,410,['K1 kolom tengah WF 250×125×6×9','KK1 dua sisi + haunch L 1.500','pelat ujung 510×150×14, dua sisi','4 M20 A325 tiap sisi [STD]','pelat tutup 300×150×12','talang BJLS 0,5 dibelah firewall (asumsi)','firewall bata + parapet (ARS-01)','pengaku kolom PL 10, 2 sisi'],103)
    judul(A1+4,Y1+10.5,'D4','KOLOM TENGAH + 2 KUDA-KUDA','1 : 10',f=F4)
    # ------------------------------------------------ D3 bubungan
    v=V(720,541,100.0); er=lambda x:-SLOPE*abs(x)
    for s in (-1,1):
        rafel(v,s*0.012,s*0.98,sg=-1); R_(v,min(0,s*0.012),max(0,s*0.012),-0.165,0.150,fc=PL,lw=P25,z=7,lay='S-PLAT'); putusv(v.p(s*0.98,0)[0],v.y(er(0.98)-dv-0.05),v.y(er(0.98)+dv+0.05))
        for x in (0.15,0.72): cnp(v,s*x,er(x)+dv,ang=-s*ANG,sg=s)
        L([v.p(0,dv+0.137),v.p(s*0.98,er(0.98)+dv+0.137)],lw=P5,z=8.4,lay='A-ATAP')
    for y in (0.075,-0.075): baut_sisi(v,-0.012,0.012,y,d=0.016)
    L(v.pts([(-0.26,er(0.26)+dv+0.150),(-0.03,dv+0.185),(0,dv+0.20),(0.03,dv+0.185),(0.26,er(0.26)+dv+0.150)]),c='#2f4f6b',lw=P5,z=8.6,lay='A-NOK')
    L([v.p(0,-0.24),v.p(0,0.38)],c='#888',lw=P13,ls=DOT,z=9.5,lay='A-GRID'); level(v.p(-0.62,0)[0]-14,v.y(0.0)+26,'+10,83',side='r') if False else None
    dim(v.p(0,-0.165),v.p(0.72,-0.165),'720',off=-22,side=-1) if False else None
    bal(v.p(-0.62,er(0.62)-0.02),(v.p(-0.62,0)[0],v.y(-0.46)),1); bal(v.p(0.006,-0.15),(v.p(0.16,0)[0],v.y(-0.33)),2); bal(v.p(-0.02,-0.075),(v.p(-0.16,0)[0],v.y(-0.33)),3); bal(v.p(0.75,er(0.75)+dv+0.10),(v.p(0.80,0)[0],v.y(0.31)),4); bal(v.p(0.17,er(0.17)+dv+0.175),(v.p(0.30,0)[0],v.y(0.35)),5)
    q=V(778,455,200.0); R_(q,-0.075,0.075,-0.165,0.150,fc=PLT,lw=P35,z=5,lay='S-PLAT')
    for a,b in ((dv-0.0095,dv),(-dv,-dv+0.0095)): baja(q.pts([(-0.0625,a),(0.0625,a),(0.0625,b),(-0.0625,b)]),z=6,sp=0.9,lw=P25)
    R_(q,-0.003,0.003,-dv+0.0095,dv-0.0095,fc='#a5503f',lw=P18,z=6.1,lay='S-BAJA')
    for y in (0.075,-0.075):
        for x in (-0.04,0.04): baut_muka(q,x,y,d=0.016)
    rantai(q,[-0.165,-0.075,0.075,0.150],-0.075,off=5.5,u='mm',vert=True); dim(q.p(-0.04,0.150),q.p(0.04,0.150),'80',off=4.5); dim(q.p(-0.075,-0.165),q.p(0.075,-0.165),'150',off=-5,side=-1); ket(q.p(0,0)[0],q.y(0.150)+13,'pelat ujung 1 : 5')
    S=iso_sc(az=-60,el=26)
    for s in (-1,1):
        S.raf(s*0.012,s*0.62,sg=-1); S.box(min(0,s*0.012),max(0,s*0.012),-0.075,0.075,-0.165,0.150,'#93a0b0',lay='S-PLAT')
        for y in (0.075,-0.075):
            for w in (-0.04,0.04): S.bolt((s*0.012,w,y),(s,0,0),0.016,L=0.01)
        x=0.40; S.cnp((s*x,-0.26,er(x)+dv),(s*CA,0,-SA),(s*SA,0,CA),0.52)
    S.draw(675,404,100); ket(655,362,'isometri')
    daftar(742,409,['KK1 WF 250×125×6×9','pelat ujung 2 × 12, 315×150','4 M16 A325 [STD]','gording, pertama 150 dari as','nok galvalume + seal'],85)
    judul(A2+4,Y1+10.5,'D3','SAMBUNGAN BUBUNGAN (RIDGE)','1 : 10',f=F4)
    # ------------------------------------------------ D1 base plate
    v=V(60,262,100.0)
    def pd(v,hw,seed,sisi):
        beton(v.pts([(-hw,-0.42),(hw,-0.42),(hw,0),(-hw,0)]),seed=seed,sp=2.0,edge=False)
        for a_,b_ in (((-hw,-0.42),(-hw,0)),((-hw,0),(hw,0)),((hw,0),(hw,-0.42))): L([v.p(*a_),v.p(*b_)],lw=P5,z=5.6,lay='S-PEDESTAL')
        putus(v.p(-hw-0.03,0)[0],v.p(hw+0.03,0)[0],v.y(-0.42),amp=1.6); g_=0.215 if not sisi else 0.165; w=0.175 if not sisi else 0.125; P_(v.pts([(-g_,0),(g_,0),(g_-0.02,0.03),(-g_+0.02,0.03)]),fc='#c4c4be',lw=P18,z=6,lay='S-GROUT'); R_(v,-w,w,0.03,0.046,fc=PL,lw=P25,z=6.5,lay='S-PLAT')
    pd(v,0.30,101,0); R_(v,-0.125,0.125,0.046,0.50,fc=C_BJ,ec=C_BJE,lw=P35,z=6,lay='S-KOLOM'); putus(v.p(-0.16,0)[0],v.p(0.16,0)[0],v.y(0.50),amp=1.6)
    w=V(134,262,100.0); pd(w,0.20,102,1); R_(w,-0.0625,0.0625,0.046,0.50,fc=C_BJ,ec=C_BJE,lw=P35,z=6,lay='S-KOLOM'); putus(w.p(-0.10,0)[0],w.p(0.10,0)[0],w.y(0.50),amp=1.6)
    for s in (-1,1):
        L([v.p(s*0.116,0.046),v.p(s*0.116,0.50)],c=C_BJE,lw=P18,z=6.1,lay='S-KOLOM'); L([w.p(s*0.003,0.046),w.p(s*0.003,0.50)],c=C_BJE,lw=P13,ls=(0,(4,2)),z=6.1,lay='S-KOLOM')
        for o,x in ((v,s*ANGK[0]),(w,s*ANGK[1])):
            L([o.p(x,0.105),o.p(x,-0.415)],c='#2f3947',lw=1.0*MM,z=7,lay='S-ANGKUR'); [R_(o,x-0.0165,x+0.0165,a,a+0.016,fc='#59626f',lw=P09,z=7.3,lay='S-BAUT') for a in (0.050,0.069)]
    dim(v.p(-0.12,0.046),v.p(0.12,0.046),'240',off=-52,side=-1) if False else None
    dim(v.p(-0.30,-0.42),v.p(0.30,-0.42),'600',off=-4.5,side=-1); dim(w.p(-0.20,-0.42),w.p(0.20,-0.42),'400',off=-4.5,side=-1)
    ket(v.p(0,0)[0],Y1-5,'depan'); ket(w.p(0,0)[0],Y1-5,'samping'); ket(191,Y1-5,'isometri')
    las(*w.p(0.0625,0.048),w.p(0.115,0)[0],w.y(0.27),'6',keliling=True)
    bal(v.p(0.05,0.36),(v.p(0.23,0)[0],v.y(0.40)),1); bal(v.p(-0.16,0.038),(v.p(-0.25,0)[0],v.y(0.20)),2); bal(v.p(0.20,0.012),(v.p(0.27,0)[0],v.y(0.13)),3); bal(v.p(-0.12,-0.25),(v.p(-0.22,0)[0],v.y(-0.20)),4)
    S=iso_sc(az=-52,el=28); S.box(-0.3,0.3,-0.2,0.2,-0.30,0,BTN,tex=('beton',2.0),lay='S-PEDESTAL'); S.box(-0.2,0.2,-0.15,0.15,0,0.03,'#b9b9b2',lay='S-GROUT'); S.box(-0.175,0.175,-0.125,0.125,0.03,0.046,'#93a0b0',lay='S-PLAT'); S.wf((0,0,0.046),(0,0,0.46),(1,0,0),0.25,0.125,0.006,0.009,KOL,lay='S-KOLOM')
    for x in (-ANGK[0],ANGK[0]):
        for y in (-ANGK[1],ANGK[1]): S.bolt((x,y,0.046),(0,0,1),0.019); S.bolt((x,y,0.062),(0,0,1),0.019,L=0.03,wash=False)
    S.draw(192,266,86)
    y=daftar(80,212.5-1,['K1 WF 250×125×6×9','base plate 350×250×16','grout non-susut t 30','4 M19 L 500, 240 × 170 [STD]'],146,cols=2)
    judul(26,Y2+10.5,'D1','BASE PLATE','1 : 10',f=F4)
    # ------------------------------------------------ D5 gording
    v=V(278,292,200.0); 
    R_(v,-0.19,0.19,-0.085,0,fc=C_BJ,ec=C_BJE,lw=P35,z=5,lay='S-KUDA-KUDA'); L([v.p(-0.19,-0.009),v.p(0.19,-0.009)],c=C_BJE,lw=P18,z=5.2,lay='S-KUDA-KUDA')
    putus(v.p(-0.21,0)[0],v.p(0.21,0)[0],v.y(-0.085),amp=1.6); [putusv(v.p(s*0.19,0)[0],v.y(-0.095),v.y(0.012),amp=1.6) for s in (-1,1)]
    P_(v.pts([(-0.05,0),(0,0),(0,0.05),(-0.005,0.05),(-0.005,0.005),(-0.05,0.005)]),fc=PL,lw=P18,z=8.1,lay='S-PLAT'); cnp(v,0,0.0,k=1.4); baut_sisi(v,-0.005,0.0025,0.030,d=0.012)
    P_(v.pts([(-0.050,0),(-0.057,0),(-0.050,0.006)]),fc=INK,lw=P09,z=8.3,lay='S-LAS')
    def seng(v,x0,x1,y,p=0.10,h=0.012): 
        P=[];x=x0
        while x<x1-1e-9: P+=[(x,y),(x+p*0.55,y),(x+p*0.65,y+h),(x+p*0.90,y+h)]; x+=p
        L(v.pts([q for q in P if q[0]<=x1]+[(x1,y)]),c='#2f4f6b',lw=P35,z=8.6,lay='A-ATAP')
    L([v.p(-0.19,0.127),v.p(0.19,0.127)],c='#2f4f6b',lw=P5,z=8.6,lay='A-ATAP')
    w=V(278,234,200.0); d_=0.125
    baja(w.pts([(-0.0625,-0.009),(0.0625,-0.009),(0.0625,0),(-0.0625,0)]),z=6,sp=0.9,lw=P35); R_(w,-0.003,0.003,-0.07,-0.009,fc='#a5503f',lw=P25,z=6,lay='S-BAJA'); putus(w.p(-0.05,0)[0],w.p(0.05,0)[0],w.y(-0.07),amp=1.6)
    R_(w,-0.21,0.21,0,0.125,fc='#dfe4ea',lw=P35,z=7,lay='S-GORDING'); [L([w.p(-0.21,a),w.p(0.21,a)],c='#555',lw=P13,z=7.1,lay='S-GORDING') for a in (0.0025,0.1225,)]; R_(w,-0.06,0.06,0,0.05,fc='none',ec=INK,lw=P18,ls=(0,(4,2)),z=7.3,lay='S-PLAT'); [baut_muka(w,x,0.030,d=0.012) for x in (-0.035,0.035)]
    [putusv(w.p(s*0.21,0)[0],w.y(-0.012),w.y(0.137),amp=1.6) for s in (-1,1)]; seng(w,-0.21,0.21,0.127)
    dim(w.p(-0.035,0),w.p(0.035,0),'70',off=-14.5,side=-1,ext=False) if False else None; dim(w.p(-0.06,0.127),w.p(0.06,0.127),'120 siku',off=4.5); dim(v.p(-0.05,0),v.p(-0.05,0.05),'50',off=8,side=1)
    T(231,Y1-5,'samping',f=F25,bold=True,c='#444'); T(231,w.y(0.165),'depan',f=F25,bold=True,c='#444'); ket(382,Y1-5,'isometri')
    bal(v.p(0.12,-0.05),(v.p(0.13,0)[0]+5,v.y(-0.075)),1) if False else bal(v.p(-0.10,-0.05),(v.p(-0.15,0)[0],v.y(-0.045)),1); bal(v.p(0.048,0.115),(v.p(0.10,0)[0],v.y(0.085)),2); bal(v.p(-0.025,0.003),(v.p(-0.12,0)[0],v.y(0.085)),3); bal(v.p(0.012,0.030),(v.p(0.10,0)[0],v.y(0.03)),4); bal(v.p(0.15,0.127),(v.p(0.10,0)[0],v.y(0.152)),5)
    S=iso_sc(az=-48,el=26); S.wf((-0.26,0,-0.125),(0.26,0,-0.125),(0,0,1),0.25,0.125,0.006,0.009,KOL,lay='S-KUDA-KUDA'); S.cnp((0,-0.24,0),(1,0,0),(0,0,1),0.48); S.box(-0.05,0,-0.06,0.06,0.0003,0.005,'#93a0b0',lay='S-PLAT'); S.box(-0.005,-0.0002,-0.06,0.06,0.005,0.05,'#93a0b0',lay='S-PLAT')
    for y in (-0.035,0.035): S.bolt((-0.005,y,0.030),(-1,0,0),0.012,L=0.0)
    S.weldb((-0.05,-0.06,0),(-0.05,0.06,0),(-1,0,0),(0,0,1),0.006)
    S2=S; S.draw(268,213+0,0.01) if False else None
    daftar(332,241,['KK1 WF 250×125×6×9','gording CNP 125×50×20×2,0 @1,20','siku L 50×50×5, L 120, las sudut 4','2 baut M12','galvalume 0,40 + sekrup'],95,gap=0.8)
    S.draw(381,287,132)
    judul(B[1]+4,Y2+10.5,'D5','GORDING – KUDA-KUDA','1 : 5',f=F4)
    # ------------------------------------------------ D8 leger
    v=V(462,276,200.0)
    R_(v,-0.10,0,-0.14,0.17,fc=C_BJ,ec=C_BJE,lw=P35,z=5,lay='S-KOLOM'); L([v.p(-0.009,-0.14),v.p(-0.009,0.17)],c=C_BJE,lw=P18,z=5.1,lay='S-KOLOM'); putusv(v.p(-0.10,0)[0],v.y(-0.15),v.y(0.18),amp=1.6); [putus(v.p(-0.11,0)[0],v.p(0.02,0)[0],v.y(a),amp=1.6) for a in (-0.14,0.17)]
    P_(v.pts([(0,0),(0.06,0),(0.06,-0.006),(0.006,-0.006),(0.006,-0.06),(0,-0.06)]),fc=PL,lw=P18,z=8,lay='S-PLAT'); cnp(v,0.008,0.0,k=1.4); baut_sisi(v,-0.006,0.0025,0.036,d=0.012,ax='y'); P_(v.pts([(0,-0.06),(0,-0.067),(0.006,-0.06)]),fc=INK,lw=P09,z=8.3,lay='S-LAS')
    L([v.p(0.0605,-0.14),v.p(0.0605,0.17)],c='#2f4f6b',lw=P5,z=8.6,lay='A-DINDING')
    w=V(528,276,200.0); R_(w,-0.0625,0.0625,-0.14,0.17,fc=C_BJ,ec=C_BJE,lw=P35,z=5,lay='S-KOLOM'); [putus(w.p(-0.085,0)[0],w.p(0.085,0)[0],w.y(a),amp=1.6) for a in (-0.14,0.17)]; R_(w,-0.05,0.05,-0.06,0,fc=PLT,lw=P25,z=6,lay='S-PLAT'); R_(w,-0.13,0.13,0,0.125,fc='#dfe4ea',lw=P35,z=7,lay='S-GORDING'); [L([w.p(-0.13,a),w.p(0.13,a)],c='#555',lw=P13,z=7.1,lay='S-GORDING') for a in (0.02,0.105)]; [putusv(w.p(s*0.13,0)[0],w.y(-0.012),w.y(0.137),amp=1.6) for s in (-1,1)]
    for x in (-0.03,0.03): baut_sisi(w,-0.006,0.0025,x,d=0.012,ax='y')
    ket(v.p(0,0)[0],Y1-5,'potongan'); ket(w.p(0,0)[0],Y1-5,'tampak luar'); dim(w.p(-0.03,-0.06),w.p(0.03,-0.06),'60',off=-4,side=-1); dim(w.p(-0.13,0),w.p(-0.13,0.125),'125',off=4.5)
    bal(v.p(-0.05,0.10),(v.p(-0.05,0)[0],v.y(0.05)),1); bal(v.p(0.040,0.112),(v.p(0.10,0)[0],v.y(0.15)),2); bal(v.p(0.003,-0.045),(v.p(-0.05,0)[0],v.y(-0.075)),3); bal(v.p(0.036,-0.013),(v.p(0.10,0)[0],v.y(-0.055)),4); bal(v.p(0.0605,-0.11),(v.p(0.10,0)[0],v.y(-0.125)),5)
    S=iso_sc(az=-40,el=24); S.wf((-0.125,0,-0.17),(-0.125,0,0.22),(1,0,0),0.25,0.125,0.006,0.009,KOL,lay='S-KOLOM'); S.box(0,0.006,-0.05,0.05,-0.06,0,'#93a0b0',lay='S-PLAT'); S.box(0.006,0.06,-0.05,0.05,-0.006,0,'#93a0b0',lay='S-PLAT'); S.cnp((0.008,-0.26,0.0004),(1,0,0),(0,0,1),0.52)
    for y in (-0.03,0.03): S.bolt((0.036,y,-0.006),(0,0,-1),0.012)
    S.draw(592,281,112); ket(592,Y1-5,'isometri')
    daftar(503,233,['K1 WF 250×125×6×9','leger CNP 125×50×20×2,0 + isian Ø10','siku L 60×60×6, L 100, las sudut 4','2 baut M12','seng 0,35 + sekrup roofing'],124,gap=0.6)
    judul(B[2]+4,Y2+10.5,'D8','LEGER – KOLOM','1 : 5',f=F4)
    # ------------------------------------------------ D7 trekstang
    v=V(692,284,200.0); 
    for x in (-0.20,0.16): cnp(v,x,-0.0625,k=1.4); [R_(v,x+a,x+b,-0.010,0.010,fc='#59626f',lw=P09,z=9,lay='S-BAUT') for a,b in ((-0.015,-0.003),(0.005,0.017))]; [R_(v,x+a,x+b,-0.014,0.014,fc='#c5cbd4',lw=P09,z=8.9,lay='S-BAUT') for a,b in ((-0.003,0),(0.0028,0.005))]
    for a,b in ((-0.27,-0.02),(0.02,0.27)): R_(v,a,b,-0.006,0.006,fc='#7d8794',lw=P18,z=8.5,lay='S-TREKSTANG')
    putusv(v.p(-0.02,0)[0],v.y(-0.022),v.y(0.022),amp=1.4); putusv(v.p(0.02,0)[0],v.y(-0.022),v.y(0.022),amp=1.4); L([v.p(-0.25,0.0645),v.p(0.25,0.0645)],c='#2f4f6b',lw=P5,z=8.6,lay='A-ATAP')
    dim(v.p(-0.20,-0.0625),v.p(0.16,-0.0625),'1.200 (jarak gording)',off=-7,side=-1)
    w=V(791,284,200.0); R_(w,-0.10,0.10,-0.0625,0.0625,fc='#dfe4ea',lw=P35,z=7,lay='S-GORDING'); [putusv(w.p(s*0.10,0)[0],w.y(-0.075),w.y(0.075),amp=1.6) for s in (-1,1)]; [baut_muka(w,x,0,d=0.012) for x in (-0.025,0.025)]; dim(w.p(-0.025,-0.0625),w.p(0.025,-0.0625),'50',off=-5,side=-1)
    ket(v.p(0,0)[0],Y1-5,'samping (searah kemiringan)'); ket(w.p(0,0)[0],Y1-5,'depan')
    bal(v.p(0.09,0),(v.p(0.09,0)[0],v.y(0.135)),1); bal(v.p(-0.165,0.0615),(v.p(-0.12,0)[0],v.y(0.135)),2); bal(v.p(-0.189,0.004),(v.p(-0.07,0)[0],v.y(0.045)),3)
    S=iso_sc(az=-50,el=26); S.cnp((-0.22,-0.26,-0.0625),(1,0,0),(0,0,1),0.52); S.cnp((0.22,-0.26,-0.0625),(1,0,0),(0,0,1),0.52)
    for y0,a,b in ((0.03,-0.42,0.26),(-0.03,0.17,0.45)): S.rod((a,y0,0),(b,y0,0),0.012,'#7d8794',n=8,lay='S-TREKSTANG',hvy=0.18,lw=0.09)
    for x in (-0.22,0.22): S.bolt((x,0.03,0),(-1,0,0),0.012); S.bolt((x+0.0025,0.03,0),(1,0,0),0.012)
    S.bolt((0.22,-0.03,0),(-1,0,0),0.012); S.bolt((0.2225,-0.03,0),(1,0,0),0.012); S.draw(681,235,96)
    daftar(738,248,['trekstang Ø12, ulir + mur 2 sisi','gording CNP 125×50×20×2,0, lubang Ø14','mur + ring tiap gording, selang-seling 50 mm [STD]'],88,gap=0.8)
    judul(B[3]+4,Y2+10.5,'D7','TREKSTANG','1 : 5',f=F4)
    # ------------------------------------------------ D6 ikatan angin
    v=V(56,128,100.0); al=math.atan2(BAY,SPAN/2/CA); ux,uy=math.cos(al),math.sin(al)
    R_(v,-0.0625+0,0.0625,-0.42,0.46,fc=C_BJ,ec=C_BJE,lw=P35,z=5,lay='S-KUDA-KUDA') if False else None
    # denah: kuda-kuda mendatar, batang menyerong ke atas
    v=V(42,108,100.0); R_(v,-0.14,1.18,-0.0625,0.0625,fc=C_BJ,ec=C_BJE,lw=P35,z=5,lay='S-KUDA-KUDA'); L([v.p(-0.14,0.003),v.p(1.18,0.003)],c=C_BJE,lw=P13,ls=(0,(4,2)),z=5.1,lay='S-KUDA-KUDA'); L([v.p(-0.14,-0.003),v.p(1.18,-0.003)],c=C_BJE,lw=P13,ls=(0,(4,2)),z=5.1,lay='S-KUDA-KUDA'); [putusv(v.p(x,0)[0],v.y(-0.09),v.y(0.09)) for x in (-0.14,1.18)]
    P_(v.pts([(0.02,0.003),(0.30,0.003),(0.30,0.09),(0.20,0.17),(0.12,0.17),(0.02,0.07)]),fc=PLT,lw=P25,z=5.6,lay='S-PLAT')
    def batang(a,b,w,fc,z,lw=P18): n_=(-uy*w/2,ux*w/2); P_(v.pts([(0.16+ux*a+n_[0],0.10+uy*a+n_[1]),(0.16+ux*b+n_[0],0.10+uy*b+n_[1]),(0.16+ux*b-n_[0],0.10+uy*b-n_[1]),(0.16+ux*a-n_[0],0.10+uy*a-n_[1])]),fc=fc,lw=lw,z=z,lay='S-IKATAN-ANGIN')
    batang(-0.035,0.14,0.05,'#aeb8c4',6); batang(0.10,0.46,0.016,'#7d8794',6.2); batang(0.62,1.02,0.016,'#7d8794',6.2); batang(0.44,0.64,0.034,'#93a0b0',6.4); batang(0.49,0.59,0.018,'white',6.5); batang(0.47,0.50,0.012,'#7d8794',6.6); batang(0.58,0.61,0.012,'#7d8794',6.6); baut_muka(v,0.16,0.10,d=0.016)
    c=v.p(0.16+ux*1.02,0.10+uy*1.02); L([(c[0]-3*uy-1,c[1]+3*ux),(c[0]+3*uy-1,c[1]-3*ux)],lw=P25,z=9)
    ket(v.p(0.55,0)[0],Y2-5,'tampak atas'); 
    w=V(188,142,200.0); 
    for a,b in ((-0.125,-0.116),(0.116,0.125)): baja(w.pts([(-0.0625,a),(0.0625,a),(0.0625,b),(-0.0625,b)]),z=6,sp=0.9,lw=P25)
    R_(w,-0.003,0.003,-0.116,0.116,fc='#a5503f',lw=P25,z=6,lay='S-BAJA'); R_(w,0.003,0.115,0.030,0.038,fc=PL,lw=P18,z=6.2,lay='S-PLAT'); P_(w.pts([(0.003,0.030),(0.009,0.030),(0.003,0.024)]),fc=INK,lw=P09,z=6.4,lay='S-LAS'); P_(w.pts([(0.003,0.038),(0.009,0.038),(0.003,0.044)]),fc=INK,lw=P09,z=6.4,lay='S-LAS'); R_(w,0.070,0.135,0.038,0.046,fc='#aeb8c4',lw=P18,z=6.3,lay='S-IKATAN-ANGIN'); baut_sisi(w,0.030,0.046,0.095,d=0.016,ax='y')
    ket(w.p(0.02,0)[0],Y2-5,'potongan 1 : 5')
    bal(v.p(0.95,-0.03),(v.p(1.02,0)[0],v.y(-0.15)),1); bal(v.p(0.27,0.04),(v.p(0.36,0)[0],v.y(-0.15)),2); bal(v.p(0.16+ux*0.30,0.10+uy*0.30),(v.p(0.60,0)[0],v.y(0.13)),3); bal(v.p(0.16+ux*0.54,0.10+uy*0.54),(v.p(0.50,0)[0],v.y(0.62)),4); bal(v.p(0.16,0.10),(v.p(0.03,0)[0],v.y(0.30)),5)
    S=iso_sc(az=-58,el=30); S.wf((-0.12,0,0),(0.80,0,0),(0,0,1),0.25,0.125,0.006,0.009,KOL,lay='S-KUDA-KUDA'); m_=-1
    S.prism([(0.02,-0.003),(0.02,-0.07),(0.12,-0.17),(0.20,-0.17),(0.30,-0.09),(0.30,-0.003)],((0,0,0.030),(1,0,0),(0,1,0)),0.008,'#93a0b0',lay='S-PLAT')
    pz=0.046; p0=np.array((0.16,-0.10,pz)); d3=np.array((ux,-uy,0)); n3=np.array((uy,ux,0))
    S.sweep([p0+d3*a+n3*b+np.array((0,0,-0.008)) for a,b in ((-0.035,-0.025),(0.14,-0.025),(0.14,0.025),(-0.035,0.025))],(0,0,0.008),'#c2cad4',lay='S-IKATAN-ANGIN')
    o_=np.array((0,0,0.004)); S.rod(p0+d3*0.10+o_,p0+d3*0.46+o_,0.016,'#7d8794',n=8,lay='S-IKATAN-ANGIN',hvy=0.18,lw=0.09); S.rod(p0+d3*0.62+o_,p0+d3*0.80+o_,0.016,'#7d8794',n=8,lay='S-IKATAN-ANGIN',hvy=0.18,lw=0.09)
    for t in (-1,1): S.sweep([p0+o_+d3*a+n3*(t*0.013+b)+np.array((0,0,-0.006)) for a,b in ((0.45,-0.004),(0.63,-0.004),(0.63,0.004),(0.45,0.004))],(0,0,0.012),'#93a0b0',lay='S-IKATAN-ANGIN')
    for a in (0.445,0.615): S.rod(p0+o_+d3*a,p0+o_+d3*(a+0.025),0.034,'#93a0b0',n=8,lay='S-IKATAN-ANGIN',hvy=0.18,lw=0.09)
    S.bolt((0.16,-0.10,pz),(0,0,1),0.016,L=0.01); S.draw(132,73.5,1) if False else None
    S.draw(248,140,142); ket(292,Y2-5,'isometri')
    daftar(104,75,['KK1 WF 250×125×6×9','pelat buhul t 8, las sudut 6 ke badan','batang Ø16, ulir di turnbuckle','turnbuckle M16, kencangkan sampai lurus','1 M16 + pelat ujung 60×8 [STD]'],244,cols=2)
    judul(26,62,'D6','IKATAN ANGIN','1 : 10',f=F4)
    # ------------------------------------------------ tabel + isometri D6 + simbol
    rows=[('Detail','Baut / angkur','Pelat (mm)','Las sudut (mm)'),('D1 base plate','4 M19, L 500','350×250×16','6 keliling'),('D2 tepi + haunch','8 M20 A325','ujung 530×150×16, pengaku 10','8 sayap, 6 badan'),('D3 bubungan','4 M16 A325','2 × (315×150×12)','6 keliling'),
          ('D4 kolom tengah','2 × 4 M20 A325','ujung 510×150×14, tutup 12','6 keliling'),('D5 gording','2 M12','L 50×50×5, L 120','4'),('D6 ikatan angin','1 M16','buhul 8, pelat ujung 60×8','6'),('D7 trekstang','mur M12 2 sisi','—','—'),('D8 leger','2 M12','L 60×60×6, L 100','4')]
    y=tabel(A1+4,Y2-3,'TABEL BAUT, PELAT & LAS — semua ukuran sambungan [STD]',rows,[50,50,98,54],rh=7.2)
    yy=y-7; o=A1+4; T(o,yy,'SIMBOL',f=F35,bold=True); yy-=9.5
    las(o+1,yy-3,o+7,yy+1.0,'6'); T(o+26,yy,'las sudut kaki 6 mm'); las(o+86,yy-3,o+92,yy+1.0,'6',both=True); T(o+111,yy,'dua sisi'); las(o+150,yy-3,o+156,yy+1.0,'6',keliling=True); T(o+175,yy,'keliling'); yy-=13
    baut_muka(V(o+5,yy,170.0),0,0,d=0.02); T(o+12,yy,'baut (muka)'); baut_sisi(V(o+64,yy,170.0),-0.012,0.012,0,d=0.02); T(o+73,yy,'baut (samping)')
    q_=[(o+126,yy-2.2),(o+139,yy-2.2),(o+139,yy+2.2),(o+126,yy+2.2)]; baja(q_,z=6,lw=P35); T(o+142,yy,'baja terpotong'); P_([(o+192,yy-2.2),(o+205,yy-2.2),(o+205,yy+2.2),(o+192,yy+2.2)],fc=C_BJ,ec=C_BJE,lw=P35,z=6); T(o+208,yy,'baja tampak')
    y=catatan(A2+4,Y2-3,'CATATAN SAMBUNGAN',['!Baut dan las bertanda [STD] belum dihitung. Momen terfaktor pada D2 = 229 kNm dan D4 = 247 kNm (STR-03); kapasitas sambungan wajib dihitung ahli struktur bersama keputusan profil WF 250 atau WF 400.',
        '!Bila WF 400×200×8×13 dipakai: ukuran pelat ujung, haunch, jarak baut, base plate dan angkur ikut berubah.',
        'Baja BJ 37; baut A325 dikencangkan penuh (putaran mur), lubang = d + 2 mm; angkur M19 lubang Ø22; baut M12 mutu 4.6.',
        'Las E70xx, dikerjakan di bengkel kecuali disebut lain; permukaan kontak baut A325 tidak dicat.',
        'Jarak angkur melintang 170 mm supaya mur bebas dari sayap kolom (lebar 125 mm).',
        'Tampak samping dan isometri memakai nomor bagian yang sama dengan daftar di tiap detail.',
        'Ukuran diperiksa ulang pada gambar bengkel (shop drawing) sebelum fabrikasi.'],208)
    # letak detail pada portal 1:250
    L([(A2,122),(829,122)],lw=P18,z=18,lay='PANEL'); T(A2+4,117.5,'LETAK DETAIL PADA PORTAL  1 : 250',f=F3,bold=True)
    p=V(A2+17,60,4.0); W2=2*SPAN; L([p.p(-1.2,0),p.p(W2+1.2,0)],lw=P35,z=5,lay='A-TANAH')
    for i,x in enumerate((0,SPAN,W2)): R_(p,x-0.3,x+0.3,0,E_PED,fc=C_BTN,lw=P25,z=5,lay='S-PEDESTAL'); R_(p,x-0.15,x+0.15,E_PED,E_EAVE,fc=C_CUT,ec=C_BJE,lw=P25,z=5.2,lay='S-KOLOM')
    q=p.pts([(SPAN-0.09,0),(SPAN+0.09,0),(SPAN+0.09,8.76),(SPAN-0.09,8.76)]); fill(q,'#e9b77e',z=5.6,lay='HATCH-BATA-ISIAN'); P_(q,ec='#6b4312',lw=P18,z=5.7,lay='A-FIREWALL')
    for s in range(2):
        m=s*SPAN+SPAN/2
        for sg in (-1,1): xa=m-sg*SPAN/2; P_(p.pts([(xa,E_EAVE-0.14),(m,E_RIDGE-0.14),(m,E_RIDGE+0.14),(xa,E_EAVE+0.14)]),fc=C_CUT,ec=C_BJE,lw=P25,z=5.4,lay='S-KUDA-KUDA'); P_(p.pts([(xa,E_EAVE-0.14),(xa+sg*1.5,E_EAVE-0.14+1.5*SLOPE),(xa,E_EAVE-0.4)]),fc=C_CUT,ec=C_BJE,lw=P18,z=5.35,lay='S-HAUNCH')
    def tk(x,e_,n,tx,te):
        a=p.p(x,e_); b=p.p(tx,te); L([a,b],c=RED,lw=P18,z=8,lay='SIMBOL-DETAIL'); C_(b[0],b[1],3.7,fc='white',ec=RED,lw=P25,z=9,lay='SIMBOL-DETAIL'); T(b[0],b[1],n,f=F22,ha='center',bold=True,c=RED,lay='SIMBOL-DETAIL')
    rr=lambda x:E_EAVE+SLOPE*(SPAN/2-abs((x%SPAN)-SPAN/2))
    tk(0,E_PED,'D1',2.6,2.4); tk(0.1,E_EAVE-0.1,'D2',2.8,5.6); tk(SPAN/2,E_RIDGE,'D3',SPAN/2,8.0); tk(SPAN+0.1,E_EAVE-0.1,'D4',SPAN+2.8,5.6); tk(SPAN*0.76,rr(SPAN*0.76),'D7',SPAN*0.76-0.7,6.5); tk(SPAN*1.32,rr(SPAN*1.32),'D5',SPAN*1.32+0.5,6.9); tk(SPAN*1.72,rr(SPAN*1.72),'D6',SPAN*1.72-0.5,6.7); tk(W2,4.2,'D8',W2-2.8,4.2)
    return save('STR-04','Detail Sambungan Baja')
if __name__=='__main__':
    todo=sys.argv[1:] or ['STR-01','STR-02','STR-03','STR-04']
    for k in todo: globals()[k.replace('-','')]()
