"""ARS-06 Aksonometri terurai + potongan sudut + kompleks, dan ARS-00 Sampul — Pabrik INScom Mojowiryo Rev.1 (A1).
python gamtek_aks.py [ARS-06] [ARS-00]   (hero sampul: /home/claude/gam/ref/hero.jpg, cadangan n1_udara.jpg)"""
import sys, os, math, json, textwrap, numpy as np
import draftkit as D
from draftkit import poly, line, INK, RED, BLU, STEEL, GRY, PEN, CADL
from matplotlib.patches import Circle, Rectangle, Polygon as MPoly, PathPatch
from matplotlib.collections import LineCollection
from gparams import *
from aks3d import Scene, MM, _path
import shapely
from shapely.geometry import Polygon as SP, LineString, box as SBOX
OUT=os.environ.get('OUT_DIR','/home/claude/gam/out'); os.makedirs(OUT,exist_ok=True)
REF='/home/claude/gam/ref'; ENG='/home/claude/eng/projects/mojowiryo'
PJ=json.load(open(ENG+'/project.json')); KX=PJ['kompleks']
def F(mm): return mm/0.727*MM              # tinggi huruf besar (mm kertas) -> pt Inter
T25,T28,T30,T35,T50=F(2.5),F(2.8),F(3.0),F(3.5),F(5.0)
def T(x,y,t,fs=T25,ha='left',va='center',c=INK,w='normal',z=30,layer='A-TEKS',bg=None,**k):
    with CADL.layer(layer): return D.ax.text(x,y,t,fontsize=fs,ha=ha,va=va,color=c,weight=w,zorder=z,bbox=dict(fc=bg,ec='none',pad=0.8) if bg else None,**k)
def ln(P,w=0.13,c=INK,z=20,ls='-',layer='0'):
    with CADL.layer(layer): D.ax.plot([q[0] for q in P],[q[1] for q in P],c=c,lw=w*MM,zorder=z,ls=ls,solid_capstyle='butt')
def judul(x,y,num,t,sk,sub=None,sc_mm=None,bar=None,lembar='ARS-06'):
    """judul gambar standar Rev.1: gelembung nomor/lembar, judul 5 mm, skala + skala grafis."""
    with CADL.layer('JUDUL'):
        r=7.3; D.ax.add_patch(Circle((x+r,y),r,fc='white',ec=INK,lw=0.35*MM,zorder=30)); ln([(x,y),(x+2*r,y)],0.25,z=31,layer='JUDUL')
        T(x+r,y+3.0,num,F(3.2),'center',w='bold',z=31,layer='JUDUL'); T(x+r,y-2.9,lembar,F(2.2),'center',z=31,layer='JUDUL')
        tt=T(x+2*r+3,y+3.4,t,T50,w='bold',z=31,layer='JUDUL'); D.fig.canvas.draw(); bb=tt.get_window_extent(); x1=bb.x1*25.4/D.fig.dpi
        ln([(x+2*r+3,y-0.4),(x1,y-0.4)],0.35,z=31,layer='JUDUL'); T(x+2*r+3,y-4.0,sk,T25,z=31,layer='JUDUL')
        if sc_mm:
            tot,st=bar; bx=x1-tot*sc_mm; n=int(round(tot/st))
            for i in range(n): D.ax.add_patch(Rectangle((bx+i*st*sc_mm,y-5.2),st*sc_mm,1.2,fc=INK if i%2==0 else 'white',ec=INK,lw=0.09*MM,zorder=31))
            for i in (0,n): T(bx+i*st*sc_mm,y-2.5 if False else y-7.6,f'{i*st:g}'+(' m' if i==n else ''),F(2.2),'center',z=31,layer='JUDUL')
    return x1
def rb(v,d=0): return f'{v:,.{d}f}'.replace(',','#').replace('.',',').replace('#','.')
# ---------- bahan (warna tipis) ----------
M=dict(beton='#dedcd6',lantai='#ebe9e4',strauss='#d3d0c8',baja='#eba99d',gording='#f4cfc5',bata='#f3e6c6',seng='#e3e9ee',atap='#e6ecf0',fw='#ecd2a6',pintu='#aebac4',kanopi='#c4cdd4',
       talang='#cfe0ec',tanah='#dcc6a8',plester='#f4f1ea',pvc='#f3f6f8',baut='#8a8a8a',grout='#c9c6be')
STL='#8d2b20'
# ---------- elevasi turunan ----------
ANG=math.atan(SLOPE); DV2=WF['d']/2/math.cos(ANG)      # tepi atas kuda-kuda = garis kerja + d/2 tegak
zt=lambda x: E_EAVE+SLOPE*min(x,SPAN-x)                # garis kerja (x dari as kolom)
ZG=DV2+0.125                                          # muka atas gording di atas garis kerja
ZR=ZG+0.012                                           # lembar atap
Z_FW=E_EAVE+ZR+1.00                                   # firewall: parapet 1,00 m di atas atap di as kolom
def gord_x():
    """posisi gording tiap sisi (dari as kolom), @1,20 miring dari bubungan — sama dgn STR-03."""
    n=int((SPAN/2/math.cos(ANG))//PROF['gjar']); return [SPAN/2-k*PROF['gjar']*math.cos(ANG) for k in range(n+1)]
# ---------- kuantitas (rumus = tabel STR-01 & STR-03) ----------
def kuant():
    B=blocks(); L=66.0; nb=11; lm=SPAN/math.cos(ANG); ng=2*len(gord_x())
    one=dict(p1=2*(nb+1),kol=2*(nb+1),kuda=nb+1,kuda_m=(nb+1)*lm,gord=ng*L,trek=2*nb*lm,angin=3*2*2*math.hypot(lm/2,BAY),angind=8,sloof=2*L+2*SPAN,lantai=SPAN*L)
    S={k:0.0 for k in one}
    for g in B:
        ns=len(g); l=round(g[0]['v1']-g[0]['v0']); b=int(l/BAY); n=(ns+1)*(b+1)
        S['p1']+=n; S['kol']+=n; S['kuda']+=ns*(b+1); S['kuda_m']+=ns*(b+1)*lm; S['gord']+=ns*ng*l; S['trek']+=ns*2*b*lm; S['angin']+=ns*12*math.hypot(lm/2,BAY); S['angind']+=8
        S['sloof']+=(ns+1)*l+2*ns*SPAN; S['lantai']+=ns*SPAN*l
    S['sloof']-=66+72
    for nm_ in (12,13): S['p1']-=nm_; S['kol']-=nm_   # as bersama B6|B7 dan B9|B10 dihitung satu kali (= STR-01: 379)
    # selubung: dinding luar, firewall (panjang bersama), atap per deret bersebelahan
    U={u['k']:u for u in KX['unit']}; Ln=lambda k: U[k]['z1']-U[k]['z0']
    gb=lambda : (SPAN*E_BATA-DOOR['w']*E_BATA)+SPAN*E_BATA; gs=lambda: 2*(SPAN*(E_EAVE-E_BATA)+SPAN*(E_RIDGE-E_EAVE)/2)-DOOR['w']*(DOOR['h']-E_BATA)
    a1=lambda ls,n:(ls*E_BATA+n*gb(), ls*(E_EAVE-E_BATA)+n*gs())
    one['bata'],one['seng']=a1(L,1); one['fw']=L*Z_FW; one['atap']=(SPAN+OVH)/math.cos(ANG)*(L+2*OVH); one['pintu']=1; one['fwn']=1
    ls=0; fw=0; at=0; fwn=0
    for g in KX['grup']:
        q=[Ln(k) for k in g['u']]; ls+=q[0]+q[-1]+sum(abs(a-b) for a,b in zip(q[:-1],q[1:])); fw+=sum(min(a,b) for a,b in zip(q[:-1],q[1:])); fwn+=len(q)-1
        at+=sum((SPAN+(OVH if i in (0,len(q)-1) else 0))*(l+2*OVH) for i,l in enumerate(q))/math.cos(ANG)
    S['bata'],S['seng']=a1(ls,24); S['fw']=fw*Z_FW; S['fwn']=fwn; S['atap']=at; S['pintu']=24
    for d in (one,S): d['baja']=((d['kol']*(E_EAVE-E_PED)+d['kuda_m'])*29.6+d['gord']*4.03)/1000; d['st']=2*d['p1']
    return one,S
# =====================================================================  MODEL TERURAI 1:200
def m_terurai(sc,off,az,el,ox,oy,tarik=(5.5,7.0)):
    s=Scene(az,el,sc,ox,oy); L=66.0; W=SPAN; ys=[j*BAY for j in range(12)]; ST=dict(w=(0.25,0.13,0.0),ec=STL); BT=dict(w=(0.25,0.15,0.09))
    def lev(i,dx=0,dy=0): s.off=np.array([dx,dy,off[i]],float)
    # 1 pondasi + strauss + pedestal
    lev(0)
    for x in (0,W):
        for y in ys:
            s.box(x-.75,x+.75,y-.75,y+.75,E_FB,E_FT,M['beton'],'S-PONDASI',**BT); s.box(x-.3,x+.3,y-.2,y+.2,E_FT,E_PED,M['beton'],'S-PEDESTAL',**BT)
            for k in (-.45,.45): s.cyl((x+k,y,E_PB),(x+k,y,E_FB),.15,M['strauss'],'S-STRAUSS',n=12,w=(0.18,0.13,0))
    # 2 sloof + lantai (sudut depan dibuka: sloof -> wiremesh -> beton)
    lev(1)
    for x in (0,W): s.box(x-.1,x+.1,-.1,L+.1,-.4,0,M['beton'],'S-SLOOF',**BT)
    for y in (0,L): s.box(.1,W-.1,y-.1,y+.1,-.4,0,M['beton'],'S-SLOOF',**BT)
    s.box(.13,W-.13,15,L-.13,-.15,0,M['lantai'],'S-LANTAI',w=(0.35,0.18,0.13))
    s.prism([(.13,7.5,-.15),(W-.13,7.5,-.15),(W-.13,15,-.15),(.13,15,-.15)],(0,0,.02),'#f1ead9','S-LANTAI',w=(0.18,0.13,0))
    for y in np.arange(8.0,15,.5): s.wire((.13,y,-.10),(W-.13,y,-.10),'S-WIREMESH',.09,'#666')
    for x in np.arange(.63,W-.2,.5): s.wire((x,7.5,-.10),(x,15,-.10),'S-WIREMESH',.09,'#666')
    for y in ys[3:-1]: s.wire((.13,y,.001),(W-.13,y,.001),'S-DILATASI',.09,'#777')
    for y in ys[3:]:
        for x,a in ((0,.13),(W,-.13)): 
            for q in ((x+a,y-.2,x+a*2.3,y-.2),(x+a*2.3,y-.2,x+a*2.3,y+.2),(x+a*2.3,y+.2,x+a,y+.2)): s.wire((q[0],q[1],.001),(q[2],q[3],.001),'S-LANTAI',.09,'#555')
    # 3 kolom + ikatan angin dinding
    lev(2)
    for x in (0,W):
        for y in ys:
            s.box(x-.175,x+.175,y-.125,y+.125,E_PED,E_PED+.03,M['baja'],'S-KOLOM',**ST); s.box(x-.125,x+.125,y-.0625,y+.0625,E_PED+.03,E_EAVE,M['baja'],'S-KOLOM',w=(0.25,0.18,0),ec=STL)
        for j in (0,10):
            a,b=ys[j],ys[j+1]; s.wire((x,a,E_PED+.3),(x,b,E_EAVE-.2),'S-ANGIN',.18,STL); s.wire((x,b,E_PED+.3),(x,a,E_EAVE-.2),'S-ANGIN',.18,STL)
    # 4 kuda-kuda + haunch
    lev(3); h=DV2
    for y in ys:
        P=[(-.125,zt(0)-h-.22),(0.135,zt(0)-h-.22),(1.5,zt(1.5)-h),(W/2,E_RIDGE-h),(W-1.5,zt(1.5)-h),(W-.135,zt(0)-h-.22),(W+.125,zt(0)-h-.22),(W+.125,zt(0)+h),(W/2,E_RIDGE+h),(-.125,zt(0)+h)]
        s.xz(P,y-.0625,y+.0625,M['baja'],'S-KUDA',w=(0.25,0.18,0),ec=STL,smooth=20)
    # 5 gording + trekstang + ikatan angin
    lev(4); gx=[x for x in gord_x()]+[-.07]
    for x in gx:
        for xx in (x,W-x) if abs(x-W/2)>.01 else (x-.09,x+.09):
            z=zt(min(max(xx,-1),W+1))+DV2; s.box(xx-.03,xx+.03,-OVH*.9,L+OVH*.9,z,z+.125,M['gording'],'S-GORDING',w=(0.18,0.13,0),ec=STL)
    for j in range(11):
        for f in (1/3,2/3):
            y=ys[j]+BAY*f
            for a,b in ((.0,W/2),(W,W/2)): s.wire((a,y,zt(a)+DV2+.13),(b,y,E_RIDGE+DV2+.13),'S-TREKSTANG',.13,BLU)
    for j in (0,5,10):
        for a,b in ((0,W/2),(W,W/2)):
            for y0,y1 in ((ys[j],ys[j+1]),(ys[j+1],ys[j])): s.wire((a,y0,zt(a)+DV2+.13),(b,y1,E_RIDGE+DV2+.13),'S-ANGIN',.25,STL)
    # 6 dinding bata + seng (sudut dibuka: leger terlihat), firewall ditarik ke barat, pintu + kanopi ditarik ke utara
    lev(5); a,b=(W-DOOR['w'])/2,(W+DOOR['w'])/2
    s.prism([(-.25,-.25,-.02),(W+.25,-.25,-.02),(W+.25,L+.25,-.02),(-.25,L+.25,-.02)],(0,0,.01),'#ffffff','A-TUTUP',w=(0,0,0),fill=False)   # penutup: lapis bawah tidak tembus
    ro=lambda x: zt(max(0,min(W,x)))+DV2+.10
    s.box(-.23,-.13,-.23,L+.23,0,E_BATA,M['bata'],'A-DINDING-BATA',**BT); yp=10.0
    s.box(-.27,-.24,yp,L+.27,E_BATA-.1,ro(0),M['seng'],'A-DINDING-SENG',**BT)
    for e in LEGER_E+[E_EAVE-.1]: s.box(-.25,-.125,-.2,yp,e-.0625,e+.0625,M['gording'],'S-LEGER',w=(0.18,0.13,0),ec=STL)
    for y in np.arange(yp+.5,L,.5): s.wire((-.271,y,E_BATA-.1),(-.271,y,ro(0)),'A-DINDING-SENG',.07,'#7d8890')
    for e in np.arange(.6,3,.6): s.wire((-.231,-.23,e),(-.231,L+.23,e),'A-DINDING-BATA',.07,'#a08f63')
    for y0,y1 in ((-.23,-.13),(L+.13,L+.23)):
        dr=y0<0
        if dr:
            for x0,x1 in ((-.13,a),(b,W+.23)): s.box(x0,x1,y0,y1,0,E_BATA,M['bata'],'A-DINDING-BATA',**BT)
        else: s.box(-.13,W+.23,y0,y1,0,E_BATA,M['bata'],'A-DINDING-BATA',**BT)
        y2,y3=(y0-.04,y0-.01) if dr else (y1+.01,y1+.04); z0=E_BATA-.1
        P=[(-.27,z0),(a,z0),(a,DOOR['h']),(b,DOOR['h']),(b,z0),(W+.27,z0),(W+.27,ro(W)),(W/2,ro(W/2)),(-.27,ro(0))] if dr else [(-.27,z0),(W+.27,z0),(W+.27,ro(W)),(W/2,ro(W/2)),(-.27,ro(0))]
        s.xz(P,y2,y3,M['seng'],'A-DINDING-SENG',**BT); yy=y2-.001 if dr else y2-.001
        for x in np.arange(.25,W,.5): 
            z1=DOOR['h'] if dr and a<x<b else z0; s.wire((x,yy,z1),(x,yy,ro(x)),'A-DINDING-SENG',.07,'#7d8890')
        yb=y0-.001
        for e in np.arange(.6,3,.6):
            for x0,x1 in (((-.23,a),(b,W+.23)) if dr else ((0,W+.23),)): s.wire((x0,yb,e),(x1,yb,e),'A-DINDING-BATA',.07,'#a08f63')
    lev(5,dx=tarik[1]); s.box(W-.075,W+.075,0,L,0,Z_FW,M['fw'],'A-FIREWALL',w=(0.5,0.25,0.13))
    for k,e in enumerate(np.arange(.6,Z_FW-.1,.6)): s.wire((W-.076,0,e),(W-.076,L,e),'A-FIREWALL',.07,'#9b8350')
    s.wire((W-.077,0,E_EAVE+ZR),(W-.077,L,E_EAVE+ZR),'A-FIREWALL',.18,'#6d5a2c')
    lev(5,dy=-tarik[0])
    for x0,x1 in ((a,W/2-.02),(W/2+.02,b)):
        s.box(x0,x1,-.35,-.29,0,DOOR['h'],M['pintu'],'A-PINTU',w=(0.35,0.25,0.13))
        for e in np.arange(1.0,DOOR['h'],1.0): s.wire((x0,-.351,e),(x1,-.351,e),'A-PINTU',.09,'#555')
    cw,cd,ce=DOOR['canopy']; s.box(W/2-cw/2,W/2+cw/2,-.27-cd,-.27,ce,ce+.2,M['kanopi'],'A-KANOPI',w=(0.35,0.25,0.13))
    # 7 atap + nok + talang
    lev(6); za=lambda x: zt(x) if x>=0 else E_EAVE+SLOPE*x
    s.xz([(-OVH,E_EAVE-SLOPE*OVH+ZG),(W/2,E_RIDGE+ZG),(W,E_EAVE+ZG),(W,E_EAVE+ZG+.05),(W/2,E_RIDGE+ZG+.05),(-OVH,E_EAVE-SLOPE*OVH+ZG+.05)],-OVH,L+OVH,M['atap'],'A-ATAP',w=(0.5,0.25,0.18))
    zz=ZG+.051
    for y in np.arange(-OVH+.5,L+OVH-.1,.5):
        s.wire((-OVH,y,E_EAVE-SLOPE*OVH+zz),(W/2-.25,y,zt(W/2-.25)+zz),'A-ATAP',.07,'#7d8890'); s.wire((W/2+.25,y,zt(W/2-.25)+zz),(W,y,E_EAVE+zz),'A-ATAP',.07,'#7d8890')
    s.xz([(W/2-.25,zt(W/2-.25)+ZG+.05),(W/2,E_RIDGE+ZG+.05),(W/2+.25,zt(W/2-.25)+ZG+.05),(W/2,E_RIDGE+ZG+.14)],-OVH,L+OVH,M['talang'],'A-NOK',w=(0.25,0.18,0.13))
    ze=E_EAVE-SLOPE*OVH+ZG; s.box(-OVH-.22,-OVH,-OVH,L+OVH,ze-.17,ze+.03,M['talang'],'A-TALANG',w=(0.35,0.18,0.13))
    s.box(W-.30,W,-OVH,L+OVH,E_EAVE+DV2+.0,E_EAVE+DV2+.12,M['talang'],'A-TALANG',w=(0.25,0.13,0))
    # garis penghubung urai (putus)
    s.off=np.zeros(3); H=dict(layer='A-BANTU',lw=.13,c='#444',ls=(0,(5,3)))
    zc={0:(E_PED,E_PED),1:(0,0),2:(E_PED,E_EAVE),3:(E_EAVE,E_EAVE+DV2),4:(E_EAVE+DV2,E_EAVE+ZG),5:(0,E_EAVE+.2),6:(E_EAVE+ZG,E_EAVE+ZG)}
    for x,y in ((0,0),(0,L),(W,0),(W,L)):
        for i in range(6): s.wire((x,y,off[i]+zc[i][1]),(x,y,off[i+1]+zc[i+1][0]),**H,eps=.02)
    for x,z in ((a,0),(b,0)): s.wire((x,-.3,off[5]),(x,-.3-tarik[0],off[5]),**H)
    for y,z in ((0,0),(L,0),(L,Z_FW),(0,Z_FW)): s.wire((W,y,off[5]+z),(W+tarik[1],y,off[5]+z),**H,eps=.05)
    return s
# =====================================================================  MODEL POTONGAN SUDUT 1:50 (isometri)
def wfx(s,x,y,z0,z1,mat,layer,w,d=.25,bf=.125,tw=.008,tf=.011):
    """kolom WF: badan searah X."""
    s.box(x-d/2+tf,x+d/2-tf,y-tw/2,y+tw/2,z0,z1,mat,layer,w=w,ec=STL)
    for q in (-1,1): s.box(x+q*(d/2)-(tf if q>0 else 0),x+q*(d/2)+(0 if q>0 else tf),y-bf/2,y+bf/2,z0,z1,mat,layer,w=w,ec=STL)
def cnp_y(s,x,z,y0,y1,mat,layer,w,ang=0,sgn=1,h=.125,b=.05,c=.02,t=.005):
    """gording CNP memanjang Y; titik (x,z) = sisi bawah punggung; ang = kemiringan."""
    P=[(0,0),(b,0),(b,c),(b-t,c),(b-t,t),(t,t),(t,h-t),(b-t,h-t),(b-t,h-c),(b,h-c),(b,h),(0,h)]; ca,sa=math.cos(ang),math.sin(ang)
    s.xz([(x+sgn*(u*ca)-v*sa*1.0,z+sgn*u*sa+v*ca) for u,v in P],y0,y1,mat,layer,w=w,ec=STL)
def m_sudut(sc,ox,oy,Xm=4.7,Ym=6.85,zb=-3.20):
    s=Scene(45,math.degrees(math.asin(1/math.sqrt(3))),sc,ox,oy,k=math.sqrt(1.5)); a=ANG; W=SPAN
    SW=dict(w=(0.35,0.18,0.10)); BW=dict(w=(0.50,0.25,0.18)); LW=dict(w=(0.25,0.13,0.09))
    rng=np.random.default_rng(4); ys=[y for y in (0.0,6.0) if y<=Ym]
    # tanah: blok di belakang galian, sisi bawah putus bergerigi
    gx,gy=1.05,1.05; zt_=-.15
    def dasar(a0,a1,n=16): t=np.linspace(a0,a1,n); return [(q,-2.55+.16*math.sin(3.1*q)+.10*rng.uniform(-1,1)) for q in t]
    s.prism([(gx,gy,zt_-.001),(Xm,gy,zt_-.001),(Xm,Ym,zt_-.001),(gx,Ym,zt_-.001)],(0,0,-.05),M['tanah'],'A-TANAH',w=(0.25,0.18,0))
    Pn=[(gx,zt_-.05),(Xm,zt_-.05)]+dasar(Xm,gx); s.xz(Pn,gy,gy+.02,M['tanah'],'A-TANAH',w=(0.35,0.18,0),smooth=80)
    Pe=[(gy,zt_-.05),(Ym,zt_-.05)]+dasar(Ym,gy); s.yz(Pe,gx,gx+.02,M['tanah'],'A-TANAH',w=(0.35,0.18,0),smooth=80)
    for (P,f) in ((Pn,lambda q,z:(q,gy-.002,z)),(Pe,lambda q,z:(gx-.002,q,z))):     # arsir tanah: kelompok 3 garis miring
        pg=SP(P).buffer(-.03); x0,z0,x1,z1=pg.bounds
        for q in np.arange(x0-2,x1+2,.42):
            for r,zz in enumerate(np.arange(z0,z1,.42)):
                for k in range(3):
                    g=LineString([(q+k*.07+(r%2)*.21,zz),(q+k*.07+(r%2)*.21+.22,zz+.22)]).intersection(pg)
                    if g.length>.08 and g.geom_type=='LineString': (u0,w0),(u1,w1)=g.coords; s.wire(f(u0,w0),f(u1,w1),'A-ARSIR-TANAH',.09,'#8f7650')
    # lantai: beton + bukaan sudut memperlihatkan wiremesh
    cx=cy=2.15
    s.prism([(cx,.13,-.15),(Xm,.13,-.15),(Xm,Ym,-.15),(.13,Ym,-.15),(.13,cy,-.15),(cx,cy,-.15)],(0,0,.15),M['lantai'],'S-LANTAI',w=(0.5,0.35,0.25))
    for q in np.arange(1.10,cx+.02,.15): s.wire((q,1.06,-.10),(q,cy,-.10),'S-WIREMESH',.13,'#444'); s.wire((1.06,q,-.10),(cx,q,-.10),'S-WIREMESH',.13,'#444')
    for y in (6.0,): s.wire((.13,y,.001),(Xm,y,.001),'S-DILATASI',.13,'#555')
    for i in range(150):      # tekstur titik beton pada sisi potong lantai
        q=rng.uniform(cx,Xm); z=rng.uniform(-.14,-.01); s.wire((q,.129,z),(q+.015,.129,z),'HATCHSKIP',.13,'#777')
    # pondasi, pedestal, sloof
    for y in ys:
        s.box(-.85,.85,y-.85,y+.85,E_FB-.05,E_FB,M['grout'],'S-LANTAIKERJA',**LW)
        s.box(-.75,.75,y-.75,y+.75,E_FB,E_FT,M['beton'],'S-PONDASI',**BW); s.box(-.3,.3,y-.2,y+.2,E_FT,E_PED-.03,M['beton'],'S-PEDESTAL',**BW)
        for k in (-.45,.45):
            zz=zb if y==0 else zb+.35; s.cyl((k,y,zz),(k,y,E_FB-.05),.15,M['strauss'],'S-STRAUSS',n=28,**SW)
        for i in range(120):   # butiran beton
            f=rng.integers(0,4); z=rng.uniform(E_FT,E_PED-.05); d=.012
            if f==0: q=rng.uniform(-.28,.28); s.wire((q,y-.2005,z),(q+d,y-.2005,z+d*.4),'HATCHSKIP',.13,'#8a867c')
            elif f==1: q=rng.uniform(-.18,.18); s.wire((-.3005,y+q,z),(-.3005,y+q+d,z+d*.4),'HATCHSKIP',.13,'#8a867c')
            else:
                z=rng.uniform(E_FB+.02,E_FT-.02); q=rng.uniform(-.73,.73)
                if f==2: s.wire((q,y-.7505,z),(q+d,y-.7505,z+d*.4),'HATCHSKIP',.13,'#8a867c')
                else: s.wire((-.7505,y+q,z),(-.7505,y+q+d,z+d*.4),'HATCHSKIP',.13,'#8a867c')
    for y0,y1 in ((.2,5.8),(6.2,Ym)): 
        if y1>y0: s.box(-.10,.10,y0,y1,-.4,0,M['beton'],'S-SLOOF',**SW)
    s.box(.3,Xm,-.10,.10,-.4,0,M['beton'],'S-SLOOF',**SW)
    # kolom + grout + base plate + angkur
    for y in ys:
        s.box(-.2,.2,y-.15,y+.15,E_PED-.03,E_PED,M['grout'],'S-GROUT',**LW); s.box(-.175,.175,y-.125,y+.125,E_PED,E_PED+.016,M['baja'],'S-KOLOM',w=(0.35,0.18,.13),ec=STL)
        for dx in (-.15,.15):
            for dy in (-.09,.09): s.cyl((dx,y+dy,E_PED+.016),(dx,y+dy,E_PED+.055),.022,M['baut'],'S-BAUT',n=8,**LW)
        wfx(s,0,y,E_PED+.016,E_EAVE+DV2,M['baja'],'S-KOLOM',(0.35,0.18,0.10))
        # kuda-kuda: sayap atas/bawah + badan + haunch + end plate
        x0=.141; tz=lambda x: E_EAVE+SLOPE*x+DV2; bz=lambda x: E_EAVE+SLOPE*x-DV2; t=.012
        s.box(.125,.141,y-.075,y+.075,E_EAVE-DV2-.27,E_EAVE+DV2+.06,M['baja'],'S-KUDA',w=(0.35,0.18,.13),ec=STL)
        s.xz([(x0,bz(x0)+t),(Xm,bz(Xm)+t),(Xm,tz(Xm)-t),(x0,tz(x0)-t)],y-.004,y+.004,M['baja'],'S-KUDA',w=(0.25,0.13,0),ec=STL)
        for f in (lambda x:(bz(x),bz(x)+t),lambda x:(tz(x)-t,tz(x))): s.xz([(x0,f(x0)[0]),(Xm,f(Xm)[0]),(Xm,f(Xm)[1]),(x0,f(x0)[1])],y-.0625,y+.0625,M['baja'],'S-KUDA',w=(0.35,0.18,.10),ec=STL)
        s.xz([(x0,bz(x0)-.22),(1.5,bz(1.5)),(x0,bz(x0))],y-.004,y+.004,M['baja'],'S-KUDA',w=(0.25,0.13,0),ec=STL)
        s.xz([(x0,bz(x0)-.232),(1.5,bz(1.5)-.012),(1.5,bz(1.5)),(x0,bz(x0)-.22)],y-.0625,y+.0625,M['baja'],'S-KUDA',w=(0.35,0.18,.10),ec=STL)
    # gording + siku dudukan + trekstang
    GX=[x for x in gord_x() if x<Xm-.05]+[-.07]; zg=lambda x: E_EAVE+SLOPE*x+DV2
    for x in GX:
        cnp_y(s,x,zg(x),-OVH+.02,Ym,M['gording'],'S-GORDING',(0.30,0.15,0.09),ang=a)
        for y in ys: s.xz([(x-.055,zg(x-.055)),(x-.004,zg(x-.004)),(x-.004-.10*math.sin(a),zg(x)+.10*math.cos(a)),(x-.010-.10*math.sin(a),zg(x)+.10*math.cos(a)),(x-.010,zg(x)+.006),(x-.055,zg(x-.055)+.006)],y-.06,y+.06,M['baut'],'S-SIKU',**LW)
    for y in (2.0,4.0): s.wire((-.07,y,zg(-.07)+.07),(Xm,y,zg(Xm)+.07),'S-TREKSTANG',.35,BLU)
    # ikatan angin atap Ø16 (0,0)-(W/2,6) dan silangnya; turnbuckle
    ang_z=lambda x: E_EAVE+SLOPE*x+.02
    def rod(p0,p1,r=.012,layer='S-ANGIN',tb=.55):
        p0,p1=np.array(p0),np.array(p1); s.cyl(p0,p1,r,M['baja'],layer,n=8,w=(0.25,0.18,0),ec=STL)
        if tb: q=p0+(p1-p0)*tb; u=(p1-p0)/np.linalg.norm(p1-p0); s.cyl(q-u*.11,q+u*.11,.026,M['baut'],layer,n=8,w=(0.25,0.18,0))
    f=(Xm)/(W/2); rod((.16,.05,ang_z(.16)),(Xm,6*f,ang_z(Xm)),tb=.55); rod((.16,5.95,ang_z(.16)),(Xm,6-6*f,ang_z(Xm)),tb=.80)
    rod((-.05,.07,E_PED+.35),(-.05,5.93,E_EAVE-.35),tb=.30); rod((.02,5.93,E_PED+.35),(.02,.07,E_EAVE-.35),tb=.72)
    # leger + siku
    for e in LEGER_E+[E_EAVE-.1]:
        s.yz([(-.27,e-.0625),(Ym,e-.0625),(Ym,e+.0625),(-.27,e+.0625)],-.25,-.244,M['gording'],'S-LEGER',w=(0.30,0.15,0.09),ec=STL)
        for zz in (e-.0625,e+.0565): s.box(-.244,-.20,-.27,Ym,zz,zz+.006,M['gording'],'S-LEGER',w=(0.18,0.13,0.09),ec=STL)
        s.box(-.244,Xm,-.25,-.244,e-.0625,e+.0625,M['gording'],'S-LEGER',w=(0.30,0.15,0.09),ec=STL)
        for zz in (e-.0625,e+.0565): s.box(-.20,Xm,-.244,-.20,zz,zz+.006,M['gording'],'S-LEGER',w=(0.18,0.13,0.09),ec=STL)
        for y in ys: s.box(-.20,-.125,y-.005,y+.055,e-.05,e+.05,M['baut'],'S-SIKU',**LW)
    # bata ringan 60x20 bertangga + plester
    BR=dict(w=(0.35,0.13,0.10)); hb=.2
    for j in range(15):
        st=.62+.30*(j//2)*1.0+(.3 if j%2 else 0); z=j*hb
        for ax_,mx in (('y',Ym),('x',Xm)):
            q=st+(.0 if ax_=='y' else .25); 
            while q<mx-.01:
                e_=min(mx,q+.6)
                pk=[(q,e_)]
                if ax_=='y' and j*hb<E_PED-.05: pk=[(c,d) for c,d in ((q,min(e_,5.8)),(max(q,6.2),e_)) if d>c+.01]
                for c,d in pk:
                    if ax_=='y': s.box(-.23,-.13,c,d,z,z+hb,M['bata'],'A-DINDING-BATA',**BR)
                    else: s.box(c,d,-.23,-.13,z,z+hb,M['bata'],'A-DINDING-BATA',**BR)
                q=e_
    # seng gelombang: lembar bertangga
    def seng_e(y0,y1,z0,z1):
        s.box(-.285,-.272,y0,y1,z0,z1,M['seng'],'A-DINDING-SENG',w=(0.35,0.18,0.13))
        for y in np.arange(y0+.1,y1-.02,.1): s.wire((-.2855,y,z0),(-.2855,y,z1),'A-DINDING-SENG',.09,'#7d8890')
    zs=E_EAVE+DV2+.02
    seng_e(3.55,4.45,4.35,zs); seng_e(4.45,5.35,3.55,zs); seng_e(5.35,Ym,2.9,zs)
    def seng_n(x0,x1,z0,z1):
        s.xz([(x0,z0),(x1,z0),(x1,z1(x1)),(x0,z1(x0))],-.285,-.272,M['seng'],'A-DINDING-SENG',w=(0.35,0.18,0.13))
        for x in np.arange(x0+.1,x1-.02,.1): s.wire((x,-.2855,z0),(x,-.2855,z1(x)),'A-DINDING-SENG',.09,'#7d8890')
    zn=lambda x: zg(x)+.10; seng_n(2.95,3.85,4.35,zn); seng_n(3.85,Xm,2.9,zn)
    s.yz([(5.35,2.90),(Ym,2.90),(Ym,3.06),(5.35,3.06)],-.30,-.286,M['talang'],'A-FLASHING',**LW)
    # atap: lembar bertangga + talang + RD
    zr=lambda x: E_EAVE+SLOPE*x+ZG+.006
    def atap(y0,y1,x0):
        s.xz([(x0,zr(x0)),(Xm,zr(Xm)),(Xm,zr(Xm)+.014),(x0,zr(x0)+.014)],y0,y1,M['atap'],'A-ATAP',w=(0.50,0.25,0.18))
        for y in np.arange(y0+.15,y1-.03,.15): s.wire((x0,y,zr(x0)+.0145),(Xm,y,zr(Xm)+.0145),'A-ATAP',.09,'#7d8890')
    atap(2.7,3.6,2.95); atap(3.6,4.5,1.60); atap(4.5,Ym,-OVH)
    zq=zr(-OVH); y0=3.4
    for P in ([(-OVH,zq-.02),(-OVH-.012,zq-.02),(-OVH-.012,zq-.18),(-OVH,zq-.18)],[(-OVH,zq-.18),(-OVH-.23,zq-.18),(-OVH-.23,zq-.168),(-OVH,zq-.168)],[(-OVH-.23,zq-.18),(-OVH-.26,zq+.02),(-OVH-.248,zq+.02),(-OVH-.218,zq-.18)]):
        s.xz(P,y0,Ym,M['talang'],'A-TALANG',w=(0.35,0.18,0.13))
    s.cyl((-.45,6.55,-.15),(-.45,6.55,zq-.45),.057,M['pvc'],'A-RD',n=20,**SW); s.cyl((-.45,6.55,zq-.45),(-.69,6.55,zq-.235),.057,M['pvc'],'A-RD',n=20,**SW)
    for z in (2.0,3.8,5.4): s.box(-.392,-.285,6.53,6.57,z,z+.03,M['baut'],'A-RD',**LW)
    return s
# =====================================================================  KOMPLEKS 1:2000 (isometri)
ZN=dict(IN=('#a9c9e4','Receiving & inspeksi'),QC=('#bfe0e1','QC lab & uji fungsi'),RM=('#d5e6c4','Bahan impor'),RP=('#f7dc9e','Lini repacking'),PK=('#f6cbad','Kemasan, laser marking'),
        FG=('#dbd1ea','Barang jadi & proyek'),OUT=('#efb0a9','Dispatch, e-commerce'),RMA=('#dfc0cf','Retur, RMA, servis'),GD=('#ebeae6','Cadangan'))
def m_kompleks(sc,ox,oy):
    s=Scene(45,math.degrees(math.asin(1/math.sqrt(3))),sc,ox,oy,k=math.sqrt(1.5)); q=lambda x,z:(-x,z)
    B=[tuple(p) for p in PJ['site']['zona'][0]['p'][0]['o']]
    s.prism([(-x,z,-.9) for x,z in _ringkas(B)],(0,0,.8),'#f3efe6','A-TAPAK',w=(0.35,0.18,0),smooth=12)
    for z in PJ['site']['zona']:
        col={'grass':'#dbe7c9','paving':'#ece9e3','grassBlock':'#d3dfc3','asphalt':'#d5d5d3','concrete':'#e3e1dc'}.get(z['mat'])
        if not col or 'rangka' in z['n']: continue
        for p in z['p']:
            r=_ringkas(p['o']); 
            if len(r)<3 or abs(SP(r).area)<6: continue
            s.prism([(-x,y,-.1) for x,y in r],(0,0,.05+max(0,z['y']+.06)),(col,1.0),'A-PERKERASAN',w=(0.0,0.09,0),smooth=12)
    for m in PJ['site']['massa']:
        if m['mat']=='machY' or m['y1']<.15 and 'Jembatan' not in m['n']: continue
        for p in m['p']: s.prism([(-x,y,m['y0']) for x,y in _ringkas(p['o'])],(0,0,m['y1']-m['y0']),'#fbfaf6','A-PAGAR',w=(0.13,0.09,0),smooth=12)
    for b in PJ['konteks']['bangunan']:
        s.box(-b['x1'],-b['x0'],b['z0'],b['z1'],0,b['h'],'#ffffff','A-BANGUNAN',w=(0.25,0.13,0))
        if b['h']>10:
            for e in (3.8,7.6):
                s.wire((-b['x1']-.01,b['z0'],e),(-b['x1']-.01,b['z1'],e),'A-BANGUNAN',.09); s.wire((-b['x1'],b['z0']-.01,e),(-b['x0'],b['z0']-.01,e),'A-BANGUNAN',.09)
    for u in KX['unit']:
        X0,X1,Y0,Y1=-u['x1'],-u['x0'],u['z0'],u['z1']; xm=(X0+X1)/2
        s.xz([(X0,0),(X1,0),(X1,E_EAVE),(xm,E_RIDGE),(X0,E_EAVE)],Y0,Y1,(ZN[u['zona']][0],0.25),'A-GUDANG',w=(0.25,0.13,0.13))
        for y in np.arange(Y0+6,Y1-1,6):
            if abs(y-(Y0+Y1)/2)<8: continue
            s.wire((X0,y,E_EAVE+.02),(xm,y,E_RIDGE+.02),'A-ATAP',.07,'#6b6b6b')
        yd=Y0-.05 if u['d']==1 else None
        if yd is not None:
            for x0,x1,z0,z1 in ((xm-2.5,xm+2.5,0,6),): s.xz([(x0,z0),(x1,z0),(x1,z1),(x0,z1)],yd-.05,yd,'#5d666e','A-PINTU',w=(0.13,0.13,0))
    for g in KX['grup']:
        us=[u for u in KX['unit'] if u['k'] in g['u']]; us.sort(key=lambda u:-u['x1'])
        for a_,b_ in zip(us[:-1],us[1:]):
            y0,y1=max(a_['z0'],b_['z0']),min(a_['z1'],b_['z1']); s.box(-a_['x0']-.15,-a_['x0']+.15,y0,y1,E_EAVE-.2,Z_FW,M['fw'],'A-FIREWALL',w=(0.18,0.13,0))
    return s
def _ringkas(P,t=.15):
    r=list(SP(P).buffer(0).simplify(t).exterior.coords)[:-1] if SP(P).buffer(0).geom_type=='Polygon' else list(P); return [tuple(q) for q in r]
def _silang(a,b,c,d):
    f=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]); return f(a,b,c)*f(a,b,d)<-1e-9 and f(c,d,a)*f(c,d,b)<-1e-9
def kolom_label(items,x,yt,yb,ha='left',fs=T25,lh=1.12,dot=.5,shoulder=4.0,xs=None):
    """leader tanpa silang: slot rata, urut tinggi titik, tukar bila berpotongan. items: [(titik kertas, teks)]."""
    n=len(items); ys=list(np.linspace(yt,yb,n)); it=sorted(items,key=lambda q:-q[0][1]); sg=-1 if ha=='left' else 1
    el=lambda i:(x+sg*shoulder,ys[i])
    for _ in range(60):
        ok=True
        for i in range(n):
            for j in range(i+1,n):
                if _silang(it[i][0],el(i),it[j][0],el(j)): it[i],it[j]=it[j],it[i]; ok=False
        if ok: break
    for i,(p,t) in enumerate(it):
        with CADL.layer(CADL.SKIP): D.ax.plot([p[0],el(i)[0]],[p[1],el(i)[1]],c='white',lw=.55*MM,zorder=24)
        ln([p,el(i),(x+sg*.8,ys[i])],.15,z=25,layer='LEADER')
        with CADL.layer('LEADER'): D.ax.add_patch(Circle(p,dot,fc=INK,ec='white',lw=.1*MM,zorder=26))
        T(x,ys[i],t,fs,ha,linespacing=lh,z=27,c=RED if t.startswith('!') else INK)
def dim_iso(p,q,n,t,off=5.0,fs=T25):
    """dimensi sejajar sumbu aksonometri; n = arah geser kertas."""
    a=(p[0]+n[0]*off,p[1]+n[1]*off); b=(q[0]+n[0]*off,q[1]+n[1]*off); u=np.array(b)-a; u/=np.hypot(*u)
    for r,w in ((p,a),(q,b)): ln([(r[0]+n[0]*1.2,r[1]+n[1]*1.2),(w[0]+n[0]*1.2,w[1]+n[1]*1.2)],.09,layer='DIMENSI')
    ln([a,b],.13,layer='DIMENSI')
    for w in (a,b): ln([(w[0]-.9*(u[0]+n[0]),w[1]-.9*(u[1]+n[1])),(w[0]+.9*(u[0]+n[0]),w[1]+.9*(u[1]+n[1]))],.35,layer='DIMENSI')
    g=math.degrees(math.atan2(u[1],u[0])); g=g-180 if g>90 else g+180 if g<-90 else g; m=((a[0]+b[0])/2+n[0]*3.0,(a[1]+b[1])/2+n[1]*3.0)
    T(*m,t,fs,'center',rotation=g,layer='DIMENSI',rotation_mode='anchor')
def utara_iso(sc3,x,y,r=6.5):
    """kompas rebah pada bidang tanah aksonometri (U = arah utara tapak, -Y)."""
    k=r/sc3.sc; f=lambda X,Y:(x+(np.array([X,Y,0.])@sc3.r)*sc3.sc*k, y+(np.array([X,Y,0.])@sc3.u)*sc3.sc*k)
    with CADL.layer('SIMBOL'):
        D.ax.add_patch(MPoly([f(math.cos(t),math.sin(t)) for t in np.linspace(0,2*math.pi,49)],fc='white',ec=INK,lw=.18*MM,zorder=22))
        D.ax.add_patch(MPoly([f(0,-1),f(.42,.72),f(0,.42)],fc=INK,ec=INK,lw=.13*MM,zorder=23)); D.ax.add_patch(MPoly([f(0,-1),f(-.42,.72),f(0,.42)],fc='white',ec=INK,lw=.13*MM,zorder=23))
    q=f(0,-1.5); T(q[0],q[1],'U',T30,'center',w='bold',layer='SIMBOL')
def panel(x0,y0,x1,y1):
    with CADL.layer('PANEL'): D.ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fill=False,ec=INK,lw=.35*MM,zorder=19))
def lembar(judul_,no,nn): D.sheet(judul_,no,f'{nn} / 13')
def ARS06():
    lembar('AKSONOMETRI TERURAI,\nPOTONGAN SUDUT & KOMPLEKS','ARS-06','07'); q1,q24=kuant(); assert abs(q24['lantai']-38364)<1,q24['lantai']
    PX=492; panel(22,52,PX,582); panel(PX,205,829,582); panel(PX,52,829,205)
    # ---- 1 terurai
    off=np.array([0,11.5,21.5,33.0,46.0,62.0,80.6]); s=m_terurai(5.0,off,18,27,345.5,86.2); s.solve(gap=1.2); s.draw(D.ax)
    P=lambda i,X,Y,Z,dx=0,dy=0: s.p(X+dx,Y+dy,Z+off[i]); W=SPAN; L=66.
    f=lambda v,d=0: rb(v,d); c=CJ['gambar']; cg=CJ['gording']['CNP 125×50×20×2,0']; ug=CJ['gording_usul']
    C=[(1,'PONDASI & STRAUSS',P(0,W+.75,0,E_FB+.2),['P1 1,50×1,50×0,40 (−1,90 s/d −1,50),','pedestal 40×60 s/d +1,50, 2 strauss Ø30','L 4,00 s/d −5,90'],None,(f"{q1['p1']} titik, {q1['st']} strauss",f"{f(q24['p1'])} titik, {f(q24['st'])} strauss")),
       (2,'SLOOF & LANTAI',P(1,W,0,-.15),['S1 20×40, 4D13 + 2D10; lantai K-300','t 15, wiremesh M8-150, dilatasi @6,00'],None,(f"{f(q1['sloof'])} m′, {f(q1['lantai'])} m²",f"{f(q24['sloof'])} m′, {f(q24['lantai'])} m²")),
       (3,'KOLOM K1',P(2,W+.12,0,4.6),['WF 250×125×6×9 as 6,00, +1,50 s/d +7,50;','ikatan angin dinding Ø16 bentang ujung'],[f"Cek: rasio {f(c['r_col'],2)} (maks 1,0); usulan",f"{CJ['usul']}, lihat STR-03"],(f"{q1['kol']} batang",f"{f(q24['kol'])} batang")),
       (4,'KUDA-KUDA',P(3,W,0,zt(0)-.1),['WF 250×125×6×9 bentang 23,00, 16°,','haunch 1,50 m di tiap ujung'],[f"Cek: rasio {f(c['r_raf'],2)} (maks 1,0); usulan",f"{CJ['usul']}, lihat STR-03"],(f"{q1['kuda']} portal, {f(q1['kuda_m'])} m′",f"{f(q24['kuda'])} portal, {f(q24['kuda_m'])} m′")),
       (5,'GORDING & IKATAN ANGIN',P(4,W,-.5,E_EAVE+.4),['CNP 125×50×20×2,0 @1,20; trekstang Ø12','2 baris per petak; ikatan angin Ø16 di 3','petak + turnbuckle'],[f"Cek: rasio {f(cg['ratio'],2)} (maks 1,0); usulan",f"{ug}, lihat STR-03"],(f"{f(q1['gord'])} m′",f"{f(q24['gord'])} m′")),
       (6,'PINTU GESER & KANOPI',P(5,W/2+2.5,-.3,1.5,dy=-5.5),['plat baja 2 daun 5,00×6,00;','kanopi 8,00×1,20 di +6,30'],None,('1 set','24 set')),
       (7,'DINDING LUAR',P(5,W+.2,-.27,5.2),['bata ringan t 10 s/d +3,00; di atasnya','seng 0,35 mm pada leger CNP 125 [STD]'],None,(f"{f(q1['bata'])} + {f(q1['seng'])} m²",f"{f(q24['bata'])} + {f(q24['seng'])} m²")),
       (8,'FIREWALL',P(5,W,0,Z_FW-.6,dx=7.0),['firewall sesuai ARS-01: bata penuh antar','unit + parapet 1,00 m di atas atap'],None,(f"1 bidang, {f(q1['fw'])} m²",f"{q24['fwn']} bidang, {f(q24['fw'])} m²")),
       (9,'ATAP, NOK & TALANG',P(6,W-3,-.55,zt(3)+ZG),['galvalume 0,40 mm + nok; talang luar','BJLS 0,5 + RD PVC Ø4"; talang lembah','BJLS 0,5 lebar 60'],None,(f"{f(q1['atap'])} m²",f"{f(q24['atap'])} m²"))]
    xb=410.5; hh=[(len(k[3])+(len(k[4]) if k[4] else 0)+2)*4.5+6.4 for k in C]; tot=sum(hh); y=574.0; gp=(574.0-64.0-tot)/(len(C)-1)
    for k,h in list(zip(C,hh))[::-1]:
        n,t,p,sp,mer,(a1,a24)=k; yb=y-1.6
        ln([p,(xb-8.5,yb),(xb-4.2,yb)],.15,z=25,layer='LEADER'); D.ax.add_patch(Circle(p,.65,fc=INK,ec='white',lw=.13*MM,zorder=26))
        with CADL.layer('LEADER'): D.ax.add_patch(Circle((xb,yb),4.2,fc=INK,ec=INK,zorder=26))
        T(xb,yb,str(n),F(3.3),'center',c='white',w='bold',z=27)
        T(xb+6.6,yb,t,F(2.75),w='bold'); yy=yb-5.6
        for r in sp: T(xb+6.6,yy,r); yy-=4.5
        for r in (mer or []): T(xb+6.6,yy,r,c=RED); yy-=4.5
        yy-=.5
        for lab,v in (('1 unit',a1),('24 unit',a24)): T(xb+6.6,yy,lab,c='#666'); T(xb+20.5,yy,v,w='bold'); yy-=4.5
        y-=h+gp
    n=np.array(s.p(0,0,0))-np.array(s.p(0,L,0)); n=np.array([-n[1],n[0]])/np.hypot(*n); dim_iso(P(6,W,-OVH,E_EAVE+ZG+.1),P(6,W,L+OVH,E_EAVE+ZG+.1),n,'66,00 (11 petak × 6,00) + overstek 2 × 0,60',3.8)
    judul(27,63.5,'1','AKSONOMETRI TERURAI, GUDANG A1 (TIPIKAL)','SKALA 1 : 200, proyeksi trimetrik (utara di kanan bawah). Jumlah 24 unit = rumus tabel STR-01 & STR-03.')
    # ---- 2 potongan sudut
    c=m_sudut(20.0,650,283.0); c.solve(eps=.002,gap=.25,sub=1.0); c.draw(D.ax); a=c.p; zg=lambda x: E_EAVE+SLOPE*x+DV2
    R=[(a(4.3,3.0,zg(4.3)+.15),'atap galvalume 0,40 mm\n+ sekrup roofing'),(a(3.62,2.0,zg(3.62)+.07),'trekstang Ø12, 2 baris per petak'),(a(3.45,-.35,zg(3.43)+.08),'gording CNP 125×50×20×2,0\n@1,20 pada siku L 50×50×5'),
       (a(2.75,.0-.06,zg(2.75)-.02),'kuda-kuda WF 250×125×6×9'),(a(4.3,-.285,7.2),'seng 0,35 mm vertikal,\nsekrup roofing @30'),(a(.75,-.06,E_EAVE+SLOPE*.75-DV2-.09),'haunch 1,50 m, end plate 16\n+ baut M20 A325'),
       (a(1.7,-.25,6.0),'leger CNP 125 + isian besi\nØ10, +3,00/+4,50/+6,00 [STD]'),(a(.05,-.06,4.0),'kolom WF 250×125×6×9\n+1,50 s/d +7,50'),(a(3.6,-.23,1.5),'bata ringan t 10, ±0,00 s/d\n+3,00, plester + aci 2 sisi'),
       (a(.17,-.125,E_PED+.01),'base plate 350×250×16,\n4 angkur M19, grout 30'),(a(2.0,1.25,-.10),'wiremesh M8-150'),(a(3.0,-.10,-.25),'sloof 20×40, 4D13 + 2D10,\nØ8-150'),(a(.2,-.2,.2),'pedestal 40×60, 8D16'),
       (a(4.25,1.05,-2.05),'tanah dasar dipadatkan'),(a(2.9,2.4,0),'lantai beton K-300 t 15,\ndilatasi @6,00'),(a(.6,-.75,-1.7),'pondasi plat P1\n1,50×1,50×0,40'),(a(.5,-.85,-1.925),'lantai kerja K-100 t 5'),(a(.55,-.08,-3.0),'2 strauss Ø30 K-250, dipotong;\nujung di −5,90')]
    kolom_label(R,768.5,574,214)
    for p,P_,q,t in ((a(-.48,6.55,3.0),[(499.5,560),(499.5,570.6)],(498.5,574),'RD PVC Ø4", klem @1,50 m'),(a(-.86,4.9,zg(-.86)+.06),[(528,549.5)],(504,557),'talang luar BJLS 0,5,\nbracket @1,00 m')):
        ln([p]+P_,.15,z=25,layer='LEADER'); D.ax.add_patch(Circle(p,.5,fc=INK,ec='white',lw=.1*MM,zorder=26)); T(*q,t,linespacing=1.12,z=27)
    judul(497,217,'2','POTONGAN SUDUT TIMUR LAUT','SKALA 1 : 50 isometri, lapis dibuka bertahap')
    utara_iso(c,514,240,8)
    # ---- 3 kompleks
    k=m_kompleks(0.5,618.5,120.5); k.solve(eps=.02,gap=3); k.draw(D.ax)
    for u in KX['unit']:
        X0,X1,Y0,Y1=-u['x1'],-u['x0'],u['z0'],u['z1']; xm=(X0+X1)/2; T(*k.p(X0+5.4,(Y0+Y1)/2,zt(5.4)),u['k'],T25,'center',w='bold',z=26,rotation=-30 if False else 0)
    for q,t,rt in ((k.p(-158.5,62,0),'JALAN RAYA',-30),): T(*q,t,F(2.2),'center',rotation=rt,rotation_mode='anchor',z=26)
    for p,q,t in ((k.p(-118.2,-41,11.4),(664,57.5),'kantor 3 lantai 20×30'),(k.p(-149,8,0),(520,85) if False else (531,58),'jembatan & gerbang')):
        ln([p,(q[0]-5 if q[0]>600 else q[0]+3,q[1]+(0 if q[0]>600 else 3.2))]+([(q[0]-1,q[1])] if q[0]>600 else []),.15,z=25,layer='LEADER'); D.ax.add_patch(Circle(p,.5,fc=INK,ec='white',lw=.1*MM,zorder=26)); T(*q,t,z=27)
    judul(497,197,'3','KOMPLEKS 24 GUDANG','SKALA 1 : 2.000 isometri')
    grp={}
    for u in KX['unit']: grp.setdefault(u['zona'],[]).append(u['k'])
    x,y=750.5,127; T(x,y,'ZONA FUNGSI (tapak lantai, m²)',F(2.6),w='bold'); y-=6.2
    ar={}
    for u in KX['unit']: ar[u['zona']]=ar.get(u['zona'],0)+(u['x1']-u['x0'])*(u['z1']-u['z0'])
    for z in ('IN','QC','RM','RP','PK','FG','OUT','RMA','GD'):
        D.ax.add_patch(Rectangle((x,y-1.8),5,3.6,fc=ZN[z][0],ec=INK,lw=.18*MM,zorder=20)); T(x+7,y,ZN[z][1]); T(826,y,rb(ar[z]),ha='right',w='bold'); y-=6.9
    ln([(x,y+3.2),(826,y+3.2)],.25); T(x,y,'24 gudang',w='bold'); T(826,y,rb(sum(ar.values())),ha='right',w='bold')
    return s,c,k
# =====================================================================  ARS-00 SAMPUL
ORG='#e67817'
DAFTAR=[('ARS-00','Sampul','data proyek, daftar gambar, legenda, peta lokasi'),('ARS-01','Situasi','siteplan, intensitas, potongan tapak'),('ARS-02','Denah','blok A1–A4, isi sesuai fungsi, pojok, pintu'),
        ('ARS-03','Tampak','utara, selatan, timur, deret blok A & B'),('ARS-04','Potongan','melintang, memanjang, perspektif dalam'),('ARS-05','Detail arsitektur','pintu, kanopi, nok, talang, jalusi, jadwal'),
        ('ARS-06','Aksonometri','gudang terurai, potongan sudut, kompleks'),('ARS-07','Detail gerbang & perkerasan','gerbang, pos jaga, perkerasan, saluran belok sumur'),
        ('STR-01','Rencana pondasi','pondasi, strauss, sloof, rekap 24 unit'),('STR-02','Detail pondasi & beton','penulangan P1, pedestal, sloof, lantai'),
        ('STR-03','Rencana kolom & atap','portal, diagram momen, cek struktur, berat baja'),('STR-04','Detail sambungan baja','base plate, haunch, bubungan, gording'),('STR-05','Jembatan','jembatan akses di atas saluran')]
def geo(g,fc='none',ec=INK,w=.13,z=10,layer='0',ls='-'):
    for q in ([g] if g.geom_type in ('Polygon','LineString') else getattr(g,'geoms',[])):
        if q.is_empty: continue
        if q.geom_type=='LineString': ln(list(q.coords),w,ec,z,ls,layer)
        elif q.geom_type=='Polygon':
            with CADL.layer(layer): D.ax.add_patch(PathPatch(_path(q),fc=fc,ec=ec if w else 'none',lw=w*MM,zorder=z,ls=ls))
        else: geo(q,fc,ec,w,z,layer,ls)
def teks(x,y,t,mm,w='normal',c=INK,ha='left',va='center',**k): return T(x,y,t,F(mm),ha,va,c,w,**k)
def kepala(x,y,t,x1):
    ln([(x,y+4.6),(x1,y+4.6)],.5,z=20); teks(x,y,t,3.5,'bold')
def keyplan_besar(ox,oy,sc):
    """site 1:1000 garis halus; (ox,oy) = titik x=0,z=0 proyek."""
    f=lambda x,z:(ox+x*sc,oy-z*sc); pg=lambda o,h=():SP([f(*q) for q in o],[[f(*q) for q in r] for r in h]).buffer(0)
    S=PJ['site']; B=pg(S['zona'][0]['p'][0]['o'])
    # sekitar: jalan raya + saluran
    zr=[z for z in S['zona'] if 'Jalan raya' in z['n']][0]['p'][0]['o']; jr=pg(zr); lim=SBOX(ox-206*sc,oy-90*sc,ox+168*sc,oy+107*sc)
    geo(jr.intersection(lim),'#ececea',INK,.18,8,'A-JALAN'); xk=(146.48,149.18); kl=SBOX(*f(xk[0],87),*f(xk[1],-66)); geo(kl,'#cfe2f1',BLU,.13,8.1,'A-SALURAN')
    geo(B,'#ffffff',INK,.0,8.2,'A-TAPAK')
    st={'grass':('#e9f0de','#8fa676'),'paving':('#f7f6f3','#aaa'),'grassBlock':('#eef2e4','#9aa886'),'asphalt':('#efefee','#aaa'),'concrete':('#f4f3f0','#999')}
    for z in S['zona']:
        if z['mat'] not in st or 'rangka' in z['n'] or 'raya' in z['n']: continue
        for p in z['p']: geo(pg(p['o'],p.get('h',[])),st[z['mat']][0],st[z['mat']][1],.09,8.4,'A-PERKERASAN')
    for z in S['zona']:
        if z['mat']=='mark':
            for p in z['p']:
                g=pg(p['o']); 
                if g.area>.02: geo(g,'#b9b9b6','none',0,8.5,'A-MARKA')
    for m in S['massa']:
        if m['mat']=='machY': continue
        for p in m['p']: geo(pg(p['o'],p.get('h',[])),'#ffffff' if 'Jembatan' in m['n'] else '#444',INK,.09 if 'Jembatan' not in m['n'] else .25,8.8 if 'Jembatan' not in m['n'] else 8.6,'A-PAGAR')
    geo(SP(B.exterior),'none',INK,.35,9.5,'A-BATAS',(0,(14,2.5,2,2.5)))
    # bangunan + bayangan
    G=[(b['x0'],b['x1'],b['z0'],b['z1']) for b in PJ['konteks']['bangunan']]
    for b in PJ['konteks']['bangunan']:
        q=(b['x0'],b['x1'],b['z0'],b['z1']); d=b['h']*.35*sc; bx=SBOX(*f(q[0],q[3]),*f(q[1],q[2])); geo(SP([(x+d,y-d*.8) for x,y in bx.exterior.coords]),'#d2d2ce','none',0,8.7,'A-BAYANGAN'); geo(bx,'#ffffff',INK,.25,9,'A-BANGUNAN')
        if q[1]-q[0]>9 and b['h']>10: D.h_lines([f(q[0],q[2]),f(q[1],q[2]),f(q[1],q[3]),f(q[0],q[3])],ang=45,sp=1.6,c='#999',lw=.09*MM,z=9.1,layer='HATCH-KANTOR')
    for u in KX['unit']:
        x0,x1,z0,z1=u['x0'],u['x1'],u['z0'],u['z1']; xm=(x0+x1)/2; d=7.5*.35*sc
        geo(SP([f(x0,z0),f(x1,z0),f(x1,z1),f(x0,z1)]).buffer(0) and SP([(a+d,b-d*.8) for a,b in (f(x0,z0),f(x1,z0),f(x1,z1),f(x0,z1))]),'#d2d2ce','none',0,8.7,'A-BAYANGAN')
    for u in KX['unit']:
        x0,x1,z0,z1=u['x0'],u['x1'],u['z0'],u['z1']; xm=(x0+x1)/2; tip=u['k'] in ('A1','A2','A3','A4')
        geo(SP([f(x0,z0),f(xm,z0),f(xm,z1),f(x0,z1)]),'#fbe9d8' if tip else '#ffffff','none',0,9,'A-GUDANG'); geo(SP([f(xm,z0),f(x1,z0),f(x1,z1),f(xm,z1)]),'#f7ddc4' if tip else '#f1f1ef','none',0,9,'A-GUDANG')
        zz=np.arange(z0+1.5,z1-.5,1.5); xt=SBOX(xm-5.4,(z0+z1)/2-26,xm+4.8,(z0+z1)/2+26)
        for z in zz:
            g=LineString([(x0,z),(x1,z)]).difference(xt)
            for q in getattr(g,'geoms',[g]): ln([f(*c) for c in q.coords],.05,'#8c8c8c',9.1,layer='A-ATAP')
        g=LineString([(xm,z0),(xm,z1)]).difference(xt)
        for q in getattr(g,'geoms',[g]): ln([f(*c) for c in q.coords],.13,INK,9.2,(0,(8,2,1.5,2)),layer='A-NOK')
        geo(SP([f(x0,z0),f(x1,z0),f(x1,z1),f(x0,z1)]),'none',INK,.25,9.3,'A-GUDANG')
        zd=z0 if u['d']==1 else z1; ln([f(xm-2.5,zd),f(xm+2.5,zd)],.9,ORG if tip else INK,9.6,layer='A-PINTU')
        zc=(z0+z1)/2; cx,cy=f(xm,zc); teks(cx-1.7,cy+18.0,u['k'],3.6,'bold',ha='center',rotation=90,layer='A-TEKS') if False else None
        T(cx-2.4,cy,u['k'],F(3.4),'center',w='bold',rotation=90,z=30); T(cx+2.7,cy,u['f'],F(2.2),'center',rotation=90,z=30,c='#333')
    for g in KX['grup']:
        us=sorted([u for u in KX['unit'] if u['k'] in g['u']],key=lambda u:-u['x1'])
        for a_,b_ in zip(us[:-1],us[1:]): ln([f(a_['x0'],max(a_['z0'],b_['z0'])),f(a_['x0'],min(a_['z1'],b_['z1']))],.7,INK,9.7,layer='A-FIREWALL')
    c=[f(12.24,16),f(104.24,16),f(104.24,82),f(12.24,82)]; geo(SP(c).buffer(.9,join_style='mitre'),'none',ORG,.7,9.8,'A-TANDA')
    T(*f(-45,8),'JALAN AKSES PABRIK 16,00 m',F(2.5),'center',z=30); T(*f((min(q[0] for q in zr)+max(q[0] for q in zr))/2,-28),'JALAN RAYA',F(2.5),'center',rotation=90,z=30)
    for x_,z_ in ((7.24,49),(-71.76,49),(7.24,-34),(-94.76,-38)): T(*f(x_,z_),'JEDA API 10 m',F(2.2),'center',rotation=90,z=30,bg='#eef2e4')
    kx=PJ['konteks']['bangunan'][0]; T(*f((kx['x0']+kx['x1'])/2,(kx['z0']+kx['z1'])/2),'KANTOR\n3 LANTAI',F(2.2),'center',w='bold',bg='white',z=31,linespacing=1.15)
    T(*f(122,40),'APRON\nTRUK',F(2.2),'center',z=31,linespacing=1.15)
    return f,lim
def peta(x0,y0,x1,y1,sc,cx,cz):
    O=json.load(open(ENG+'/osm.json')); fr=SBOX(x0,y0,x1,y1); mx,my=(x0+x1)/2,(y0+y1)/2; f=lambda x,z:(mx+(x-cx)*sc,my-(z-cz)*sc)
    geo(fr,'#fbfaf7','none',0,5,'A-PETA'); site=[f(*q) for q in O['hole']]; Sg=SP(site)
    for i,w in enumerate(O['water']): geo(SP([f(*q) for q in w]).buffer(.18 if len(w)>4 else 0).intersection(fr),'#cfe2f1',BLU,.13,6,'A-AIR')
    R=[(r['w'],LineString([f(*q) for q in r['l']])) for r in O['roads']]
    for k,(a_,b_) in enumerate(((.5,'#555'),(0.,'white'))):
        for w,l in R: 
            h=(1.05 if w>=6 else .55)+(0.18 if k==0 else 0); geo(l.buffer(h,cap_style='flat',join_style='round').intersection(fr),b_,'none',0,6.4+(.1 if k else 0)+(.02 if w>=6 else 0),'A-JALAN')
    H=[SP([f(*q) for q in b['p']]) for b in O['buildings']]; H=[h for h in H if h.is_valid and fr.contains(h) and not h.intersects(Sg)]
    from matplotlib.collections import PatchCollection
    with CADL.layer('A-RUMAH'): D.ax.add_collection(PatchCollection([PathPatch(_path(h)) for h in H],fc='#8d8a84',ec='none',lw=0,zorder=6.8))
    # radius 500 m dari gerbang
    gx,gy=f(142.5,8.8); 
    for r in (250,500):
        g=LineString([(gx+r*sc*math.cos(t),gy+r*sc*math.sin(t)) for t in np.linspace(0,2*math.pi,181)]).intersection(fr); geo(g,'none','#666',.13,7,'A-RADIUS',(0,(6,3)))
        T(gx+r*sc*math.cos(math.radians(140)),gy+r*sc*math.sin(math.radians(140)),f'{r} m',F(2.2),'center',bg='#fbfaf7',z=8)
    geo(Sg,'#fbe3cc',INK,.35,7.2,'A-TAPAK'); T(f(-203,0)[0]-1.6,f(0,-12)[1],'TAPAK',F(2.6),'right',w='bold',c='#b4540a',z=8)
    for u in KX['unit']: geo(SP([f(u['x0'],u['z0']),f(u['x1'],u['z0']),f(u['x1'],u['z1']),f(u['x0'],u['z1'])]),ORG,'#ffffff',.13,7.3,'A-GUDANG')
    # silang koordinat UTM tiap 500 m
    _,_,G=units(); 
    for E in range(648500,651501,500):
        for N in range(9178500,9181001,500):
            u,v=G.u2l(E,N); p=f(146.48-u,84.5-v)
            if x0+4<p[0]<x1-4 and y0+4<p[1]<y1-4:
                a=math.radians(3.96); ca,sa=math.cos(a)*2.2,math.sin(a)*2.2; ln([(p[0]-ca,p[1]-sa),(p[0]+ca,p[1]+sa)],.18,z=7.6,layer='A-GRID'); ln([(p[0]+sa,p[1]-ca),(p[0]-sa,p[1]+ca)],.18,z=7.6,layer='A-GRID')
                T(p[0]+(3.4 if E<650000 else -3.4),p[1],'E '+rb(E)+'  N '+rb(N),F(2.2),ha='left' if E<650000 else 'right',z=7.7) if (E,N) in ((649000,9180000),(650500,9179500)) else None
    geo(fr,'none',INK,.35,12,'A-PETA')
    T(f(171,-430)[0]+2.4,f(171,-430)[1],'JALAN RAYA',F(2.2),'center',rotation=89,z=9,bg='#fbfaf7')
    lx,ly=f(-28,0); return f
def utara(x,y,r=8.5,rot=3.96):
    a=math.radians(rot); f=lambda q,w:(x+q*math.cos(a)-w*math.sin(a),y+q*math.sin(a)+w*math.cos(a))
    with CADL.layer('SIMBOL'):
        D.ax.add_patch(Circle((x,y),r,fc='white',ec=INK,lw=.25*MM,zorder=30)); D.ax.add_patch(MPoly([f(0,r),f(-r*.36,-r*.72),f(0,-r*.42)],fc=INK,ec=INK,lw=.18*MM,zorder=31)); D.ax.add_patch(MPoly([f(0,r),f(r*.36,-r*.72),f(0,-r*.42)],fc='white',ec=INK,lw=.18*MM,zorder=31))
    q=f(0,r+3.0); T(q[0],q[1],'U',F(3.2),'center',w='bold',rotation=rot,layer='SIMBOL')
def skala_grafis(x,y,sc,tot,st):
    n=int(round(tot/st))
    for i in range(n): D.ax.add_patch(Rectangle((x+i*st*sc,y),st*sc,1.2,fc=INK if i%2==0 else 'white',ec=INK,lw=.13*MM,zorder=30))
    for i in (0,n): T(x+i*st*sc,y+3.2,f'{i*st:g}'.replace('.',',')+(' m' if i==n else ''),F(2.2),'center')
def qr(url,x,y,w):
    import cv2; m=cv2.QRCodeEncoder_create().encode(url); m=m[:,:] if m.ndim==2 else m[:,:,0]; ys,xs=np.where(m<128); m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]; n=m.shape[0]; k=w/n
    g=shapely.union_all([SBOX(x+j*k,y+(n-1-i)*k,x+(j+1)*k,y+(n-i)*k) for i in range(n) for j in range(n) if m[i,j]<128]).buffer(0)
    with CADL.layer('SIMBOL'): D.ax.add_patch(PathPatch(_path(g),fc=INK,ec='none',zorder=30))
def ARS00():
    lembar('SAMPUL, DAFTAR GAMBAR\n& LEGENDA','ARS-00','01'); from PIL import Image; import matplotlib.font_manager as FM
    # ---- gambar utama 16:9, menempel ke sudut kanan atas bingkai
    hx0,hy0,hx1,hy1=331.0,302.75,831.0,584.0; src=REF+'/hero.jpg'; src=src if os.path.exists(src) else REF+'/n1_udara.jpg'; im=Image.open(src).convert('RGB'); w,h=im.size; r=(hx1-hx0)/(hy1-hy0)
    if w/h>r: q=int(h*r); im=im.crop(((w-q)//2,0,(w-q)//2+q,h))
    else: q=int(w/r); t=int((h-q)*.5); im=im.crop((0,t,w,t+q))
    print('HERO',src,im.size); D.ax.imshow(np.asarray(im),extent=(hx0,hx1,hy0,hy1),aspect='auto',interpolation='none',zorder=15); D.ax.set_xlim(0,841); D.ax.set_ylim(0,594); geo(SBOX(hx0,hy0,hx1,hy1),'none',INK,.7,21,'KOP')
    # ---- judul proyek
    X=28; D.ax.add_patch(Rectangle((262,564.2),60,2.2,fc=ORG,ec='none',zorder=20))
    for i,(a_,b_) in enumerate((('GAMBAR KERJA','bold'),('Revisi 1','normal'),('22-12-2026','normal'))): teks(322,558-i*6.2,a_,3.2,b_,ha='right')
    qr('https://pabrik-inscom-mojowiryo.vercel.app',294,470.3,28); teks(290,477.2,'Model 3D',2.5,ha='right'); teks(290,472.6,'interaktif',2.5,ha='right')
    fp=FM.FontProperties(fname='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf')
    from matplotlib.textpath import TextPath; from matplotlib.transforms import Affine2D
    tp=lambda t:TextPath((0,0),t,size=100,prop=fp); b0=tp('Mojowiryo').get_extents(); k_=294/(b0.x1-b0.x0); pit=100*k_*.86
    for i,t in enumerate(('Mojowiryo','INScom','Pabrik')):      # jejak huruf vektor (DXF tidak bergantung font)
        q=tp(t); bb=q.get_extents(); pt_=q.transformed(Affine2D().translate(-bb.x0,0).scale(k_).translate(X,418+i*pit))
        with CADL.layer('JUDUL'): D.ax.add_patch(PathPatch(pt_,fc=INK,ec='none',lw=0,zorder=22))
    # ---- data proyek
    dt=[('Pemilik','INScom'),('Perencana','PT Selaras Adhi Perkasa'),('Lokasi','Desa Mojowiryo, Kec. Kemlagi,\nKab. Mojokerto, Jawa Timur'),('Koordinat UTM 49S','E 649.896  N 9.179.800\n(sudut tenggara lahan)'),
        ('Luas lahan','55.583 m²'),('Gudang','24 unit, 38.364 m²'),('Bentang & jarak as','23,00 m, portal @6,00 m'),('Tinggi','kolom +7,50, bubungan +10,83')]
    for i,(a,b) in enumerate(dt):
        x=X+(i%2)*150; y=389-(i//2)*21.5; ln([(x,y+5.2),(x+(144 if i%2 else 142),y+5.2)],.18,z=20); teks(x,y+1.2,a,2.5,c='#666'); T(x,y-2.4,b,F(3.1),va='top',w='bold',linespacing=1.12)
    # ---- daftar gambar
    kepala(X,289,'DAFTAR GAMBAR',226); y=279.5; pt=17.05
    for i,(no,t,isi) in enumerate(DAFTAR):
        yy=y-i*pt; ln([(X,yy+4.8),(226,yy+4.8)],.35 if no in ('STR-01',) else .13,z=20) if i else None
        if no=='ARS-00': pass
        teks(X,yy-1.4,no,4.2,'bold'); teks(X+38,yy-1.4,t,3.6,'bold'); teks(X+38,yy-7.4,isi,2.5,c='#444'); teks(226,yy-1.4,f'{i+1:02d}',4.2,ha='right',c='#666')
    # ---- key plan 1:1000
    kepala(240,289,'KEY PLAN',608); T(608,289,'SKALA 1 : 1.000',T25,ha='right'); oy=177.5; f,lim=keyplan_besar(240+203.5,oy,1.0)
    utara(338,266,7.5); skala_grafis(440,266,1.0,100,25)
    # tanda blok tipikal
    p=f(58,82); ln([p,(p[0],91.2)],.35,ORG,z=25); D.ax.add_patch(Rectangle((p[0]-73,85.0),146,6.2,fc=ORG,ec='none',zorder=25)); T(p[0],88.1,'BLOK TIPIKAL A1–A4: ARS-02 s/d ARS-06, STR-01 s/d STR-04',F(2.4),'center',c='white',w='bold',z=26)
    # ---- singkatan
    SG=[('WF','profil I sayap lebar'),('CNP','kanal C berbibir'),('HTB','baut mutu tinggi A325'),('BJTS','baja tulangan sirip'),('BJTP','baja tulangan polos'),('BJLS','plat baja lapis seng'),('RD','talang tegak'),('PL','plat baja'),
        ('K1','kolom tipe 1'),('P1','pondasi plat tipe 1'),('S1','sloof tipe 1'),('GSB','garis sempadan'),('KDB','koef. dasar bangunan'),('KDH','koef. dasar hijau'),('KRK','keterangan rencana kota'),('PBG','persetujuan bangunan'),
        ('SKK','sertifikat ahli konstruksi'),('SNI','standar nasional'),('PJU','penerangan jalan'),('RMA','retur & garansi')]
    kepala(240,76.5,'SINGKATAN',608)
    for i,(a,b) in enumerate(SG): x=240+(i//4)*74.5; yy=69.6-(i%4)*5.0; teks(x,yy,a,2.4,'bold'); teks(x+12.5,yy,b,2.3)
    # ---- peta lokasi 1:10.000
    kepala(622,289,'PETA LOKASI',829); T(829,289,'SKALA 1 : 10.000',T25,ha='right'); peta(622,171,829,284.5-2,.1,60,-30); utara(817,268,6.0); 
    skala_grafis(628,174.5,.1,500,250); T(827,174.8,'© OpenStreetMap; rumah indikatif',F(2.2),ha='right',z=30,bg='#fbfaf7')
    legenda(622,162)
def legenda(x,y):
    kepala(x,y,'BAHAN',x+62); kepala(x+70,y,'SIMBOL',x+134); kepala(x+142,y,'GARIS',x+207)
    p=11.3; y0=y-9.5; K=lambda i:[(x,y0-i*p-4),(x+17,y0-i*p-4),(x+17,y0-i*p+4),(x,y0-i*p+4)]
    B=['beton bertulang','baja terpotong','bata ringan t 10','firewall bata penuh','seng / galvalume','tanah asli / urug','air, saluran','paving, grass block','rumput']
    for i,t in enumerate(B):
        P=K(i)
        if i==0: D.h_concrete(P,seed=2,sp=1.3,edge=False)
        elif i==1: poly(P,fc='#f2c4bd',ec='none',z=4); D.h_lines(P,45,1.5,c=STEEL,lw=.13*MM)
        elif i==2: D.h_brick(P,h=2,w=5,c='#8f8763',bg='#f6eed8')
        elif i==3: D.h_brick(P,h=2,w=5,c='#6d5a2c',bg='#ecd2a6')
        elif i==4: poly(P,fc='#e6ecf0',ec='none',z=4); D.h_lines(P,90,1.2,c='#6f7a82',lw=.13*MM)
        elif i==5: poly(P,fc='#ead9c0',ec='none',z=4); D.h_lines(P,45,.9,c='#8f7650',lw=.13*MM)
        elif i==6: D.h_water(P,sp=1.6)
        elif i==7: D.h_brick(P,h=1.6,w=3.2,c='#999',bg='#f4f3f0')
        else:
            poly(P,fc='#e3edd5',ec='none',z=4); rng=np.random.default_rng(3)
            for _ in range(26):
                a,b=rng.uniform(x+1,x+16),rng.uniform(P[0][1]+.8,P[2][1]-1.4)
                for d in (-.45,0,.45): ln([(a,b),(a+d,b+1.0-abs(d)*.4)],.09,'#5f7a45',4.6,layer='HATCH-RUMPUT')
        poly(P,fc='none',ec=INK,lw=.25*MM,z=8); teks(x+20.5,y0-i*p,t,2.5)
    xs=x+70; c=lambda i:(xs+8.5,y0-i*p)
    S_=['as kolom','elevasi dari ±0,00','arah potongan / lembar','nomor gambar / lembar','nomor lapis di ARS-06','utara','ukuran (m)','penunjuk keterangan','tambahan standar']
    for i,t in enumerate(S_):
        a,b=c(i); C_=lambda r,**k: D.ax.add_patch(Circle((a,b),r,zorder=9,ec=INK,lw=.25*MM,**k))
        if i==0: C_(4.2,fc='white'); T(a,b,'A',F(3.2),'center',w='bold')
        elif i==1: poly([(a-6,b+2.6),(a-2,b+2.6),(a-4,b-.6)],fc='white',lw=.25*MM,z=9); ln([(a-7,b-.6),(a+7,b-.6)],.18); T(a-1,b+1.7,'+7,50',F(2.2))
        elif i==2: D.ax.add_patch(MPoly([(a-4.6,b),(a+4.6,b),(a,b+5.2)],fc=INK,zorder=8.6)); C_(3.6,fc='white'); ln([(a-3.6,b),(a+3.6,b)],.13); T(a,b+1.7,'A',F(2.2),'center',w='bold'); T(a,b-1.8,'05',F(2.2),'center')
        elif i==3: C_(4.6,fc='white'); ln([(a-4.6,b),(a+4.6,b)],.13); T(a,b+2.0,'D1',F(2.2),'center',w='bold'); T(a,b-2.0,'STR',F(2.2),'center') if False else T(a,b-2.0,'12',F(2.2),'center')
        elif i==4: C_(4.6,fc=INK); T(a,b,'1',F(3.0),'center',c='white',w='bold')
        elif i==5:
            C_(4.2,fc='white'); D.ax.add_patch(MPoly([(a,b+4.2),(a-1.5,b-3),(a,b-1.8)],fc=INK,zorder=9.2)); D.ax.add_patch(MPoly([(a,b+4.2),(a+1.5,b-3),(a,b-1.8)],fc='white',ec=INK,lw=.13*MM,zorder=9.2))
        elif i==6: ln([(a-7.5,b-1.5),(a+7.5,b-1.5)],.13); [ln([(q-.9,b-2.4),(q+.9,b-.6)],.35) for q in (a-7.5,a+7.5)]; T(a,b+1.1,'6,00',F(2.2),'center')
        elif i==7: ln([(a-7,b-2.5),(a-1,b+1.5),(a+7,b+1.5)],.15); D.ax.add_patch(Circle((a-7,b-2.5),.6,fc=INK,zorder=9))
        else: T(a,b,'[STD]',F(2.8),'center',w='bold')
        teks(xs+20.5,b,t,2.5)
    xs=x+142
    for i,(w,ls,col,t) in enumerate(((.70,'-',INK,'terpotong'),(.35,'-',INK,'tepi benda'),(.18,'-',INK,'detail'),(.13,'-','#8a8a8a','di belakang potongan'),(.13,(0,(12,2.5,2,2.5)),INK,'as'),(.25,(0,(5,2.5)),INK,'tersembunyi'),(.35,(0,(14,2.5,2,2.5)),INK,'batas lahan'),(.70,'-',ORG,'blok tipikal'))):
        b=y0-i*p; ln([(xs,b),(xs+17,b)],w,col,9,ls); teks(xs+20.5,b,t,2.5)
    b=y0-8*p; T(xs,b,'teks merah',T25,c=RED,w='bold'); teks(xs+20.5,b,'hasil cek struktur',2.5)
def simpan(no,dxf):
    import textcheck as TC
    ov=TC.overlaps(D.fig); print(f'TEXT-OVERLAP {no}: {len(ov)}')
    for ar,a_,b_ in ov[:30]: print(f'  {ar:6.2f} @({a_[0]:.0f},{a_[1]:.0f}) [{a_[4]}] x [{b_[4]}]')
    kecil=[(t.get_text()[:30],round(t.get_fontsize()/MM*.727,2)) for t in D.ax.texts if t.get_fontsize()/MM*.727<2.19 and t.get_gid()!='KOP']; print('TEKS<2,2 mm (di luar kop):',len(kecil),kecil[:6])
    D.fig.savefig(f'{OUT}/{no}.pdf'); D.fig.savefig(f'/tmp/f_ref/{no}.png',dpi=95)
    if os.environ.get('DXF','1')=='1':
        import dxfexport, ezdxf; dxfexport.export(D.fig,f'{OUT}/{dxf}.dxf'); d=ezdxf.readfile(f'{OUT}/{dxf}.dxf'); print('AUDIT',dxf,len(d.audit().errors),'error')
if __name__=='__main__':
    q=sys.argv[1:] or ['ARS-06','ARS-00']
    if 'ARS-06' in q: ARS06(); simpan('ARS-06','ARS-06 Aksonometri')
    if 'ARS-00' in q: ARS00(); simpan('ARS-00','ARS-00 Sampul')
