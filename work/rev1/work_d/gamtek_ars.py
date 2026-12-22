"""Gambar kerja arsitektur Rev.1 Pabrik INScom Mojowiryo: ARS-02 denah, ARS-03 tampak, ARS-04 potongan, ARS-05 detail,
ARS-07 gerbang, pos jaga, perkerasan.
python gamtek_ars.py [ARS-02 ...]   env DXF=0 untuk lewati DXF; OUT folder keluaran; PNG folder pratinjau."""
import sys, os, math, numpy as np
from gparams import *
from ars_sym import *
from ars_kit import _gray,_parts,_sh,_cl
import draftkit as D, logo_inscom as LI
OUT=os.environ.get('OUT','/home/claude/gam/out'); os.makedirs(OUT,exist_ok=True); PNG=os.environ.get('PNG','/tmp/d')
BL=blocks(); NOL=66.0
JUD={'ARS-02':('DENAH GUDANG TIPIKAL\nBLOK A1–A4',3,'DENAH'),'ARS-03':('TAMPAK GUDANG',4,'TAMPAK'),'ARS-04':('POTONGAN GUDANG',5,'POTONGAN'),'ARS-05':('DETAIL ARSITEKTUR',6,'DETAIL ARSITEKTUR'),'ARS-07':('GERBANG, POS JAGA\n& PERKERASAN',8,'DETAIL GERBANG')}
FUNG={'A1':('Receiving & inspeksi masuk','IN'),'A2':('QC lab & uji fungsi','QC'),'A3':('Gudang bahan impor','RM'),'A4':('Gudang bahan impor','RM')}
E_PAR=8.80                      # puncak parapet firewall = muka atap di talang (±+7,80) + 1,00
T_FW=0.15                       # tebal jadi firewall (asumsi: bata ringan 10 + plester 2 sisi)
ANG=math.atan(SLOPE); CO=math.cos(ANG); DR=WF['d']/CO    # tinggi vertikal kuda-kuda
rup=lambda s: E_EAVE+SLOPE*(SPAN/2-abs(s-SPAN/2))          # garis kerja kuda-kuda pada jarak s dari as kiri
E_GT=0.125/CO                   # tinggi vertikal gording
roof=lambda s: rup(s)+DR/2+E_GT # muka atap
def ribu(x): return f'{x:,.0f}'.replace(',','.')
def begin(no):
    j,n,_=JUD[no]; sheet(no,j,n)
def finish(no):
    tag=JUD[no][2]; dxf=f'{OUT}/{no} {tag}.dxf' if os.environ.get('DXF','1')=='1' else None
    import textcheck as TC
    ov=TC.overlaps(D.fig); print(f'TEXT-OVERLAP {no}: {len(ov)}')
    for ar,a_,b_ in ov[:30]: print(f'  {ar:6.2f} @({a_[0]:.0f},{a_[1]:.0f}) [{a_[4]}] x @({b_[0]:.0f},{b_[1]:.0f}) [{b_[4]}]')
    # teks < 2,2 mm di luar kop, teks keluar bingkai
    for b in TC.text_boxes(D.fig):
        if b[0]<20 or b[2]>831 or b[1]<10 or b[3]>584: print('  KELUAR BINGKAI',b)
    for a in D.fig.axes:
        for t in a.texts:
            if t.get_gid()!='KOP' and t.get_fontsize()*25.4/72*CAP<2.19: print('  KECIL',round(t.get_fontsize()*25.4/72*CAP,2),t.get_text()[:30])
    D.fig.savefig(f'{OUT}/{no}.pdf'); D.fig.savefig(f'{PNG}/{no}.png',dpi=100)
    if dxf:
        import dxfexport, ezdxf; dxfexport.export(D.fig,dxf); au=ezdxf.readfile(dxf).audit(); print('AUDIT',no,'error',len(au.errors),'fix',len(au.fixes))
    D.plt.close(D.fig)

# ============================== DENAH ==============================
def wfp(v,x,y,rot=0,z=8):
    """WF 250×125×6×9 di denah, badan searah x."""
    d,b,tw_,tf=WF['d'],WF['bf'],WF['tw'],WF['tf']
    P=[(-d/2,-b/2),(-d/2+tf,-b/2),(-d/2+tf,-tw_/2),(d/2-tf,-tw_/2),(d/2-tf,-b/2),(d/2,-b/2),(d/2,b/2),(d/2-tf,b/2),(d/2-tf,tw_/2),(-d/2+tf,tw_/2),(-d/2+tf,b/2),(-d/2,b/2)]
    pol(v.pts([(x+p,y+q) for p,q in P]),fc=INK if v.sc<20 else C_ST,ec=INK if v.sc<20 else C_STL,lw=HH if v.sc<20 else MD,z=z,layer='S-KOLOM')
def keyplan(x0,y0,sc,hl,h=2.2):
    u,o,G=units(); LOC=G.LOC; umax=max(c[0] for c in LOC); kp=lambda uu,vv:(x0+(umax-uu)*sc,y0+vv*sc)
    with CADL.layer('KEYPLAN'):
        pol([kp(a,b) for a,b in LOC],fc='#f6f7f3',lw=SS,z=5); r0,r1=G.P['V_R0'],G.P['V_R1']
        pol([kp(0.12,r0),kp(umax-8,r0),kp(umax-8,r1),kp(0.12,r1)],fc='#dfe1e3',ec='none',z=5.1); pol([kp(-1,-7),kp(-4.5,-7),kp(-4.5,148),kp(-1,148)],fc=C_H2O,ec='none',z=5.05)
        for x in u:
            on=x['blok']==hl[0] and x['no'] in hl[1]; P=[kp(x['u0'],x['v0']),kp(x['u1'],x['v0']),kp(x['u1'],x['v1']),kp(x['u0'],x['v1'])]
            pol(P,fc=C_STL if on else ('#e9efe2' if x.get('arsir') else '#fbfbfa'),lw=HH,z=5.2)
            if not x.get('arsir'): T(*kp((x['u0']+x['u1'])/2,(x['v0']+x['v1'])/2),f"{x['blok']}{x['no']}",h=h+(.6 if on else 0),ha='center',b=1 if on else 0,c='white' if on else INK,layer='KEYPLAN')
        b=o['kantor']; pol([kp(b[0],b[2]),kp(b[1],b[2]),kp(b[1],b[3]),kp(b[0],b[3])],fc='#d5d5d5',lw=HH,z=5.25); T(*kp((b[0]+b[1])/2,(b[2]+b[3])/2),'K',h=2.2,ha='center',layer='KEYPLAN')
    return kp
def dinding_ujung(v,ns,y,sg,holes,lw=MD):
    """dinding bata luar as 0,13–0,25 di sisi y (sg arah luar)."""
    xx=[-.25]+[q for h in holes for q in h]+[ns*SPAN+.25]
    for a,b in zip(xx[0::2],xx[1::2]):
        P=v.pts([(a,y+sg*.13),(b,y+sg*.13),(b,y+sg*.25),(a,y+sg*.25)])
        if v.sc>15: hat(P,45,1.5,'#8d7a52',TT,layer='HATCH-DINDING',fc=C_BRK); pol(P,lw=XX if v.sc>15 else lw,z=6,layer='A-DINDING')
        else: pol(P,fc='#8b8b8b',lw=lw,z=6,layer='A-DINDING')
def ARS02():
    begin('ARS-02'); ns=4; L=NOL; W=ns*SPAN; v=V(66,120.5,5.0); xs=[i*SPAN for i in range(5)]; ys=[j*BAY for j in range(12)]
    # ---- konteks: jeda api barat, strip selatan, jalan akses, blok B
    yr=L+16.0; xe=W+1.0
    with CADL.layer('A-TAPAK'):
        rc(v,-4.6,-1.0,-2.5,L,fc=C_GRN,ec='none',z=1); hat(v.pts([(-4.6,-2.5),(-1,-2.5),(-1,L),(-4.6,L)]),45,3.0,'#c3cfb8',TT,z=1.1,layer='HATCH-GRASSBLOCK')
        rc(v,-1.0,-.35,-2.5,L,fc=C_H2O,lw=HH,z=1.2); rc(v,-.25,W+.25,-2.5,-.25,fc='#f4f3ef',ec='none',z=1); rc(v,-.35,xe,-1.5,-.8,fc=C_H2O,lw=HH,z=1.3); ln([v.p(-4.6,-2.5),v.p(xe,-2.5)],lw=BB,z=2)
        rc(v,W+.25,xe,-2.5,L,fc='#f4f3ef',ec='none',z=1)
        rc(v,-4.6,xe,L+.25,yr-.25,fc='#f3f3f1',ec='none',z=1); brick(v.pts([(-4.6,L+1.1),(xe,L+1.1),(xe,yr-1.1),(-4.6,yr-1.1)]),h=1.6,w=3.2,c='#dcdcd8',fc=None,z=1.1)
        for a in (L+.3,yr-1.1): rc(v,-4.6,xe,a,a+.8,fc='#e8eef3',lw=HH,z=1.3); segs([[v.p(x,a),v.p(x,a+.8)] for x in np.arange(-4.5,xe,.4)],'#a9b6c2',TT,1.4)
        ln([v.p(-4.6,L+8),v.p(xe,L+8)],c='#b8b8b8',lw=FF,ls=(0,(10,6)),z=1.5)
        # blok B di seberang
        rc(v,-.25,W+.25,yr,yr+2.6,fc='#fafafa',ec='none',z=1); 
        for i in range(4):
            cx=i*SPAN+SPAN/2; a0=-.25 if i==0 else i*SPAN; a1=W+.25 if i==3 else (i+1)*SPAN
            for a,b in ((a0,cx-2.5),(cx+2.5,a1)): rc(v,a,b,yr-.25,yr-.13,fc='#8b8b8b',lw=SS,z=2)
            T(*v.p(cx,yr+1.45),f'GUDANG B{4-i}',h=2.5,ha='center',c='#555')
        for x in xs: rc(v,x-T_FW/2,x+T_FW/2,yr-.1,yr+2.6,fc=INK if 0<x<W else '#8b8b8b',ec='none',z=2)
        brk(v.p(-1.5,yr+2.6),v.p(W+1.0,yr+2.6)); brk(v.p(-4.6,-2.9),v.p(-4.6,yr-.2),s=1.4)
    T(*v.p(66,L+12.6),'JALAN AKSES PABRIK  16,00 m',h=4,ha='center',b=1,bg='#f3f3f1'); T(*v.p(66,L+10.7),'paving K-450 t 10, lebar 14,40 + U-ditch 2 × 0,80 (ARS-01)',h=2.5,ha='center',bg='#f3f3f1')
    T(*v.p(-2.75,33),'JEDA API 10,00 m, jalur damkar (ARS-01)',h=2.5,ha='center',rot=90,bg=C_GRN)
    T(*v.p(63.0,-1.98),'strip 2,50: pedestrian −0,15, saluran, pagar',h=2.2,ha='center',c='#444')
    # truk di jalan
    put(v,truk_plan(),30.5,L+10.7,layer='A-KENDARAAN',z=4); put(v,truk_plan(6.6,'#efefec'),11.5,L+2.2,rot=math.pi/2,layer='A-KENDARAAN',z=4); 
    # ---- lantai + isi
    rc(v,-.13,W+.13,-.13,L+.13,fc='#fdfdfc',ec='none',z=1.8,layer='A-LANTAI')
    for x in xs: cen([v.p(x,-7.8),v.p(x,yr+5.1)],z=2.2)
    for j,y in enumerate(ys): cen([v.p(-6.1,y),v.p(W+1.6,y)],z=2.2)
    for i in range(4):
        k=f'A{4-i}'; cx=i*SPAN+SPAN/2; it,lane,org=tata(FUNG[k][1],11+i,L)
        for a0,a1,s0,s1 in lane:
            P=v.pts([(cx+a0,L-s0),(cx+a1,L-s0),(cx+a1,L-s1),(cx+a0,L-s1)]); pol(P,fc='#fbf4de',ec=C_YEL,lw=FF,z=2.4,layer='A-MARKA')
        for sd in (-1,1): ln([v.p(cx+sd*2.5,L-.6),v.p(cx+sd*2.5,2.2)],c=C_YEL,lw=SS,ls=(0,(7,3)),z=2.4,layer='A-MARKA')
        for b,dx,s,r in it: put(v,b,cx+dx,L-s,r,layer='A-PERABOT',z=5)
        for dx,s,r in org: put(v,orang_plan(),cx+dx,L-s,r,layer='A-ORANG',z=5.4)
        for s,di in ((25.5,-1),(50.5,-1),(48.0,1)):       # panah jalur forklift
            x0,y0=v.p(cx-1.2*di,L-s); a=2.2; ln([(x0,y0+di*4.5),(x0,y0-di*3.5)],c='#b98f1f',lw=SS,z=2.6,layer='A-MARKA'); pol([(x0-1.1,y0+di*3.0),(x0+1.1,y0+di*3.0),(x0,y0+di*6.2)],fc='#b98f1f',ec='none',z=2.6,layer='A-MARKA')
        for s in (9,21,33,45,57):                           # highbay (di atas bidang potong)
            for sd in (-1,1):
                c=v.p(cx+sd*5.58,L-s); 
                with CADL.layer('E-LAMPU'): ax().add_patch(D.Circle(c,1.9,fill=False,ec='#5b6b2e',lw=pw(SS),ls=(0,(2.2,1.4)),zorder=7)); segs([[(c[0]-1.0,c[1]),(c[0]+1.0,c[1])],[(c[0],c[1]-1.0),(c[0],c[1]+1.0)]],'#5b6b2e',HH,7)
        for sd in (-1,1):
            for s in (3.2,38.6): rc(v,cx+sd*11.28-.17,cx+sd*11.28+.17,L-s-.17,L-s+.17,fc='#c94b3b',lw=HH,z=7,layer='A-APAR')
        # pintu geser 2 daun: tertutup (penuh), terbuka (putus)
        yy=L+.33
        with CADL.layer('A-PINTU'):
            rc(v,cx-2.6,cx,yy,yy+.13,fc='#4d5663',lw=HH,z=8); rc(v,cx,cx+2.6,yy,yy+.13,fc='#4d5663',lw=HH,z=8)
            for s in (-1,1): pol(v.pts([(cx+s*2.55,yy),(cx+s*5.15,yy),(cx+s*5.15,yy+.13),(cx+s*2.55,yy+.13)]),ec=INK,lw=HH,ls=HID,z=8); a=v.p(cx+s*2.9,yy+.62); b=v.p(cx+s*4.7,yy+.62); ln([a,b],lw=HH,z=8); pol([(b[0],b[1]),(b[0]-s*1.9,b[1]+.7),(b[0]-s*1.9,b[1]-.7)],fc=INK,ec='none',z=8)
            pol(v.pts([(cx-4,L+.25),(cx+4,L+.25),(cx+4,L+1.45),(cx-4,L+1.45)]),ec='#555',lw=HH,ls=HID,z=7.5,layer='A-KANOPI')
            # pintu darurat P2
            rc(v,cx-.5,cx+.5,-.26,-.12,fc='white',ec='none',z=6.5); a=v.p(cx-.5,-.19); ln([a,v.p(cx-.5,-1.19)],lw=MD,z=8); t=np.linspace(-math.pi/2,0,14); ln([v.p(cx-.5+math.cos(q),-.19+math.sin(q)) for q in t],lw=HH,z=8)
        for s in (-1,1):                                    # V1 di atas (putus)
            for q in (3.4,7.6): ln([v.p(cx+s*q-1.2,-.36),v.p(cx+s*q+1.2,-.36)],c=BLU,lw=MD,ls=(0,(3,1.6)),z=8,layer='A-JALUSI'); ln([v.p(cx+s*(q+2.6)-1.2,L-.02),v.p(cx+s*(q+2.6)+1.2,L-.02)],c=BLU,lw=MD,ls=(0,(3,1.6)),z=8,layer='A-JALUSI')
        # label ruang
        x0,y0=v.p(cx,33.3); 
        with CADL.layer('A-RUANG'): ax().add_patch(D.Rectangle((x0-18.6,y0-17.5),37.2,35,fc='white',ec=INK,lw=pw(FF),zorder=9)); ln([(x0-18.6,y0+8.6),(x0+18.6,y0+8.6)],lw=FF,z=9.1)
        T(x0,y0+13,f'GUDANG {k}',h=4.0,ha='center',b=1,layer='A-RUANG')
        for q,l in enumerate(wrap(FUNG[k][0],35.5)): T(x0,y0+5.4-q*4.2,l,h=2.5,ha='center',layer='A-RUANG')
        T(x0,y0-3.2,'23,00 × 66,00 m',h=2.5,ha='center',layer='A-RUANG'); T(x0,y0-7.9,'1.518 m²',h=2.8,b=1,ha='center',layer='A-RUANG'); lev(x0-7.5,y0-16.0,'±0,00',L=13)
        T(*v.p(cx,L-.95),f'P1',h=2.5,ha='center',b=1,z=9,bg='#fdfdfc'); T(*v.p(cx+1.55,-.95),'P2',h=2.2,ha='center',b=1,z=9)
    # ---- dinding, firewall, kolom, talang
    holes=[(i*SPAN+SPAN/2-2.5,i*SPAN+SPAN/2+2.5) for i in range(4)]; dinding_ujung(v,ns,L,1,holes); dinding_ujung(v,ns,0,-1,[])
    for s,x in ((-1,0.0),(1,W)): rc(v,min(x+s*.13,x+s*.25),max(x+s*.13,x+s*.25),-.25,L+.25,fc='#8b8b8b',lw=MD,z=6,layer='A-DINDING')
    for x in xs[1:-1]: rc(v,x-T_FW/2,x+T_FW/2,-.55,L+.55,fc=INK,ec=INK,lw=SS,z=6.2,layer='A-FIREWALL')
    for x in xs:
        for y in ys: rc(v,x-.30,x+.30,y-.20,y+.20,fc='#e6e6e6',lw=HH,z=7,layer='S-PEDESTAL'); wfp(v,x,y,z=8)
        for y in ys[::2]:
            for dx in ((-.36,.36) if 0<x<W else ((-.5,) if x==0 else (.5,))):
                with CADL.layer('A-DRAINASE'): ax().add_patch(D.Circle(v.p(x+dx,y+.62),.75,fc='white',ec=BLU,lw=pw(SS),zorder=8.2))
    # hidran halaman (ARS-01)
    for hx in (24.24,W+.62):
        with CADL.layer('A-HIDRAN'): c=v.p(hx,L+1.75 if hx<W else L-1.6); ax().add_patch(D.Circle(c,2.5,fc='white',ec='#b33a2c',lw=pw(MD),zorder=9)); T(c[0],c[1],'H',h=2.8,ha='center',va='center_baseline',b=1,c='#b33a2c')
    # ---- as, dimensi, potongan
    for i,x in enumerate(xs): bubble(*v.p(x,-8.7),str(i+1)); bubble(*v.p(x,yr+6.0),str(i+1))
    for j,y in enumerate(ys): bubble(*v.p(-7.0,y),AX_LET[j])
    y1,y2=v.p(0,-4.2)[1],v.p(0,-6.1)[1]
    for a,b in zip(xs[:-1],xs[1:]): dim((v.p(a,0)[0],y1),(v.p(b,0)[0],y1),'23,00')
    dim((v.p(0,0)[0],y2),(v.p(W,0)[0],y2),'92,00',b if 0 else 0)
    q=[0]
    for i in range(4): q+=[i*SPAN+9,i*SPAN+14]
    q+=[W]; q2=[]
    for i in range(4): q2+=[i*SPAN,i*SPAN+9,i*SPAN+14]
    q2+=[W]; dims(v,q2,yr+3.7)
    dims(v,ys,W+2.3,vert=True,side=1); xx=v.p(W+4.0,0)[0]; dim((xx,v.p(0,0)[1]),(xx,v.p(0,L)[1]),'66,00')
    dim(v.p(-5.4,L),v.p(-5.4,yr),'16,00')
    cutm((44,v.p(0,15)[1]),(1,0),(0,1),'A','ARS-04'); cutm((551.5,v.p(0,15)[1]),(-1,0),(0,1),'A','ARS-04',L=4)
    cutm((v.p(34.5,0)[0],576.5),(0,-1),(-1,0),'B','ARS-04',L=7); cutm((v.p(34.5,0)[0],v.p(0,-8.7)[1]),(0,1),(-1,0),'B','ARS-04',L=7)
    callout(v.p(W,L),8.5,'3','ARS-02',(547,v.p(0,L)[1]+18)); callout(v.p(SPAN*3.5+3.2,L+.4),11.5,'4','ARS-02',(v.p(SPAN*3.5+3.2,0)[0]+21,v.p(0,L)[1]+17))
    north(35,569,7.5)
    # keterangan langsung
    lead(v.p(SPAN*2,51),v.p(SPAN*2+1.2+.9,53.2),'FIREWALL sesuai ARS-01',h=2.5,bg=True); lead(v.p(SPAN*1+.36,42.62),v.p(SPAN*1+2.1,40.4),'RD Ø4" di talang',h=2.5,bg=True)
    lead(v.p(SPAN*1.5-7.6,-.36),v.p(SPAN*1.5-6.6,1.55),'jalusi V1 [STD]',h=2.5,bg=True)
    title(26,60,'1','DENAH BLOK A1–A4','1 : 200',(5,20,5),note='bidang potong +2,00 · satuan meter')
    panel(20,50,560,584)
    # ============ 2 key plan + legenda
    panel(560,466,831,584); keyplan(566,487,.5,('A',[1,2,3,4])); north(753,570,5.5) if 0 else None; title(566,476.5,'2','KEY PLAN','1 : 2.000',(.5,100,50))
    lx=750; ly=head(lx,578,'LEGENDA',76)-5
    def leg(f,t):
        nonlocal ly
        L_=wrap(t,63); f(lx+5,ly); 
        for l in L_: T(lx+12.5,ly,l,h=2.5); ly-=4.2
        ly-=2.1
    def sq(fc,h_=None):
        return lambda x,y: (pol([(x-5,y-1.7),(x+5,y-1.7),(x+5,y+1.7),(x-5,y+1.7)],fc=fc,lw=FF,z=12))
    leg(sq(INK),'firewall bata penuh t 15 (asumsi) + parapet 1,00 m'); leg(sq('#8b8b8b'),'bata ringan t 10 s/d +3,00, seng di atasnya'); leg(sq('#fbf4de'),'jalur staging, garis cat kuning')
    leg(lambda x,y: ln([(x-5,y),(x+5,y)],c=C_YEL,lw=SS,ls=(0,(6,3)),z=12),'jalur forklift 5,00 m')
    leg(lambda x,y:(ax().add_patch(D.Circle((x,y),1.9,fill=False,ec='#5b6b2e',lw=pw(SS),ls=(0,(2.2,1.4)),zorder=12)),segs([[(x-1,y),(x+1,y)],[(x,y-1),(x,y+1)]],'#5b6b2e',HH,12)),'highbay +6,20 (indikatif, ME)')
    leg(lambda x,y:ax().add_patch(D.Circle((x,y),1.0,fc='white',ec=BLU,lw=pw(SS),zorder=12)),'pipa turun RD PVC Ø4" AW')
    leg(lambda x,y:(ax().add_patch(D.Circle((x,y),2.3,fc='white',ec='#b33a2c',lw=pw(MD),zorder=12)),T(x,y,'H',h=2.5,ha='center',va='center_baseline',b=1,c='#b33a2c')),'hidran halaman (ARS-01)')
    leg(lambda x,y:pol([(x-1.2,y-1.2),(x+1.2,y-1.2),(x+1.2,y+1.2),(x-1.2,y+1.2)],fc='#c94b3b',lw=HH,z=12),'APAR (posisi indikatif)')
    # ============ 3 detail pojok 1:20
    panel(560,322,831,466)
    with D.inset(561,341,830.6,465.6):
        vd=V(566+88-(W)*50,418-L*50,50.0); X,Y=W,L
        rc(vd,X-2,X+.13,Y-2.2,Y+.13,fc='#fafaf8',ec='none',z=1); hat(vd.pts([(X-2,Y-2.2),(X-.1,Y-2.2),(X-.1,Y-.1),(X-2,Y-.1)]),0,99,'#ddd',z=1.1) if 0 else None
        rc(vd,X-2,X+1.35,Y+.25,Y+1.2,fc='#f3f3f1',ec='none',z=1); rc(vd,X+.25,X+1.35,Y-2.2,Y+1.2,fc='#f3f3f1',ec='none',z=1)
        conc(vd.pts([(X-2,Y+.30),(X+1.35,Y+.30),(X+1.35,Y+.40),(X-2,Y+.40)]),sp=1.6,lw=SS); rc(vd,X-2,X+1.35,Y+.40,Y+.78,fc=C_H2O,ec='none',z=4)   # U-ditch
        # sloof putus
        for P in ([(X-2,Y-.1),(X+.1,Y-.1),(X+.1,Y-2.2)],[(X-2,Y+.1),(X-.0,Y+.1)],): ln(vd.pts(P),c='#777',lw=HH,ls=HID,z=3)
        # dinding L
        g=_sh(vd.pts([(X-2.3,Y+.13),(X+.13,Y+.13),(X+.13,Y-2.4),(X+.25,Y-2.4),(X+.25,Y+.25),(X-2.3,Y+.25)])); hat(g,45,1.6,'#8d7a52',TT,layer='HATCH-DINDING',fc=C_BRK,z=6); geom(g,lw=XX,z=6.5,layer='A-DINDING')
        rc(vd,X-.30,X+.30-.17,Y-.20,Y+.13,fc=C_CON,lw=SS,z=5,layer='S-PEDESTAL'); pol(vd.pts([(X-.3,Y-.2),(X+.3,Y-.2),(X+.3,Y+.2),(X-.3,Y+.2)]),lw=FF,ls=HID,z=6.8,layer='S-PEDESTAL')
        wfp(vd,X,Y,z=8); ax().add_patch(D.Circle(vd.p(X+.42,Y-.55),.057*50,fc='white',ec=BLU,lw=pw(MD),zorder=8)); ax().add_patch(D.Circle(vd.p(X+.42,Y-.55),.05*50,fc=C_H2O,ec=BLU,lw=pw(HH),zorder=8.1))
        rc(vd,X+.25,X+.36,Y-.575,Y-.525,fc='#777',lw=HH,z=7.9)
        cen([vd.p(X,Y-2.4),vd.p(X,Y+1.05)],z=9); cen([vd.p(X-2.3,Y),vd.p(X+1.25,Y)],z=9)
        brk(vd.p(X-1.72,Y-.25),vd.p(X-1.72,Y+.85)); brk(vd.p(X-.25,Y-1.62),vd.p(X+.55,Y-1.62))
        dim(vd.p(X-.30,Y-.95),vd.p(X+.30,Y-.95),'0,60'); dim(vd.p(X-.72,Y-.20),vd.p(X-.72,Y+.20),'0,40'); dim(vd.p(X+.25,Y-1.25),vd.p(X+.42,Y-1.25),'0,17',shift=9); dim(vd.p(X+.13,Y-1.25),vd.p(X+.25,Y-1.25),'0,12',shift=-8.5)
        dim(vd.p(X-1.25,Y+.13),vd.p(X-1.25,Y+.25),'0,12',shift=-8); dim(vd.p(X-1.25,Y+.30),vd.p(X-1.25,Y+.86),'0,56',up=1) if 0 else None
        bubble(vd.p(X,0)[0],vd.p(0,Y+1.05)[1]+4,'5'); bubble(vd.p(X+1.25,Y)[0]+4,vd.p(0,Y)[1],'L') 
        leads([(vd.p(X+.05,Y+.75),'U-ditch jalan akses 0,80, tutup grating (ARS-01)'),(vd.p(X+.19,Y+.17),'bata ringan t 10 + plester, muka dalam 0,13 dari as'),(vd.p(X+.09,Y+.02),'kolom K1 WF 250×125×6×9'),(vd.p(X+.22,Y-.14),'pedestal 40×60 s/d +1,50'),
               (vd.p(X+.42,Y-.53),'RD PVC Ø4" AW, klem @1,50 m, ke saluran keliling'),(vd.p(X+.20,Y-1.05),'plester + aci + cat eksterior'),(vd.p(X-1.0,Y-1.45),'lantai beton K-300 t 15 + wiremesh M8-150, ±0,00')],746,461,344,w=82)
    title(566,332,'3','POJOK AS 5 / L','1 : 20',(50,.5,.25),note='meter')
    # ============ 4 detail pintu 1:25 (½, simetris)
    panel(560,192,831,322); vp=V(580,268,40.0)
    with D.inset(561,212,830.6,321.6):
        rc(vp,0,6.2,-1.5,.13,fc='#fafaf8',ec='none',z=1); rc(vp,0,6.2,.25,1.26,fc='#f3f3f1',ec='none',z=1); brick(vp.pts([(0,.98),(6.2,.98),(6.2,1.3),(0,1.3)]),h=4,w=8,c='#d2d2ce',fc=None,z=1.1)
        for a,b_ in ((.42,.50),(.90,.98)): conc(vp.pts([(0,a),(6.2,a),(6.2,b_),(0,b_)]),sp=1.6,lw=HH,z=3)
        rc(vp,0,6.2,.50,.90,fc='#e8eef3',ec='none',z=2); segs([[vp.p(x,.50),vp.p(x,.90)] for x in np.arange(.05,6.2,.10)],'#8fa0b0',TT,2.2); ln([vp.p(0,.70),vp.p(6.2,.70)],c='#8fa0b0',lw=TT,z=2.3)
        P=vp.pts([(2.5,.13),(5.85,.13),(5.85,.25),(2.5,.25)]); hat(P,45,1.5,'#8d7a52',TT,layer='HATCH-DINDING',fc=C_BRK,z=6); ln([vp.p(5.85,.13),vp.p(2.5,.13),vp.p(2.5,.25),vp.p(5.85,.25)],lw=XX,z=6.5)
        rc(vp,2.44,2.56,-.02,.13,fc=C_ST,ec=C_STL,lw=SS,z=6.4,layer='S-KOLOM')
        with CADL.layer('A-PINTU'):
            rc(vp,0,2.6,.31,.36,fc=C_DR,lw=MD,z=8)
            for x in (.02,.88,1.72,2.54): rc(vp,x,x+.05,.315,.355,fc='white',lw=HH,z=8.1)
            pol(vp.pts([(2.55,.31),(5.15,.31),(5.15,.36),(2.55,.36)]),lw=FF,ls=HID,z=8); ln([vp.p(0,.335),vp.p(5.25,.335)],c='#777',lw=HH,z=7.8,ls=CEN); rc(vp,5.2,5.28,.27,.40,fc='#555',lw=HH,z=8.2)
            a,b_=vp.p(3.3,.60),vp.p(4.7,.60); ln([a,b_],lw=SS,z=8); pol([(b_[0]+3,b_[1]),(b_[0],b_[1]+1),(b_[0],b_[1]-1)],fc=INK,ec='none',z=8)
            rc(vp,0,2.44,-.10,.30,fc='#e6e6e2',lw=HH,z=4)
        pol(vp.pts([(-.2,.25),(4.0,.25),(4.0,1.45),(-.2,1.45)]),ec='#666',lw=HH,ls=HID,z=7,layer='A-KANOPI')
        put(vp,forklift_plan(),1.0,-1.55,math.pi*0,layer='A-KENDARAAN',z=3.5,ghost=.25); put(vp,orang_plan(),2.05,-.75,.4,layer='A-ORANG',z=5)
        ln([vp.p(0,-1.5),vp.p(0,1.2)],lw=HH,ls=CEN,z=9); segs([[(vp.p(0,0)[0]-2.6,vp.p(0,yy_)[1]+q),(vp.p(0,0)[0]+2.6,vp.p(0,yy_)[1]+q)] for q in (-.8,.8) for yy_ in (-1.25,1.12)],INK,SS,9)
        brk(vp.p(5.85,-.05),vp.p(5.85,.42)); dim(vp.p(0,1.08),vp.p(2.5,1.08),'2,50 (½ bukaan)'); dim(vp.p(2.5,1.08),vp.p(5.2,1.08),'2,70 (daun terbuka)')
        lead(vp.p(2.5,.03),(706,247),'kusen baja + kolom pintu',w=60); lead(vp.p(2.3,-.04),(706,240),'balok rel beton K-300, rel bawah tanam',w=90); lead(vp.p(1.9,.335),(706,231),'daun plat baja 2 mm + rangka hollow 50×100, 2 × 2,60 m',w=66)
        lead(vp.p(4.75,.19),(781,257),'bata ringan t 10 + plester',w=60) if 0 else lead(vp.p(3.3,.19),(724,258),'bata ringan t 10 + plester',w=60); lead(vp.p(5.24,.30),(787,249),'stopper ujung rel',ha='right',w=60)
    title(566,202,'4','PINTU GESER P1 (½ DENAH)','1 : 25',(40,1,.5),note='simetris terhadap as pintu')
    # ============ tabel + catatan
    panel(560,50,831,192); rows=[('Blok','Bentang × panjang','As','Luas','Kolom','Firewall')]; tot=nk=nf=0
    for g_ in BL:
        ns_=len(g_); L_=round(max(x['v1']-x['v0'] for x in g_)); nb=int(L_/BAY); nm=f"{g_[0]['blok']}{g_[0]['no']}"+(f"–{g_[0]['blok']}{g_[-1]['no']}" if ns_>1 else '')
        a=ns_*SPAN*L_; tot+=a; k=(ns_+1)*(nb+1); bs={'B7':12,'B10':13}.get(g_[0]['blok']+str(g_[0]['no']),0); k-=bs; nk+=k; f=fw_len(g_); nf+=f; rows.append((nm,f'{ns_} × 23,00 × {L_},00 m',f'1–{ns_+1} / A–{AX_LET[nb]}',ribu(a)+' m²',str(k)+('*' if bs else ''),ribu(f)+' m' if f else '—'))
    rows.append(('24 unit','','',ribu(tot)+' m²',str(nk),ribu(nf)+' m'))
    y=table(566,188,'TABEL TIPE BLOK (seluruh kompleks)',rows,[34,70,48,40,28,39],rh=5.6,al='lllrrr',bold_last=True)
    notes(566,y-4,'CATATAN',['Peil ±0,00 lantai gudang = +53,075 (ARS-01). Ukuran dalam meter, as ke as kolom.','Blok lain mengikuti tipikal ini; jumlah bentang dan panjang sesuai tabel. Unit bersebelahan berbagi kolom tengah. * kolom di batas B6|B7 dan B9|B10 dihitung satu kali.','Firewall antar unit sesuai ARS-01: bata penuh ±0,00 s/d parapet +8,80 (1,00 m di atas atap), menerus menutup celah atap. Panjang di tabel termasuk batas B6|B7 dan B9|B10.',
        'Lantai beton K-300 t 15 + wiremesh M8-150, urug pasir t 10, tanah dipadatkan 95 % Proctor [STD].','Dinding: bata ringan t 10 ±0,00 s/d +3,00 di atas sloof; seng 0,35 pada leger CNP s/d bidang atap.','Pintu P1 geser plat baja 2 daun 5,00 × 6,00 menghadap jalan akses; kanopi 8,00 × 1,20 di +6,30. Talang BJLS 0,5; RD PVC Ø4" AW tiap 12 m.',
        'Isi ruang (rak, meja, jalur) mengikuti fungsi unit di ARS-01 dan bersifat indikatif; P2, V1, APAR = [STD], perlu konfirmasi pemilik.',
        '!Profil baja ikut CAD (WF 250×125×6×9). Cek SNI 1727:2020: kapasitas kurang; usulan WF 400×200×8×13 dan CNP 150×65×20×3,2, keputusan ahli struktur (STR-03).'],259)
    finish('ARS-02')
# ============================== TAMPAK ==============================
C_PL='#e2e3e1'; C_SG='#f2f4f6'; C_SGL='#9aa4ae'
def pju():
    b=Blk(); b.R(-.16,0,.16,.35,C_CON); b.R(-.05,.35,.05,7.0,'#cfd4d9'); b.P([(-.75,7.05),(.45,7.45),(.48,7.38),(-.72,6.98)],'#8fa3b8'); b.P([(.05,6.6),(1.1,6.75),(1.1,6.68),(.05,6.5)],'#cfd4d9'); b.R(.75,6.62,1.25,6.74,'#f7f1d6'); return b
def muka_unit(v,x0,kode,sisi='depan',seng=.25,kiri=0,kanan=0,rinci=1,buka=None,isi=None,tanda=True):
    """tampak pelana satu unit. kiri/kanan: 1 = berbatas firewall, 0 = tepi luar. matahari dari kiri atas."""
    X=lambda s:x0+s; xm=SPAN/2; R=lambda s:E_EAVE+SLOPE*(xm-abs(s-xm))+DR/2+E_GT; g=lambda P: _sh(v.pts([(X(a),b) for a,b in P]))
    wall=g([(0,0),(SPAN,0),(SPAN,R(SPAN)),(xm,R(xm)),(0,R(0))]); bata=g([(0,0),(SPAN,0),(SPAN,E_BATA),(0,E_BATA)]); atas=wall.difference(bata); L=HH if rinci else TT
    geom(atas,fc=C_SG,ec='none',z=4,layer='HATCH-ISIAN'); geom(bata,fc=C_PL,ec='none',z=4,layer='HATCH-ISIAN')
    sh=[]; k=v.sc; ov=.6
    rk=Polygon([(X(-.2)*k,(R(0)-.06-.05)*k),(X(xm)*k,(R(xm)-.05)*k),(X(SPAN+.2)*k,(R(0)-.11)*k),(X(SPAN+.2)*k,(R(0)-.11-.62)*k),(X(xm+.45)*k,(R(xm)-.68)*k),(X(xm)*k,(R(xm)-.55)*k),(X(-.2)*k,(R(0)-.66)*k)]); rk=affinity.translate(rk,v.ox,v.oy); sh.append(rk)
    if kiri: sh.append(g([(0,0),(.55,0),(.55,R(0)+.3),(0,R(0))]))
    D0,D1=xm-DOOR['w']/2,xm+DOOR['w']/2; cw,cd,ce=DOOR['canopy']; c0,c1=xm-cw/2,xm+cw/2
    if sisi=='depan': sh.append(g([(c0+.1,ce),(c1,ce),(c1+.9,ce-1.0),(c0+.95,ce-1.0),(c0+.1,ce-.1)]))
    S_=unary_union(sh).intersection(wall); shade(S_.intersection(atas),'#d2d8de',4.05); shade(S_.intersection(bata),'#c4c7c8',4.05)
    # seng bergaris
    L_=[]; 
    for s in np.arange(seng/2,SPAN,seng): L_.append([v.p(X(s),E_BATA),v.p(X(s),R(s))])
    segs(L_,C_SGL,TT,4.1,CADL.SKIP); CADL.spec_patch(ax(),v.pts([(X(0),E_BATA),(X(SPAN),E_BATA),(X(SPAN),R(SPAN)),(X(xm),R(xm)),(X(0),R(0))]),dict(layer='HATCH-SENG',pat='USER',angle=90,sp=seng*v.sc,c=C_SGL),4.1)
    if rinci>1:
        for e in LEGER_E+[7.5,8.7,9.9]:
            w=[s for s in (0,SPAN)] if e<R(0) else [xm-(R(xm)-e)/SLOPE,xm+(R(xm)-e)/SLOPE]
            segs([[(v.p(X(s),e)[0]-.12,v.p(X(s),e)[1]),(v.p(X(s),e)[0]+.12,v.p(X(s),e)[1])] for s in np.arange(w[0]+.12,w[1],.25)],'#5e6872',FF,4.15,'A-DINDING')
        segs([[v.p(X(s),.02),v.p(X(s),E_BATA-.05)] for s in (6.0,17.0)],'#aaa',TT,4.15,'A-DINDING')
    with CADL.layer('A-DINDING'):
        rc(v,X(0),X(SPAN),E_BATA-.06,E_BATA+.06,fc='#fbfbfb',lw=L,z=4.3); geom(wall,lw=SS if rinci else FF,z=4.4); rc(v,X(0),X(SPAN),0,.20,fc='#cfcfcb',ec='#999',lw=TT,z=4.2)
    # jalusi V1
    if rinci:
        for sg in (-1,1):
            for q in ((6.0,10.0) if sisi=='depan' else (3.4,7.6)):
                a=xm+sg*q-1.2; e=6.62; rc(v,X(a),X(a+2.4),e,e+.6,fc='#fdfdfd',lw=SS if rinci>1 else HH,z=4.6,layer='A-JALUSI'); n=6 if rinci>1 else 4
                segs([[v.p(X(a+.05),e+.6*j/n),v.p(X(a+2.35),e+.6*j/n)] for j in range(1,n)],'#6b7680',HH if rinci>1 else TT,4.65,'A-JALUSI')
    if sisi=='depan':
        with CADL.layer('A-PINTU'):
            op=buka or 0; dep=v.pts([(X(D0),0),(X(D1),0),(X(D1),DOOR['h']),(X(D0),DOOR['h'])])
            if op: pol(dep,fc='#6f7780',lw=SS,z=4.7); segs([[v.p(X(D0),e),v.p(X(D1),e)] for e in np.arange(3.2,6,.35)],'#7f8790',TT,4.71); pol(v.pts([(X(D0),0),(X(D1),0),(X(D1-1.2),.9),(X(D0+1.2),.9)]),fc='#a9aeb3',ec='none',z=4.72); rc(v,X(D0+1.2),X(D1-1.2),.9,3.3,fc='#8b939b',ec='none',z=4.72)
            if isi: isi()
            for sg in (-1,1):
                a=xm+(sg*2.6*op if op else 0); p0,p1=(a-2.55,a) if sg<0 else (a,a+2.55); rc(v,X(p0),X(p1),.02,DOOR['h']+.05,fc=C_DR,lw=SS if rinci else FF,z=5)
                if rinci:
                    segs([[v.p(X(p0+.08),e),v.p(X(p1-.08),e)] for e in (1.0,2.0,3.0,4.0,5.0)],'#5f6975',HH,5.1); segs([[v.p(X(p0+q),.05),v.p(X(p0+q),6.0)] for q in (.08,1.27,2.47)],'#5f6975',HH if rinci>1 else TT,5.1)
                    if rinci>1: segs([[v.p(X(p0+q),.05),v.p(X(p0+q),6.0)] for q in np.arange(.28,2.4,.2)],'#98a2ae',TT,5.05); rc(v,X((p1-.35) if sg<0 else (p0+.2)),X((p1-.2) if sg<0 else (p0+.35)),1.0,1.35,fc=INK,lw=TT,z=5.2)
            shd=_sh(v.pts([(X(D0-2.4*op),DOOR['h']+.05),(X(D1+2.4*op),DOOR['h']+.05),(X(D1+2.4*op),ce-1.0),(X(D0-2.4*op),ce-1.0)])).intersection(g([(c0+.1,ce),(c1,ce),(c1+.9,ce-1.0),(c0+.95,ce-1.0)]))
            if not op: geom(shd,fc='#98a1ad',ec='none',z=5.02,layer='HATCH-BAYANGAN')
            if rinci: rc(v,X(D0-2.7),X(D1+2.7),DOOR['h']+.05,DOOR['h']+.20,fc='#8f979f',lw=HH,z=5.3)
        with CADL.layer('A-KANOPI'):
            rc(v,X(c0),X(c1),ce,ce+.30,fc='#aeb6be',lw=SS if rinci else HH,z=5.6); 
            if rinci: segs([[v.p(X(s),ce+.08),v.p(X(s),ce+.30)] for s in np.arange(c0+.12,c1,.25)],'#78828c',TT,5.65); rc(v,X(c0),X(c1),ce,ce+.08,fc='#e6e9ec',lw=TT,z=5.66)
            if rinci: segs([[v.p(X(s),ce+.30),v.p(X(s),ce+1.0)] for s in (c0+.15,c1-.15)],INK,FF,5.5)
        if tanda and rinci:
            with CADL.layer('A-TANDA'): rc(v,X(xm-1.35),X(xm+1.35),7.75,9.15,fc='white',lw=SS,z=5.7)
            T(*v.p(X(xm),8.44),kode,h=min(7.5,.72*v.sc),ha='center',va='center_baseline',b=1,c='#0b6aa6',layer='A-TANDA')
    elif rinci:
        with CADL.layer('A-PINTU'): rc(v,X(xm-.5),X(xm+.5),0,2.2,fc=C_DR,lw=SS,z=5); rc(v,X(xm+.22),X(xm+.42),.98,1.06,fc=INK,lw=TT,z=5.1); rc(v,X(xm-.7),X(xm+.7),2.35,2.42,fc='#8f979f',lw=HH,z=5.1)
    # lisplang / tepi atap
    with CADL.layer('A-ATAP'):
        a0=0.075 if kiri else -OVH; a1=SPAN-.075 if kanan else SPAN+OVH; T0=.13
        for lo,hi,fc,lw in ((-.16,T0-.06,'#fbfbfb',SS if rinci else FF),(T0-.06,T0,'#8f979f',HH)): pol(v.pts([(X(a0),R(a0)+lo),(X(xm),R(xm)+lo),(X(a1),R(a1)+lo),(X(a1),R(a1)+hi),(X(xm),R(xm)+hi),(X(a0),R(a0)+hi)]),fc=fc,lw=lw,z=5.4)
        if rinci: pol(v.pts([(X(xm-.35),R(xm)-.35*SLOPE+T0),(X(xm),R(xm)+T0+.07),(X(xm+.35),R(xm)-.35*SLOPE+T0)]),lw=SS,z=5.5,closed=False)
    with CADL.layer('A-TALANG'):
        for sd,f in ((-1,kiri),(1,kanan)):
            if f: continue
            xo=(-OVH if sd<0 else SPAN+OVH); e=R(xo); rc(v,X(min(xo,xo+sd*.22)),X(max(xo,xo+sd*.22)),e-.20,e+.02,fc='#fbfbfb',lw=SS if rinci else HH,z=5.6)
            if rinci: q=(.17 if sd<0 else SPAN-.17); q=-.17 if sd<0 else SPAN+.17; ln([v.p(X(xo+sd*.1),e-.2),v.p(X(xo+sd*.1),e-.42),v.p(X(q),e-.75),v.p(X(q),.1)],c=BLU,lw=MD if v.sc<8 else SS,z=5.55)
def firewall_muka(v,x,lw=SS):
    with CADL.layer('A-FIREWALL'): rc(v,x-T_FW/2,x+T_FW/2,0,E_PAR,fc=C_BRK,lw=lw,z=6); rc(v,x-.13,x+.13,E_PAR,E_PAR+.07,fc='#fbfbfb',lw=lw,z=6.1)
def tanah_garis(v,a,b,th=2.6,c='#ddd6c8'):
    pol([(v.p(a,0)[0],v.oy-th),(v.p(b,0)[0],v.oy-th),(v.p(b,0)[0],v.oy),(v.p(a,0)[0],v.oy)],fc=c,ec='none',z=3.8,layer='HATCH-ISIAN'); ln([v.p(a,0),v.p(b,0)],lw=XX,z=8,layer='A-TANAH')
def deret(v,us,sisi='depan',rinci=1,seng=.25,buka={},isi={}):
    """us: [(kode,x0,firewall kiri,firewall kanan)]"""
    for k,x0,a,b in us: muka_unit(v,x0,k,sisi,seng,a,b,rinci,buka.get(k),isi.get(k))
    for k,x0,a,b in us:
        if a: firewall_muka(v,x0,SS if rinci else FF)
def barisan(bl):
    u=[x for x in units()[0] if x['blok']==bl and not x.get('arsir')]; u.sort(key=lambda x:x['u0']); um=u[0]['u0']; out=[]
    for x in u:
        kr=any(abs(y['u1']-x['u0'])<.05 for y in u); kn=any(abs(y['u0']-x['u1'])<.05 for y in u); out.append((f"{bl}{x['no']}",x['u0']-um,kr,kn))
    if bl=='B': LQ=max(o[1] for o in out)+SPAN; out=[(k,LQ-x-SPAN,b,a) for k,x,a,b in out][::-1]
    return out
def sisi_timur(v,L=66.0):
    """tampak timur A1: kiri = selatan (as A), kanan = utara (as L)."""
    R0=E_EAVE+DR/2+E_GT-OVH*SLOPE; R1=E_RIDGE+DR/2+E_GT+.13
    with CADL.layer('A-DINDING'):
        rc(v,0,L,0,E_BATA,fc=C_PL,ec='none',z=4); rc(v,0,L,E_BATA,E_EAVE,fc=C_SG,ec='none',z=4); 
        rc(v,0,L,E_EAVE-.75,E_EAVE,fc='#d2d8de',ec='none',z=4.05,layer='HATCH-BAYANGAN')
        segs([[v.p(x,E_BATA),v.p(x,E_EAVE)] for x in np.arange(.125,L,.25)],C_SGL,TT,4.1,CADL.SKIP); CADL.spec_patch(ax(),v.pts([(0,E_BATA),(L,E_BATA),(L,E_EAVE),(0,E_EAVE)]),dict(layer='HATCH-SENG',pat='USER',angle=90,sp=.25*v.sc,c=C_SGL),4.1)
        rc(v,0,L,E_BATA-.06,E_BATA+.06,fc='#fbfbfb',lw=HH,z=4.3); rc(v,0,L,0,E_EAVE,lw=SS,z=4.4); rc(v,0,L,0,.2,fc='#cfcfcb',ec='#999',lw=TT,z=4.2); segs([[v.p(x,.2),v.p(x,E_BATA-.06)] for x in np.arange(6,L,6)],'#b5b5b2',TT,4.2)
    with CADL.layer('A-ATAP'):
        a,b=-OVH,L+OVH; rc(v,a,b,R0,R1,fc='#e4e8eb',ec='none',z=4.5); segs([[v.p(x,R0),v.p(x,R1)] for x in np.arange(a+.15,b,.30)],'#a7b0b8',TT,4.6,CADL.SKIP); CADL.spec_patch(ax(),v.pts([(a,R0),(b,R0),(b,R1),(a,R1)]),dict(layer='HATCH-ATAP',pat='USER',angle=90,sp=.3*v.sc,c='#a7b0b8'),4.6)
        for x in np.arange(6,L,6): ln([v.p(x,R0),v.p(x,R1)],c='#8c969f',lw=HH,z=4.65)
        rc(v,a,b,R1-.16,R1+.06,fc='#f7f8f9',lw=HH,z=4.7); rc(v,a,b,R0,R1+.06,lw=SS,z=4.8); 
    with CADL.layer('A-TALANG'):
        rc(v,a,b,R0-.22,R0+.02,fc='#fbfbfb',lw=SS,z=5); 
        for x in np.arange(0,L+.01,12): xx=min(max(x,.35),L-.35); rc(v,xx-.055,xx+.055,.1,R0-.22,fc='white',ec=BLU,lw=HH,z=5.1); segs([[v.p(xx-.12,e),v.p(xx+.12,e)] for e in (.8,2.3,3.8,5.3,6.8)],BLU,HH,5.2)
def papan_logo(v,xc,yc=5.28,w=8.1,h=4.2,lw=7.5):
    with CADL.layer('A-TANDA'):
        rc(v,xc-w/2+.18,xc+w/2+.18,yc-h/2-.22,yc+h/2-.22,fc='#c3cad1',ec='none',z=5.2,layer='HATCH-BAYANGAN'); rc(v,xc-w/2,xc+w/2,yc-h/2,yc+h/2,fc='white',lw=SS,z=5.4); asp=.5212; x,y=v.p(xc-lw/2,yc-lw*asp/2); LI.draw(ax(),x,y,lw*v.sc,z=5.6)
def arah(x,y,n,d,r=2.7):
    with CADL.layer('SIMBOL-POTONGAN'): pol([(x+d[1]*r,y+d[0]*r),(x-d[1]*r,y-d[0]*r),(x+d[0]*r*1.8,y+d[1]*r*1.8)],fc=INK,ec=INK,lw=.05,z=12.4); ax().add_patch(D.Circle((x,y),r,fc='white',ec=INK,lw=pw(SS),zorder=12.5)); T(x,y,str(n),h=2.5,ha='center',va='center_baseline',b=1,z=12.6)
def ARS03():
    begin('ARS-03'); g0=barisan('A')[:4]; W=92.0
    # ---------------- 1 tampak jalan akses 1:150
    panel(20,448,831,584); v=V(119,490,20/3)
    with D.inset(20.3,448.3,830.7,583.7):
        for x,sd,H,Wd in ((-9.4,3,8.6,6),(17,4,12.2,8),(29.5,6,11.5,7.5),(52,9,12.0,8),(63,2,11.3,7),(75,5,12.4,8),(98,7,10.5,7),(12,12,10.8,7),(40,13,10.6,7)): put(v,pohon(sd,H,Wd),x,0,z=2.5,ghost=.62,layer='POHON')
        tanah_garis(v,-15,107)
        # A5 di seberang jeda api
        muka_unit(v,102.0,'A5','depan',.25,0,1,1); 
        def isi1(): put(v,truk_blk('#e3e9ee',True),11.5,0,z=4.9,layer='A-KENDARAAN'); put(v,orang('dorong'),9.6,0,z=4.95,layer='A-ORANG')
        def isi3(): put(v,rak_ujung(5),46+9.6,.9,sc=.45,z=4.8,ghost=.45); put(v,rak_ujung(8),46+13.4,.9,sc=.45,z=4.8,ghost=.45); put(v,forklift(2,1.0,.5),46+11.4,.25,sc=.9,z=4.9,layer='A-KENDARAAN')
        deret(v,g0,'depan',1,.25,{'A1':.92,'A3':.92},{'A1':isi1,'A3':isi3})
        for x in (0,46,92): put(v,pju(),x-.9 if x else x-1.6,0,z=7,layer='A-PJU')
        # truk, orang, pohon di depan
        shade(v.pts([(29.2,-.01),(46.6,-.01),(47.6,-.35),(30.2,-.35)]),'#bdb8ad',8.2); put(v,truk40(),29.0,-.12,z=8.5,layer='A-KENDARAAN')
        for x,p,m in ((20.5,'bicara',1),(21.6,'bicara',-1),(53,'jalan',1),(66.8,'jalan',-1),(-3.4,'depan',1),(86,'jalan',-1),(100.6,'depan',1)): put(v,orang(p),x,-.08,mx=m,z=8.6,layer='A-ORANG')
        put(v,forklift(1),79.2,-.1,mx=-1,z=8.5,layer='A-KENDARAAN'); put(v,pohon(8,6.6,4.6),-6.6,0,z=8.4,layer='POHON'); put(v,perdu(2),-10.6,0,z=8.45,layer='POHON'); put(v,perdu(4),-8.2,0,z=8.45,layer='POHON'); put(v,hidran(),95.6,0,z=8.5,layer='A-HIDRAN')
        for e,t in ((E_RIDGE,'+10,83'),(E_PAR,'+8,80'),(E_EAVE,'+7,50'),(DOOR['h'],'+6,00'),(E_BATA,'+3,00'),(0,'±0,00')): lev(26,v.y(e),t,'r',L=14)
        KN=[(1,(9.0,roof(9.0)+.05),7.0),(2,(23,E_PAR),23),(3,(23+3.4,5.0),29.6),(8,(23+11.5+1.2,9.0),40.5),(1,(46+6,roof(6)+.05),49.5),(6,(46+14.9,6.45),64),(7,(46+17.6,6.9),66.5),(5,(69+12.6,5.4),83.5),(4,(69+17.6,1.6),88.5),(9,(92.7,7.55),95.6),(10,(92.17,5.6),98.4),(14,(-1.6,5.2),-2.6)]
        for n,p,x in KN: key(v.p(*p),n,(v.p(x,0)[0],576))
        T(*v.p(97.4,1.75),'JEDA API 10,00',h=2.5,ha='center',b=1,bg=True)
    for i in range(5):
        x=i*SPAN; cen([v.p(x,-.2),(v.p(x,0)[0],475.5)],z=9); bubble(v.p(x,0)[0],471,str(5-i))
    dims(v,[q for i in range(4) for q in (i*SPAN,i*SPAN+9,i*SPAN+14)]+[W],-1.45)
    title(26,458.5,'1','TAMPAK UTARA (JALAN AKSES)','1 : 150',(20/3,15,5)); 
    # ---------------- 2 selatan 1:250, 3 timur 1:200
    panel(20,342,424,448); panel(424,342,831,448)
    v=V(35,381,4.0); us=[(k,92-23-x,b,a) for k,x,a,b in g0][::-1]
    with D.inset(20.3,358,423.7,447.7):
        for x,sd,H,Wd in ((6,4,12,8),(20,6,12.6,8),(37,9,11.5,7),(60,2,12.3,8),(84,5,11.8,8)): put(v,pohon(sd,H,Wd),x,0,z=2.5,ghost=.68,layer='POHON')
        tanah_garis(v,-5,97,2.2); deret(v,us,'belakang',1,.35)
        for x,p,m in ((4,'jalan',1),(33.0,'bicara',1),(58,'depan',1),(83.2,'jalan',-1)): put(v,orang(p),x,0,mx=m,z=8.5,layer='A-ORANG')
        for e,t in ((E_RIDGE,'+10,83'),(E_PAR,'+8,80'),(E_EAVE,'+7,50'),(E_BATA,'+3,00'),(0,'±0,00')): lev(v.p(W+.9,0)[0]+3.0,v.y(e) if e!=E_EAVE else v.y(e)-.6,t,'r',L=11)
        for n,p,q in ((11,(11.5,1.6),(16.5,-0)),(7,(23+11.5+3.4,6.95),(46-7.5,14.0)),(2,(46,E_PAR),(46+2.5,14.0)),(3,(69-4.5,5),(69-6,14.0)),(4,(69+5,1.6),(69+5,1.6))):
            key(v.p(*p),n,v.p(*q) if n not in (11,4) else (v.p(p[0]+(3.2 if n==11 else 0),p[1])))
    for i in range(5): x=i*SPAN; cen([v.p(x,-.2),(v.p(x,0)[0],368.5)],z=9); bubble(v.p(x,0)[0],364.2,str(i+1),r=3.9)
    dims(v,[i*SPAN for i in range(5)],-2.4)
    title(26,350.5,'2','TAMPAK SELATAN','1 : 250',(4,20,5)); 
    v=V(447,379.5,5.0); L=66.0
    with D.inset(424.3,358,830.7,447.7):
        for x,sd,H,Wd in ((-2.0,3,7,4.6),(-3.9,8,5.5,4)): put(v,pohon(sd,H,Wd),x,0,z=2.5,ghost=.3,layer='POHON')
        tanah_garis(v,-4.4,71,2.4); sisi_timur(v); papan_logo(v,54.0)
        for x,p,m in ((8.4,'jalan',1),(20.5,'bicara',1),(21.6,'bicara',-1),(41.2,'jalan',-1),(62.4,'depan',1)): put(v,orang(p),x,0,mx=m,z=8.5,layer='A-ORANG')
        for x in (3,16,28.6,34,46.4): put(v,perdu(int(x)),x,0,z=8.4,layer='POHON')
        for e,t in ((E_RIDGE,'+10,83'),(E_EAVE,'+7,50'),(E_BATA,'+3,00'),(0,'±0,00')): lev(v.p(L+1.5,0)[0]+1.5,v.y(e),t,'r',L=11)
        for n,p,q in ((12,(26,9.6),(26,12.6)),(1,(38,9.6),(38,12.6)),(9,(14,R0y(-OVH)),(14,12.6)),(10,(24,5.6),(27,5.6)),(8,(54,6.9),(54,12.6))):
            key(v.p(*p),13 if n==8 else n,v.p(*q))
    for j in range(12): x=j*BAY; cen([v.p(x,-.2),(v.p(x,0)[0],368.5)],z=9); bubble(v.p(x,0)[0],364.2,AX_LET[j],r=3.9)
    dims(v,[j*BAY for j in range(12)],-1.95)
    title(430,350.5,'3','TAMPAK TIMUR','1 : 200',(5,20,5),note='kiri = selatan')
    # ---------------- 4 tampak 1 unit 1:75
    panel(20,140,392,342); v=V(56,180.5,40/3)
    with D.inset(20.3,156,391.7,341.7):
        for x,sd,H,Wd in ((-1.8,14,8.8,6.5),(24.0,15,6.4,4.4)): put(v,pohon(sd,H,Wd),x,0,z=2.5,ghost=.5,layer='POHON')
        tanah_garis(v,-2.6,25.0,3.2); muka_unit(v,0,'A1','depan',.25,0,1,2); firewall_muka(v,SPAN)
        put(v,orang('jalan'),6.6,-.02,z=8.5,layer='A-ORANG'); put(v,orang('bicara'),18.4,-.02,mx=-1,z=8.5,layer='A-ORANG'); put(v,forklift(2),3.0,-.02,z=8.5,layer='A-KENDARAAN')
        K4=[(1,(5.0,roof(5.0)),(1.6,10.6)),(12,(11.6,roof(11.5)+.18),(14.6,11.75)),(8,(12.4,8.9),(17.4,11.55)),(7,(18.2,7.0),(20.6,10.2)),(2,(23,E_PAR),(22.6,9.9)),(9,(-.72,7.6),(-1.6,8.9)),(10,(-.17,5.2),(-1.6,5.2)),(3,(4.6,4.9),(2.2,4.9)),(4,(20.6,1.5),(20.6,1.5)),(5,(12.9,4.6),(12.9,4.6)),(6,(8.2,6.45),(4.9,5.9))]
        for n,p,q in K4: key(v.p(*p),n,v.p(*q))
        for e,t in ((E_RIDGE,'+10,83'),(E_PAR,'+8,80'),(E_EAVE,'+7,50'),(E_BATA,'+3,00'),(0,'±0,00')): lev(372,v.y(e),t,'r',L=13)
    dims(v,[0,9,14,23],-.86)
    for x,t in ((0,'5'),(23,'4')): cen([v.p(x,-.1),(v.p(x,0)[0],166.5)],z=9); bubble(v.p(x,0)[0],162.2,t,r=4.3)
    dim(v.p(7.5,9.85),v.p(15.5,9.85),'8,00 kanopi') if 0 else None
    for e,t in ((6.3,'+6,30'),(5.93 if 0 else 6.0,'+6,00')): pass
    title(26,148.8,'4','TAMPAK 1 UNIT (A1)','1 : 75',(40/3,5,1))
    # ---------------- 5 papan logo 1:75 + jadwal bahan
    panel(392,140,831,342); x=398; y=table(x,338,'JADWAL BAHAN & WARNA FASAD',[('No','Elemen','Bahan / finishing','Warna'),
        ('1','Atap','galvalume 0,40 TCT + flashing','alami'),('2','Firewall','bata penuh t 15 (asumsi) + plester, topi beton','abu RAL 7035'),('3','Dinding atas','seng gelombang 0,35 vertikal','abu muda'),('4','Dinding bawah','bata ringan t 10, plester, aci, cat eksterior','abu RAL 7035'),
        ('5','Pintu P1','plat baja 2 mm + rangka hollow 50×100, geser','abu RAL 7016'),('6','Kanopi','rangka hollow + galvalume 0,40; 8,00 × 1,20','abu RAL 7016'),('7','Jalusi V1 [STD]','bilah galvalume 0,40; 2,40 × 0,60','alami'),('8','Kode unit','papan 2,70 × 1,40 (konsep)','putih / biru'),
        ('9','Talang luar','BJLS 0,5 + bracket @1,00','putih'),('10','Pipa turun RD','PVC Ø4" AW tiap 12 m','putih'),('11','Pintu P2 [STD]','baja 1 daun 1,00 × 2,20, buka keluar','abu RAL 7016'),('12','Nok','galvalume 0,40, lebar 0,60','alami'),('13','Papan logo','8,10 × 4,20, logo INScom (konsep)','putih'),('14','PJU surya','tiang PJU tenaga surya INScom (ARS-01)','galvanis')],[11,36,92,33],rh=5.2,al='clll')
    notes(x,y-4,'CATATAN',['Firewall + parapet 1,00 m di atas atap (+8,80) sesuai ARS-01, tampak sebagai sirip di antara unit.','Peil jalan akses = ±0,00 (+53,075) mengikuti ARS-01.','V1 dipasang di muka dan belakang (8 per unit) karena sisi panjang unit tengah tertutup firewall; [STD], perlu konfirmasi.'],172)
    kp=keyplan(408,146,.4,('A',[1,2,3,4])); 
    for n,(a_,b_),d in ((1,(88,77),(0,-1)),(2,(88,-9),(0,1)),(3,(31,35),(-1,0)),(6,(180,77),(0,-1)),(6,(212,77),(0,1))): arah(*kp(a_,b_),n,d)
    T(572,216.5,'ARAH PANDANG  1 : 2.500',h=2.5,ha='right',b=1)
    v=V(592,218,20.0)
    with D.inset(576,157,830.7,341.7):
        with CADL.layer('A-DINDING'):
            rc(v,-.4,11.6,E_BATA,E_EAVE,fc=C_SG,ec='none',z=4) if 0 else None
        vv=V(588,176,20.0); a,b=0,11.4
        rc(vv,a,b,0,E_BATA,fc=C_PL,ec='none',z=4); rc(vv,a,b,E_BATA,E_EAVE,fc=C_SG,ec='none',z=4); rc(vv,a,b,E_EAVE-.75,E_EAVE,fc='#d2d8de',ec='none',z=4.05,layer='HATCH-BAYANGAN')
        segs([[vv.p(q,E_BATA),vv.p(q,E_EAVE)] for q in np.arange(a+.1,b,.0667*2)],C_SGL,TT,4.1,CADL.SKIP); CADL.spec_patch(ax(),vv.pts([(a,E_BATA),(b,E_BATA),(b,E_EAVE),(a,E_EAVE)]),dict(layer='HATCH-SENG',pat='USER',angle=90,sp=2.67,c=C_SGL),4.1)
        rc(vv,a,b,E_BATA-.06,E_BATA+.06,fc='#fbfbfb',lw=SS,z=4.3); rc(vv,a,b,0,.2,fc='#cfcfcb',ec='#999',lw=TT,z=4.2); tanah_garis(vv,a-.4,b+.4,3)
        rc(vv,a,b,R0y(-OVH)-.02,R0y(0)+.9,fc='#e4e8eb',ec='none',z=4.5); segs([[vv.p(q,R0y(-OVH)),vv.p(q,R0y(0)+.9)] for q in np.arange(a+.1,b,.2)],'#a7b0b8',TT,4.6); rc(vv,a,b,R0y(-OVH)-.22,R0y(-OVH)+.02,fc='#fbfbfb',lw=SS,z=5)
        for q in (a,b): brk(vv.p(q,-.1),vv.p(q,8.3)) 
        papan_logo(vv,5.7); put(vv,orang('jalan'),1.2,0,z=8.5,layer='A-ORANG'); put(vv,orang('bicara'),9.4,0,mx=-1,z=8.5,layer='A-ORANG'); put(vv,perdu(3),3.2,0,z=8.4,layer='POHON'); put(vv,perdu(5),7.8,0,z=8.4,layer='POHON')
        dim(vv.p(1.65,2.75),vv.p(9.75,2.75),'8,10',up=1.0); dim(vv.p(10.45,3.18),vv.p(10.45,7.38),'4,20',side=-1)
    title(582,149.5,'5','PAPAN LOGO INScom','1 : 50',(20,2,.5),note='konsep')
    # ---------------- 6,7 strip deret A dan B 1:400
    panel(20,50,831,140)
    for bl,oy,t in (('A',108.6,'DERET A dari jalan akses (utara), kiri = timur'),('B',72.6,'DERET B dari jalan akses (selatan), kiri = barat')):
        v=V(56,oy,2.5); u=barisan(bl); tanah_garis(v,-6,302,1.6)
        for x0,sd in zip((-4.4,299.5),(3,8)): put(v,pohon(sd,7.5,5),x0,0,z=2.5,ghost=.3,layer='POHON')
        deret(v,u,'depan',0,.5)
        for k,x0,a,b in u: T(v.p(x0+SPAN/2,0)[0],oy-4.4,k,h=2.8,ha='center',b=1)
        us_=sorted(u,key=lambda q:q[1]); gap=[(p[1]+SPAN,q[1]) for p,q in zip(us_[:-1],us_[1:]) if q[1]-p[1]-SPAN>1]
        for a,b in gap: T(v.p((a+b)/2,0)[0],oy-4.4,'jeda api',h=2.2,ha='center',c='#555'); put(v,pohon(1+int(a)%9,5.5,4),(a+b)/2,0,z=2.6,ghost=.35,layer='POHON')
        lev(24,v.y(E_RIDGE),'+10,83','r',L=13); lev(24,v.y(0),'±0,00','r',L=13)
    title(26,58,'6','DERET A','1 : 400',None) if 0 else None
    title(560,56.8 if 0 else 57.5,'6','TAMPAK DERET A DAN B','1 : 400',(2.5,40,10)) if 0 else title(26,57.0,'6','TAMPAK DERET BLOK A (ATAS) DAN BLOK B (BAWAH)','1 : 400',(2.5,40,10),note='dilihat dari jalan akses')
    finish('ARS-03')
R0y=lambda s: E_EAVE+DR/2+E_GT+s*SLOPE
def fw_len(g):
    """batas di dalam blok + batas dengan unit menempel di sisi barat blok (B6|B7, B9|B10)."""
    us=sorted(g,key=lambda x:x['u0']); f=sum(min(a['v1']-a['v0'],b['v1']-b['v0']) for a,b in zip(us[:-1],us[1:]))
    for x in units()[0]:
        if x['blok']==us[-1]['blok'] and not x.get('arsir') and abs(x['u0']-us[-1]['u1'])<.05: f+=min(x['v1']-x['v0'],us[-1]['v1']-us[-1]['v0'])
    return f

# ============================== POTONGAN ==============================
def cnp(v,x,y,rot=0,h=.125,b=.05,t=.004,lip=.02,m=1,fc='white',lw=HH,z=7.2,layer='S-GORDING'):
    """CNP terpotong, x,y = tengah badan bawah; rot = miring."""
    P=[(0,0),(b,0),(b,lip),(b-t,lip),(b-t,t),(t,t),(t,h-t),(b-t,h-t),(b-t,h-lip),(b,h-lip),(b,h),(0,h)]; c,n=math.cos(rot),math.sin(rot)
    if v.sc<30: P=[(0,0),(b,0),(b,h),(0,h)]
    pol(v.pts([(x+(p*m)*c-q*n,y+(p*m)*n+q*c) for p,q in P]),fc=fc,lw=lw,z=z,layer=layer)
def poche(P,z=6.5,lw=XX,sp=1.4,fc=C_BRK):
    hat(P,45,sp,'#8d7a52',TT,layer='HATCH-DINDING',fc=fc,z=z); geom(_sh(P),lw=lw,z=z+.2,layer='A-DINDING')
def rangka(v,x0,kiri=1,kanan=1,lw=MD,fc=C_ST,ec=C_STL,z=5.6):
    """kuda-kuda WF tampak, 1 bentang dari as x0; haunch 1,5 m."""
    hw=WF['d']/2; tf=WF['tf']/CO
    for sg in (1,-1):
        xa=x0 if sg>0 else x0+SPAN; f=lambda s:xa+sg*s; tp=lambda s:E_EAVE+SLOPE*s
        with CADL.layer('S-KUDA'):
            hl=1.5; pol(v.pts([(f(hw),tp(hw)-DR/2),(f(hw+hl),tp(hw+hl)-DR/2),(f(hw),tp(hw)-DR/2-.22)]),fc=fc,ec=ec,lw=lw*.7,z=z)
            pol(v.pts([(f(hw),tp(hw)+DR/2),(f(SPAN/2),E_RIDGE+DR/2),(f(SPAN/2),E_RIDGE-DR/2),(f(hw),tp(hw)-DR/2)]),fc=fc,ec=ec,lw=lw,z=z+.05)
            segs([[v.p(f(hw),tp(hw)+o),v.p(f(SPAN/2),E_RIDGE+o)] for o in (DR/2-max(tf,.6/v.sc),-DR/2+max(tf,.6/v.sc))],ec,HH,z+.06)
    with CADL.layer('S-KUDA'): rc(v,x0+SPAN/2-.018,x0+SPAN/2+.018,E_RIDGE-DR/2-.08,E_RIDGE+DR/2+.03,fc=ec,ec=ec,lw=HH,z=z+.1)
def atap_cut(v,x0,kiri=1,kanan=1,z=7):
    """gording + lembar atap terpotong; kiri/kanan 1 = tepi firewall, 0 = overstek luar."""
    n=int((SPAN/2/CO)//PROF['gjar'])
    for sg in (1,-1):
        xr=x0+SPAN/2; xa=x0 if sg>0 else x0+SPAN; fw=kiri if sg>0 else kanan
        for k in range(n+1):
            s=max(.07,k*PROF['gjar']*CO); x=xr-sg*s; y=E_RIDGE-SLOPE*s+DR/2; cnp(v,x,y,rot=sg*ANG,m=1 if sg>0 else -1,z=z)
        xe=xa+sg*(.24 if fw else -OVH); ye=E_EAVE+SLOPE*(xe-xa)*sg+DR/2+E_GT; ln([v.p(xe,ye),v.p(xr,E_RIDGE+DR/2+E_GT)],lw=XX,z=z+.3,layer='A-ATAP')
    xr=x0+SPAN/2; y=E_RIDGE+DR/2+E_GT; ln([v.p(xr-.32,y-.32*SLOPE+.05),v.p(xr,y+.07),v.p(xr+.32,y-.32*SLOPE+.05)],lw=MD,z=z+.4,layer='A-ATAP')
def talang_fw(v,x,z=7.5,lw=SS):
    with CADL.layer('A-TALANG'):
        for sg in (-1,1):
            a,b=x+sg*(T_FW/2+.005),x+sg*.30; e=E_EAVE+DR/2+E_GT+.02; pol(v.pts([(a,e+.05),(a,e-.16),(b,e-.16),(b,e+.03)]),fc=C_H2O,ec=INK,lw=lw,z=z,closed=False)
def talang_luar(v,x,sg,z=7.5,lw=SS):
    with CADL.layer('A-TALANG'):
        xo=x+sg*OVH; e=E_EAVE+DR/2+E_GT-SLOPE*OVH; pol(v.pts([(xo-sg*.02,e-.02),(xo-sg*.02,e-.20),(xo+sg*.20,e-.20),(xo+sg*.22,e+.0)]),fc=C_H2O,ec=INK,lw=lw,z=z,closed=False)
def dinding_luar_cut(v,x,sg,z=6.5):
    a,b=x+sg*.13,x+sg*.25; poche(v.pts([(a,0),(b,0),(b,E_BATA),(a,E_BATA)]),z=z,lw=BB)
    ln([v.p(x+sg*.262,E_BATA-.08),v.p(x+sg*.262,E_EAVE+.18)],lw=BB,z=z+.3,layer='A-DINDING')
    for e in LEGER_E+[7.40]: rc(v,min(x+sg*.125,x+sg*.25),max(x+sg*.125,x+sg*.25),e-.0 if e==3 else e-.025,(e+.05) if e==3 else e+.025,fc='white',lw=HH,z=z+.35,layer='S-LEGER')
def sloofc(v,x,lw=MD,sp=1.4): conc(v.pts([(x-SLOOF[0]/2,-SLOOF[1]),(x+SLOOF[0]/2,-SLOOF[1]),(x+SLOOF[0]/2,0),(x-SLOOF[0]/2,0)]),sp=sp,seed=int(x)+9,lw=lw,z=6)
def pondasi(v,x,arah='x',sp=1.7,strauss=True,lw=SS):
    pw_=PED[0] if arah=='x' else PED[1]
    with CADL.layer('S-PONDASI'):
        if strauss:
            for k in ((-1,1) if arah=='x' else (0,)):
                xp=x+k*STRAUSS['sp']/2
                for a,b in ((E_FB,v.brk[0]),(v.brk[1],E_PB)): conc(v.pts([(xp-.15,b),(xp+.15,b),(xp+.15,a),(xp-.15,a)]),sp=sp,seed=31+k,lw=FF,z=5)
                brk(v.p(xp-.15,v.brk[0]),v.p(xp+.15,v.brk[0]),s=.9,ext=1.2,lw=FF); brk(v.p(xp-.15,v.brk[1]),v.p(xp+.15,v.brk[1]),s=.9,ext=1.2,lw=FF)
        conc(v.pts([(x-.75,E_FB),(x+.75,E_FB),(x+.75,E_FT),(x-.75,E_FT)]),sp=sp,seed=int(x*3)+1,lw=lw,z=5.1); conc(v.pts([(x-pw_/2,E_FT),(x+pw_/2,E_FT),(x+pw_/2,E_PED),(x-pw_/2,E_PED)]),sp=sp,seed=int(x*3)+2,lw=lw,z=5.2)
def kolom_t(v,x,lebar=.25,atas=None,z=5.6,lw=MD,fc=C_ST):
    with CADL.layer('S-KOLOM'):
        t=atas or E_EAVE+DR/2; rc(v,x-lebar/2,x+lebar/2,E_PED+.02,t,fc=fc,ec=C_STL,lw=lw,z=z)
        if lebar>.2: o=max(WF['tf'],.6/v.sc); segs([[v.p(x+s*(lebar/2-o),E_PED+.02),v.p(x+s*(lebar/2-o),t)] for s in (-1,1)],C_STL,HH,z+.01)
        rc(v,x-lebar*.72,x+lebar*.72,E_PED,E_PED+.03,fc=C_STL,ec=C_STL,lw=HH,z=z+.02)
def dinding_utara_dalam(v,x0,pint=True,g=.35):
    """latar: dinding muka dari dalam (abu tipis)."""
    xm=x0+SPAN/2; R=lambda s:rup(s)+DR/2+E_GT; pol(v.pts([(x0,0),(x0+SPAN,0),(x0+SPAN,R(0)),(xm,R(SPAN/2)),(x0,R(0))]),fc='#f7f8f8',ec='none',z=1.5,layer='HATCH-ISIAN'); rc(v,x0,x0+SPAN,0,E_BATA,fc='#eeede8',ec='none',z=1.55)
    segs([[v.p(x0+s,E_BATA),v.p(x0+s,R(s))] for s in np.arange(.25,SPAN,.5)],'#d3d8dc',TT,1.6,'A-LATAR'); segs([[v.p(x0,e),v.p(x0+SPAN,e)] for e in (E_BATA,4.5,6.0,7.5)],'#9aa2a9',HH,1.65,'A-LATAR')
    for e in (8.7,9.9): w=(R(SPAN/2)-e)/SLOPE; segs([[v.p(xm-w,e),v.p(xm+w,e)]],'#9aa2a9',HH,1.65,'A-LATAR')
    for sg in (-1,1):
        for q in (6.0,10.0): rc(v,xm+sg*q-1.2,xm+sg*q+1.2,6.62,7.22,fc='#eaf1f6',ec='#9aa2a9',lw=HH,z=1.7,layer='A-LATAR'); segs([[v.p(xm+sg*q-1.2,6.62+.1*j),v.p(xm+sg*q+1.2,6.62+.1*j)] for j in range(1,6)],'#aab4bc',TT,1.72,'A-LATAR')
    rc(v,xm-2.5,xm+2.5,0,6,fc='#ffffff',ec='#7c858d',lw=SS,z=1.75,layer='A-LATAR')
    with D.inset(v.p(xm-2.5,0)[0]+.1,v.p(xm-2.5,0)[1],v.p(xm+2.5,0)[0]-.1,v.p(xm+2.5,6)[1]) if 0 else CADL.layer('A-LATAR'):
        rc(v,xm-2.5,xm+2.5,0,.75,fc='#e9e9e6',ec='none',z=1.76); rc(v,xm-2.5,xm+2.5,.75,3.3,fc='#eef0f0',ec='none',z=1.76); segs([[v.p(xm-2.5,.75),v.p(xm+2.5,.75)],[v.p(xm-2.5,1.95),v.p(xm+2.5,1.95)],[v.p(xm-2.5,3.3),v.p(xm+2.5,3.3)]],'#b9c0c5',HH,1.77)
    for sg in (-1,1): rc(v,min(xm+sg*2.5,xm+sg*2.62),max(xm+sg*2.5,xm+sg*2.62),0,6.1,fc='#c9ced3',ec='#7c858d',lw=HH,z=1.8,layer='A-LATAR')
    rc(v,xm-2.62,xm+2.62,6.0,6.12,fc='#c9ced3',ec='#7c858d',lw=HH,z=1.8,layer='A-LATAR')
def tanah_pot(v,xa,xb,dasar,atas=-.25,dp=9):
    if v.brk: soil(v.pts([(xa,v.brk[0]),(xb,v.brk[0]),(xb,atas),(xa,atas)]),depth=dp,z=3.2); soil(v.pts([(xa,dasar),(xb,dasar),(xb,v.brk[1]),(xa,v.brk[1])]),bands=3,depth=.1,z=3.2,c='#efe7da')
    else: soil(v.pts([(xa,dasar),(xb,dasar),(xb,atas),(xa,atas)]),depth=dp,z=3.2)
def pot_A():
    v=V(116,430,40/3,brk=(-2.15,-5.55)); W=46.0; xL,xR=-2.55,W+1.75
    with D.inset(20.3,367,830.7,583.7):
        tanah_pot(v,xL,xR,E_PB-.18)
        # lantai: urug pasir, beton
        for a,b in ((.10,SPAN-.10),(SPAN+.10,W-.10),(W+.10,xR)):
            sand(v.pts([(a,-.25),(b,-.25),(b,-.15),(a,-.15)]),z=4.2,sp=.9); conc(v.pts([(a,-.15),(b,-.15),(b,0),(a,0)]),sp=1.25,seed=int(a)+3,lw=MD,z=5.4)
        for a in (0,SPAN,W): conc(v.pts([(a-.1,-.001),(a+.1,-.001),(a+.1,0),(a-.1,0)]),sp=9,lw=HH) if 0 else None
        # luar: jeda api
        rc(v,xL,-.25,-.25,0,fc='#eef1e8',lw=HH,z=4) ; conc(v.pts([(-1.35,-.75),(-.35,-.75),(-.35,0),(-.45,0),(-.45,-.65),(-1.25,-.65),(-1.25,0),(-1.35,0)]),sp=1.3,lw=SS,z=5); rc(v,-1.25,-.45,-.65,.01,fc='white',ec='none',z=5.02); water(v.pts([(-1.25,-.65),(-.45,-.65),(-.45,-.40),(-1.25,-.40)]),z=5.05) 
        ln([v.p(xL,0),v.p(-1.35,0)],lw=XX,z=7); ln([v.p(xL,0),v.p(xL,0)],lw=XX,z=7) if 0 else None
        # latar + rangka as D di belakang bidang potong
        for x0,k in ((0,'A4'),(SPAN,'A3')): dinding_utara_dalam(v,x0)
        for x0 in (0,SPAN): rangka(v,x0); atap_cut(v,x0,kiri=x0>0,kanan=1)
        pol(v.pts([(W+.125,E_EAVE+DR/2+.036),(xR,E_EAVE+SLOPE*1.75+DR/2),(xR,E_EAVE+SLOPE*1.75-DR/2-.15),(W+.125,E_EAVE-DR/2-.2)]),fc=C_ST,ec=C_STL,lw=MD,z=5.6,layer='S-KUDA'); ln([v.p(W+.24,roof(.24)),v.p(xR,roof(1.75))],lw=XX,z=7.3,layer='A-ATAP')
        for x in (0,SPAN,W): pondasi(v,x); sloofc(v,x); kolom_t(v,x)
        dinding_luar_cut(v,0,-1); talang_luar(v,0,-1)
        for x in (SPAN,W): poche(v.pts([(x-T_FW/2,0),(x+T_FW/2,0),(x+T_FW/2,E_PAR),(x-T_FW/2,E_PAR)]),z=6.5,lw=XX,sp=1.3); conc(v.pts([(x-.13,E_PAR),(x+.13,E_PAR),(x+.13,E_PAR+.07),(x-.13,E_PAR+.07)]),sp=1,lw=SS,z=7.6); talang_fw(v,x)
        # isi
        for x0,sd in ((0,3),(SPAN,21)):
            c=x0+SPAN/2
            for i,a in enumerate((-10.45,-6.2,-4.95,4.95,6.2,10.45)): put(v,rak_ujung(sd+i*5),c+a,0,z=8,layer='A-PERABOT')
            for a in (-5.58,5.58): put(v,highbay(),c+a,6.2,z=5.5,layer='E-LAMPU'); 
        put(v,forklift(2),9.2,0,z=8.2,layer='A-KENDARAAN'); put(v,orang('jalan'),13.6,0,z=8.2,layer='A-ORANG',mx=-1); put(v,orang('bicara'),3.4,0,z=8.2,layer='A-ORANG')
        put(v,orang('dorong'),SPAN+9.0,0,z=8.2,layer='A-ORANG'); put(v,tangan(),SPAN+9.75,0,z=8.2); put(v,muat(4),SPAN+10.6,.04,z=8.25); put(v,orang(),SPAN+13.8,0,z=8.2,layer='A-ORANG'); put(v,forklift(1),SPAN+17.6,0,mx=1,z=8.2,sc=1,layer='A-KENDARAAN') if 0 else None; put(v,orang('jalan'),SPAN+19.8,0,z=8.2,layer='A-ORANG')
        brk(v.p(xR,-2.0),v.p(xR,8.35)); brk(v.p(xL,-2.0),v.p(xL,.35),s=1.2)
        for x in (0,SPAN,W): cen([v.p(x,E_PB-.5),(v.p(x,0)[0],368)],z=9.5); cen([v.p(x,E_PAR+.2 if x else 8.2),v.p(x,E_PAR+1.2 if x else 9.4)],z=9.5)
        # keterangan
        leads([(v.p(3.4,roof(3.4)),'atap galvalume 0,40'),(v.p(2.15,rup(2.15)+DR/2+.06),'gording CNP 125×50×20×2,0 @1,20'),(v.p(1.2,rup(1.2)),'kuda-kuda WF 250×125×6×9, haunch 1,50'),(v.p(-.72,7.42),'talang luar BJLS 0,5 (det. 4)'),(v.p(-.26,5.3),'seng 0,35 pada leger CNP 125'),
               (v.p(0.02,4.0),'kolom WF 250×125×6×9'),(v.p(-.19,2.2),'bata ringan t 10 s/d +3,00 (det. 6)'),(v.p(-.22,.9),'pedestal 40×60 s/d +1,50'),(v.p(-.05,-.25),'sloof 20×40'),(v.p(-.6,-1.7),'pondasi 1,50×1,50×0,40'),(v.p(-.5,-2.0),'2 strauss Ø30, P 4,00')],78,578,394,w=54,ha='right')
        lead(v.p(SPAN,8.35),(v.p(SPAN+1.6,0)[0],v.y(10.75)),'FIREWALL bata penuh sesuai ARS-01',w=46); T(v.p(SPAN+1.6,0)[0],v.y(10.75)-7.2,'parapet 1,00 m di atas atap',h=2.5) if 0 else None
        lead(v.p(SPAN-.25,7.72),(v.p(SPAN-1.6,0)[0],v.y(10.75)),'talang BJLS 0,5 dibelah firewall, RD Ø4" (det. 5)',ha='right',w=46)
        dim(v.p(SPAN+.62,7.78),v.p(SPAN+.62,8.80),'1,00',up=.6,side=-1)
        for x0,k in ((0,'A4'),(SPAN,'A3')):
            c=v.p(x0+SPAN/2,8.05); T(c[0],c[1]+5.5,f'GUDANG {k}',h=4,ha='center',b=1,bg='#f7f8f8'); T(c[0],c[1]-.6,'Gudang bahan impor, 1.518 m²',h=2.5,ha='center',bg='#f7f8f8')
        lead(v.p(SPAN+5.95 if 0 else SPAN/2+5.58,6.3),v.p(SPAN/2+3.6,7.45) if 0 else v.p(SPAN/2+3.3,5.35),'highbay +6,20',ha='right',bg='#f7f8f8')
        lead(v.p(SPAN*1.5+4.4,3.9),v.p(SPAN*1.5+3.6,4.75),'rak selektif 3 tingkat',ha='right',bg='#f7f8f8'); lead(v.p(SPAN+7.5,-.06),v.p(SPAN+9.4,-.95),'lantai beton K-300 t 15 + wiremesh M8-150, urug pasir t 10, tanah dipadatkan',w=130,bg=C_SOIL)
        xx=v.p(W+1.75,0)[0]+4
        for e,t,s in ((E_RIDGE,'+10,83','bubungan'),(E_PAR,'+8,80','parapet firewall'),(E_EAVE,'+7,50','atas kolom'),(E_BATA,'+3,00','atas bata'),(E_PED,'+1,50','atas pedestal'),(0,'±0,00','lantai gudang'),(E_FT,'−1,50',None),(E_FB,'−1,90',None),(E_PB,'−5,90','ujung strauss')): lev(xx+4,v.y(e),t,'r',L=23 if s else 14,sub=s)
        dims(v,[0,E_BATA,E_EAVE,E_RIDGE],W+5.1,vert=True,side=-1) if 0 else None
        dims(v,[0,SPAN/2,SPAN,SPAN*1.5,W],E_PB-.45); dims(v,[0,SPAN,W],E_PB-1.08)
        x9=816; dim((x9,v.y(0)),(x9,v.y(E_BATA)),'3,00'); dim((x9,v.y(E_BATA)),(x9,v.y(E_EAVE)),'4,50'); dim((x9,v.y(E_EAVE)),(x9,v.y(E_RIDGE)),'3,33'); 
    for x,t in ((0,'1'),(SPAN,'2'),(W,'3')): bubble(v.p(x,0)[0],362.0,t)
    title(26,349,'1','POTONGAN A-A','1 : 75',(40/3,5,1),note='as 1–3, melihat ke utara'); 
    T(816,350.5,'Profil baja ikut CAD (WF 250×125×6×9, CNP 125×50×20×2,0). Cek SNI 1727:2020: kapasitas kurang;\nusulan WF 400×200×8×13 dan CNP 150×65×20×3,2, keputusan ahli struktur (STR-03).',h=2.5,ha='right',c=RED)
    return v
def pot_B():
    v=V(452,276.5,5.0,brk=(-2.1,-5.6)); L=66.0; yt=E_RIDGE+DR/2+E_GT
    with D.inset(424.3,257,830.7,339.7):
        tanah_pot(v,-3.4,L+4.4,E_PB-.15,dp=4.5)
        sand(v.pts([(.1,-.25),(L-.1,-.25),(L-.1,-.15),(.1,-.15)]),z=4.2,sp=.9); pol(v.pts([(0,-.15),(L,-.15),(L,0),(0,0)]),fc='#cfcfcb',lw=SS,z=5.4,layer='S-LANTAI')
        # latar: firewall as 2 + kolom + bidang bawah atap turun ke as 2
        brick(v.pts([(.1,0),(L-.1,0),(L-.1,E_EAVE),(.1,E_EAVE)]),h=1.0,w=3.0,c='#ddd0b4',fc='#fbf7ee',z=2)
        rc(v,.1,L-.1,E_EAVE,yt,fc='#f1f3f4',ec='none',z=2); n=int((SPAN/2/CO)//PROF['gjar']); ys=[E_RIDGE-SLOPE*k*PROF['gjar']*CO+DR/2 for k in range(n+1)]
        for y in ys: rc(v,-OVH,L+OVH,y,y+.12,fc='white',ec='#7c858d',lw=TT,z=3,layer='S-GORDING')
        for j in range(12):
            y=j*BAY; pondasi(v,y,'y',sp=1.2,lw=FF); kolom_t(v,y,.125,E_EAVE+DR/2,z=3.4,lw=FF); rc(v,y-.0625,y+.0625,E_EAVE,E_RIDGE,fc=C_ST,ec=C_STL,lw=FF,z=3.5,layer='S-KUDA'); rc(v,y-.0625,y+.0625,E_RIDGE-DR/2,E_RIDGE+DR/2,fc=C_STL,ec=C_STL,lw=HH,z=3.6,layer='S-KUDA')
        for j in (0,5,10): segs([[v.p(j*6,E_EAVE+.1),v.p(j*6+6,E_RIDGE-.1)],[v.p(j*6,E_RIDGE-.1),v.p(j*6+6,E_EAVE+.1)]],C_STL,HH,3.3,'S-ANGIN')
        pol(v.pts([(0,-.4),(L,-.4),(L,-.15),(0,-.15)]),lw=TT,ls=HID,z=5.5,layer='S-SLOOF')
        # isi: rak tampak muka, orang, forklift, lampu
        put(v,rak_muka(20,5),1.55,0,z=6,layer='A-PERABOT',lwk=.7); 
        for y in (9,21,33,45,57): put(v,highbay(),L-y,6.2,z=6.1,layer='E-LAMPU')
        put(v,forklift(2),40,0,z=8,layer='A-KENDARAAN'); put(v,orang('jalan'),24,0,z=8,layer='A-ORANG'); put(v,orang('bicara'),47,0,z=8,layer='A-ORANG'); put(v,orang('depan'),60.6,0,z=8,layer='A-ORANG'); put(v,orang('dorong'),12,0,z=8,layer='A-ORANG'); put(v,tangan(),12.75,0,z=8); put(v,muat(9),13.6,.04,z=8.1)
        for q in (59.6,61.0): put(v,muat(int(q)),q,0,z=7.5) if 0 else None
        # dinding ujung terpotong
        for y,sg,buk in ((0,-1,2.2),(L,1,6.0)):
            a,b=sorted((y+sg*.13,y+sg*.25)); conc(v.pts([(y-.1,-.4),(y+.1,-.4),(y+.1,0),(y-.1,0)]),sp=1.1,lw=FF,z=6)
            if buk<E_BATA: rc(v,a,b,buk,E_BATA,fc=C_BRK,lw=MD,z=7); 
            ln([v.p(y+sg*.27,max(buk,E_BATA-.05)),v.p(y+sg*.27,yt)],lw=MD,z=7.1,layer='A-DINDING')
            for e in (3.0,4.5,6.1,7.5,8.7,9.9): 
                if e>=buk: rc(v,a,b,e-.03,e+.03,fc='white',lw=TT,z=7.2,layer='S-LEGER')
        rc(v,L+.33,L+.43,.02,6.05,fc=C_DR,lw=HH,z=7,layer='A-PINTU'); pol(v.pts([(L+.2,6.62),(L+1.45,6.32),(L+1.45,6.24),(L+.2,6.5)]),fc='#aeb6be',lw=SS,z=7.3,layer='A-KANOPI'); ln([v.p(L+.27,7.35),v.p(L+1.4,6.36)],lw=HH,z=7.3)
        rc(v,-.32,-.26,0,2.2,fc=C_DR,lw=HH,z=7,layer='A-PINTU')
        ln([v.p(-OVH,yt),v.p(L+OVH,yt)],lw=XX,z=7.5,layer='A-ATAP')
        # luar: strip selatan, jalan akses
        rc(v,-3.4,-.3,-.35,-.15,fc='#dedcd6',lw=HH,z=5); rc(v,-1.5,-.8,-.75,-.15,fc=C_H2O,lw=SS,z=5.1); rc(v,L+.3,L+4.4,-.2,0,fc='#dedcd6',lw=HH,z=5); rc(v,L+.35,L+1.15,-.75,-.02,fc=C_H2O,lw=SS,z=5.1); ln([v.p(-3.4,-.15),v.p(-1.5,-.15)],lw=BB,z=7); ln([v.p(L+1.15,0),v.p(L+4.4,0)],lw=BB,z=7)
        put(v,orang('jalan'),L+3.0,0,mx=-1,z=8,layer='A-ORANG')
        for j in range(12): cen([v.p(j*BAY,E_PB-.3),(v.p(j*BAY,0)[0],258)],z=9.5,lw=TT)
        dims(v,[j*BAY for j in range(12)],E_PB-.38) 
        for e,t in ((E_RIDGE,'+10,83'),(E_EAVE,'+7,50'),(E_BATA,'+3,00'),(0,'±0,00'),(E_FB,'−1,90')): lev(804,v.y(e),t,'r',L=14)
        T(v.p(33,0)[0],v.y(8.6),'bidang bawah atap turun ke firewall as 2',h=2.5,ha='center',bg='#f1f3f4')
        lead(v.p(L+.38,4.2),v.p(L+2.2,4.2),'P1',b=0) if 0 else None
    for j in range(12): bubble(v.p(j*BAY,0)[0],255.0,AX_LET[j],r=3.6,h=2.6)
    title(430,243.5,'2','POTONGAN B-B','1 : 200',(5,20,5),note='tengah unit A3, melihat ke barat')
def persp(x0,y0,x1,y1):
    """perspektif satu titik di dalam A3 dari sisi selatan ke pintu; painter jauh → dekat."""
    import matplotlib.colors as mc
    f=268.0; cx,cy=(x0+x1)/2+6,y0+(y1-y0)*.375; ex,ez,ey=.35,2.05,3.6; H=SPAN/2
    pj=lambda X,Z,Y:(cx+f*(X-ex)/max(Y-ey,.35),cy+f*(Z-ez)/max(Y-ey,.35))
    fade=lambda c,Y,k=1.0:(lambda a,t:mc.to_hex(a*(1-t)+t*np.array([.985,.985,.98])))(np.array(mc.to_rgb(c)),min(.80,max(0,(Y-ey-4)/62))*.86*k)
    lwd=lambda Y:max(TT,min(SS,.30-(Y-ey)*.0045)); Pp=lambda L_:[pj(*q) for q in L_]
    F=[];Fc=[];Ec=[];Lw=[]
    def q(P,fc,Y,ec='#4b4b4b',lw=None,k=1): F.append(Pp(P)); Fc.append(fade(fc,Y,k)); Ec.append(fade(ec,Y,k)); Lw.append(lw or lwd(Y))
    def flush(z,layer): 
        if F: polys(list(F),list(Fc),list(Ec),list(Lw),z,layer); F.clear();Fc.clear();Ec.clear();Lw.clear()
    zr=lambda X:E_RIDGE+DR/2-SLOPE*abs(X); L=66.0; yn=ey+.9
    with D.inset(x0,y0,x1,y1):
        # kulit: lantai, dinding, atap
        ys=[yn]+[j*BAY for j in range(1,12)]
        for a,b in list(zip(ys[:-1],ys[1:]))[::-1]:
            m=(a+b)/2
            q([(-H,0,a),(H,0,a),(H,0,b),(-H,0,b)],'#d7d8d6',m,'#a7a9a8',TT)
            for s in (-1,1): q([(s*(H-.075),0,a),(s*(H-.075),0,b),(s*(H-.075),7.7,b),(s*(H-.075),7.7,a)],'#efe4cd' if s<0 else '#e6dac1',m,'#c9b88f',TT); q([(s*H,zr(H),a),(s*H,zr(H),b),(0,zr(0),b),(0,zr(0),a)],'#dfe4e8' if s<0 else '#d3dade',m,'#aab4bc',TT)
        flush(2,'A-LATAR')
        # pantulan cahaya pintu di lantai
        for w0,w1,ya,yb,c in ((2.6,4.0,18,L,'#e6e7e5'),(2.3,2.9,30,L,'#f3f3f0')): polys([Pp([(-w0,0,yb),(w0,0,yb),(w1,0,ya),(-w1,0,ya)])],[c],['none'],TT,2.1,'HATCH-ISIAN')
        # bata, gording, sambungan lantai
        S1=[];S2=[];S3=[]
        for s in (-1,1):
            for z in np.arange(.2,7.7,.2):
                S1.append([pj(s*(H-.075),z,yn),pj(s*(H-.075),z,30)])
                if abs(z/.4-round(z/.4))<1e-6: S1.append([pj(s*(H-.075),z,30),pj(s*(H-.075),z,L)])
            for k in range(1,10): X=s*(k*1.2*CO); S2.append([pj(X,zr(X)-.02,yn),pj(X,zr(X)-.02,L)]); S2.append([pj(X+s*.05,zr(X)-.03,yn),pj(X+s*.05,zr(X)-.03,36)])
        for y in np.arange(6,L,3): S3.append([pj(-H,0,y),pj(H,0,y)])
        for X in (-7.6,-3.8,3.8,7.6): S3.append([pj(X,0,yn),pj(X,0,L)])
        segs(S1,'#cdbd97',TT,2.2,'A-LATAR'); segs(S2,'#8f9aa3',HH,2.2,'S-GORDING'); segs(S3,'#aeb0af',TT,2.15,'A-LATAR')
        for s in (-1,1):
            y=5.0
            while y<L-2: polys([Pp([(s*2.5-.06,0,y),(s*2.5+.06,0,y),(s*2.5+.06,0,y+1.6),(s*2.5-.06,0,y+1.6)])],[fade('#e2b338',y)],['none'],TT,2.3,'A-MARKA'); y+=2.6
        # dinding utara + pintu terbuka
        Y=L; q([(-H,0,Y),(H,0,Y),(H,3,Y),(-H,3,Y)],'#dcdad3',Y,'#8d8d8d',HH); q([(-H,3,Y),(H,3,Y),(H,zr(H),Y),(0,zr(0),Y),(-H,zr(H),Y)],'#dde2e6',Y,'#8d8d8d',HH); flush(3,'A-LATAR')
        segs([[pj(-H,e,Y),pj(H,e,Y)] for e in (4.5,6.0,7.5)]+[[pj(X,3,Y),pj(X,zr(X),Y)] for X in np.arange(-11,11.1,.75)],'#b9c0c5',TT,3.05,'A-LATAR')
        polys([Pp([(-2.5,0,Y),(2.5,0,Y),(2.5,6,Y),(-2.5,6,Y)])],['#ffffff'],['#5d656c'],SS,3.1,'A-PINTU'); polys([Pp([(-2.5,0,Y),(2.5,0,Y),(2.5,1.05,Y),(-2.5,1.05,Y)]),Pp([(-2.5,1.05,Y),(2.5,1.05,Y),(2.5,3.0,Y),(-2.5,3.0,Y)])],['#e4e3df','#eceff1'],['#b9c0c5','#b9c0c5'],TT,3.12,'A-LATAR')
        sc=f/(L+7-ey); put(V(pj(0,0,L+7)[0],pj(0,0,L+7)[1],sc),truk_blk('#dfe7ee',False),0,0,z=3.2,layer='A-KENDARAAN')
        for s in (-1,1):
            for c in (6.0,10.0): polys([Pp([(s*c-1.2,6.62,Y),(s*c+1.2,6.62,Y),(s*c+1.2,7.22,Y),(s*c-1.2,7.22,Y)])],['#f7fbfd'],['#8d979f'],TT,3.1,'A-JALUSI')
        # rangka + lampu jauh → dekat
        it=[(j*BAY,'r') for j in range(1,11)]+[(L-s,'h') for s in (9,21,33,45,57)]
        for Y,t in sorted(it,reverse=True):
            if Y-ey<1.2: continue
            if t=='r':
                for s in (-1,1):
                    X0=H-.125; z0=lambda X:zr(X)-.02; d=DR
                    q([(s*(H-.02),0,Y),(s*(H-.36),0,Y),(s*(H-.36),E_PED,Y),(s*(H-.02),E_PED,Y)],'#d2d2ce',Y); q([(s*(H-.36),0,Y),(s*(H-.36),0,Y+.4),(s*(H-.36),E_PED,Y+.4),(s*(H-.36),E_PED,Y)],'#c2c2be',Y)
                    q([(s*(H-.05),E_PED,Y),(s*X0,E_PED,Y),(s*X0,7.45,Y),(s*(H-.05),7.6,Y)],'#dda39a',Y,C_STL); q([(s*X0,E_PED,Y),(s*X0,E_PED,Y+.125),(s*X0,7.45,Y+.125),(s*X0,7.45,Y)],'#c98479',Y,C_STL)
                    q([(s*X0,z0(X0),Y),(0,z0(0),Y),(0,z0(0)-d,Y),(s*X0,z0(X0)-d,Y)],'#dda39a',Y,C_STL); q([(s*X0,z0(X0)-d,Y),(0,z0(0)-d,Y),(0,z0(0)-d,Y+.125),(s*X0,z0(X0)-d,Y+.125)],'#c98479',Y,C_STL)
                    q([(s*X0,z0(X0)-d,Y),(s*(X0-1.5),z0(X0-1.5)-d,Y),(s*X0,z0(X0)-d-.24,Y)],'#dda39a',Y,C_STL)
                    a,b=pj(s*X0,z0(X0)-.03,Y),pj(0,z0(0)-.03,Y)
                q([(-.02,z0(0),Y),(.02,z0(0),Y),(.02,z0(0)-d-.08,Y),(-.02,z0(0)-d-.08,Y)],C_STL,Y,C_STL)
            else:
                for s in (-1,1):
                    X=s*5.58; q([(X-.012,6.55,Y),(X+.012,6.55,Y),(X+.012,zr(X)-.1,Y),(X-.012,zr(X)-.1,Y)],'#555555',Y)
                    q([(X-.1,6.38,Y),(X+.1,6.38,Y),(X+.1,6.56,Y),(X-.1,6.56,Y)],'#8a8f94',Y); q([(X-.1,6.38,Y),(X+.1,6.38,Y),(X+.3,6.2,Y),(X-.3,6.2,Y)],'#e9ebec',Y); q([(X+.3*math.cos(a),6.2,Y+.3*math.sin(a)) for a in np.linspace(0,6.28,17)[:-1]],'#fff3c4',Y,k=.3)
        flush(4,'S-KUDA')
        for j in (5,10):                                   # ikatan angin
            for s in (-1,1): segs([[pj(s*H*.97,zr(H*.97)-.25,j*6),pj(s*H/2,zr(H/2)-.25,j*6+6)],[pj(s*H/2,zr(H/2)-.25,j*6),pj(s*H*.97,zr(H*.97)-.25,j*6+6)],[pj(s*H/2,zr(H/2)-.25,j*6),pj(0,zr(0)-.25,j*6+6)],[pj(0,zr(0)-.25,j*6),pj(s*H/2,zr(H/2)-.25,j*6+6)]],fade(C_STL,j*6),HH,3.9,'S-ANGIN')
        # rak jauh → dekat
        r=np.random.default_rng(8)
        def bx(X0,X1,Z0,Z1,Y0,Y1,c,ec='#8f7646',k=1,garis=0):
            Yn=max(Y0,ey+.5); sX=X0 if ex<X0 else X1 if ex>X1 else None; Ym=Y0
            dk=lambda c_,t:mc.to_hex(np.array(mc.to_rgb(c_))*t)
            if Z1<ez: q([(X0,Z1,Yn),(X1,Z1,Yn),(X1,Z1,Y1),(X0,Z1,Y1)],dk(c,1.0 if c!='#fff' else 1),Ym,ec)
            elif Z0>ez: q([(X0,Z0,Yn),(X1,Z0,Yn),(X1,Z0,Y1),(X0,Z0,Y1)],dk(c,.80),Ym,ec)
            if sX is not None: 
                q([(sX,Z0,Yn),(sX,Z0,Y1),(sX,Z1,Y1),(sX,Z1,Yn)],dk(c,.93),Ym,ec)
                if garis and Y1-ey<34:
                    for t in (1/3,2/3): zz=Z0+(Z1-Z0)*t; q([(sX,zz,Yn),(sX,zz,Y1),(sX,zz+.004,Y1),(sX,zz+.004,Yn)],dk(c,.8),Ym,ec,TT)
                    ym=(Yn+Y1)/2; q([(sX,Z0,ym),(sX,Z0,ym+.005),(sX,Z1,ym+.005),(sX,Z1,ym)],dk(c,.8),Ym,ec,TT)
            if Y0>ey+.5: q([(X0,Z0,Y0),(X1,Z0,Y0),(X1,Z1,Y0),(X0,Z1,Y0)],c,Ym,ec)
        w=2.78; nb=20
        for i in range(nb-1,-1,-1):
            Ya=1.6+i*w; Yb=Ya+w
            if Yb<ey+1.0: continue
            for a in (10.45,6.2,4.95):
                for s in (-1,1):
                    X=s*a; d=.5
                    # bayangan lantai
                    q([(X-.62,0,max(Ya,ey+.6)),(X+.62,0,max(Ya,ey+.6)),(X+.62,0,Yb),(X-.62,0,Yb)],'#bcbdbb',Ya,'#bcbdbb',TT)
                    q([(X+d-.05,0,Yb),(X+d+.05,0,Yb),(X+d+.05,5.0,Yb),(X+d-.05,5.0,Yb)],STEELB,Yb,'#4f6377'); q([(X-d-.05,0,Yb),(X-d+.05,0,Yb),(X-d+.05,5.0,Yb),(X-d-.05,5.0,Yb)],STEELB,Yb,'#4f6377')
                    for lv,z in enumerate(LV):
                        if lv:
                            for e in (s*-1,) : pass
                            for xb in ((X-d,X+d) if s*1>0 else (X+d,X-d))[::-1]: 
                                bx(xb-.025,xb+.025,z-.06,z+.05,Ya,Yb,'#dfa566','#8a5f2c')
                        for yc in (Yb-.72,Ya+.72):
                            if r.random()>.13:
                                z0=z+(.05 if lv else 0); h=[1.0,1.15,1.3][int(r.integers(0,3))]; c=['#efdcb6','#e6cfa4','#f4e6c8','#dfe3e6'][int(r.choice(4,p=[.4,.27,.23,.1]))]
                                bx(X-.5,X+.5,z0,z0+.13,yc-.58,yc+.58,'#d9c096'); bx(X-.49,X+.49,z0+.13,z0+h,yc-.57,yc+.57,c,garis=1)
                    if Ya>ey+.8 and i in (0,1,2,3): pass
        flush(6,'A-PERABOT')
        # tiang rak depan digambar lewat bx tiap modul sudah cukup; orang & forklift
        for b,X,Y,m,z in ((orang('bicara'),-1.0,33,1,6.2),(orang('bicara'),-.2,33,-1,6.2),(forklift(2),3.3,18.5,-1,6.4),(orang('jalan'),-2.9,14.6,1,6.6),(orang('depan'),3.0,10.6,1,6.7)):
            p=pj(X,0,Y); sc=f/(Y-ey); vv=V(p[0],p[1],sc); r_=.42 if b is not forklift(2) else 1.3
            with CADL.layer('HATCH-BAYANGAN'): ax().add_patch(D.Ellipse((p[0]+(0.9*sc*m if r_>1 else 0),p[1]),2*r_*sc*1.05,.16*sc,fc='#aeb0ae',ec='none',zorder=z-.05))
            put(vv,b,0,0,mx=m,z=z,ghost=min(.5,max(0,(Y-16)/50)),lwk=1.15 if Y<16 else .9,layer='A-ORANG')
        W_='#ffffff'
        lead(pj(-4.61,zr(4.61)-.02,20.6),(x0+62,y1-9),'gording CNP 125×50×20×2,0 @1,20',w=70,bg=W_); lead(pj(5.0,zr(5)-.15,18),(x1-96,y1-9),'kuda-kuda WF 250×125×6×9 @6,00',ha='left',w=90,bg=W_)
        lead(pj(-H+.075,6.7,25),(x0+22,y1-31),'firewall bata penuh',ha='left',w=60,bg=W_); lead(pj(5.58,6.45,21),(x1-46,y1-43),'highbay +6,20',ha='left',w=60,bg=W_)
def ARS04():
    begin('ARS-04'); panel(20,340,831,584); pot_A(); panel(20,50,424,340); 
    persp(20.4,69,423.6,339.6); title(26,59,'3','PERSPEKTIF DALAM GUDANG A3','bebas',note='satu titik hilang, dari ujung selatan ke pintu P1')
    panel(424,234,831,340); pot_B()
    x=[424,560,696,831]
    for a,b in zip(x[:-1],x[1:]): panel(a,50,b,234)
    det_talang_luar(424,560); det_talang_fw(560,696); det_dinding(696,831)
    finish('ARS-04')
def wf_miring(v,x0,x1,f,z=6,lw=SS,tf=None):
    """gelagar WF tampak samping di antara x0..x1; f(x) = garis tengah."""
    t=(tf or WF['tf'])/CO; h=DR/2
    with CADL.layer('S-KUDA'):
        pol(v.pts([(x0,f(x0)+h),(x1,f(x1)+h),(x1,f(x1)-h),(x0,f(x0)-h)]),fc=C_ST,ec=C_STL,lw=lw,z=z)
        for o in (h-t,-h+t): ln([v.p(x0,f(x0)+o),v.p(x1,f(x1)+o)],c=C_STL,lw=FF,z=z+.05)
def gelombang(v,x0,x1,f,amp=.012,p=.075,lw=BB,z=8,layer='A-ATAP'):
    """lembar trapesium terpotong mengikuti f(x)."""
    P=[];x=x0;s=1 if x1>x0 else -1; k=0
    while (x-x1)*s<-1e-6: P+= [(x,f(x)),(x+s*p*.35,f(x)),(x+s*p*.5,f(x)+amp),(x+s*p*.85,f(x)+amp)]; x+=s*p
    P.append((x1,f(x1))); ln(v.pts(P),lw=lw,z=z,layer=layer)
def baut(v,x,y,r=.010,rot=0): 
    with CADL.layer('S-BAUT'): c=v.p(x,y); ax().add_patch(D.Circle(c,r*v.sc,fc='white',ec=INK,lw=pw(FF),zorder=9)); segs([[(c[0]-r*v.sc*.6,c[1]),(c[0]+r*v.sc*.6,c[1])],[(c[0],c[1]-r*v.sc*.6),(c[0],c[1]+r*v.sc*.6)]],INK,TT,9.1)
def det_talang_luar(xa,xb):
    v=V(xa+95,95-6.76*100,100.0); f=lambda x:E_EAVE+SLOPE*x; rt=lambda x:f(x)+DR/2+E_GT
    with D.inset(xa+.3,92.5,xb-.3,233.7):
        # kolom + kuda-kuda + haunch
        with CADL.layer('S-KOLOM'): pol(v.pts([(-.125,6.6),(.125,6.6),(.125,f(.125)+DR/2),(-.125,f(-.125)+DR/2)]),fc=C_ST,ec=C_STL,lw=MD,z=6); [ln([v.p(x,6.6),v.p(x,f(x)+DR/2)],c=C_STL,lw=FF,z=6.1) for x in (-.116,.116)]
        pol(v.pts([(.137,f(.137)-DR/2),(.6,f(.6)-DR/2),(.6,f(.6)-DR/2-.12),(.137,f(.137)-DR/2-.22+.01)]),fc=C_ST,ec=C_STL,lw=SS,z=6.05); wf_miring(v,.137,.6,f,z=6.1,lw=MD)
        rc(v,.125,.137,7.10,f(.137)+DR/2+.02,fc=C_STL,ec=C_STL,lw=HH,z=6.4); [baut(v,.131,e) for e in (7.2,7.32,7.44,7.56)]
        ln([v.p(-.125,f(-.125)+DR/2),v.p(.125,f(.125)+DR/2)],c=C_STL,lw=BB,z=6.5)
        # gording, atap, seng, leger
        for x in (-.10,.38): cnp(v,x,f(x)+DR/2+.003,rot=ANG,z=7.5,lw=SS,fc='#eef0f2')
        ln([v.p(-.66,rt(-.66)+.006),v.p(.62,rt(.62)+.006)],lw=XX,z=8,layer='A-ATAP'); ln([v.p(-.66,rt(-.66)+.032),v.p(.62,rt(.62)+.032)],lw=FF,z=8,layer='A-ATAP'); ln([v.p(-.66,rt(-.66)+.006),v.p(-.66,rt(-.66)+.032)],lw=FF,z=8,layer='A-ATAP'); [ln([v.p(x+.02,rt(x+.02)+.03),v.p(x+.03,rt(x)-.05)],lw=SS,z=8.2) for x in (-.09,.39)]
        rc(v,-.25,-.125,7.36,7.41,fc='#eef0f2',lw=SS,z=7) if 0 else cnp(v,-.25,7.31,rot=0,h=.05,b=.125,t=.004,lip=.02,z=7,lw=SS,fc='#eef0f2',layer='S-LEGER')
        ln([v.p(-.262,6.6),v.p(-.262,rt(-.262)-.03)],lw=BB,z=8,layer='A-DINDING'); 
        # talang + bracket + lisplang
        e=rt(-.6)-.02
        with CADL.layer('A-TALANG'):
            pol(v.pts([(-.60,e),(-.60,e-.17),(-.82,e-.17),(-.835,e+.01)]),fc='white',ec='none',z=7.4); water(v.pts([(-.60,e-.17),(-.82,e-.17),(-.828,e-.08),(-.60,e-.08)]),z=7.5); ln(v.pts([(-.60,e+.0),(-.60,e-.17),(-.82,e-.17),(-.838,e+.02),(-.815,e+.02)]),lw=BB,z=8.1)
            ln(v.pts([(-.262,7.22),(-.262,7.22)]),lw=SS) if 0 else None; ln(v.pts([(-.27,e-.12),(-.27,e-.185),(-.835,e-.185)]),c='#555',lw=MD,z=7.9); ln(v.pts([(-.27,7.02),(-.60,e-.185)]),c='#555',lw=SS,z=7.9)
            ln(v.pts([(-.70,e-.185),(-.70,e-.30),(-.32,e-.52),(-.32,6.6)]),c=BLU,lw=HH,z=7) if 0 else None
            pol(v.pts([(-.755,e-.17),(-.755,e-.27),(-.36,e-.46),(-.36,6.6),(-.47,6.6),(-.47,e-.52),(-.865,e-.33),(-.865,e-.17)] ) if 0 else v.pts([(-.765,e-.17),(-.765,e-.30),(-.655,e-.30),(-.655,e-.17)]),fc='white',ec=BLU,lw=SS,z=7)
        cen([v.p(0,6.62),v.p(0,8.02)],z=9); brk(v.p(-.30,6.62),v.p(.20,6.62)); brk(v.p(.6,f(.6)-.42),v.p(.6,rt(.6)+.08))
        dim(v.p(-.60,7.96),v.p(0,7.96),'600'); dim(v.p(-.82,7.96),v.p(-.60,7.96),'220'); segs([[v.p(-.60,7.94),v.p(-.60,rt(-.6)+.03)],[v.p(-.82,7.94),v.p(-.82,rt(-.6)+.03)]],INK,TT,9); lev(xa+7,v.y(7.5)-14,'+7,50','r',L=16) if 0 else None; dim(v.p(-.93,e-.17),v.p(-.93,e),'170') if 0 else None
        for n,p,q in ((1,(.12,rt(.12)+.02),(.10,8.05)),(2,(.372,f(.36)+DR/2+.07),(.30,8.07)),(3,(.31,f(.31)),(.31,7.13)),(4,(0,7.0),(.34,6.90)),(5,(-.71,rt(-.6)-.14),(-.43,7.50)),(6,(-.5,rt(-.6)-.205),(-.53,7.10)),(7,(-.71,rt(-.6)-.30),(-.80,7.02)),(8,(-.262,6.95),(-.42,6.86))): key(v.p(*p),n,v.p(*q))
    klist(xa+4,90.5,['galvalume 0,40 + sekrup','gording CNP 125×50×20×2,0','kuda-kuda WF 250 + haunch','kolom WF 250×125×6×9','talang BJLS 0,5, 220 × 170','bracket baja @1,00 m','RD PVC Ø4" AW','seng 0,35 + leger CNP 125'],xb-xa-6,cols=2)
    title(xa+4,59,'4','TALANG LUAR','1 : 10',(100,.2,.1) if 0 else None,note='mm')
def det_talang_fw(xa,xb):
    m=(xa+xb)/2; Yb=lambda e:e if e<8.3 else e-.50; v0=None; f=lambda x:E_EAVE+SLOPE*abs(x); rt=lambda x:f(x)+DR/2+E_GT
    class VV(V):
        def y(s,e): return s.oy+Yb(e)*s.sc
    v=VV(m,95-7.07*100,100.0)
    with D.inset(xa+.3,92.5,xb-.3,233.7):
        with CADL.layer('S-KOLOM'):
            rc(v,-.125,.125,6.8,f(0)+DR/2-.02,fc=C_ST,ec=C_STL,lw=MD,z=5); [ln([v.p(x,6.8),v.p(x,f(0)+DR/2-.02)],c=C_STL,lw=FF,z=5.1) for x in (-.116,.116)]
        for s in (-1,1):
            g=lambda x,s=s:f(x); X=lambda x,s=s:s*x
            with CADL.layer('S-KUDA'):
                pol(v.pts([(X(.137),f(.137)-DR/2),(X(.68),f(.68)-DR/2),(X(.68),f(.68)-DR/2-.12),(X(.137),f(.137)-DR/2-.21)]),fc=C_ST,ec=C_STL,lw=SS,z=5.2)
                pol(v.pts([(X(.137),f(.137)+DR/2),(X(.68),f(.68)+DR/2),(X(.68),f(.68)-DR/2),(X(.137),f(.137)-DR/2)]),fc=C_ST,ec=C_STL,lw=MD,z=5.3); [ln([v.p(X(.137),f(.137)+o),v.p(X(.68),f(.68)+o)],c=C_STL,lw=FF,z=5.35) for o in (DR/2-.009,-DR/2+.009)]
            rc(v,min(X(.125),X(.137)),max(X(.125),X(.137)),7.10,f(.137)+DR/2+.01,fc=C_STL,ec=C_STL,lw=HH,z=5.4); [baut(v,X(.131),e) for e in (7.2,7.32,7.44,7.56)]
            cnp(v,X(.44),f(.44)+DR/2+.003,rot=s*ANG,m=s,z=7.5,lw=SS,fc='#eef0f2'); P=[]; x=.27
            while x<.68: P+=[(X(x),rt(x)+.004),(X(x+.042),rt(x)+.004),(X(x+.06),rt(x)+.02),(X(x+.10),rt(x)+.02)]; x+=.12
            ln([v.p(X(.26),rt(.26)+.006),v.p(X(.70),rt(.70)+.006)],lw=XX,z=8,layer='A-ATAP'); ln([v.p(X(.26),rt(.26)+.032),v.p(X(.70),rt(.70)+.032)],lw=FF,z=8,layer='A-ATAP')
            e=rt(.30)
            with CADL.layer('A-TALANG'):
                pol(v.pts([(X(.08),e+.12),(X(.08),e-.15),(X(.30),e-.15),(X(.30),e-.03)]),fc='white',ec='none',z=7.0); water(v.pts([(X(.08),e-.15),(X(.30),e-.15),(X(.30),e-.08),(X(.08),e-.08)]) if s>0 else v.pts([(-.30,e-.15),(-.08,e-.15),(-.08,e-.08),(-.30,e-.08)]),z=7.1); ln(v.pts([(X(.08),e+.16),(X(.08),e-.15),(X(.30),e-.15),(X(.30),e-.02),(X(.34),e-.01)]),lw=BB,z=8.1)
                ln(v.pts([(X(.075),e+.19),(X(.095),e+.17),(X(.095),e+.05)]),c=INK,lw=MD,z=8.2); pol(v.pts([(X(.135),e-.15),(X(.135),e-.30),(X(.245),e-.30),(X(.245),e-.15)]),fc='white',ec=BLU,lw=SS,z=7.6)
            dim(v.p(-.30 if s<0 else .08,rt(.3)+.24),v.p(-.08 if s<0 else .30,rt(.3)+.24),'220')
        poche(v.pts([(-.075,6.8),(.075,6.8),(.075,8.80),(-.075,8.80)]),z=6.2,lw=XX,sp=1.8); 
        rc(v,-.12,.12,8.20,8.54,fc='white',ec='white',lw=HH,z=8.6) if 0 else None
        rc(v,-.12,.12,8.085,8.61,fc='white',ec='none',z=8.6); brk((v.p(-.075,0)[0],v.y(8.085)),(v.p(.075,0)[0],v.y(8.085)),s=1.4); brk((v.p(-.075,0)[0],v.y(8.61)),(v.p(.075,0)[0],v.y(8.61)),s=1.4); 
        conc(v.pts([(-.13,8.80),(.13,8.80),(.13,8.87),(-.13,8.87)]),sp=1.6,lw=MD,z=8.3); 
        cen([v.p(0,7.09),v.p(0,8.93)],z=9); brk(v.p(-.2,7.10),v.p(.2,7.10)); lev(xa+6,v.y(8.80),'+8,80','r',L=16); lev(xa+6,v.y(7.5),'+7,50','r',L=0.1) if 0 else None
        for n,p,q in ((1,(.02,8.72),(.27,8.78)),(2,(.12,8.84),(.45,8.97)) if 0 else (2,(.11,8.835),(.52,8.86)),(3,(.19,rt(.3)-.10),(.52,7.46)),(4,(.09,rt(.3)+.14),(.40,8.62)),(5,(.55,rt(.55)+.02),(.58,8.16)),(6,(-.5,f(.5)),(-.60,7.30)),(7,(.19,rt(.3)-.26),(.46,7.26)),(8,(-.10,7.18),(-.34,7.14))): key(v.p(*p),n,v.p(*q))
    klist(xa+4,90.5,['firewall bata penuh t 15 (asumsi)','topi beton 26 × 7 (asumsi)','talang BJLS 0,5, 220 × 150, 2 sisi','flashing BJLS 0,4 + sealant','atap galvalume 0,40','kuda-kuda WF 250 + end plate','RD PVC Ø4" AW tiap sisi','kolom tengah WF 250 (di belakang)'],xb-xa-6,cols=2)
    title(xa+4,59,'5','TALANG DI FIREWALL','1 : 10',None,note='mm')
def det_dinding(xa,xb):
    class VV(V):
        def y(s,e): return s.oy+(e if e<1.6 else e-1.72)*s.sc
    v=VV(xa+36,119,50.0)
    with D.inset(xa+.3,68,xb-.3,233.7):
        soil(v.pts([(-.62,-.86),(.62,-.86),(.62,-.25),(-.62,-.25)]),z=3.5,depth=14); rc(v,-.62,-.25,-.25,-.02,fc='#e4e2dc',lw=HH,z=4)
        sand(v.pts([(.1,-.25),(.62,-.25),(.62,-.15),(.1,-.15)]),z=4); conc(v.pts([(-.11,-.15),(.62,-.15),(.62,0),(-.11,0)]),sp=1.7,seed=4,lw=BB,z=5); segs([[v.p(-.05,-.05),v.p(.62,-.05)]],C_STL,SS,5.5,'S-TULANGAN')
        with CADL.layer('S-TULANGAN'): [ax().add_patch(D.Circle(v.p(x,-.062),.45,fc=C_STL,ec='none',zorder=5.6)) for x in np.arange(.05,.62,.15)]
        # sloof di bawah as, bata luar as 0,13–0,25 bertumpu tepi sloof
        conc(v.pts([(-.25,-.40),(.10,-.40),(.10,-.15),(-.25,-.15)]) if 0 else v.pts([(-.10,-.40),(.10,-.40),(.10,-.0),(-.10,-.0)]),sp=1.7,seed=6,lw=XX,z=6); conc(v.pts([(-.27,-.18),(-.10,-.18),(-.10,0),(-.27,0)]),sp=1.6,seed=7,lw=BB,z=6)
        with CADL.layer('S-TULANGAN'): [ax().add_patch(D.Circle(v.p(x,y),.5,fc=C_STL,ec='none',zorder=6.6)) for x in (-.065,.065) for y in (-.36,-.045)]; pol(v.pts([(-.075,-.37),(.075,-.37),(.075,-.035),(-.075,-.035)]),ec=C_STL,lw=FF,z=6.5)
        # bata + plester
        for a,b in ((0,1.12),(2.72,3.0)):
            hat(v.pts([(-.24,a),(-.14,a),(-.14,b),(-.24,b)]),45,1.5,'#8d7a52',TT,layer='HATCH-DINDING',fc=C_BRK,z=6); 
            for x0,x1 in ((-.255,-.24),(-.14,-.125)): rc(v,x0,x1,a,b,fc='#cfcdc6',lw=HH,z=6.1)
            ln([v.p(-.255,a),v.p(-.255,b)],lw=BB,z=6.3); ln([v.p(-.125,a),v.p(-.125,b)],lw=BB,z=6.3)
            segs([[v.p(-.24,y),v.p(-.14,y)] for y in np.arange(.2,3.0,.2) if a<=y<=b],'#8d7a52',FF,6.2)
        ln([v.p(-.255,3.0),v.p(-.125,3.0)],lw=BB,z=6.3)
        # kolom & pedestal (di belakang)
        conc(v.pts([(-.12,0),(.30,0),(.30,1.12),(-.12,1.12)]),sp=2.4,seed=8,lw=FF,z=4.5,fc='#efefed',c='#aaa'); rc(v,-.12,.125,2.72,3.96,fc='#f2d5d0',ec=C_STL,lw=FF,z=4.5,layer='S-KOLOM'); segs([[v.p(x,2.72),v.p(x,3.96)] for x in (-.116,.116)],C_STL,HH,4.6)
        cnp(v,-.255,3.0,h=.05,b=.125,t=.004,z=7,lw=SS,fc='#eef0f2',layer='S-LEGER') ; cnp(v,-.25,3.52,h=.05,b=.125,t=.004,z=7,lw=SS,fc='#eef0f2',layer='S-LEGER') if 0 else None
        P=[]; y=2.95
        ln([v.p(-.268,2.93),v.p(-.268,3.96)],lw=BB,z=7.2,layer='A-DINDING'); ln(v.pts([(-.262,3.10),(-.262,2.99),(-.30,2.93),(-.30,2.89)]),c=BLU,lw=MD,z=7.3)
        for a,b in ((-.34,.40),): brk(v.p(a,1.12),v.p(b,1.12)); brk(v.p(a,2.72),v.p(b,2.72))
        brk(v.p(-.34,3.96),v.p(.2,3.96)); brk(v.p(.62,-.8),v.p(.62,.03),s=1.2)
        for e,t in ((0,'±0,00'),(3.0,'+3,00')): lev(xa+5,v.y(e) if e else v.y(e),t,'r',L=14)
        dim(v.p(-.255,.62),v.p(-.125,.62),'130',shift=9)
        leads([(v.p(-.268,3.45),'seng 0,35, sekrup @300'),(v.p(-.20,3.03),'leger CNP 125 + isian Ø10'),(v.p(-.30,2.91),'flashing BJLS 0,4, tekuk 30 mm'),(v.p(-.19,2.85),'bata ringan t 10 + plester, aci'),(v.p(.06,2.76),'kolom WF 250 (di belakang)'),(v.p(.2,.85),'pedestal 40×60 (di belakang)'),(v.p(.45,-.07),'lantai K-300 t 15 + wiremesh M8-150'),(v.p(.5,-.21),'urug pasir t 10'),(v.p(.03,-.3),'sloof 20×40, 4D13 / Ø8-150'),(v.p(-.19,-.13),'kaki sloof penumpu bata (asumsi)')],xa+72,230,80,w=60)
    title(xa+4,59,'6','DINDING LUAR','1 : 20',None,note='mm')
# ============================== DETAIL ==============================
def hollow(v,x0,y0,w,h,t=.0023,fc='#eef0f2',z=7,lw=SS,layer='A-PINTU'):
    """profil hollow terpotong, dinding hitam."""
    with CADL.layer(layer): rc(v,x0,x0+w,y0,y0+h,fc=INK if v.sc<60 else '#5d6670',lw=lw,z=z); rc(v,x0+max(t,.35/v.sc),x0+w-max(t,.35/v.sc),y0+max(t,.35/v.sc),y0+h-max(t,.35/v.sc),fc=fc,lw=TT,z=z+.05)
def sekrup(v,x,y,rot=0,L=.045,z=9):
    c,n=math.cos(rot),math.sin(rot); q=lambda a,b:v.p(x+a*c-b*n,y+a*n+b*c)
    with CADL.layer('S-BAUT'): pol([q(-.009,.0),q(.009,.0),q(.006,.007),q(-.006,.007)],fc='#444',lw=HH,z=z); pol([q(-.004,.007),q(.004,.007),q(.004,.013),q(-.004,.013)],fc='#444',lw=HH,z=z); ln([q(0,0),q(0,-L)],lw=MD,z=z-.1)
def det_P1():
    xa,xb=20,352; v=V(140,420,20.0); xm=0
    with D.inset(28,416,252,583.5):
        muka_unit(v,-11.5,'A1','depan',.25,0,1,2,tanda=False); tanah_garis(v,-5.6,5.6,3.2)
        with CADL.layer('A-PINTU'):
            for sg in (-1,1): pol(v.pts([(sg*2.5,.03),(sg*5.10,.03),(sg*5.10,6.05),(sg*2.5,6.05)]),ec=INK,lw=HH,ls=HID,z=5.9); a,b=v.p(sg*2.9,3.55),v.p(sg*4.7,3.55); ln([a,b],lw=SS,z=6); pol([(b[0]+sg*3,b[1]),(b[0],b[1]+1.1),(b[0],b[1]-1.1)],fc=INK,ec='none',z=6)
            for x in np.arange(-5.0,5.1,1.25): rc(v,x-.04,x+.04,6.03,6.24,fc='#5d6670',lw=TT,z=5.9)
            ln([v.p(-5.2,.03),v.p(5.2,.03)],c='#444',lw=BB,z=6)
        put(v,orang('jalan'),-3.9,0,z=8.5,layer='A-ORANG'); put(v,orang('bicara'),3.6,0,z=8.5,mx=-1,layer='A-ORANG')
        brk(v.p(-5.35,-.1),v.p(-5.35,7.95)); brk(v.p(5.35,-.1),v.p(5.35,7.95))
        dim(v.p(-4,7.45),v.p(4,7.45),'8,00 kanopi')
        for n,p,q in ((1,(-1.2,4.6),(-1.2,4.6)),(2,(3.3,6.12),(4.6,5.35)),(3,(-3.2,6.45),(-4.6,5.35)),(4,(-4.4,2.5),(-4.4,2.5)),(5,(-4.5,4.3),(-4.5,4.3)),(6,(.27,1.18),(1.1,1.75))): key(v.p(*p),n,v.p(*q),r=2.4)
    dims(v,[-5.2,-2.5,0,2.5,5.2],-.36)
    # potongan melalui pintu
    u=V(282,420,20.0)
    with D.inset(256,404,351.5,583.5):
        soil(u.pts([(-1.05,-.72),(2.1,-.72),(2.1,-.15),(-1.05,-.15)]),z=3,depth=6); conc(u.pts([(-1.05,-.15),(.22,-.15),(.22,-.45),(.42,-.45),(.42,0),(-1.05,0)]),sp=1.4,lw=BB,z=5,seed=5)
        conc(u.pts([(.42,-.62),(1.22,-.62),(1.22,0),(1.14,0),(1.14,-.54),(.50,-.54),(.50,0),(.42,0)]),sp=1.2,lw=SS,z=5,seed=6); rc(u,.50,1.14,-.54,0,fc='white',ec='none',z=4.95); water(u.pts([(.50,-.54),(1.14,-.54),(1.14,-.36),(.50,-.36)])); rc(u,.46,1.18,-.05,0,fc='#777',lw=HH,z=5.6)
        rc(u,1.22,2.1,-.10,0,fc='#d4d2cb',lw=SS,z=5); ln([u.p(1.22,0),u.p(2.1,0)],lw=BB,z=6)
        # atas pintu: leger, seng, rel, daun
        ln([u.p(.262,6.0),u.p(.262,7.95)],lw=BB,z=7,layer='A-DINDING'); [rc(u,.125,.25,e-.03,e+.03,fc='white',lw=HH,z=7,layer='S-LEGER') for e in (6.08,7.5)]; rc(u,-.02,.13,6.0,6.16,fc=C_ST,ec=C_STL,lw=SS,z=6.5,layer='S-KOLOM')
        hollow(u,.31,6.06,.05,.10); rc(u,.32,.36,.05,6.03,fc=C_DR,lw=SS,z=7,layer='A-PINTU'); [ln([u.p(.32,e),u.p(.36,e)],lw=HH,z=7.1) for e in (1,2,3,4,5)]
        with CADL.layer('A-KANOPI'): pol(u.pts([(.27,6.60),(1.45,6.38),(1.45,6.30),(.27,6.52)]),fc='#aeb6be',lw=SS,z=7.3); ln([u.p(.27,7.35),u.p(1.38,6.40)],lw=SS,z=7.2)
        for e in (1.0,2.2): rc(u,-.35 if 0 else .10,.13,0,6.0,fc='#dfe3e7',ec='#9aa2a9',lw=TT,z=3) if e==1 else None
        put(u,orang('jalan'),-.55,0,mx=1,z=8,layer='A-ORANG')
        brk(u.p(-.1,7.95),u.p(.5,7.95)); brk(u.p(-1.05,-.6),u.p(-1.05,.12),s=1.2)
        cen([u.p(0,-.75),u.p(0,7.7)],z=8)
        for e,t in ((7.5,'+7,50'),(6.30,'+6,30'),(E_BATA,'+3,00'),(0,'±0,00')): lev(u.p(1.95,0)[0],u.y(e),t,'r',L=14)
        dim(u.p(.72,0.03),u.p(.72,6.0),'6,00',up=.9); dim(u.p(.25,7.62),u.p(1.45,7.62),'1,20',up=.8)
    # denah segaris
    p=V(140,378,20.0)
    with D.inset(28,364,252,404.5):
        rc(p,-5.3,5.3,-.55,.13,fc='#fafaf8',ec='none',z=1); rc(p,-5.3,5.3,.25,1.3,fc='#f3f3f1',ec='none',z=1); rc(p,-5.3,5.3,.50,1.14,fc='#e8eef3',lw=HH,z=1.2); segs([[p.p(x,.5),p.p(x,1.14)] for x in np.arange(-5.3,5.3,.15)],'#9fb0be',TT,1.3)
        for sg in (-1,1): P=p.pts([(sg*2.5,.13),(sg*5.3,.13),(sg*5.3,.25),(sg*2.5,.25)]); hat(P,45,1.2,'#8d7a52',TT,layer='HATCH-DINDING',fc=C_BRK,z=6); pol(P,lw=BB,z=6.3); rc(p,sg*2.5-.06,sg*2.5+.06,-.02,.13,fc=C_ST,ec=C_STL,lw=SS,z=6.4,layer='S-KOLOM')
        with CADL.layer('A-PINTU'):
            for sg in (-1,1): rc(p,min(0,sg*2.6),max(0,sg*2.6),.31,.37,fc=C_DR,lw=SS,z=8); pol(p.pts([(sg*2.55,.31),(sg*5.15,.31),(sg*5.15,.37),(sg*2.55,.37)]),lw=HH,ls=HID,z=8); a,b=p.p(sg*3.0,.72),p.p(sg*4.6,.72); ln([a,b],lw=SS,z=8); pol([(b[0]+sg*2.6,b[1]),(b[0],b[1]+.9),(b[0],b[1]-.9)],fc=INK,ec='none',z=8)
            rc(p,-2.44,2.44,-.10,.28,fc='#e6e6e2',lw=HH,z=4)
        pol(p.pts([(-4,.25),(4,.25),(4,1.45),(-4,1.45)]),ec='#555',lw=HH,ls=HID,z=7,layer='A-KANOPI'); cen([p.p(0,-.6),p.p(0,1.3)],z=9)
        T(p.p(-3.9,0)[0],p.p(0,-.32)[1],'dalam',h=2.5,ha='center'); T(p.p(0,0)[0],p.p(0,.80)[1],'jalan akses, U-ditch',h=2.5,ha='center',bg='#e8eef3')
    y=578; 
    for t in (): pass
    title(26,357.5,'1','PINTU GESER P1','1 : 50',(20,2,1),note='tampak luar, potongan, denah')
def det_rel_atas():
    xa,xb=352,512; v=V(xa+62,455,200.0)  # titik nol = as rel, muka bawah rel
    with D.inset(xa+.3,398,xb-.3,583.7):
        # ambang + leger + seng di kiri (dalam), luar di kanan
        cnp(v,-.245,.02,h=.125,b=.05,t=.0035,z=6,lw=SS,fc=C_ST,layer='S-LEGER'); cnp(v,-.145,.02,h=.125,b=.05,t=.0035,m=-1,z=6,lw=SS,fc=C_ST,layer='S-LEGER')
        ln([v.p(-.137,-.04),v.p(-.137,.63)],lw=BB,z=7,layer='A-DINDING'); ln([v.p(-.131,-.04),v.p(-.131,.63)],lw=FF,z=7,layer='A-DINDING'); ln(v.pts([(-.145,-.045),(-.125,-.045),(-.125,.0)]),c=BLU,lw=MD,z=7.2)
        # bracket siku + baut; rel C 100×50 (bukaan ke bawah)
        with CADL.layer('A-PINTU'): pol(v.pts([(-.126,.015),(-.126,.165),(-.118,.165),(-.118,.061),(.055,.061),(.055,.053),(-.118,.053),(-.118,.015)]),fc='#8a939c',lw=SS,z=7.5); pol(v.pts([(-.118,.061),(-.118,.145),(-.062,.061)]),fc='#c5ccd3',lw=HH,z=7.4)
        for y in (.035,.130): ln([v.p(-.205,y),v.p(-.095,y)],lw=BB,z=8,layer='S-BAUT'); rc(v,-.112,-.098,y-.011,y+.011,fc='#444',lw=HH,z=8.1,layer='S-BAUT'); rc(v,-.205,-.192,y-.011,y+.011,fc='#444',lw=HH,z=8.1,layer='S-BAUT')
        rc(v,-.008,.008,.044,.080,fc='#444',lw=HH,z=8,layer='S-BAUT'); rc(v,-.016,.016,.061,.073,fc='#444',lw=HH,z=8.1,layer='S-BAUT')
        t=.0035
        with CADL.layer('A-PINTU'): pol(v.pts([(-.05,0),(-.05,.053),(.05,.053),(.05,0),(.014,0),(.014,t),(.05-t,t),(.05-t,.053-t),(-.05+t,.053-t),(-.05+t,t),(-.014,t),(-.014,0)]),fc='#5d6670',lw=SS,z=7.6)
        for s in (-1,1):
            c=v.p(s*.028,.0225)
            with CADL.layer('A-PINTU'): ax().add_patch(D.Circle(c,.018*200,fc='#d9dde1',ec=INK,lw=pw(SS),zorder=7.8)); ax().add_patch(D.Circle(c,.007*200,fc='white',ec=INK,lw=pw(HH),zorder=7.9)); rc(v,min(s*.004,s*.028),max(s*.004,s*.028),.0195,.0255,fc='#777',lw=HH,z=7.95)
        rc(v,-.005,.005,-.075,.034,fc='#444',lw=HH,z=8); rc(v,-.013,.013,-.050,-.040,fc='#666',lw=HH,z=8.1); rc(v,-.013,.013,-.034,-.024,fc='#666',lw=HH,z=8.1)
        # daun
        hollow(v,-.025,-.150,.05,.10,z=7.5,lw=MD); rc(v,.025,.031,-.28,-.050,fc='#4d5663',lw=HH,z=7.6,layer='A-PINTU'); rc(v,-.025,.025,-.28,-.150,fc='#f3f4f5',ec='#9aa2a9',lw=HH,z=7)
        rc(v,-.013,.013,-.062,-.050,fc='#666',lw=HH,z=8.1); brk(v.p(-.05,-.275),v.p(.055,-.275))
        # tutup hujan
        ln(v.pts([(-.125,.215),(-.05,.212),(.085,.175),(.085,-.02)]),c=BLU,lw=BB,z=8.3); sekrup(v,-.131,.235,-math.pi/2,L=.02)
        cen([v.p(0,-.285),v.p(0,.62)],z=9); brk(v.p(-.17,.625),v.p(-.10,.625)); ln([v.p(-.29,-.045),v.p(-.145,-.045)],lw=SS,z=6)
        dim(v.p(-.05,.095),v.p(.05,.095),'100',up=.8); dim(v.p(.115,0),v.p(.115,.053),'50',side=-1); lev(xa+7,v.y(-.045),'+6,00','r',L=16); T(xa+20,v.y(.45),'dalam',h=2.5,ha='center',c='#555'); T(v.p(.09,0)[0],v.y(.45),'luar',h=2.5,ha='center',c='#555')
        leads([(v.p(-.134,.36),'seng 0,35 pada leger CNP 125'),(v.p(.03,.190),'tutup hujan BJLS 0,4 (asumsi)'),(v.p(-.08,.075),'bracket siku + baut M12 (asumsi)'),(v.p(.048,.035),'rel C 100×50 galvanis'),(v.p(.034,.018),'roller 4 roda, kapasitas 500 kg'),(v.p(.012,-.045),'baut gantung, dapat disetel'),(v.p(.02,-.11),'rangka hollow 50×100'),(v.p(.028,-.21),'plat baja 2 mm')],xa+107,574,407,w=50)
    title(xa+4,357.5,'2','REL ATAS P1','1 : 5',note='mm')
    klist(xa+4,392,['ambang: 2 CNP 125 di antara kolom pintu','rel menerus 10,40 m, stopper di kedua ujung'],xb-xa-8,start=7) if 0 else notes(xa+4,393,None,['Rel menerus 10,40 m, stopper di kedua ujung.','Ambang 2 CNP 125 di antara kolom pintu (asumsi).','Bracket @1,25 m (asumsi).'],xb-xa-8,num=False)
def det_rel_bawah():
    xa,xb=512,672; v=V(xa+68,468,200.0)
    with D.inset(xa+.3,398,xb-.3,583.7):
        g=[(-.34,-.15),(-.10,-.15),(-.10,-.30),(.10,-.30),(.10,-.012),(.022,-.004),(.022,-.03),(-.022,-.03),(-.022,0),(-.34,0)]
        soil(v.pts([(-.34,-.35),(.205,-.35),(.205,-.10),(-.34,-.10)]),z=3,depth=30); sand(v.pts([(-.34,-.20),(-.10,-.20),(-.10,-.15),(-.34,-.15)]),z=4); conc(v.pts(g),sp=2.6,lw=XX,z=5,seed=12)
        conc(v.pts([(.115,-.34),(.195,-.34),(.195,0),(.115,0)]),sp=2.4,lw=SS,z=5,seed=14); rc(v,.10,.115,-.30,-.012,fc='#555',lw=HH,z=5.2); 
        rc(v,.16,.212,-.008,0,fc='#999',lw=HH,z=5.6); rc(v,.204,.210,-.045,0,fc='#777',lw=HH,z=5.5); pol(v.pts([(.150,-.05),(.200,-.05),(.200,-.043),(.157,-.043),(.157,0),(.150,0)]),fc='#777',lw=HH,z=5.6)
        with CADL.layer('S-TULANGAN'):
            for x,y in ((-.075,-.275),(.075,-.275),(-.075,-.05),(.075,-.05)): ax().add_patch(D.Circle(v.p(x,y),.005*200,fc=C_STL,ec='none',zorder=6))
            pol(v.pts([(-.083,-.283),(.083,-.283),(.083,-.042),(-.083,-.042)]),ec=C_STL,lw=SS,z=5.9); segs([[v.p(-.34,-.05),v.p(-.09,-.05)]],C_STL,SS,5.9); [ax().add_patch(D.Circle(v.p(x,-.061),.8,fc=C_STL,ec='none',zorder=6)) for x in (-.30,-.15)]
        with CADL.layer('A-PINTU'):
            pol(v.pts([(-.020,-.03),(.020,-.03),(.020,-.024),(-.020,-.024)]),fc='#5d6670',lw=HH,z=6); c=v.p(0,-.0105); ax().add_patch(D.Circle(c,.0135*200,fc='#5d6670',ec=INK,lw=pw(SS),zorder=6.1)); ax().add_patch(D.Circle(c,.0095*200,fc='white',ec=INK,lw=pw(TT),zorder=6.2)); [ln([v.p(s*.015,-.028),v.p(s*.045,-.11)],c=C_STL,lw=MD,z=5.95) for s in (-1,1)]
            # roda V-groove
            pol(v.pts([(-.022,.0),(-.007,.0),(0,.008),(.007,.0),(.022,.0),(.022,.072),(-.022,.072)]),fc='#d9dde1',lw=MD,z=6.5); rc(v,-.04,.04,.033,.041,fc='#777',lw=HH,z=6.6); [rc(v,min(s*.028,s*.034),max(s*.028,s*.034),.012,.095,fc='#5d6670',lw=HH,z=6.7) for s in (-1,1)]
            hollow(v,-.025,.095 if 0 else .085,.05,.10,z=6.4,lw=MD) ; rc(v,.031 if 0 else .036,.042,.012,.37,fc='#4d5663',lw=HH,z=7); rc(v,-.025,.036,.185,.37,fc='#f3f4f5',ec='#9aa2a9',lw=HH,z=6); rc(v,.034,.044,.003,.03,fc='#333',lw=HH,z=7.1)
        brk(v.p(-.05,.365),v.p(.065,.365)); cen([v.p(0,-.34),v.p(0,.40)],z=9); brk(v.p(-.325,-.28),v.p(-.325,.03)); lev(xa+7,v.y(0),'±0,00','r',L=16); T(xa+20,v.y(.20),'dalam',h=2.5,ha='center',c='#555'); T(v.p(.13,0)[0],v.y(.20),'luar',h=2.5,ha='center',c='#555')
        dim(v.p(-.10,-.325),v.p(.10,-.325),'200',up=.8) if 0 else None
        leads([(v.p(.039,.30),'plat baja 2 mm + rangka hollow 50×100'),(v.p(.01,.05),'roda pemandu V-groove'),(v.p(.039,.015),'karet penutup (asumsi)'),(v.p(.006,-.004),'rel bawah pipa Ø25 tanam + angkur'),(v.p(.107,-.10),'dilatasi + sealant'),(v.p(.17,-.20),'U-ditch jalan akses + grating'),(v.p(.07,-.24),'balok rel beton K-300, 20×30 (asumsi)')],xa+115,574,402,w=43)
        lead(v.p(.30,-.004),(xa+112,416),'grating U-ditch',w=46) if 0 else None
    notes(xa+4,393,None,['Bukaan rel dibersihkan berkala; muka luar miring 1 % ke U-ditch.','Lantai gudang K-300 t 15 + wiremesh M8-150.'],xb-xa-8,num=False)
    title(xa+4,357.5,'3','REL BAWAH P1','1 : 5',note='mm')
def det_kanopi():
    xa,xb=672,831; v=V(xa+2,410-6.02*100,100.0); ys=lambda x:6.60-(x-.27)*(.22/1.18)
    with D.inset(xa+.3,398,xb-.3,583.7):
        ln([v.p(.262,6.10),v.p(.262,7.62)],lw=BB,z=7,layer='A-DINDING'); [cnp(v,.125,e-.025,h=.05,b=.125,t=.0035,z=6.5,lw=SS,fc='#eef0f2',layer='S-LEGER') for e in (6.12,6.56,7.36)]; rc(v,.045,.125,5.98,7.62,fc='#f2d5d0',ec=C_STL,lw=SS,z=5,layer='S-KOLOM'); ln([v.p(.116,5.98),v.p(.116,7.62)],c=C_STL,lw=FF,z=5.1)
        with CADL.layer('A-KANOPI'):
            pol(v.pts([(.27,ys(.27)-.055),(1.45,ys(1.45)-.055),(1.45,ys(1.45)-.015),(.27,ys(.27)-.015)]),fc='#eef0f2',lw=MD,z=7)
            for x in (.29,.66,1.03,1.40): hollow(v,x,ys(x)-.055,.04,.04,z=7.2,layer='A-KANOPI')
            ln([v.p(.265,ys(.265)-.008),v.p(1.50,ys(1.50)-.008)],lw=XX,z=7.5); ln([v.p(.265,ys(.265)+.018),v.p(1.50,ys(1.50)+.018)],lw=FF,z=7.5); ln(v.pts([(.262,6.80),(.268,6.80),(.268,ys(.27)+.05),(.42,ys(.42)+.028)]),c=BLU,lw=MD,z=7.7)
            pol(v.pts([(1.45,ys(1.45)-.0),(1.462,ys(1.45)-.0),(1.462,6.30),(1.45,6.30)]),fc='#777',lw=HH,z=7.6)
            pol(v.pts([(.29,7.375),(.29,7.340),(1.395,6.415),(1.420,6.440)]),fc='#c5ccd3',lw=SS,z=7.1); rc(v,.262,.272,7.27,7.45,fc='#5d6670',lw=HH,z=7.6); baut(v,.30,7.35,.009); baut(v,1.39,6.44,.009); rc(v,.262,.272,ys(.27)-.12,ys(.27)+.03,fc='#5d6670',lw=HH,z=7.6)
        for x in (.45,.85,1.25): sekrup(v,x,ys(x)+.018,-math.atan(.22/1.18),L=.05)
        dim(v.p(.262,6.13),v.p(1.462,6.13),'1.200',up=.9); lev(v.p(1.10,0)[0],v.y(6.30)-14,'+6,30','r',L=14) if 0 else lev(v.p(.62,0)[0],v.y(6.30),'+6,30','r',L=15)
        brk(v.p(.05,6.0),v.p(.27,6.0)); brk(v.p(.05,7.60),v.p(.29,7.60))
        for n,p,q in ((1,(1.12,ys(1.12)+.01),(1.30,6.85)),(2,(.80,ys(.80)-.035),(.92,6.22)),(3,(.75,6.97),(.95,7.25)),(4,(.267,7.32),(.45,7.56)),(5,(.35,ys(.35)+.045),(.62,6.80)),(6,(1.456,6.36),(1.30,6.22)),(7,(.09,6.98),(.42,7.06))): key(v.p(*p),n,v.p(*q))
        cen([v.p(0,6.0),v.p(0,7.62)],z=9) if 0 else None
    klist(xa+4,395.5,['galvalume 0,40, miring ±10°','rangka hollow 40×40','penggantung pipa Ø1"','plat + baut ke kolom/leger','flashing BJLS 0,4','lisplang plat tekuk','kolom WF 250'],xb-xa-6,cols=2)
    title(xa+4,357.5,'4','KANOPI','1 : 10',note='mm')
def det_bata_seng():
    xa,xb=20,222; v=V(xa+62,268-3.0*200,200.0)
    with D.inset(xa+.3,216,xb-.3,347.7):
        # as kolom di kanan; luar di kiri. x=0 muka luar plester
        hat(v.pts([(.015,2.72),(.115,2.72),(.115,2.985),(.015,2.985)]),45,2.4,'#8d7a52',TT,layer='HATCH-DINDING',fc=C_BRK,z=6)
        for a,b in ((0,.015),(.115,.130)): sand(v.pts([(a,2.72),(b,2.72),(b,2.985),(a,2.985)]),z=6.1,fc='#dcdad3',sp=.8); pol(v.pts([(a,2.72),(b,2.72),(b,2.985),(a,2.985)]),lw=FF,z=6.2)
        ln(v.pts([(0,2.72),(0,2.985)]),lw=XX,z=6.4); ln(v.pts([(.13,2.72),(.13,2.985)]),lw=XX,z=6.4); rc(v,0,.13,2.985,3.0,fc='#bdbcb6',lw=MD,z=6.4); ln([v.p(.015,2.80),v.p(.115,2.80)],lw=SS,z=6.3)
        # leger CNP + isian Ø10 + dynabolt
        cnp(v,.0025,3.0,h=.05,b=.125,t=.003,lip=.02,z=7,lw=MD,fc='#5d6670',layer='S-LEGER'); 
        with CADL.layer('S-TULANGAN'): ax().add_patch(D.Circle(v.p(.065,3.025),.005*200,fc=C_STL,ec=INK,lw=pw(HH),zorder=7.4))
        rc(v,.080,.088,2.90,3.012,fc='#444',lw=HH,z=7.2,layer='S-BAUT'); rc(v,.073,.095,3.003,3.012,fc='#444',lw=HH,z=7.3,layer='S-BAUT')
        # kolom
        rc(v,.130,.139,2.72,3.33,fc=C_ST,ec=C_STL,lw=MD,z=6.6,layer='S-KOLOM'); rc(v,.139,.30,2.72,3.33,fc='#f6e3e0',ec=C_STL,lw=HH,z=6.5,layer='S-KOLOM'); 
        # seng, sekrup, foam, flashing
        ln([v.p(-.006,2.945),v.p(-.006,3.33)],lw=XX,z=8,layer='A-DINDING'); ln([v.p(-.030,2.945),v.p(-.030,3.33)],lw=FF,z=8,layer='A-DINDING'); ln([v.p(-.006,2.945),v.p(-.030,2.945)],lw=FF,z=8)
        rc(v,-.028,-.008,2.955,2.985,fc='#8b8f95',lw=HH,z=7.9); sekrup(v,-.030,3.025,math.pi/2,L=.05)
        ln(v.pts([(.0,3.055),(-.003,3.0),(-.003,2.985),(-.045,2.925),(-.045,2.895),(-.038,2.888)]),c=BLU,lw=XX,z=8.2)
        brk(v.p(-.045,3.325),v.p(.30,3.325)); brk(v.p(-.02,2.722),v.p(.30,2.722)); lev(xa+6,v.y(3.0),'+3,00','r',L=20); T(xa+18,v.y(3.2),'luar',h=2.5,ha='center',c='#555')
        dim(v.p(0,2.76) ,v.p(.13,2.76),'130',off=0,up=.8) if 0 else None
        leads([(v.p(-.006,3.22),'seng gelombang 0,35 mm'),(v.p(.2,3.16),'kolom WF 250×125×6×9'),(v.p(-.034,3.025),'sekrup roofing + karet, @300'),(v.p(.065,3.025),'leger CNP 125 + isian besi Ø10'),(v.p(-.02,2.97),'closure foam (asumsi)'),(v.p(-.040,2.905),'flashing BJLS 0,4, tetesan 30 mm'),(v.p(.084,2.93),'dynabolt Ø10 @600 (asumsi)'),(v.p(.06,2.76),'bata ringan t 10, plester + aci 2 sisi')],xa+137,342,222,w=62)
    title(xa+6,207.5,'5','SAMBUNGAN BATA–SENG','1 : 5',note='mm')
def det_nok():
    xa,xb=222,424; m=xa+101; v=V(m,318-11.09*200,200.0); f=lambda x:E_RIDGE-SLOPE*abs(x); rt=lambda x:f(x)+DR/2+E_GT
    with D.inset(xa+.3,236,xb-.3,347.7):
        for s in (-1,1):
            X=lambda x,s=s:s*x
            with CADL.layer('S-KUDA'):
                pol(v.pts([(X(.012),f(.012)+DR/2),(X(.50),f(.50)+DR/2),(X(.50),f(.50)-DR/2),(X(.012),f(.012)-DR/2)]),fc=C_ST,ec=C_STL,lw=MD,z=5.3); [ln([v.p(X(.012),f(.012)+o),v.p(X(.50),f(.50)+o)],c=C_STL,lw=FF,z=5.35) for o in (DR/2-.0094,-DR/2+.0094)]
                rc(v,min(X(0),X(.012)),max(X(0),X(.012)),E_RIDGE-DR/2-.06,E_RIDGE+DR/2+.004,fc=C_STL,ec=C_STL,lw=HH,z=5.5)
            cnp(v,X(.10),f(.10)+DR/2+.003,rot=-s*ANG,m=-s if 0 else s,z=7.5,lw=MD,fc='#5d6670',t=.003); 
            ln([v.p(X(.035),rt(.035)+.006),v.p(X(.50),rt(.50)+.006)],lw=XX,z=8,layer='A-ATAP'); ln([v.p(X(.035),rt(.035)+.032),v.p(X(.50),rt(.50)+.032)],lw=FF,z=8,layer='A-ATAP')
            pol(v.pts([(X(.215),rt(.215)+.010),(X(.245),rt(.245)+.010),(X(.245),rt(.245)+.032),(X(.215),rt(.215)+.032)]),fc='#8b8f95',lw=HH,z=8.1)
            ln(v.pts([(0,rt(0)+.055),(X(.29),rt(.29)+.040),(X(.30),rt(.30)+.018)]),lw=XX,z=8.4,layer='A-ATAP'); sekrup(v,X(.13),rt(.13)+.047,-s*ANG,L=.085)
            for e in (-.10,-.03,.04): 
                pass
        for e in (E_RIDGE-.165,E_RIDGE-.075,E_RIDGE+.015,E_RIDGE+.085): 
            with CADL.layer('S-BAUT'): ln([v.p(-.034,e),v.p(.034,e)],lw=BB,z=8); [rc(v,min(s*.012,s*.024),max(s*.012,s*.024),e-.012,e+.012,fc='#444',lw=HH,z=8.1) for s in (-1,1)]
        cen([v.p(0,10.68),v.p(0,11.20)],z=9); [brk(v.p(s*.485,f(.485)-DR/2-.02),v.p(s*.485,rt(.485)+.05)) for s in (-1,1)]
        dim(v.p(-.30,rt(0)+.095),v.p(0,rt(0)+.095),'300'); dim(v.p(0,rt(0)+.095),v.p(.30,rt(0)+.095),'300')
        for n,p,q in ((1,(-.17,rt(.17)+.047),(-.40,rt(0)+.10)),(2,(.40,rt(.40)+.02),(.41,rt(0)+.10)),(3,(-.135,rt(.12)-.055),(-.27,10.76)),(4,(.30,f(.30)),(.30,10.72)),(5,(.018,E_RIDGE-.075),(.13,10.70)),(6,(-.23,rt(.23)+.02),(-.42,10.82))): key(v.p(*p),n,v.p(*q))
        lev(xa+4.5,v.y(10.83) if 0 else v.y(E_RIDGE)-13,'+10,83','r',L=17) if 0 else None
    klist(xa+4,234,['nok galvalume 0,40, lebar 600','atap galvalume 0,40','gording CNP 125×50×20×2,0','kuda-kuda WF 250, 16°','end plate + baut (STR-04)','closure foam (asumsi)'],xb-xa-6,cols=2)
    title(xa+4,207.5,'6','NOK (BUBUNGAN)','1 : 5',note='titik kerja +10,83')
def det_saluran():
    xa,xb=424,627
    class VV(V):
        def y(s,e): return s.oy+(e if e<3 else e-5.86)*s.sc
    v=VV(xa+58,250,50.0)
    with D.inset(xa+.3,216,xb-.3,347.7):
        soil(v.pts([(-1.10,-.68),(1.25,-.68),(1.25,-.15),(-1.10,-.15)]),z=3,depth=22); conc(v.pts([(.40 if 0 else .32,-.15),(1.25,-.15),(1.25,0),(.32,0)]),sp=1.8,lw=BB,z=5,seed=21)
        conc(v.pts([(-.30,-.60),(.30,-.60),(.30,-.05),(.20,-.05),(.20,-.50),(-.20,-.50),(-.20,-.05),(-.30,-.05)]),sp=1.6,lw=BB,z=5,seed=22); rc(v,-.20,.20,-.50,-.05,fc='white',ec='none',z=5.05); water(v.pts([(-.20,-.50),(.20,-.50),(.20,-.32),(-.20,-.32)]),z=5.1); sand(v.pts([(-1.10,-.15),(-.30,-.15),(-.30,-.10),(-1.10,-.10)]),z=4)
        rc(v,-.27,.27,-.05,0,fc='#cfd4d9',lw=SS,z=6); segs([[v.p(x,-.05),v.p(x,0)] for x in np.arange(-.24,.27,.04)],INK,HH,6.1); rc(v,-1.10,-.30,-.10,0 if 0 else -.02,fc='#dedcd6',lw=SS,z=5); ln([v.p(-1.1,-.02),v.p(-.30,-.02)],lw=BB,z=6)
        # dinding
        P=[(.45,0),(.57,0),(.57,.95),(.45,.95)]; hat(v.pts(P),45,1.5,'#8d7a52',TT,layer='HATCH-DINDING',fc=C_BRK,z=6); pol(v.pts(P),lw=BB,z=6.2); rc(v,.57,.95,0,.95,fc='#efefed',ec='#aaa',lw=FF,z=4)
        ln([v.p(.44,6.95),v.p(.44,7.62)],lw=BB,z=7); rc(v,.57,.82,6.95,7.62+.02,fc='#f2d5d0',ec=C_STL,lw=FF,z=5,layer='S-KOLOM')
        # RD
        with CADL.layer('A-DRAINASE'):
            rc(v,.10-.055+.0,.10+.055,-.30,.95,fc='white',ec=BLU,lw=MD,z=7) if 0 else None
            pol(v.pts([(.29,.95),(.40,.95),(.40,.22),(.155,.02),(.155,-.22),(.045,-.22),(.045,.08),(.29,.28)]),fc='#f7fafc',ec=BLU,lw=MD,z=7); pol(v.pts([(.29,6.95),(.40,6.95),(.40,7.12),(-.055+.02,7.40) if 0 else (-.02,7.36),(-.02,7.46),(-.13,7.46),(-.13,7.28),(.29,7.03)]),fc='#f7fafc',ec=BLU,lw=MD,z=7)
            for e in (.55,): rc(v,.27,.45,e,e+.03,fc='#777',lw=HH,z=7.2)
            for e in (.30,): rc(v,.28,.41,e,e+.05,fc='#e3edf5',ec=BLU,lw=HH,z=7.1)
        with CADL.layer('A-TALANG'): ln(v.pts([(.03,7.63),(.03,7.46),(-.19,7.46),(-.21,7.65)]),lw=BB,z=8); water(v.pts([(-.19,7.46),(.03,7.46),(.03,7.53),(-.195,7.53)]),z=7.5)
        q=lambda x:7.60+SLOPE*(x-.03); ln([v.p(-.03,q(-.03)+.06),v.p(.72,q(.72)+.06)],lw=XX,z=8,layer='A-ATAP')
        for x0,x1 in ((.20,.95),): brk(v.p(x0,.95),v.p(x1,.95)); brk(v.p(x0,6.95),v.p(x1,6.95))
        brk(v.p(1.25,-.6),v.p(1.25,.08),s=1.2); lev(v.p(.98,0)[0]+3,v.y(0),'±0,00','r',L=14) if 0 else None
        dim(v.p(-.20,-.66),v.p(.20,-.66),'400',up=-5.0) if 0 else dim(v.p(-.20,.17),v.p(.20,.17),'400',off=0) if 0 else None
        dim(v.p(-.45,-.50),v.p(-.45,-.05),'450'); dim(v.p(-.20,-.62) if 0 else (v.p(-.20,0)[0],221.5),(v.p(.20,0)[0],221.5),'400',up=.7)
        leads([(v.p(-.16,7.58),'talang BJLS 0,5 + saringan daun (asumsi)'),(v.p(.34,7.0),'RD PVC Ø4" AW + klem @1,50'),(v.p(.52,.70),'dinding bata ringan t 10'),(v.p(.36,.32),'sambungan elbow 45°'),(v.p(.20,-.02),'grating baja 30×5 / tutup beton'),(v.p(.9,-.08),'lantai gudang ±0,00'),(v.p(.25,-.40),'saluran beton K-225 40×45, miring 0,5 %')],xa+136,342,222,w=62)
    title(xa+4,207.5,'7','TALANG–RD–SALURAN','1 : 20',note='mm')
def det_P2():
    xa,xb=627,831; v=V(xa+12,226,40.0)
    with D.inset(xa+.3,216,xb-.3,347.7):
        w0,w1=0,1.8; rc(v,w0,w1,0,2.75,fc=C_PL,ec='none',z=3); 
        with CADL.layer('A-PINTU'):
            rc(v,.34,1.46,0,2.26,fc='#8f979f',lw=MD,z=5); rc(v,.40,1.40,.01,2.20,fc=C_DR,lw=SS,z=5.2); rc(v,.55,1.25,1.45,1.95,fc='#dcebf3',lw=SS,z=5.3) if 0 else None
            segs([[v.p(1.40,.01),v.p(.40,1.10)],[v.p(.40,1.10),v.p(1.40,2.20)]],INK,HH,5.5,ls=HID); rc(v,.47,1.33,1.0,1.06,fc='#444',lw=HH,z=5.6); rc(v,.45,.53,.96,1.10,fc='#666',lw=HH,z=5.7); rc(v,1.27,1.35,.96,1.10,fc='#666',lw=HH,z=5.7); rc(v,.95,1.35,2.10,2.17,fc='#666',lw=HH,z=5.6); rc(v,.40,1.40,.01,.25,fc='#98a2ae',lw=HH,z=5.3)
            [rc(v,1.385,1.415,e,e+.12,fc='#555',lw=TT,z=5.8) for e in (.25,1.05,1.85)]
        rc(v,.30,1.50,2.36,2.42,fc='#8f979f',lw=SS,z=5); rc(v,.55,1.25,2.48,2.68,fc='#cfe3d2',ec='#4d7a55',lw=SS,z=5); T(*v.p(.90,2.58),'KELUAR',h=2.5,ha='center',va='center_baseline',b=1,c='#2f5e38')
        ln([v.p(w0,0),v.p(w1,0)],lw=XX,z=8); brk(v.p(0,-.02),v.p(0,2.75)); brk(v.p(w1,-.02),v.p(w1,2.75)); put(v,orang('bicara'),.18 if 0 else 2.12,0,z=9,mx=-1,layer='A-ORANG') if 0 else None
        dim(v.p(1.62,0),v.p(1.62,2.2),'2.200'); 
        # denah
        p=V(xa+104,322,40.0)
        for a,b in ((0,.40),(1.40,1.9)): P=p.pts([(a,0),(b,0),(b,.12),(a,.12)]); hat(P,45,1.4,'#8d7a52',TT,layer='HATCH-DINDING',fc=C_BRK,z=6); pol(P,lw=BB,z=6.2)
        with CADL.layer('A-PINTU'):
            for a in (.34,1.40): rc(p,a,a+.06,-.02,.14,fc='#5d6670',lw=HH,z=6.5)
            rc(p,1.355,1.40,-1.0,.0,fc=C_DR,lw=MD,z=6.6); t=np.linspace(math.pi/2*2,math.pi/2*3,24); ln([p.p(1.40+1.0*math.cos(q),0+1.0*math.sin(q)) for q in t],lw=HH,z=6.5); pol(p.pts([(.40,.0),(1.40,.0),(1.40,.045),(.40,.045)]),lw=HH,ls=HID,z=6.4)
        dim(p.p(.40,.30),p.p(1.40,.30),'1.000'); T(p.p(.95,0)[0],p.p(0,-.36)[1],'luar',h=2.5,ha='center',c='#555'); ln([p.p(0,0),p.p(0,.12)],lw=HH) if 0 else None
        leads([(v.p(1.15,2.13),'door closer'),(v.p(1.40,1.80),'kusen baja + 3 engsel'),(v.p(1.10,1.03),'panic bar +1,00'),(v.p(1.2,.55),'daun baja 1 lapis, buka keluar'),(v.p(1.0,.12),'plat tendang')],xa+104,274,228,w=88)
    title(xa+4,207.5,'8','PINTU DARURAT P2 [STD]','1 : 25',note='mm')
def det_V1():
    xa,xb=20,300; v=V(xa+20,118,50.0)
    with D.inset(xa+.3,66,xb-.3,197.7):
        a,b=-.3,2.7; rc(v,a,b,-.45,1.05,fc=C_SG,ec='none',z=3); segs([[v.p(x,-.45),v.p(x,1.05)] for x in np.arange(a+.05,b,.10)],C_SGL,TT,3.2,CADL.SKIP); CADL.spec_patch(ax(),v.pts([(a,-.45),(b,-.45),(b,1.05),(a,1.05)]),dict(layer='HATCH-SENG',pat='USER',angle=90,sp=5,c=C_SGL),3.2)
        shade(v.pts([(0,0),(2.45,0),(2.45,-.05),(.05,-.05)]),'#c3cad1',3.3)
        with CADL.layer('A-JALUSI'):
            rc(v,-.04,2.44,-.04,.64,fc='#fdfdfd',lw=MD,z=5); rc(v,0,2.4,0,.6,fc='#8a939c',lw=SS,z=5.1)
            for k in range(7): e=.012+k*.084; rc(v,0,2.4,e,e+.062,fc='#eef0f2',lw=HH,z=5.2)
            for x in (.8,1.6): rc(v,x-.015,x+.015,0,.6,fc='#d5dadf',lw=HH,z=5.3)
        dim(v.p(0,-.26),v.p(2.4,-.26),'2.400',up=.8); dim(v.p(-.16,0),v.p(-.16,.6),'600'); brk(v.p(a,1.03),v.p(b,1.03)) if 0 else None
        for x in (a,b): brk(v.p(x,-.45),v.p(x,1.05),ext=0)
        cutm((v.p(1.2,0)[0],v.y(-.38)-10 if 0 else 190),(0,-1),(-1,0),'C','ARS-05',L=3) if 0 else None
        # potongan 1:5
        p=V(xa+196,69,200.0); 
        with CADL.layer('A-JALUSI'):
            ln([p.p(-.008,-.02),p.p(-.008,.02)],lw=XX,z=7); 
            for e,sg in ((.0,1),(.585,-1)): pol(p.pts([(-.004,e-.015 if sg>0 else e+.045),(.036,e-.015 if sg>0 else e+.045),(.036,e-.011 if sg>0 else e+.041),(0,e-.011 if sg>0 else e+.041),(0,e+.015 if sg>0 else e+.015),(-.004,e+.015)]),fc='#5d6670',lw=HH,z=6.5)
            for k in range(7): e=.02+k*.082; pol(p.pts([(-.045,e-.0),(.030,e+.0525),(.030,e+.0555),(-.045,e+.003),(-.052,e-.008),(-.049,e-.009)]),fc='#5d6670',lw=HH,z=7)
            ln([p.p(.041,0),p.p(.041,.60)],lw=SS,ls=(0,(1.2,.8)),z=7); rc(p,.030,.036,0,.60,fc='#d5dadf',lw=HH,z=6)
            for a_,b_ in ((-.028,-.0),(.605,.63)): pass
        ln([p.p(-.012,.605),p.p(-.012,.625)],lw=XX,z=7) ; ln(p.pts([(-.012,.622),(-.062,.605),(-.062,.590)]),c=BLU,lw=BB,z=7.5); T(p.p(-.12,0)[0],p.p(0,.30)[1],'luar',h=2.5,ha='center',c='#555')
        leads([(p.p(-.05,.608),'flashing BJLS 0,4'),(p.p(-.01,.455),'bilah galvalume 0,40, miring 35°'),(p.p(.041,.33),'kasa nyamuk'),(p.p(.033,.22),'penguat vertikal @800'),(p.p(.02,-.013),'rangka siku 30×30')],xa+226,190,74,w=50)
    title(xa+6,59,'9','JALUSI V1 [STD]','1 : 20 (tampak), 1 : 5 (potongan)',note='mm')
def det_kusen():
    """denah potongan pertemuan dua daun dan kusen, 1:5."""
    xa,xb=574,831; panel(xa-4,50,xb,128); c=V(xa+42,64.5-.10*200,200.0); 
    with D.inset(xa-3.7,66,xb-.3,127.7):
        def daun(v,x0,x1,ujung):
            with CADL.layer('A-PINTU'):
                rc(v,min(x0,x1),max(x0,x1),.310,.360,fc='#f3f4f5',ec='#9aa2a9',lw=HH,z=5); rc(v,min(x0,x1),max(x0,x1),.360,.366,fc='#4d5663',lw=HH,z=7.5)
            s=1 if x1>x0 else -1; hollow(v,min(x0,x0+s*.10),.310,.10,.05,z=7,lw=MD)
        daun(c,-.004,-.20,0); daun(c,.004,.17,0)
        with CADL.layer('A-PINTU'): pol(c.pts([(-.035,.366),(.045,.366),(.045,.372),(-.035,.372)]),fc='#1f5fa8',lw=HH,z=7.8); rc(c,-.004,.004,.315,.355,fc='#333',lw=HH,z=7.6); rc(c,-.10,-.085,.366,.41,fc='#444',lw=HH,z=7.6); rc(c,.085,.10,.366,.41,fc='#444',lw=HH,z=7.6)
        cen([c.p(0,.225),c.p(0,.405)],z=9); brk(c.p(-.18,.29),c.p(-.18,.39)); brk(c.p(.15,.29),c.p(.15,.39)); T(c.p(-.01,0)[0],c.y(.20),'as pintu',h=2.5,ha='center'); 
        j=V(xa+118,64.5-.10*200,200.0)   # x=0 tepi bukaan
        P=j.pts([(.045,.13),(.24,.13),(.24,.25),(.045,.25)]); hat(P,45,2.2,'#8d7a52',TT,layer='HATCH-DINDING',fc=C_BRK,z=6); ln([j.p(.24,.13),j.p(.045,.13),j.p(.045,.25),j.p(.24,.25)],lw=XX,z=6.3)
        with CADL.layer('S-KOLOM'): pol(j.pts([(-.08,.115),(.045,.115),(.045,.135),(-.075+.002,.135) if 0 else (.041,.135),(.041,.119),(-.076,.119),(-.076,.161),(.041,.161),(.041,.145),(.045,.145),(.045,.165),(-.08,.165)]),fc='#5d6670',lw=HH,z=6.6) if 0 else (rc(j,-.06,.04,.12,.22,fc=C_STL,ec=C_STL,lw=SS,z=6.6),rc(j,-.055,.035,.125,.215,fc=C_ST,ec=C_STL,lw=HH,z=6.7))
        rc(j,-.066,-.060,.112,.255,fc='#5d6670',lw=HH,z=6.8,layer='A-PINTU'); daun(j,.10,-.17,0); rc(j,.02,.032,.258,.308,fc='#333',lw=HH,z=7,layer='A-PINTU') ; rc(j,.0,.045,.250,.258,fc='#5d6670',lw=HH,z=6.9,layer='A-PINTU')
        brk(j.p(-.15,.29),j.p(-.15,.39)); brk(j.p(.225,.12),j.p(.225,.26)); dim(j.p(-.066,.395),j.p(.10,.395),'100' if 0 else '166',up=.6) if 0 else dim(j.p(0,.392),j.p(.10,.392),'100',up=.6)
        for v_,n,p,q in ((c,1,(-.05,.335),(-.13,.245)),(c,2,(.03,.369),(.05,.255)),(c,3,(.0925,.40),(.115,.245)),(j,4,(-.01,.17),(-.13,.20)),(j,5,(.026,.28),(.15,.30)),(j,6,(.14,.19),(.14,.19))): key(v_.p(*p),n,v_.p(*q))
        klist(xa+176,124,['daun P1: rangka hollow 50×100, plat 2 mm','penutup celah plat tekuk (asumsi)','handle + gembok baja','kolom pintu hollow 100×100 (asumsi)','sikat/karet penutup (asumsi)','bata ringan t 10 + plester'],78)
    title(xa,59,'10','PERTEMUAN DAUN & KUSEN','1 : 5',note='denah, atas = luar, mm')
def ARS05():
    begin('ARS-05')
    for a,b in ((20,352),(352,512),(512,672),(672,831)): panel(a,348,b,584)
    for a,b in ((20,222),(222,424),(424,627),(627,831)): panel(a,198,b,348)
    panel(20,50,300,198); panel(300,50,831,198)
    det_P1(); det_rel_atas(); det_rel_bawah(); det_kanopi(); det_bata_seng(); det_nok(); det_saluran(); det_P2(); det_V1()
    y=table(306,194,'JADWAL PINTU & VENTILASI',[('Kode','Tipe','Ukuran','Jumlah','Keterangan'),('P1','pintu geser plat baja 2 daun','5,00 × 6,00','24','1 per unit, sisi jalan akses'),('P2','pintu darurat baja 1 daun [STD]','1,00 × 2,20','24','1 per unit, sisi belakang'),('V1','jalusi galvalume [STD]','2,40 × 0,60','8 per unit','4 di muka, 4 di belakang, +6,62')],[14,68,28,24,126],rh=5.7)
    y=table(306,y-6.5,'JADWAL FINISHING',[('Ruang','Lantai','Dinding','Atap / plafon'),('Gudang','beton K-300 floor hardener','bata ringan plester, aci, cat + seng 0,35','galvalume 0,40 + insulasi alu-foil (opsi)'),('Firewall','—','bata penuh plester, aci 2 sisi','topi beton di +8,80'),('Kanopi','—','—','galvalume 0,40, rangka hollow'),('Saluran','beton K-225','—','grating baja 30×5')],[24,62,88,86],rh=5.7)
    y=table(306,y-6.5,'KEYNOTE PINTU P1 (GAMBAR 1)',[('No','Elemen','No','Elemen'),('1','daun plat baja 2 mm + rangka hollow 50×100, 2 × 2,60 m','4','bata ringan t 10 + plester, cat eksterior'),('2','rel atas C 100×50 + roller 4 roda, 10,40 m','5','seng 0,35 + leger CNP 125'),('3','kanopi 8,00 × 1,20 di +6,30 (gambar 4)','6','handle + gembok baja')],[10,132,10,108],rh=5.7)
    table(306,y-6.5,'SINGKATAN',[('Kode','Arti','Kode','Arti'),('RD','pipa turun air hujan (PVC Ø4" AW)','[STD]','tambahan standar keselamatan, perlu konfirmasi'),('BJLS','baja lembaran lapis seng','(asumsi)','belum ada di data, perlu persetujuan'),('CNP / WF','profil kanal C / profil I sayap lebar','K-300','mutu beton 300 kg/cm²')],[18,90,20,132],rh=5.6)
    notes(574,194,'CATATAN',['P2 dan V1 adalah tambahan standar keselamatan dan ventilasi [STD]; mohon konfirmasi pemilik.','V1 dipindah dari sisi panjang ke muka dan belakang karena sisi panjang unit tengah tertutup firewall (ARS-01).','Seluruh besi: cat dasar zinc chromate + finish 2 lapis. Galvalume tidak boleh kontak langsung dengan tembaga atau beton basah.',
        'Floor hardener dan dilatasi lantai @6,00 sesuai STR-02 det. 7.','Warna fasad sesuai ARS-03. Talang luar, talang di firewall, dan dinding luar: ARS-04 gambar 4–6.','Ukuran pintu diverifikasi di lapangan sebelum fabrikasi.','Butir bertanda (asumsi) melengkapi gambar dan perlu persetujuan sebelum dikerjakan.',
        '!Profil baja ikut CAD (WF 250×125×6×9). Cek SNI: kapasitas kurang; usulan WF 400×200×8×13 dan CNP 150×65×20×3,2, keputusan ahli struktur (STR-03).'],250)
    det_kusen()
    finish('ARS-05')

# ============================== ARS-07 GERBANG, POS JAGA, PERKERASAN ==============================
_MK={}
C_TRK,C_MOB,C_MTR='#8c2f24',BLU,'#c07d1a'; LS_MOB,LS_MTR=(0,(6,2.5)),(0,(3,1.8))
def tapak():
    """geometri tapak R4b (terkunci) langsung dari make.py: bagian sebelum simulasi, tanpa menulis ke folder lain."""
    if _MK: return _MK
    import ast, io, contextlib, tempfile
    os.environ.update(SHIFT6='1',VERSI='TUKAR,K2030',SUMUR_JEDA='1',EAST_ATTACH='1',JEDA='10',MAT='paving')
    src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'make.py')).read()
    s=src[:src.index('# ---------------- simulasi swept path')].replace("OUT='/home/claude/work/out'",f"OUT={tempfile.mkdtemp()!r}")
    for nd in ast.parse(src).body:
        if isinstance(nd,ast.FunctionDef) and nd.name=='pos_geom': s+='\n'+ast.get_source_segment(src,nd)
    with contextlib.redirect_stdout(io.StringIO()): exec(s,_MK)
    return _MK
def arus(P,c,lw=MD,ls='-',z=9,hd=2.6):
    """garis arus + panah ujung (koordinat kertas)."""
    (a,b),(x,y)=P[-2],P[-1]; L=math.hypot(x-a,y-b); u=((x-a)/L,(y-b)/L); n=(-u[1],u[0])
    ln(P,c=c,lw=lw,ls=ls,z=z,layer='SIM-ALUR')
    pol([(x+u[0]*hd*.7,y+u[1]*hd*.7),(x-u[0]*hd*.6+n[0]*hd*.45,y-u[1]*hd*.6+n[1]*hd*.45),(x-u[0]*hd*.6-n[0]*hd*.45,y-u[1]*hd*.6-n[1]*hd*.45)],fc=c,ec='none',z=z+.05,layer='SIM-ALUR')
def tampak_gerbang():
    G=tapak(); X0V=57.4; v=V(28+4.0,482,20.0); X=lambda q:q-X0V; xe=X(92.4)
    CK0,CK1,G0,GS,S0,S1,J0,J1=[G[k] for k in 'CK0 CK1 G0 GS SWV0 SWV1 JB0 JB1'.split()]; pg=G['pos_geom'](); HW=2.25
    with D.inset(20.3,459,830.7,583.7):
        for q,sd,H,Wd in ((60.5,3,4.75,4.6),(65.6,8,4.5,4.0),(71.0,5,4.8,4.6),(76.2,9,4.6,4.0),(91.0,6,4.7,4.0)): put(v,pohon(sd,H,Wd),X(q),0,z=2,ghost=.62,layer='POHON')
        tanah_garis(v,-.5,xe+.4,4.5)
        # di balik gerbang: truk keluar (depan) dan trailer masuk (belakang)
        put(v,truk_depan(),X(79.0),0,z=3,ghost=.30,layer='SIM-TRUK'); put(v,truk_blk(C_BLU),X(73.3),0,z=3,ghost=.30,sc=1.02,layer='SIM-TRUK')
        # tembok pagar batas muka + corong selatan (miring, terlihat memendek)
        def tembok(a,b,fc,z=5):
            with CADL.layer('A-PAGAR'): rc(v,X(a),X(b),0,HW-.15,fc=fc,lw=SS,z=z); rc(v,X(a),X(b),HW-.15,HW,fc='#f7f7f5',lw=SS,z=z); rc(v,X(a)-.02,X(b)+.02,HW,HW+.05,fc='#8f959b',lw=HH,z=z+.05); rc(v,X(a),X(b),0,.2,fc='#c9c8c3',ec='#999',lw=TT,z=z+.02)
        tembok(X0V-.1,J0,C_PL); tembok(J0,CK0,'#cfd0cd',4.8); segs([[v.p(X(q),.2),v.p(X(q),HW-.15)] for q in (60.4,63.4,66.4)],'#a9a9a4',HH,5.1)
        # pos jaga (konsep web): muka miring + muka timur di belakang tembok
        hp=3.20
        with CADL.layer('A-POS'):
            rc(v,X(CK1),X(CK1+pg['DY']),0,hp,fc='#dfe1df',lw=SS,z=4.8); rc(v,X(CK1+pg['DY']),X(91.8),0,hp,fc='#f1f1ef',lw=SS,z=4.6)
            sl=lambda s:X(CK1)+s*math.sin(pg['th'])
            for a,b in ((1.05,2.25),(2.55,3.67)): rc(v,sl(a),sl(b),1.15,2.35,fc='#bcd3e2',lw=SS,z=4.9); [ln([v.p(sl(q),1.15),v.p(sl(q),2.35)],lw=HH,z=4.95) for q in (((a+b)/2,) if a<2 else ())]; ln([v.p(sl(a)+.05,1.3),v.p(sl(b)-.1,2.2)],c='white',lw=HH,z=4.93)
            rc(v,X(CK1)-.35,X(91.8)+.3,hp,hp+.20,fc='#5a5f66',lw=SS,z=5.2); rc(v,X(CK1)-.38,X(91.8)+.33,hp+.20,hp+.27,fc='#f1f1ef',lw=HH,z=5.2)
            rc(v,sl(.85),sl(3.15),hp+.27,hp+.95,fc='#2f343a',lw=SS,z=5.3); T(*v.p((sl(.85)+sl(3.15))/2,hp+.60),'POS',h=5,ha='center',va='center_baseline',b=1,c='white',z=5.4,layer='A-TANDA')
        tembok(J1,92.5,C_PL,5)
        # papan nama (konsep web 7,20 × 2,20)
        pa,pb=X(58.9),X(66.1)
        with CADL.layer('A-TANDA'):
            rc(v,pa+.06,pb+.06,.16,2.42,fc='#b9bfc5',ec='none',z=5.3,layer='HATCH-BAYANGAN'); rc(v,pa,pb,.22,2.48,fc='white',lw=SS,z=5.4); rc(v,pa,pb,.08,.22,fc='#0b6aa6',lw=HH,z=5.4); lw_=3.3; x,y=v.p(X(61.0)-lw_/2,1.42-lw_*.5212/2); LI.draw(ax(),x,y,lw_*v.sc,z=5.6)
            for q in (60.1,62.5,64.9): rc(v,X(q)-.16,X(q)+.16,2.60,2.68,fc='#3b4046',lw=HH,z=5.5); ln([v.p(X(q),2.48),v.p(X(q),2.6)],lw=SS,z=5.45)
        T(*v.p(X(64.45),1.36),'PABRIK',h=9.5,ha='center',va='center_baseline',b=1,z=5.7,layer='A-TANDA')
        # tiang, daun geser, swing
        for a,b in ((CK0,G0),(GS,S0),(S1,CK1)):
            conc(v.pts([(X(a),0),(X(b),0),(X(b),2.6),(X(a),2.6)]),sp=1.7,seed=int(a),lw=MD,z=6.4); rc(v,X(a)-.05,X(b)+.05,2.6,2.7,fc='#4b5057',lw=SS,z=6.8,layer='S-KOLOM')
        def daun(a,b,geser):
            with CADL.layer('A-PINTU'):
                L=[[v.p(q,.16),v.p(q,2.32)] for q in np.arange(a+.15,b-.05,.15)]; segs(L,'#4d5663',SS,6)
                for z0,z1 in ((.08,.16),(.87,.93),(1.67,1.73),(2.32,2.40)): rc(v,a,b,z0,z1,fc='#aab2bb',lw=HH,z=6.1)
                for q in (a,b-.08): rc(v,q,q+.08,.08,2.40,fc='#aab2bb',lw=HH,z=6.15)
                if geser: [(ax().add_patch(D.Circle(v.p(q,.06),.06*v.sc,fc='#6d6d6d',ec=INK,lw=pw(HH),zorder=6.3))) for q in (a+.6,b-.6)]; ln([v.p(a,.0),v.p(b,.0)],c='#333',lw=BB,z=8.2)
                else: [rc(v,a-.06,a+.02,z,z+.14,fc='#333',lw=HH,z=6.9) for z in (.4,2.0)]; rc(v,b-.22,b-.10,1.02,1.16,fc='#333',lw=HH,z=6.9)
        daun(X(G0),X(GS),True); daun(X(S0)+.02,X(S1)-.02,False)
        c=X((G0+GS)/2)
        with CADL.layer('A-TANDA'): rc(v,c-1.32,c+1.32,.98,2.26,fc='white',lw=SS,z=6.5); x,y=v.p(c-1.05,1.62-1.05*.5212); LI.draw(ax(),x,y,2.1*v.sc,z=6.6)
        # skala: orang, motor, mobil
        for q,p,mx in ((67.9,'bicara',1),(80.0,'jalan',1),(83.6,'depan',1)): put(v,orang(p),X(q),0,mx=mx,z=9,layer='A-ORANG')
        put(v,motor_blk(),X(82.3),0,z=9,layer='SIM-MOTOR'); put(v,mobil(),X(86.6),0,z=9,layer='SIM-MOBIL')
        for e,t in ((0,'±0,00'),(HW,'+2,25'),(2.6,'+2,60')): pass
        for e,t,s in ((3.47,'+3,47','pos (konsep)'),(2.60,'+2,60','tiang'),(0,'±0,00','+53,075')): lev(v.p(xe,0)[0]+14,v.y(e),t,'r',L=17,sub=s)
        lev(v.p(xe,0)[0]+40,v.y(HW),'+2,25','r',L=17,sub='tembok')
        for n,p,q in ((1,(X(74.0),2.0),(X(71.6),3.75)),(2,(X(71.0),.03),(X(68.9),3.35)),(3,(X(82.55),2.1),(X(82.4),3.75)),(4,(X(GS+.25),2.3),(X(80.6),3.75)),(5,(X(68.6),1.2),(X(67.6),3.75)),(6,(X(64.0),2.35),(X(65.4),3.75)),(7,(X(85.2),1.8),(X(87.6),4.35)),(8,(X(90.8),1.4),(X(90.8),4.15))): key(v.p(*p),n,v.p(*q))
    y0=467.5
    for a,b,t in ((CK0,G0,'0,40'),(G0,GS,'11,08 pintu geser'),(GS,S0,'0,50'),(S0,S1,'1,08'),(S1,CK1,'0,40')): dim((v.p(X(a),0)[0],y0+3),(v.p(X(b),0)[0],y0+3),t)
    dim((v.p(X(58.9),0)[0],y0+3),(v.p(X(66.1),0)[0],y0+3),'7,20 papan nama (konsep)'); dim((v.p(X(CK1),0)[0],y0+3),(v.p(X(91.8),0)[0],y0+3),'8,57 pos jaga')
    dim((v.p(X(CK0),0)[0],y0-4.5),(v.p(X(CK1),0)[0],y0-4.5),'13,46 (luar tiang)'); dim((v.p(X(J0),0)[0],y0+3),(v.p(X(CK0),0)[0],y0+3),'2,60')
    title(26,451,'1','TAMPAK GERBANG DARI JALAN RAYA','1 : 50',(20,2,1),note='kiri = selatan')
    L=['daun geser 11,08: hollow 50×100 + jeruji 40×40','rel V ±22,7 m + 2 roda, motor otomatis','swing motor 1,08: engsel di tiang tengah, buka ke dalam','tiang beton 40/40, tengah 50/50, tinggi 2,60','tembok corong (3,00 × 2,60 m di denah)','papan nama INScom 7,20 × 2,20 (konsep web)','pos jaga, jendela J1 dan J6; tinggi (konsep web)','tembok pagar batas h 2,40 dari −0,15']
    klist(378,459.5,L,440,cols=2,lh=4.2,gap=.1,colw=0) if 0 else None
    for i,t in enumerate(L):
        x=300+(i//2)*133; y=456.5-(i%2)*7.5
        for j,l in enumerate(wrap(t,122)): T(x+6,y-j*4.2,l,h=2.5)
        key((x+2.2,y),i+1,r=2.2)
def denah_gerbang():
    G=tapak(); g=G.__getitem__; GD,CK0,CK1,G0,GS,S0,S1,RA,J0,J1,FR,XS,CLX=[g(q) for q in 'GD CK0 CK1 G0 GS SWV0 SWV1 RAIL0 JB0 JB1 FR XS CLX'.split()]; TY=67.3+g('DV'); SW_=g('P')['GATE_SW']
    ox,oy,k,v0=254.0,68.0,10.0,56.4; m=lambda u,v:(ox-u*k,oy+(v-v0)*k); WIN=box(-10.95,v0,22.9,93.55); M=lambda q:affinity.affine_transform(q,[-k,0,0,k,ox,oy-v0*k])
    pcs=lambda q:[p for p in _parts(q.intersection(WIN)) if p.area>.02]
    def F(q,fc,ec='none',lw=SS,z=1,layer='A-TAPAK'):
        for p in pcs(q): geom(M(p),fc=fc,ec=ec,lw=lw,z=z,layer=layer)
    BGP='#f1f0ec'
    with D.inset(20.3,67.6,364.7,441.7):
        C=g('CTX'); F(C['jalan'],'#dcdcda',INK,MD,1); F(C['bahu'],'#e9e4d8',INK,HH,1); F(C['sal'],C_H2O,INK,MD,1)
        segs([[m(-.35-q,a),m(-.35-q,a+2.2)] for q in (0,.7,1.4,2.1) for a in np.arange(56.6+q,93,3.4) if not J0-3<a<J1+1.2],'#8fb0cc',HH,1.2); ln([m(CLX,v0),m(CLX,94)],c='white',lw=BB,ls=(0,(7,5)),z=1.5)
        F(g('green'),C_GRN)
        R1=g('RIGID').union(g('jalan_pabrik')).union(g('GATE_APRON')).difference(g('built')); F(R1,BGP,z=1.1)
        for p in pcs(R1.difference(g('ASPAL')).difference(g('PAVMO')).difference(g('SALJ'))): brick(M(p),h=1.7,w=3.4,c='#d3d1ca',fc=None,z=1.3)
        F(g('ASPAL'),'#e4e9ee',INK,FF,1.6); F(g('PAVMO'),'#f3efe4','#777',HH,1.7); F(unary_union([p for p in _parts(g('PEDW').intersection(WIN)) if not p.buffer(-.1).is_empty]),'#efe9dc','#999',HH,1.6); F(g('PAVM'),C_GRN,'#777',HH,1.6)
        F(g('SALJ'),'#e3eaf0',INK,HH,1.8); segs([[m(u,a),m(u,a+.8)] for a in (68.5,83.7) for u in np.arange(GD+.1,23,.25)],'#a9b6c2',TT,1.9)
        F(g('JEMB'),'#ececea',INK,MD,2); segs([[m(u,J0+.02),m(u,J1-.02)] for u in (-2.0,-1.0)],'#c4c4c0',TT,2.1)
        for v_ in (J0,J1): ln([m(XS+FR,v_),m(0,v_)],lw=XX,z=5)
        for u,v,s in ((2.1,58.6,3),(2.3,62.2,8)): put(V(*m(u,v),k),pohon_plan(s,1.3),0,0,z=2.2,layer='POHON')
        ln([m(12,v0),m(12,85.3)],c='#777',lw=FF,ls=(0,(12,2.5,2.5,2.5,2.5,2.5)),z=2.5); T(*m(12,57.3),'GSB 12,00',h=2.2,ha='center',c='#555',bg=BGP)
        F(g('PAGAR'),INK,INK,HH,6,'A-PAGAR')
        for v_,w in ((G0-.2,.4),(GS+.25,.5),(S1+.2,.4)): a,b=m(GD,v_); pol([(a-w*k/2,b-w*k/2),(a+w*k/2,b-w*k/2),(a+w*k/2,b+w*k/2),(a-w*k/2,b+w*k/2)],fc=INK,lw=HH,z=6.4,layer='S-KOLOM')
        pg=g('pos_geom')(); O=g('pos'); I=O.buffer(-.15,join_style=2); F(O,'#3f3f3f',INK,MD,6.1,'A-DINDING'); F(I.intersection(box(-1,0,9,pg['v_part']-.075)),'#dfe8f3',z=6.2); F(I.intersection(box(-1,pg['v_part']+.075,9,99)),'#f4ecd9',z=6.2)
        T(*m(2.05,86.75),'POS',h=4,ha='center',b=1); T(*m(2.05,86.1),'gambar 3',h=2.5,ha='center'); T(*m(2.05,90.2),'R. ISTIRAHAT',h=2.5,ha='center',b=1)
        with CADL.layer('A-PINTU'):
            RU=GD+.35; pol([m(RU-.06,G0-.05),m(RU+.06,G0-.05),m(RU+.06,GS+.1),m(RU-.06,GS+.1)],fc='#4d5663',lw=HH,z=7)
            for d in (-.06,.06): ln([m(RU+d,RA),m(RU+d,GS+.2)],c='#555',lw=HH,z=6.6)
            segs([[m(RU-.22,q),m(RU+.22,q)] for q in np.arange(RA+.3,G0-.3,.6)],'#777',TT,6.5); pol([m(GD+.15,RA+.05),m(GD+.55,RA+.05),m(GD+.55,G0-.05),m(GD+.15,G0-.05)],lw=FF,ls=HID,z=7); a,b=m(RU,RA); pol([(a-2.4,b-2.2),(a+2.4,b-2.2),(a+2.4,b),(a-2.4,b)],fc='#555',lw=HH,z=7)
            pol([m(GD-.13,S0),m(GD+.13,S0),m(GD+.13,S1),m(GD-.13,S1)],fc=BGP,ec='none',z=6.3); ln([m(GD,S0),m(GD+SW_,S0)],lw=BB,z=7.2); ln([m(GD+SW_*math.sin(t),S0+SW_*math.cos(t)) for t in np.linspace(0,math.pi/2,16)],lw=HH,z=7)
        put(V(*m(GD+1.0,TY),k),truk_plan(),0,0,rot=math.pi,z=5,layer='SIM-TRUK'); put(V(*m(13.6,79.55),k),mobil_plan('#dfe5ea'),0,0,z=5,layer='SIM-MOBIL'); put(V(*m(.6,82.3),k),motor_plan(),0,0,rot=math.pi,z=8,layer='SIM-MOTOR')
        arus([m(-9.2,TY),m(-2.0,TY)],C_TRK); arus([m(22.6,77.5),m(-7.0,77.5)],C_TRK)
        ai=(g('AI')[0]+g('AI')[1])/2; arus([m(-9.2,70.9),m(5.2,70.9)]+[m(ai-3.4*math.cos(t),70.9+3.4-3.4*math.sin(t)) if 0 else m(5.2+3.4*math.sin(t),74.3-3.4*math.cos(t)) for t in np.linspace(.1,math.pi/2,10)]+[m(8.6,88.4)],C_MOB,lw=SS,ls=LS_MOB); arus([m(13.2,79.55),m(-7.0,79.55)],C_MOB,lw=SS,ls=LS_MOB)
        arus([m(-9.2,82.3),m(-1.6,82.3)],C_MTR,lw=SS,ls=LS_MTR); arus([m(3.45,82.3),m(4.95,82.3),m(4.95,92.9)],C_MTR,lw=SS,ls=LS_MTR); arus([m(5.85,92.9),m(5.85,81.6),m(3.2,81.6)] if 0 else [m(5.85,92.9),m(5.85,83.4)],C_MTR,lw=SS,ls=LS_MTR)
        T(*m(CLX+1.9,62.3),'JALAN RAYA',h=4,ha='center',b=1,rot=90,bg='#dcdcda'); T(*m(CLX-1.6,62.3),'CL +52,575',h=2.5,ha='center',rot=90,bg='#dcdcda'); T(*m(-1.35,61.2),'SUNGAI / KALI 2,70',h=2.5,ha='center',rot=90,bg=C_H2O)
        T(*m(16.0,75.75),'JALAN AKSES PABRIK',h=4,ha='center',b=1,bg=BGP); T(*m(17.6,64.9),'APRON TRUK',h=4,ha='center',b=1,bg=BGP); T(*m(17.6,64.3),'paving K-450 t 10, ±0,00 = +53,075',h=2.5,ha='center',bg=BGP)
        T(*m(12.2,TY),"TRAILER 40' menunggu di dalam gerbang",h=2.5,ha='center',bg=C_BLU); T(*m(-1.9 if 0 else 1.0,75.2),'AREA TUNGGU KONTAINER',h=2.5,ha='center',b=1,rot=90,bg='#eeede9') if 0 else None
        T(*m(5.4,88.6),'LAJUR MOTOR 2,00',h=2.2,ha='center',rot=90,bg='#e4e9ee'); T(*m(9.3,86.3),'mobil ke lorong 6,00',h=2.2,ha='center',rot=90,bg=BGP)
        w='#ffffff'; lead(m(GD+.35,63.6),m(7.3,61.4),'daun geser terbuka, tersimpan di selatan',ha='right',w=40,bg=w); lead(m(GD+.35,RA-.1),m(7.3,58.3),'stopper ujung rel',ha='right',bg=w); lead(m(GD+.75,82.55),m(7.4,81.2),'swing 1,08 khusus motor, engsel selatan, buka ke dalam',ha='right',w=50,bg=w)
        lead(m(.55,67.17),m(1.3,68.6),'corong / area tunggu kontainer',w=20,bg=None) if 0 else None
        for n,(u,v) in ((1,(20.6,62.2)),(2,(5.4,91.6))): key(m(u,v),n,fc='#fff6dd')
        for a,b,t in ((G0,GS,'pintu geser 11,08'),(GS,S0,None),(S0,S1,'1,08')): dim(m(2.75,a),m(2.75,b),t)
        T(*m(2.25,GS+.25),'0,50',h=2.2,ha='center'); dim(m(1.45,CK0),m(1.45,CK1),'13,46 (luar tiang)',shift=-11); dim(m(-.75,J0),m(-.75,J1),'jembatan 18,66',shift=-11); dim(m(-3.75,J0-FR),m(-3.75,J1+FR),'tepi jalan 20,66',shift=-11)
        dim(m(6.5,RA),m(6.5,GS+.2),'rel geser 22,66'); dim(m(20.9,68.5),m(20.9,84.5),'16,00 jalan akses'); dim(m(22.0,69.3),m(22.0,83.7),'14,40')
        for a in (68.9,84.1): T(*m(22.3,a),'0,80',h=2.2,ha='center',bg='#e3eaf0')
        dim(m(4,65.4),m(0,65.4),'4,00 corong'); dim(m(0,65.4),m(-3,65.4),'3,00'); dim(m(4,64.5),m(-3,64.5),'7,00 ke tepi jalan',shift=-16); dim(m(1,66.4),m(0,66.4),'1,00'); dim(m(4,66.4),m(1,66.4),'3,00')
        dim(m(GD+17.35,TY-1.8),m(GD+1.0,TY-1.8),'±16,50'); dim(m(4,92.4),m(.12,92.4),'3,88'); dim(m(-.6,CK1),m(-.6,91.8),'8,57 pos')
        for v_,s in ((J0-FR,-1),(J1+FR,1)): T(*m(-3.35,v_+s*.45),'R1',h=2.5,ha='center',b=1)
        a,b=m(22.95,85.35),m(11.6,93.7); pol([a,(b[0],a[1]),b,(a[0],b[1])],fc='white',lw=SS,z=15,layer='PANEL')
        akso_gerbang(a[0],a[1],b[0],441.5); north(*m(-9.3,91.2),6,rot=UT,bg='#f4f4f2',h=3.5)
    title(26,59,'2','GERBANG, JEMBATAN & SIRKULASI','1 : 100',(10,5,1),note='meter')
    for x,(c,ls,t) in zip((262,297,331),((C_TRK,'-','truk'),(C_MOB,LS_MOB,'mobil'),(C_MTR,LS_MTR,'motor'))): arus([(x,56),(x+10,56)],c,lw=MD if t=='truk' else SS,ls=ls,z=22); T(x+13.5,56,t,h=2.5,z=22)
def akso_gerbang(x0,y0,x1,y1):
    """isometri dari tenggara; ukuran denah dari ARS-01, tinggi pos dan papan nama = konsep web."""
    import matplotlib.colors as mc; from shapely.geometry.polygon import orient
    G=tapak(); s=3.333; c3=math.cos(math.pi/6); O=G['pos']; cx,cy=x0+8.0,y0+27.0; pg=G['pos_geom']()
    pj=lambda u,v,z=0:(cx+((9.0-u)+(v-66.0))*c3*s,cy+(z+((v-66.0)-(9.0-u))*.5)*s); It=[]
    fc=lambda P,c,ec='#444',lw=HH:It.append(([pj(*q) for q in P],c,ec,lw))
    def prisma(g,z0,z1,c,ct=None,ec='#444'):
        P=list(orient(g,1.0).exterior.coords); sd=[]
        for (u0,v0),(u1,v1) in zip(P[:-1],P[1:]):
            e,n=-(v1-v0),-(u1-u0); L=math.hypot(e,n) or 1                      # normal luar: timur e, utara n
            if (e-n)/L>1e-6: sd.append(((u0+u1)/2*-1-(v0+v1)/2,[(u0,v0,z0),(u1,v1,z0),(u1,v1,z1),(u0,v0,z1)],mc.to_hex(np.array(mc.to_rgb(c))*(.82+.18*max(0,e/L)))))
        for _,q,c_ in sorted(sd,key=lambda t:t[0]): fc(q,c_,ec)
        fc([(a,b,z1) for a,b in P[:-1]],ct or c,ec)
    def lantai(g,c,ec='#999',z=0):
        for p in _parts(g): fc([(a,b,z) for a,b in list(p.exterior.coords)[:-1]],c,ec,TT)
    lantai(box(-6.5,60.5,-3,92.6),'#dcdcda'); lantai(box(-3,60.5,0,92.6),C_H2O); lantai(box(0,60.5,13,92.6),'#f1f0ec'); lantai(G['green'].intersection(box(0,60.5,13,70)),C_GRN); lantai(G['JEMB'],'#ececea','#444'); lantai(G['GATE_APRON'],'#e6e5e0')
    prisma(O,0,3.2,'#f4f4f2'); q=lambda a,z:(4-a*math.cos(pg['th']),83.23+a*math.sin(pg['th']),z)
    for a,b in ((1.05,2.25),(2.55,3.67)): fc([q(a,1.15),q(b,1.15),q(b,2.35),q(a,2.35)],'#bcd3e2')
    prisma(O.buffer(.45,join_style=2).intersection(box(0,80,9,99)),3.2,3.47,'#6a7077','#e6e8ea')
    lantai(box(4.9,71.6,13.0,74.6),'#cdcbc4','none'); [prisma(box(a,72.1,a+1.0,72.5),0,.9,'#5f5f5f') for a in (6.4,7.8,9.2)]; prisma(box(5.0,72.05,13.0,74.55),.75,1.35,'#8d8d8d'); prisma(box(5.0,72.05,13.0,74.55),1.35,4.25,'#c3d5e4')
    def tiang(v,w): prisma(box(3.8,v-w/2,4.2,v+w/2),0,2.6,'#d8d8d4'); prisma(box(3.75,v-w/2-.05,4.25,v+w/2+.05),2.6,2.7,'#6a7077')
    tiang(83.03,.4); [It.append(([pj(4.0+t,81.75+.2*t,.1),pj(4.0+t,81.75+.2*t,2.4)],'none','#666',TT)) for t in np.arange(0,1.09,.18)]; [It.append(([pj(4.0,81.75,z),pj(5.08,81.97,z)],'none','#444',HH)) for z in (.1,2.4)]; tiang(81.5,.5)
    It+=[([pj(4.35,v,.1),pj(4.35,v,2.4)],'none','#6d7680',TT) for v in np.linspace(70.17,81.25,38)]+[([pj(4.35,70.17,z),pj(4.35,81.25,z)],'none','#3f464f',HH) for z in (.1,.9,1.7,2.4)]; tiang(69.97,.4)
    TB='#e6e4dd'; prisma(box(-.12,85.95,.12,92.6),0,2.3,TB); prisma(Polygon([(4.0,69.77),(1.0,67.17),(.8,67.35),(3.8,69.95)]),0,2.3,TB); prisma(box(0,67.05,1.0,67.29),0,2.3,TB); prisma(box(-.12,60.5,.12,67.17),0,2.3,TB); fc([(-.16,60.7,.2),(-.16,66.1,.2),(-.16,66.1,2.2),(-.16,60.7,2.2)],'#ffffff','#0b6aa6',SS)
    pc=PolyCollection([p if c=='none' else p+[p[0]] for p,c,_,_ in It],closed=False,facecolors=[i[1] for i in It],edgecolors=[i[2] for i in It],linewidths=[pw(i[3]) for i in It],zorder=16,joinstyle='round')
    with D.inset(x0+.3,y0+.3,x1-.3,y1-.3):
        with CADL.layer('A-AKSO'): ax().add_collection(pc,autolim=False)
        b=pj(-.16,63.4,1.1); T(b[0],b[1],'INScom',h=2.2,ha='center',va='center',b=1,c='#0b6aa6',z=17,rot=30)
        T(x0+4,y1-5,'AKSONOMETRI DARI TENGGARA',h=2.5,b=1,z=18); T(x0+4,y1-9.6,'1 : 300; tinggi pos dan papan nama (konsep)',h=2.5,z=18)
def denah_pos():
    """pos jaga 1:50; semua posisi memakai rumus draw_pos_lod400 (make.py)."""
    G=tapak(); q=G['pos_geom'](); O,W_,H_,XJ,SL,DY,t,YM,th,L=[q[k] for k in 'O W H XJ SL DY t YM th L'.split()]; TP=G['TP']; v=V(431,234.5,20.0); I_=O.buffer(-t,join_style=2)
    d_,n_=(math.cos(th),math.sin(th)),(-math.sin(th),math.cos(th)); sp=lambda s,o=0:(s*d_[0]+o*n_[0],s*d_[1]+o*n_[1]); M=lambda g:affinity.affine_transform(g,[v.sc,0,0,v.sc,v.ox,v.oy])
    WIX,EIX,HI,yA,yB=t,W_-t,H_-t,YM-t/2,YM+t/2; yW0=SL*WIX+t/math.cos(th); yd0=round(SL*(WIX+.60)+t/math.cos(th)+.10,2); yd1=yd0+1.80; J2=((yd0+yd1)/2-.75,(yd0+yd1)/2+.75); P1=(yA-1.075,yA-.175); yt0=round((yB+(HI-.45))/2-.45,2); J3=(yt0,yt0+.90); P2=(1.45,2.35); J5=(EIX-.95,EIX-.05); J1=(1.05,2.25); w6=max(.6,min(1.20,L-.30-(J1[1]+.30))); J6=(L-.30-w6,L-.30)
    FN=dict(lw=FF,z=6.1); R_=lambda x0,x1,y0,y1,**k:rc(v,x0,x1,y0,y1,**k)
    def kursi(x,y): ax().add_patch(D.Circle(v.p(x,y),.45*v.sc,fill=False,ec='#aaa',lw=pw(TT),ls=(0,(2,1.6)),zorder=6)); ax().add_patch(D.Circle(v.p(x,y),.22*v.sc,fc='#dfe4ea',ec=INK,lw=pw(FF),zorder=6.2))
    with D.inset(365.3,209,555.7,441.7):
        # konteks
        R_(-2.9,W_,-1.3,H_+1.0,fc='#f7f6f3',ec='none',z=1); R_(-2.30,-.30,-1.3,H_+1.0,fc='#e4e9ee',lw=HH,z=1.1); pol(v.pts([(0,-1.3),(0,0),(XJ,DY),(W_,DY),(W_,-1.3)]),fc='#eeede9',ec='none',z=1.2); R_(W_,W_+.12,DY,H_+1.0,fc='#8b8b8b',lw=SS,z=5.9,layer='A-PAGAR')
        arus([v.p(-.80,-1.0),v.p(-.80,1.3)],C_MTR,lw=SS,ls=LS_MTR); arus([v.p(-1.80,H_+.6),v.p(-1.80,H_-1.8)],C_MTR,lw=SS,ls=LS_MTR)
        T(*v.p(-1.30,3.0),'LAJUR MOTOR 2,00',h=2.5,ha='center',rot=90,b=1); T(*v.p(-.8,1.75) if 0 else v.p(-1.08,-.3),'masuk',h=2.2,ha='center',rot=90); T(*v.p(-2.05,H_-.6),'keluar',h=2.2,ha='center',rot=90)
        R_(-.20,.20,-TP,0,fc=INK,lw=HH,z=6.3,layer='S-KOLOM'); ln([v.p(0,-TP),v.p(0,-1.3)],lw=BB,z=6.3); T(*v.p(.16,-.95),'pintu swing 1,08',h=2.2); T(*v.p(2.55,.62),'CORONG',h=2.5,ha='center',b=1); T(*v.p(2.55,.38),'(luar gerbang)',h=2.2,ha='center')
        ov=O.buffer(.60,join_style=2).intersection(box(-5,-5,W_,H_+5)); geom(M(ov),ec='#666',lw=HH,z=4.9,layer='A-ATAP') if 0 else ln([v.p(*c) for c in ov.exterior.coords],c='#777',lw=HH,ls=HID,z=4.9,layer='A-ATAP'); T(*v.p(.75,H_+.30),'overstek dak 60',h=2.2,ha='center')
        R_(-.30,0,P1[0]-.15,P1[1]+.15,fc='white',lw=FF,z=5.5)
        # lantai
        RP=I_.intersection(box(-1,-1,W_+1,yA)); RI=I_.intersection(box(-1,yB,W_+1,H_+1)); geom(M(RP),fc='#dfe8f3',ec='none',z=5); geom(M(RI),fc='#f4ecd9',ec='none',z=5)
        gr=[LineString([v.p(x,-1),v.p(x,H_+1)]) for x in np.arange(WIX+.6,EIX,.6)]+[LineString([v.p(-1,y),v.p(W_+1,y)]) for y in np.arange(.6,HI,.6)]
        for g in (RP,RI): segs(_cl([list(l.coords) for l in gr],M(g)),'white',FF,5.05,'A-LANTAI')
        # dinding - bukaan
        cs=lambda a,b:Polygon([sp(a,-.02),sp(b,-.02),sp(b,t+.02),sp(a,t+.02)]); C=[box(-.01,a,t+.01,b) for a,b in (J2,P1,J3)]+[box(J5[0],H_-t-.01,J5[1],H_+.01),cs(*J1),cs(*J6)]
        for g in (O.difference(I_).difference(unary_union(C)),box(WIX,yA,EIX,yB).difference(box(P2[0],yA-.01,P2[1],yB+.01))): hat(M(g),45,1.4,'#8d7a52',TT,layer='HATCH-DINDING',fc=C_BRK,z=6); geom(M(g),lw=BB,z=6.3,layer='A-DINDING')
        cp=list(O.exterior.coords)[:-1]
        for i,(x,y) in enumerate(cp+[(0,YM),(W_,YM)]): h=.1 if i>=len(cp) else .2; geom(M(O.intersection(box(x-.2,y-h,x+.2,y+h))),fc='#3b3b3b',lw=HH,z=6.5,layer='S-KOLOM')
        with CADL.layer('A-JENDELA'):
            for a,b in (J2,J3): R_(0,t,a,b,fc='white',lw=SS,z=6.4); [ln([v.p(x,a),v.p(x,b)],c=BLU,lw=HH,z=6.45) for x in (t/3,2*t/3)]
            R_(J5[0],J5[1],H_-t,H_,fc='white',lw=SS,z=6.4); [ln([v.p(J5[0],H_-x),v.p(J5[1],H_-x)],c=BLU,lw=HH,z=6.45) for x in (t/3,2*t/3)]
            for a,b in (J1,J6): pol(v.pts([sp(a),sp(b),sp(b,t),sp(a,t)]),fc='white',lw=SS,z=6.4); [ln([v.p(*sp(a,o)),v.p(*sp(b,o))],c=BLU,lw=HH,z=6.45) for o in (t/3,2*t/3)]
            ln([v.p(*sp(sum(J1)/2)),v.p(*sp(sum(J1)/2,t))],lw=SS,z=6.46)
        with CADL.layer('A-PINTU'):
            ln([v.p(t,P1[1]),v.p(t+.9,P1[1])],lw=BB,z=6.6); ln([v.p(t+.9*math.cos(a),P1[1]+.9*math.sin(a)) for a in np.linspace(-math.pi/2,0,18)],lw=HH,z=6.5); ln([v.p(P2[0],yA),v.p(P2[0],yA-.9)],lw=BB,z=6.6); ln([v.p(P2[0]+.9*math.cos(a),yA+.9*math.sin(a)) for a in np.linspace(-math.pi/2,0,18)],lw=HH,z=6.5)
        # perabot
        with CADL.layer('A-PERABOT'):
            R_(WIX,WIX+.60,yd0,yd1,**FN); ln([v.p(WIX+.45,yd0),v.p(WIX+.45,yd1)],lw=HH,z=6.15); kursi(WIX+1.0,(yd0+yd1)/2); yc0=DY+t+.15; R_(EIX-.60,EIX,yc0,yc0+1.20,**FN); [R_(EIX-.14,EIX-.06,yc0+.12+k*.36,yc0+.40+k*.36,fc='#3b3b3b',lw=HH,z=6.2) for k in range(3)]; kursi(EIX-1.0,yc0+.60)
            rk0,rk1=P2[1]+.15,EIX-.05; R_(rk0,rk1,yA-.30,yA,**FN); ax().add_patch(D.Circle(v.p(WIX+.20,P1[0]-.35),.10*v.sc,fc='#c94b3b',ec=INK,lw=pw(HH),zorder=6.2)); bx0,bx1,by0,by1=EIX-.90,EIX,HI-2.0,HI; R_(bx0,bx1,by0,by1,**FN); R_(bx0+.08,bx1-.08,by1-.50,by1-.08,fc='#f4f6f8',lw=HH,z=6.15); ln([v.p(bx0,by1-.62),v.p(bx1,by1-.62)],lw=HH,z=6.15)
            R_(bx0-.45,bx0,by1-.45,by1,**FN); R_(WIX,WIX+1.20,HI-.45,HI,**FN); [ln([v.p(WIX+.4*i,HI-.45),v.p(WIX+.4*i,HI)],lw=HH,z=6.15) for i in (1,2)]; R_(WIX,WIX+.50,J3[0],J3[1],**FN); kursi(WIX+.90,sum(J3)/2)
        # sirkulasi bebas
        ym=sum(P1)/2; W1=dict(c=BLU,lw=FF,ls=(0,(1.2,1.6)),z=6.7,hd=2.0); arus([v.p(-.9,ym),v.p(1.2,ym),v.p(1.9,ym+.3),v.p(1.9,yB+.6),v.p(1.6,sum(J3)/2)],**W1); arus([v.p(1.2,ym),v.p(WIX+1.0,(yd0+yd1)/2+.40)],**W1); arus([v.p(1.9,ym),v.p(EIX-1.0,yc0+1.0)],**W1)
        # teks
        BP,BI='#dfe8f3','#f4ecd9'; T(*v.p(1.50,3.36),'R. POS / JAGA',h=3.5,ha='center',b=1,bg=BP); T(*v.p(1.50,3.09),f'{RP.area:.1f} m², FL +0,20'.replace('.',','),h=2.5,ha='center',bg=BP); T(*v.p(1.62,HI-.78),'R. ISTIRAHAT',h=3.5,ha='center',b=1,bg=BI); T(*v.p(1.62,HI-1.05),f'{RI.area:.1f} m², FL +0,20'.replace('.',','),h=2.5,ha='center',bg=BI)
        T(*v.p(WIX+.22,(yd0+yd1)/2),'meja loket 60×180',h=2.2,ha='center',rot=90); T(*v.p(EIX-.36,yc0+.60),'CCTV 60×120',h=2.2,ha='center',rot=90); T(*v.p((rk0+rk1)/2,yA-.15),'rak HT/kunci',h=2.2,ha='center'); T(*v.p(WIX+.36,P1[0]-.36),'APAR',h=2.2)
        T(*v.p((bx0+bx1)/2,by0+.68),'kasur 90×200',h=2.2,ha='center',rot=90); T(*v.p(WIX+.60,HI-.22),'loker 3 pintu',h=2.2,ha='center',bg='white'); T(*v.p(WIX+.25,sum(J3)/2),'meja',h=2.2,ha='center',rot=90); T(*v.p(bx0-.225,by1-.22),'nakas',h=2.2,ha='center')
        def tag(x,y,s): a,b=v.p(x,y); pol([(a-4,b),(a-2.4,b+2.3),(a+2.4,b+2.3),(a+4,b),(a+2.4,b-2.3),(a-2.4,b-2.3)],fc='white',lw=FF,z=9,layer='A-TAG'); T(a,b,s,h=2.5,ha='center',va='center_baseline',b=1,z=9.2,layer='A-TAG')
        tag(-1.30 if 0 else .72,P1[0]-.02 if 0 else P1[1]-.30,'P1'); tag(sum(P2)/2,yB+.24,'P2'); tag(-1.02 if 0 else -.95,sum(J2)/2,'J2'); tag(-.95,sum(J3)/2,'J3'); tag(sum(J5)/2,H_+.30,'J5'); tag(*sp(sum(J1)/2,-.36),'J1'); tag(*sp(sum(J6)/2,-.36),'J6')
        # as + dimensi
        for t_,x in (('1',0),('2',W_)): cen([v.p(x,DY-.2 if x else -.2),v.p(x,H_+1.32)],z=4.8); bubble(v.p(x,0)[0],437.0,t_,r=3.9)
        for t_,y in (('A',DY),('B',YM),('C',H_)): cen([v.p(-2.72,y),v.p(W_+.3,y)],z=4.75); bubble(v.p(-2.92,0)[0],v.p(0,y)[1],t_,r=3.9)
        c_=lambda xs:[f'{(b-a)*100:.0f}' for a,b in zip(xs[:-1],xs[1:])]
        for xs,y in ((sorted([0,P2[0],P2[1],J5[0],J5[1],W_]),H_+.62),([0,W_],H_+.95)): dims(v,xs,y,txt=[t_ if b-a>.3 else '' for t_,a,b in zip(c_(xs),xs[:-1],xs[1:])],h=2.2)
        ys=sorted([0,yW0,J2[0],J2[1],P1[0],P1[1],YM,J3[0],J3[1],H_]); dims(v,ys,-.50,vert=True,txt=[t_ if b-a>.3 else '' for t_,a,b in zip(c_(ys),ys[:-1],ys[1:])],h=2.2)
        dims(v,[DY,YM,H_],W_+.55,vert=True,txt=c_([DY,YM,H_]),h=2.5,side=-1); dims(v,[0,DY,H_],W_+1.05,vert=True,txt=c_([0,DY,H_]),h=2.5,side=-1)
        ss=[0,J1[0],J1[1],J6[0],J6[1],L]
        for a,b,t_ in zip(ss[:-1],ss[1:],c_(ss)): dim(v.p(*sp(a,-.72)),v.p(*sp(b,-.72)),t_,h=2.2,side=-1)
        dim(v.p(XJ,DY-1.0),v.p(W_,DY-1.0),f'{(W_-XJ)*100:.0f}',h=2.2,side=-1)
    north(545,218,5,rot=UT,h=3.2)
    title(370,200.5,'3','POS JAGA','1 : 50',(20,2,1),note='ukuran cm')
def saluran_sumur():
    G=tapak(); x=[q for q in G['units'] if q.get('arsir') and G['sal_jeda'](q)[1]][0]; sj,si=G['sal_jeda'](x); B_=si['BOR']; k=10.0; uc=(x['u0']+x['u1'])/2; cx,cy=632.0,263.5
    m=lambda u,v:(cx+(uc-u)*k,cy+(v-B_.y)*k); WIN=box(x['u0']-1,B_.y-4,x['u1']+1,B_.y+4); M=lambda g:affinity.affine_transform(g,[-k,0,0,k,cx+uc*k,cy-B_.y*k]); GS_='#e6ecdf'
    F=lambda g,**kw:[geom(M(p),**kw) for p in _parts(g.intersection(WIN))]
    F(box(x['u0'],0,x['u1'],99),fc=GS_,ec='none',z=1)
    for g in G['fire_lane'](x):
        for p in _parts(g.intersection(WIN).difference(si['cover'].buffer(.02)).difference(si['pad'])):
            q=M(p); a,b,c,d=q.bounds; segs(_cl([[(a-1,y),(c+1,y)] for y in np.arange(b,d+1,2.5)]+[[(xx,b-1),(xx,d+1)] for xx in np.arange(a,c+1,2.5)],q),'#b9c6ac',TT,1.2,CADL.SKIP); _spec_net(q)
    for y in x and [z for z in G['units'] if not z.get('arsir') and z['blok']==x['blok']]:
        g=box(y['u0'],y['v0'],y['u1'],y['v1']).intersection(WIN)
        if g.is_empty: continue
        geom(M(g),fc='#f4f4f2',ec='none',z=3); hat(M(g),0,1.6,'#c9ced3',TT,z=3.1,layer='HATCH-ATAP'); c=M(g).centroid; T(c.x,c.y,f"A{y['no']}",h=4,ha='center',b=1,rot=90,bg='#f4f4f2'); e=y['u0'] if abs(y['u0']-x['u1'])<.1 else y['u1']; ln([m(e,B_.y-4),m(e,B_.y+4)],lw=XX,z=4)
    for g in sj: F(g,fc=C_H2O,lw=SS,z=2)
    F(si['cover'],fc='#eceef0',lw=MD,z=2.4)
    for p in _parts(si['cover'].intersection(WIN)): hat(M(p),90,.9,'#6d7680',TT,z=2.5,layer='HATCH-GRILL')
    e0=x['u0'] if si['side']=='T' else x['u1']-1.0; P=M(box(e0,si['v0'],e0+1,si['v1'])).exterior.coords; ln(list(P),c='#888',lw=HH,ls=HID,z=2.6)
    F(si['pad'],fc='#dfe8f3',ec=BLU,lw=MD,z=5); F(si['pad'].buffer(-.12,join_style=2),fc='none',ec=BLU,lw=HH,z=5.1); b=m(B_.x,B_.y); ax().add_patch(D.Circle(b,2.0,fc=BLU,ec=BLU,zorder=5.2)); segs([[(b[0]-5,b[1]),(b[0]+5,b[1])],[(b[0],b[1]-5),(b[0],b[1]+5)]],BLU,HH,5.25)
    pol(list(M(WIN).exterior.coords)[:-1],lw=SS,z=6)
    yt=B_.y+4.32; dim(m(x['u1'],yt),m(x['u1']-1,yt),'1,00'); dim(m(x['u1']-1,yt),m(x['u0']+1,yt),'jalur damkar 8,00 (tetap)'); dim(m(x['u0']+1,yt),m(x['u0'],yt),'1,00')
    en=si['uc2']-.5 if si['side']=='T' else si['uc2']+.5; off=abs(si['off']); s_=1 if si['side']=='T' else -1
    dim(m(B_.x,B_.y-4.0),m(x['u0'],B_.y-4.0),koma2(abs(B_.x-x['u0'])),off=-4.2,up=.6); dim(m(en,B_.y-4.0),m(x['u0'],B_.y-4.0),f'geser {koma2(off)}',off=-8.8,up=.6); dim(m(en+s_*1.7,si['v0']),m(en+s_*1.7,si['v1']),koma2(si['v1']-si['v0'])); None; dim(m(si['pad'].bounds[2],B_.y+.95),m(si['pad'].bounds[0],B_.y+.95),'1,20',up=.6)
    leads([(m(x['u0']+.5,B_.y+3.4),'saluran jeda api lebar 1,00'),(m(en+s_*.5,B_.y+1.0),'saluran dibelokkan 45°, jarak bebas 30 cm; tutup grill beton heavy duty, dapat dilalui damkar'),(m(B_.x-.25,B_.y+.2),'bak sumur 120×120 + tutup besi rata paving (sumur bor eksisting)'),(m(x['u0']+.45,B_.y-2.2),'saluran lama dibongkar')],703,312,268,w=44)
    # potongan U-ditch jalan akses 1:20
    v=V(790,243,50.0); soil(v.pts([(-.72,-.86),(.72,-.86),(.72,-.22),(-.72,-.22)]),z=3,depth=26); 
    for s in (-1,1): rc(v,min(s*.41,s*.72),max(s*.41,s*.72),-.10,0,fc='#dedcd6',lw=SS,z=4); segs([[v.p(s*q,-.10),v.p(s*q,0)] for q in (.51,.61)],INK,HH,4.1); sand(v.pts([(min(s*.41,s*.72),-.15),(max(s*.41,s*.72),-.15),(max(s*.41,s*.72),-.10),(min(s*.41,s*.72),-.10)]),z=4,sp=.7); rc(v,min(s*.41,s*.72),max(s*.41,s*.72),-.22,-.15,fc='#e3dccd',lw=HH,z=3.9)
    conc(v.pts([(-.40,-.70),(.40,-.70),(.40,0),(.30,0),(.30,-.60),(-.30,-.60),(-.30,0),(-.40,0)]),sp=1.7,lw=BB,z=5,seed=8); rc(v,-.30,.30,-.60,0,fc='white',ec='none',z=5.05); water(v.pts([(-.30,-.60),(.30,-.60),(.30,-.38),(-.30,-.38)]),z=5.1); rc(v,-.34,.34,-.05,0,fc='#cfd4d9',lw=SS,z=6); segs([[v.p(q,-.05),v.p(q,0)] for q in np.arange(-.30,.34,.04)],INK,HH,6.1)
    dim(v.p(-.40,.10),v.p(.40,.10),'0,80'); dim(v.p(-.30,-.80),v.p(.30,-.80),'0,60',up=.6) ; dim(v.p(-.56,-.60),v.p(-.56,0),'0,60',up=.6)
    T(754,274,'U-DITCH JALAN AKSES 1 : 20',h=2.5,b=1); T(754,269.6,'60×60 + dinding, grill heavy duty,',h=2.5); T(754,265.4,'crown jalan 2 %; tebal dasar (asumsi)',h=2.5)
    title(561,200.5,'5','SALURAN BELOK SUMUR','1 : 100',(10,4,1),note='jeda api A7–A8, meter')
koma2=lambda q:fm(q,2)
UT=0.0                          # arah utara di kertas, dihitung dari sumbu lokal tapak
def _spec_net(g): CADL.spec_patch(ax(),list(g.exterior.coords)[:-1],dict(layer='HATCH-GRASSBLOCK',pat='NET',sp=2.5,c='#b9c6ac'),1.2)
def batu(P,ukur,seed,fc,ec='#7b7467',z=5.2,celah=.28,bulat=.35):
    """batu pecah/kerikil dari sel Voronoi yang disusutkan."""
    import shapely
    g=_sh(P); x0,y0,x1,y1=g.bounds; r=np.random.default_rng(seed); n=int((x1-x0)*(y1-y0)/ukur**2*1.25)+4; pt=shapely.MultiPoint(np.c_[r.uniform(x0-ukur,x1+ukur,n),r.uniform(y0-ukur,y1+ukur,n)]); out=[]
    for c in shapely.voronoi_polygons(pt).geoms:
        q=c.intersection(g).buffer(-celah-bulat).buffer(bulat,3)
        if q.geom_type=='Polygon' and q.area>.12: out.append(q)
    import matplotlib.colors as mc; b=np.array(mc.to_rgb(fc)); cs=[mc.to_hex(np.clip(b*(.93+.12*r.random()),0,1)) for _ in out]
    polys([list(q.exterior.coords)[:-1] for q in out],cs,ec,TT,z,'HATCH-BATU')            # batu asli ikut ke DXF (pola GRAVEL terlalu rapat di skala ini)
def perkerasan():
    """potongan 1:10 dengan muka atas miring (proyeksi kabinet), susunan lapis dari make.py (MAT=paving)."""
    S_=[('PAVING K-450 (TRUK)',[('paving heavy duty K-450 t 10, interlock','pav',.10),('pasir urug t 5','sand',.05),('base kelas A t 25','base',.25),('sirtu dipadatkan t 20','sirtu',.20)]),('PAVING K-350 (KARYAWAN)',[('paving K-350 t 8','pav',.08),('pasir urug t 5','sand',.05),('base kelas A t 20','base',.20),('sirtu t 15','sirtu',.15)]),
        ('PAVING K-300 (PEDESTRIAN)',[('paving K-300 t 6','pav',.06),('pasir urug t 5','sand',.05),('sirtu dipadatkan t 15','sirtu',.15)]),('GRASS BLOCK (DAMKAR, PARKIR)',[('grass block K-300 t 10 + rumput','gb',.10),('pasir t 5','sand',.05),('base kelas A t 20','base',.20)])]
    WD,DP,k=.80,.50,100.0; dx,dy=44.0,32.0
    for i,(nm,lay) in enumerate(S_):
        x0=365+i*116.5; ox,oy=x0+11,162.0; f=lambda a,e:(ox+a*k,oy+e*k); tp=lambda a,d,e=0:(ox+a*k+d*dx,oy+e*k+d*dy); sd=lambda d,e:(ox+WD*k+d*dx,oy+e*k+d*dy)
        key((x0+6.5,186),i+1,r=3.2,h=3.2,fc='#fff6dd'); T(x0+12,186,nm,h=3.5,b=1)
        if i: ln([(x0,50),(x0,192)],lw=TT,c='#999',z=20)
        # muka atas
        gt=box(0,0,WD,DP); L=[]
        if lay[0][1]=='pav':
            geom(affinity.affine_transform(gt,[k,dx,0,dy,ox,oy]),fc='#e2e0da',ec='none',z=4,layer='HATCH-PAVING'); u=.105
            if i==0:
                for a in range(-14,20):
                    for b in range(-8,9):
                        X,Y=a+2*b,a-2*b
                        for r_ in ((0,0,2,1),(0,1,1,3)): L.append(box((X+r_[0])*u,(Y+r_[1])*u,(X+r_[2])*u,(Y+r_[3])*u))
            else:
                for r_ in range(7):
                    for c in range(-1,6): L.append(box(c*.21+(r_%2)*.105,r_*.105,c*.21+(r_%2)*.105+.21,r_*.105+.105))
            rg=np.random.default_rng(i); Q=[]; Cc=[]
            for q in L:
                q=q.buffer(-.003).intersection(gt)
                if q.geom_type=='Polygon' and q.area>1e-4: Q.append([tp(*c) for c in list(q.exterior.coords)[:-1]]); Cc.append(['#eceae5','#e4e2dc','#dedcd5','#e8e5de'][int(rg.integers(0,4))])
            polys(Q,Cc,'#8f8c84',TT,4.1,'A-PAVING')
        else:
            geom(affinity.affine_transform(gt,[k,dx,0,dy,ox,oy]),fc='#dcdcd6',ec='none',z=4,layer='HATCH-PAVING'); Q=[]; Rm=[]; rg=np.random.default_rng(4)
            for a in np.arange(.03,WD-.05,.15):
                for d in np.arange(.03,DP-.05,.15):
                    q=box(a,d,min(a+.09,WD),min(d+.09,DP)); Q.append([tp(*c) for c in list(q.exterior.coords)[:-1]])
                    for _ in range(9): p=tp(a+rg.uniform(0,.09),d+rg.uniform(0,.09)); Rm.append([p,(p[0]+rg.uniform(-1,1),p[1]+rg.uniform(1.4,3.2))])
            polys(Q,'#c9d8b8','#7f9170',TT,4.1,'A-PAVING'); segs(Rm,'#6f8a55',HH,7.5,'A-RUMPUT')
        # lapis
        z=0; B=[0]
        for j,(t_,kd,th) in enumerate(lay):
            P=[f(0,-z-th),f(WD,-z-th),f(WD,-z),f(0,-z)]; Sd=[sd(0,-z-th),sd(DP,-z-th),sd(DP,-z),sd(0,-z)]
            if kd=='pav':
                Lp=[0]+list(np.arange(.105 if i==0 else .105,WD,.105 if i==0 else .21))+[WD]; 
                for a,b in zip(Lp[:-1],Lp[1:]): c=.006; pol([f(a+.002,-z-th),f(b-.002,-z-th),f(b-.002,-z-c),f(b-.002-c,-z),f(a+.002+c,-z),f(a+.002,-z-c)],fc='#dcdad3',lw=SS,z=5,layer='A-PAVING')
                Ls=list(np.arange(0,DP+.001,.105)); [pol([sd(a+.002,-z-th),sd(min(b,DP)-.002,-z-th),sd(min(b,DP)-.002,-z),sd(a+.002,-z)],fc='#c6c4bc',lw=FF,z=5,layer='A-PAVING') for a,b in zip(Ls[:-1],Ls[1:])]
            elif kd=='gb':
                rc_=lambda a,b,fc,zz,lw=SS:pol([f(a,-z-th),f(b,-z-th),f(b,-z),f(a,-z)],fc=fc,lw=lw,z=zz,layer='A-PAVING'); rc_(0,WD,'#d9d8d2',5)
                for a in np.arange(.03,WD-.05,.15): pol([f(a,-z-th),f(a+.09,-z-th),f(a+.075,-z),f(a+.015,-z)] if 0 else [f(a,-z-th),f(min(a+.09,WD),-z-th),f(min(a+.09,WD),-z-.012),f(a,-z-.012)],fc='#b39a78',lw=FF,z=5.1,layer='A-PAVING'); segs([[f(a+q,-z-.012),(f(a+q,0)[0]+w,f(a+q,0)[1]+h_)] for q,w,h_ in ((.01,-.8,2.6),(.03,.4,3.4),(.05,-.3,3.0),(.07,.8,2.5))],'#6f8a55',FF,7.6,'A-RUMPUT')
                pol(Sd,fc='#c6c4bc',lw=FF,z=5,layer='A-PAVING')
            elif kd=='sand': sand(P,z=5,sp=.9,fc='#f0e2c0',seed=i+3); pol(P,lw=FF,z=5.5); sand(Sd,z=5,sp=1.0,fc='#dfcfaa',seed=i+9); pol(Sd,lw=HH,z=5.5)
            else:
                f1,f2,uk=('#d8d6d1','#bdbab3',4.0) if kd=='base' else ('#dccdb4','#c2b194',2.6)
                pol(P,fc='#b7b2a8' if kd=='base' else '#c4b393',ec='none',z=5,layer='HATCH-ISIAN'); batu(P,uk,i*7+j,f1,z=5.1,bulat=.35 if kd=='base' else .7,celah=.22); pol(P,lw=SS,z=5.5); pol(Sd,fc='#9f9a90' if kd=='base' else '#ab9a7a',ec='none',z=5,layer='HATCH-ISIAN'); batu(Sd,uk*.85,i*7+j+50,f2,z=5.1,bulat=.3,celah=.2); pol(Sd,lw=HH,z=5.5)
            key(f(WD-.045,-z-th/2),j+1,r=2.2 if th>.045 else 2.0,h=2.2); z+=th; B.append(-z)
        soil([f(0,-z-.09),f(WD,-z-.09),f(WD,-z),f(0,-z)],z=4,bands=3,depth=8); pol([sd(0,-z-.09),sd(DP,-z-.09),sd(DP,-z),sd(0,-z)],fc='#efe6d8',ec='none',z=4,layer='HATCH-ISIAN'); ln([f(0,-z),f(WD,-z)],lw=BB,z=6); ln([f(0,0),f(WD,0)],lw=BB,z=6); ln([tp(0,0),tp(0,DP),tp(WD,DP),tp(WD,0)],lw=SS,z=6)
        for a,b in zip(B[:-1],B[1:]): dim((x0+6.5,oy+b*k),(x0+6.5,oy+a*k),f'{(a-b)*100:.0f}',h=2.5,up=.5)
        klist(x0+11,oy-z*k-11.5,[t_+' cm' if t_[-1].isdigit() else t_.replace(',',' cm,',1) if ', interlock' in t_ else t_.replace(' +',' cm +') for t_,_,_ in lay],100,lh=4.3,gap=.15,r=2.0)
    title(370,59,'6','POTONGAN PERKERASAN','1 : 10',(100,.5,.1) if 0 else None,note='tebal cm; muka atas miring 45°, pola indikatif; tanah dasar dipadatkan 95 % SPD per 20 cm, CBR ≥ 6 %')
def ARS07():
    global UT; G=tapak(); UT=math.degrees(math.atan2(-float(G['ux'][1]),float(G['vy'][1]))); print('utara',round(UT,2)); begin('ARS-07'); panel(20,442,831,584); panel(20,50,365,442); panel(365,192,556,442); panel(556,324,831,442); panel(556,192,831,324); panel(365,50,831,192)
    tampak_gerbang(); denah_gerbang(); denah_pos(); saluran_sumur(); perkerasan()
    y=table(562,438,'JADWAL PINTU & JENDELA POS',[('Kode','Jenis dan ukuran (cm)','Letak'),('P1','pintu aluminium 90×210 + closer','dinding barat, dari lajur motor, trap +0,10'),('P2','pintu HPL 90×210','sekat pos dan istirahat'),('J1','jendela kaca geser 2 panel 120×120','dinding miring, hadap gerbang dan swing'),('J2','jendela loket geser 150×110','dinding barat, hadap lajur motor'),('J3','jendela geser 90×120','dinding barat, di atas meja'),('J5','jendela nako 90×60','dinding utara, di atas kasur'),('J6','jendela kaca mati 112×120','dinding miring, pantau corong dan jembatan')],[14,108,141],rh=7.0)
    notes(562,y-3,None,['Muka barat pos = as gerbang; dinding timur menempel tembok pagar batas. Dinding bata ringan 15 cm jadi, kolom 20/20, lantai granit 60×60.','Finishing: plester-aci, cat emulsi; plafon gypsum +3,00; dak beton t 12 + waterproofing, overstek 60. Tanpa WC dan AC; ventilasi silang J3–J5.','Truk dan mobil: jembatan 18,66, corong 4,00 (lurus 1,00 + miring 3,00), pintu geser 11,08, jalan akses 16,00. Mobil: lorong 6,00, parkir, lalu keluar lewat drop-off dan jalur keluar 6,00.','Motor: swing 1,08, loket J2, lorong parkir timur 1,50 searah atau blok selatan 2,50 dua arah. Semua pintu dan jalur bebas ≥ 90 cm (garis titik biru).','Geometri = ARS-01 (terkunci). Bertanda (konsep) = usulan rupa dari web 3D, belum disetujui.'],263,lh=4.3,gap=1.7)
    finish('ARS-07')

if __name__=='__main__':
    F={k:globals().get(k.replace('-','')) for k in JUD}
    for w in (sys.argv[1:] or list(JUD)): F[w]()
