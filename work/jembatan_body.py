import textwrap
FL,FD,FN=3.7,3.4,3.9            # font label / dim / catatan
def labels_col(items,xcol,ytop,ybot,fs=FL,wrap=38,ha='left'):
    """items: list of (titik_kertas, teks); leader ke kolom label dengan slot rata."""
    n=len(items); ys=np.linspace(ytop,ybot,n) if n>1 else [ytop]
    order=sorted(range(n),key=lambda i:-items[i][0][1])
    for slot,i in zip(ys,order):
        p,t=items[i]; t='\n'.join(textwrap.wrap(t,wrap))
        lead(p,(xcol,slot),t,fs=fs,ha=ha)

# ================= 1. TAMPAK ATAS 1:100 =================
vA=V(25+5.6*10,440,10.0)
plan_base(vA); deck_outline(vA)
for sg in (-1,1):
    yy=sg*(JWd/2-0.10); line([vA.p(XW+0.05,yy),vA.p(XE-FRr,yy)],lw=PEN['m'],z=7)
    for xp in POSTX[:-1]+[XE-FRr]: ax.add_patch(Circle(vA.p(xp,yy),0.45,fc=INK,ec=INK,zorder=7.1))
for xx in (XW,XE): line([vA.p(xx,-JWd/2),vA.p(xx,JWd/2)],lw=PEN['s'],z=7)
txt(*vA.p(1.35,2.5),'LANTAI JEMBATAN\nbeton t = 40 cm\nmuka +0,40',fs=FL,z=7.5)
cutmark(vA,(-5.2,GIR[6]),(6.2,GIR[6]),'A','u'); cutmark(vA,(1.35,-11.9),(1.35,11.9),'B','r')
chain(vA,[XW,0.0,RIV,XE],-12.0,t_off=-3,fs=FD); dim(vA.p(XW,-12.0),vA.p(XE,-12.0),'5,00',off=-8,fs=FD)
dim(vA.p(XE+0.8,-JWd/2),vA.p(XE+0.8,JWd/2),'18,66',off=3,fs=FD); dim(vA.p(XE+1.7,-JWd/2-FRr),vA.p(XE+1.7,JWd/2+FRr),'20,66 di tepi jalan raya',off=3.5,fs=FD)
for sg in (-1,1): txt(*vA.p(XE-0.25,sg*(JWd/2+1.75)),'R1',fs=FD,z=8)
nx_,ny_=vA.p(6.0,9.3); ax.annotate('',xy=(nx_,ny_+7),xytext=(nx_,ny_),arrowprops=dict(arrowstyle='-|>',lw=PEN['s'],color=INK),zorder=9); txt(nx_,ny_+9.5,'U',fs=5.5,weight='bold',bg=False)
labels_col([(vA.p(XW+0.6,JWd/2-0.10),'railing pipa Ø3" 3 baris h 1,20'),(vA.p(-0.06,10.8),'pagar tembok batas (berimpit tepi sungai)')],vA.p(-5.4,0)[0],vA.p(0,7.5)[1],vA.p(0,4.0)[1],wrap=22,fs=3.4)
ptitle(26,300,'1','TAMPAK ATAS JEMBATAN','1 : 100')

# ================= 2. DENAH STRUKTUR 1:100 =================
vB=V(155+5.6*10,440,10.0)
plan_base(vB); deck_outline(vB,dashed=True)
for xo,sg,sd in ((XW,1,11),(XE,-1,21)):
    xp=PILE(xo,sg)
    rect(vB,xp-0.75,xp+0.75,-ABL/2,ABL/2,fc='none',ec=INK,lw=PEN['hh'],ls=(0,(3,1.5)),z=5)
    P=[(min(xo,xo+sg*TOPW),-ABL/2),(max(xo,xo+sg*TOPW),-ABL/2),(max(xo,xo+sg*TOPW),ABL/2),(min(xo,xo+sg*TOPW),ABL/2)]
    h_concrete(vB.pts(P),seed=sd,sp=1.0)
    for yy in GIR:
        ax.add_patch(Circle(vB.p(xp,yy),1.5,fill=False,ec=INK,lw=PEN['s'],zorder=6.2))
for yy in GIR: rect(vB,XW+0.05,XE-0.05,yy-0.10,yy+0.10,fc=STEEL,ec=INK,lw=PEN['hh'],z=6.6)
for xx in (PILE(XW,1),(XW+XE)/2,PILE(XE,-1)):
    for a_,b_ in zip(GIR[:-1],GIR[1:]): line([vB.p(xx,a_+0.10),vB.p(xx,b_-0.10)],c=STEEL,lw=PEN['s'],z=6.5,ls=(0,(3,1.2)))
chain(vB,GIR,XE+0.8,t_off=3,fs=3.0,vert=True)
chain(vB,[XW,PILE(XW,1),PILE(XE,-1),XE],-12.0,t_off=-3,fs=FD); dim(vB.p(XW,-12.0),vB.p(XE,-12.0),'5,00',off=-8,fs=FD)
cutmark(vB,(-5.2,GIR[6]),(6.2,GIR[6]),'A','u'); cutmark(vB,(1.35,-11.9),(1.35,11.9),'B','r')
labels_col([(vB.p(XW+0.7,GIR[8]),'WF 400×200×8×13, 10 bh @2,00, L 4,90'),(vB.p(PILE(XW,1),GIR[1]),'strauss Ø30 H 8 m, 10 bh / abutmen'),
            (vB.p((XW+XE)/2,(GIR[3]+GIR[4])/2),'diafragma C150 [STD] di tumpuan + tengah'),(vB.p(XW+0.25,-5.0),'balok kepala 50×40'),
            (vB.p(PILE(XW,1)-0.7,-7.0),'pondasi plat 1,50×0,40×18,00 (putus-putus)')],vB.p(-5.4,0)[0],vB.p(0,8.0)[1],vB.p(0,-9.5)[1],wrap=20,fs=3.4)
ptitle(156,300,'2','DENAH STRUKTUR JEMBATAN','1 : 100')

# ================= 3. POTONGAN A-A 1:50 =================
vC=V(388+3.0*20,530,20.0,brk=(-3.6,-10.3))
EB=E_DK-0.30
h_earth(vC.pts([(-3.0,E_FB-0.5),(XW-0.30,E_FB-0.5),(XW-0.30,EB),(-3.0,EB)]))
h_earth(vC.pts([(XE+0.30,E_FB-0.5),(6.0,E_FB-0.5),(6.0,EB),(XE+0.30,EB)]))
bank=[(XW+TOPW+0.05,E_BK),(0.0,E_BED+0.2),(0.25,E_BED),(RIV-0.25,E_BED),(RIV,E_BED+0.2),(XE-TOPW-0.05,E_BK)]
h_earth(vC.pts([(XW+0.80,E_FB-0.5),(XW+0.80,E_FT)]+bank+[(XE-0.80,E_FT),(XE-0.80,E_FB-0.5)]))
h_water(vC.pts([(0.12,E_WTR),(RIV-0.12,E_WTR),(RIV-0.25,E_BED),(0.25,E_BED)]),z=4.7)
line([vC.p(0.1,E_WTR),vC.p(RIV-0.1,E_WTR)],c=BLU,lw=PEN['s'],z=4.8)
txt(*vC.p(RIV/2,E_WTR+0.22),'m.a. normal (asumsi)',fs=3.1,color=BLU,bg=False)
txt(*vC.p(RIV/2,E_BED-0.30),'dasar sungai ±-2,00 (asumsi) • lebar 2,70',fs=3.1,bg=False)
for xo,sg,sd in ((XW,1,31),(XE,-1,41)): abut_sec(vC,xo,sg,sd)
for xo,sg in ((XW,1),(XE,-1)):
    xa,xb=(xo-3.0,xo) if sg==1 else (xo,xo+3.0)
    h_concrete(vC.pts([(xa,E_DK-0.30),(xb,E_DK-0.30),(xb,E_DK-0.10),(xa,E_DK-0.10)]),seed=50+sg,sp=1.0)
    rect(vC,xa,xb,E_DK-0.10,E_DK,fc='#d9d9d9',ec=INK,lw=PEN['hh'],z=5.3)
h_concrete(vC.pts([(XW+0.27,E_GT),(XE-0.27,E_GT),(XE-0.27,E_DK),(XW+0.27,E_DK)]),seed=61,sp=1.4)
for e in (E_GT+0.05,E_DK-0.05): line([vC.p(XW+0.32,e),vC.p(XE-0.32,e)],c=STEEL,lw=PEN['s'],z=5.8)
for xx in np.arange(XW+0.40,XE-0.30,0.15):
    for e in (E_GT+0.07,E_DK-0.07): ax.add_patch(Circle(vC.p(xx,e),0.35,fc=STEEL,ec='none',zorder=5.9))
rect(vC,XW+0.05,XE-0.05,E_GB,E_GT,fc='#f6d5d0',ec=STEEL,lw=PEN['s'],z=6.0)
for e in (E_GT-0.013,E_GB+0.013): line([vC.p(XW+0.05,e),vC.p(XE-0.05,e)],c=STEEL,lw=PEN['hh'],z=6.05)
for xb in (PILE(XW,1),PILE(XE,-1),(XW+XE)/2): rect(vC,xb-0.005,xb+0.005,E_GB+0.013,E_GT-0.013,fc=STEEL,ec=STEEL,lw=0.2,z=6.1)
for xx in np.arange(XW+0.20,XE-0.15,0.20): line([vC.p(xx,E_GT),vC.p(xx,E_GT+0.10)],c=STEEL,lw=PEN['s'],z=6.1)
for xx in (XW+0.25,XE-0.25): line([vC.p(xx+0.01,E_GT),vC.p(xx+0.01,E_DK)],c=INK,lw=PEN['m'],z=6.2)
for xp in POSTX:
    rect(vC,xp-0.038,xp+0.038,E_DK,E_DK+1.20,fc='white',ec=INK,lw=PEN['hh'],z=5.1); rect(vC,xp-0.10,xp+0.10,E_DK,E_DK+0.01,fc=INK,ec=INK,lw=0.2,z=5.15)
for e in (E_DK+0.40,E_DK+0.80,E_DK+1.20): rect(vC,XW+0.10,XE-0.10,e-0.038,e+0.038,fc='white',ec=INK,lw=PEN['hh'],z=5.05)
for e,t in ((E_DK+1.20,'+1,60'),(E_DK,'+0,40'),(E_GT,'±0,00'),(E_GB,'-0,40'),(E_BK,'-0,85'),(E_FT,'-2,50'),(E_FB,'-2,90'),(E_PB,'-10,90')):
    level(vC.p(6.05,e)[0],vC.y(e),t,fs=3.4)
chain(vC,[E_DK+1.20,E_DK,E_GT,E_GB,E_BK,E_FT,E_FB],5.55,t_off=0,fs=3.0,vert=True)
dim(vC.p(5.55,E_FB),vC.p(5.55,E_PB),'8,00 (tiang)',off=0,fs=3.0)
chain(vC,[XW,XW+TOPW,XE-TOPW,XE],E_PB-0.55,fs=FD)
dim(vC.p(PILE(XW,1),E_PB-1.05),vC.p(PILE(XE,-1),E_PB-1.05),'4,50 tumpuan c/c',off=0,fs=FD)
dim(vC.p(XW,E_PB-1.55),vC.p(XE,E_PB-1.55),'5,00',off=0,fs=FD)
labels_col([(vC.p(XW+0.9,E_DK+1.20),'railing pipa Ø3" (76,3×3,2) 3 baris h 1,20 galvanis'),
            (vC.p(-1.9,E_DK-0.20),'pelat injak 3,00×0,20 [STD] + perkerasan'),
            (vC.p(XW+1.2,E_DK-0.10),'lantai beton fc\' 25 t 40, D16-150 ganda 2 arah'),
            (vC.p(XW+1.6,E_GB+0.20),'WF 400×200×8×13 komposit, stud Ø19 2 baris @200'),
            (vC.p(XW+0.27,E_DK-0.2),'siar muai 30 mm (detail 10)'),
            (vC.p(XW+0.15,E_CAP-0.15),'balok kepala 50×40 + dinding kepala t 25 [STD]'),
            (vC.p(XW+0.25,-1.6),'pas. batu kali 1pc:4ps + kolom 25×25 4D16 di tiap gelagar'),
            (vC.p(XW+0.65,-1.30),'suling-suling PVC Ø2" @1,00'),
            (vC.p(XW-0.4,E_FT-0.2),'pondasi plat 1,50×0,40×18,00'),
            (vC.p(PILE(XW,1),-3.2),'strauss Ø30 H 8 m, 6D12 + spiral Ø10')],303,566,446,wrap=30,fs=3.5)
ptitle(388,402,'3','POTONGAN A-A (memanjang)','1 : 50')

# ================= 4. POTONGAN B-B 1:100 =================
vD=V(28+10.9*10,262,10.0,brk=(-3.6,-10.3))
h_earth(vD.pts([(-10.8,E_FB-0.5),(10.8,E_FB-0.5),(10.8,E_BED),(-10.8,E_BED)]),sp=1.4)
h_water(vD.pts([(-10.8,E_BED),(10.8,E_BED),(10.8,E_WTR),(-10.8,E_WTR)]),z=4.45)
rect(vD,-ABL/2,ABL/2,E_FT,E_BK,fc='#f4f1ea',ec='#777',lw=PEN['hh'],z=4.6,ls=(0,(3,1.5)))
rect(vD,-ABL/2,ABL/2,E_FB,E_FT,fc='none',ec='#777',lw=PEN['hh'],z=4.6,ls=(0,(3,1.5)))
for yy in GIR:
    for (e0,e1) in ((E_FB,vD.brk[0]),(vD.brk[1],E_PB)): rect(vD,yy-0.15,yy+0.15,e1,e0,fc='none',ec='#777',lw=PEN['hh'],ls=(0,(3,1.5)),z=4.65)
brkmark(vD,-10.8,10.8,vD.brk[0]); brkmark(vD,-10.8,10.8,vD.brk[1]+0.0001)
h_concrete(vD.pts([(-JWd/2,E_GT),(JWd/2,E_GT),(JWd/2,E_DK),(-JWd/2,E_DK)]),seed=71,sp=1.2)
for yy in GIR: wf_sec(vD.p(yy,0)[0],vD.y(E_GT),vD.sc,fc=STEEL)
for a_,b_ in zip(GIR[:-1],GIR[1:]): rect(vD,a_+0.10,b_-0.10,-0.30,-0.15,fc='none',ec=STEEL,lw=PEN['hh'],z=6.8)
for sg in (-1,1):
    yy=sg*(JWd/2-0.10); rect(vD,yy-0.038,yy+0.038,E_DK,E_DK+1.20,fc=INK,ec=INK,lw=0.2,z=7)
    for e in (E_DK+0.40,E_DK+0.80,E_DK+1.20): ax.add_patch(Circle(vD.p(yy,e),0.38,fc='white',ec=INK,lw=PEN['hh'],zorder=7.1))
for e,t in ((E_DK+1.20,'+1,60'),(E_DK,'+0,40'),(E_GB,'-0,40'),(E_FT,'-2,50'),(E_FB,'-2,90'),(E_PB,'-10,90')): level(vD.p(10.95,e)[0],vD.y(e),t,fs=3.2)
chain(vD,[-JWd/2]+GIR+[JWd/2],E_PB-0.6,fs=2.9)
dim(vD.p(-JWd/2,E_PB-1.3),vD.p(JWd/2,E_PB-1.3),'18,66 (lebar lantai)',off=0,fs=FD)
labels_col([(vD.p(GIR[1],-0.22),'diafragma C150×65×20×3,2 [STD]'),(vD.p(-4.0,-1.6),'muka abutmen (tampak, di belakang)')],vD.p(-10.7,0)[0],vD.y(1.3),vD.y(-1.1),wrap=40,fs=3.3)
ptitle(26,196,'4','POTONGAN B-B (melintang tengah bentang)','1 : 100')

# ================= 5. DETAIL RAILING 1:20 =================
vG=V(30+0.12*50,104,50.0)
h_concrete(vG.pts([(-0.10,-0.20),(2.0,-0.20),(2.0,0),(-0.10,0)]),seed=95,sp=1.4)
for xp in (0.0,1.633):
    rect(vG,xp-0.038,xp+0.038,0.01,1.20,fc='white',ec=INK,lw=PEN['s'],z=6); rect(vG,xp-0.10,xp+0.10,0.0,0.01,fc=INK,ec=INK,lw=0.2,z=6.1)
    for dx in (-0.07,0.07): line([vG.p(xp+dx,0.02),vG.p(xp+dx,-0.18)],c=INK,lw=PEN['s'],ls=(0,(2,1)),z=6.2)
for e in (0.40,0.80,1.20): rect(vG,-0.05,1.98,e-0.038,e+0.038,fc='white',ec=INK,lw=PEN['s'],z=5.9)
chain(vG,[0.0,0.40,0.80,1.20],2.10,fs=3.0,vert=True); dim(vG.p(0,-0.32),vG.p(1.633,-0.32),'±1,63 (4 tiang / sisi)',off=0,fs=3.0)
lead(vG.p(0.5,1.238),(vG.p(0.15,1.45)[0],vG.p(0.15,1.45)[1]),'tiang & 3 pipa Ø3" (76,3×3,2) galvanis + cat',fs=3.3)
lead(vG.p(0.08,0.005),(vG.p(0.62,-0.48)[0],vG.p(0.62,-0.48)[1]),'base plate 200×200×10 + 4 angkur M16 L300',fs=3.3)
ptitle(26,66,'5','DETAIL RAILING','1 : 20')

# ================= 6. DETAIL STRAUSS & PONDASI PLAT 1:20 =================
vH=V(205,305,50.0,brk=(-3.5,-10.3))
h_earth(vH.pts([(-0.95,E_PB-0.2),(0.95,E_PB-0.2),(0.95,E_FT+0.25),(-0.95,E_FT+0.25)]),sp=1.6)
h_concrete(vH.pts([(-0.75,E_FB),(0.75,E_FB),(0.75,E_FT),(-0.75,E_FT)]),seed=97,sp=1.6)
for e in (E_FB+0.07,E_FT-0.05): line([vH.p(-0.70,e),vH.p(0.70,e)],c=STEEL,lw=PEN['s'],z=6.3)
for xx in np.arange(-0.675,0.7,0.15): ax.add_patch(Circle(vH.p(xx,E_FB+0.085),0.5,fc=STEEL,ec='none',zorder=6.4))
for (e0,e1) in ((E_FB+0.10,vH.brk[0]),(vH.brk[1],E_PB)):
    rect(vH,-0.15,0.15,e1,e0,fc='white',ec=INK,lw=PEN['s'],z=5.6)
    for dx in (-0.09,0.09): line([vH.p(dx,e1+0.05),vH.p(dx,e0)],c=STEEL,lw=PEN['s'],z=5.7)
for dx in (-0.09,0.09): line([vH.p(dx,E_FB+0.10),vH.p(dx,E_FT-0.06)],c=STEEL,lw=PEN['s'],z=6.45)
for e in np.arange(E_FB-0.075,vH.brk[0],-0.075): line([vH.p(-0.11,e),vH.p(0.11,e-0.02)],c=STEEL,lw=PEN['hh'],z=5.75)
poly([vH.p(-0.15,E_PB),vH.p(0.15,E_PB),vH.p(0,E_PB-0.25)],fc='white',ec=INK,lw=PEN['s'],z=5.6)
brkmark(vH,-0.4,0.4,vH.brk[0]); brkmark(vH,-0.4,0.4,vH.brk[1]+0.0001)
dim(vH.p(-0.75,E_FT+0.12),vH.p(0.75,E_FT+0.12),'1,50',off=0,fs=3.0); dim(vH.p(-0.85,E_FB),vH.p(-0.85,E_FT),'0,40',off=0,fs=3.0)
labels_col([(vH.p(0.4,E_FB+0.085),'D16-150 bawah 2 arah, D13-200 atas'),(vH.p(0.09,E_FT-0.15),'stek 6D12 masuk plat ≥ 50 cm'),
            (vH.p(0.10,-3.2),'spiral Ø10-75 (1 m atas), Ø10-150 sisanya'),(vH.p(0.0,-10.5),'ujung -10,90 (H 8 m), beton fc\' 20')],vH.p(1.05,0)[0],vH.y(E_FT+0.1),vH.y(-10.6),wrap=24,fs=3.3)
cx,cy=vH.p(-1.70,-3.0); r=0.15*100
ax.add_patch(Circle((cx,cy),r,fc='white',ec=INK,lw=PEN['s'],zorder=6)); ax.add_patch(Circle((cx,cy),r-5,fill=False,ec=STEEL,lw=PEN['s'],zorder=6.1))
for k in range(6): ax.add_patch(Circle((cx+(r-6.2)*math.cos(k*math.pi/3),cy+(r-6.2)*math.sin(k*math.pi/3)),0.65,fc=STEEL,ec='none',zorder=6.2))
txt(cx,cy-r-3.5,'potongan tiang 1:10\n6D12, spiral Ø10, selimut 50',fs=3.0,bg=False)
ptitle(150,66,'6','DETAIL STRAUSS & PONDASI PLAT','1 : 20')

# ================= 7. DETAIL TUMPUAN 1:10 =================
vE=V(618+0.30*100,532,100.0)
h_concrete(vE.pts([(-0.30,E_CAP),(0.50,E_CAP),(0.50,E_BK-0.10),(-0.30,E_BK-0.10)]),seed=81,sp=3.0)
line([vE.p(-0.30,E_BK-0.10),vE.p(0.50,E_BK-0.10)],lw=PEN['s'],ls=(0,(6,2)),z=6)
h_concrete(vE.pts([(-0.30,E_CAP),(-0.05,E_CAP),(-0.05,E_DK),(-0.30,E_DK)]),seed=82,sp=3.0)
h_concrete(vE.pts([(-0.02,E_GT),(0.52,E_GT),(0.52,E_DK),(-0.02,E_DK)]),seed=83,sp=3.0)
line([vE.p(-0.035,E_GT),vE.p(-0.035,E_DK)],lw=PEN['hh'],z=7); poly(vE.pts([(-0.05,E_DK-0.03),(-0.02,E_DK-0.03),(-0.02,E_DK),(-0.05,E_DK)]),fc='#333',ec=INK,lw=0.2,z=7.1)
for e in (E_GT+0.05,E_DK-0.05): line([vE.p(0.02,e),vE.p(0.52,e)],c=STEEL,lw=PEN['m'],z=6.4)
for xx in np.arange(0.06,0.52,0.15):
    for e in (E_GT+0.072,E_DK-0.072): ax.add_patch(Circle(vE.p(xx,e),0.8,fc=STEEL,ec='none',zorder=6.5))
xg0=0.04; rect(vE,xg0,0.52,E_GB,E_GT,fc='#f6d5d0',ec=STEEL,lw=PEN['s'],z=6.0)
for e in (E_GT-0.013,E_GB+0.013): line([vE.p(xg0,e),vE.p(0.52,e)],c=STEEL,lw=PEN['s'],z=6.05)
xb=0.25; rect(vE,xb-0.005,xb+0.005,E_GB+0.013,E_GT-0.013,fc=STEEL,ec=STEEL,lw=0.2,z=6.1)
for xx in (0.12,0.32,0.52):
    rect(vE,xx-0.0095,xx+0.0095,E_GT,E_GT+0.10,fc='white',ec=STEEL,lw=PEN['hh'],z=6.2); rect(vE,xx-0.016,xx+0.016,E_GT+0.09,E_GT+0.10,fc=STEEL,ec=STEEL,lw=0.2,z=6.25)
rect(vE,xb-0.15,xb+0.15,E_GB-0.016,E_GB,fc='#777',ec=INK,lw=PEN['hh'],z=6.6)
rect(vE,xb-0.10,xb+0.10,E_GB-0.048,E_GB-0.016,fc='#333',ec=INK,lw=PEN['hh'],z=6.6)
for k in range(1,4): line([vE.p(xb-0.10,E_GB-0.016-0.008*k),vE.p(xb+0.10,E_GB-0.016-0.008*k)],c='white',lw=0.25,z=6.65)
rect(vE,xb-0.15,xb+0.15,E_CAP,E_GB-0.048,fc='#bbb',ec=INK,lw=PEN['hh'],z=6.55)
for dx in (-0.12,0.12):
    line([vE.p(xb+dx,E_GB+0.02),vE.p(xb+dx,E_CAP-0.38)],c=INK,lw=PEN['m'],z=6.7)
    line([vE.p(xb+dx-0.03,E_CAP-0.38),vE.p(xb+dx+0.03,E_CAP-0.38)],c=INK,lw=PEN['m'],z=6.7)
    rect(vE,xb+dx-0.02,xb+dx+0.02,E_GB,E_GB+0.012,fc=INK,ec=INK,lw=0.2,z=6.75)
for e in (E_CAP-0.05,E_BK-0.05):
    for xx in (-0.24,0.0,0.22,0.44): ax.add_patch(Circle(vE.p(xx,e),0.9,fc=STEEL,ec='none',zorder=6.3))
poly(vE.pts([(-0.25,E_CAP-0.05),(0.45,E_CAP-0.05),(0.45,E_BK-0.05),(-0.25,E_BK-0.05)]),ec=STEEL,lw=PEN['s'],z=6.3)
txt(*vE.p(0.10,E_BK-0.17),'pas. batu kali (bawah)',fs=3.1,bg=False)
labels_col([(vE.p(0.32,E_GT+0.06),'stud Ø19-100, 2 baris @200 (22 bh per ½ bentang)'),(vE.p(0.30,E_DK-0.05),'D16-150 atas & bawah, selimut 40'),
            (vE.p(-0.035,E_DK-0.015),'siar muai 30: filler + sealant poliuretan'),(vE.p(-0.17,E_CAP+0.40),'dinding kepala t 25, D13-200'),
            (vE.p(xb,E_GB+0.2),'pengaku tumpuan PL 10 kiri-kanan, las 6'),(vE.p(xb+0.13,E_GB-0.008),'plat landas 300×250×16, las sudut 6'),
            (vE.p(xb,E_GB-0.032),'elastomer berlapis 300×200×32 (SNI 3967)'),(vE.p(xb,E_CAP-0.02),'grout non-susut 30 mm'),
            (vE.p(xb+0.12,E_CAP-0.25),'angkur 2 M20 L400; sisi bebas lubang slot 25×60'),(vE.p(0.40,E_BK+0.10),'balok kepala 50×40: 8D16, sengkang Ø10-150')],
           710,574,446,wrap=30,fs=3.4)
chain(vE,[-0.30,-0.05,xb-0.15,xb+0.15,0.50],E_BK-0.24,fs=3.0)
ptitle(612,414,'7','DETAIL TUMPUAN GELAGAR','1 : 10')

# ================= 8. PENAMPANG KOMPOSIT 1:10 =================
vF=V(305+0.62*100,345,100.0)
h_concrete(vF.pts([(-0.60,E_GT),(0.60,E_GT),(0.60,E_DK),(-0.60,E_DK)]),seed=91,sp=3.0)
for xx in (-0.60,0.60): line([vF.p(xx,E_GT-0.02),vF.p(xx,E_DK+0.02)],lw=PEN['s'],ls=(0,(4,2)),z=6.3)
for e in (E_GT+0.05,E_DK-0.05): line([vF.p(-0.58,e),vF.p(0.58,e)],c=STEEL,lw=PEN['m'],z=6.4)
for xx in np.arange(-0.525,0.6,0.15):
    for e in (E_GT+0.072,E_DK-0.072): ax.add_patch(Circle(vF.p(xx,e),0.8,fc=STEEL,ec='none',zorder=6.5))
wf_sec(vF.p(0,0)[0],vF.y(E_GT),vF.sc,fc='#f2c4bd')
for dx in (-0.05,0.05):
    rect(vF,dx-0.0095,dx+0.0095,E_GT,E_GT+0.10,fc='white',ec=STEEL,lw=PEN['hh'],z=6.6); rect(vF,dx-0.016,dx+0.016,E_GT+0.09,E_GT+0.10,fc=STEEL,ec=STEEL,lw=0.2,z=6.65)
dim(vF.p(-0.10,E_GB-0.05),vF.p(0.10,E_GB-0.05),'200',off=0,fs=3.0); dim(vF.p(-0.22,E_GB),vF.p(-0.22,E_GT),'400',off=0,fs=3.0)
dim(vF.p(-0.66,E_GT),vF.p(-0.66,E_DK),'400',off=0,fs=3.0)
labels_col([(vF.p(0.05,E_GT+0.07),'stud Ø19-100 2 baris (jarak 100) @200'),(vF.p(0.40,E_DK-0.072),'D16-150 atas, dua arah'),(vF.p(0.40,E_GT+0.072),'D16-150 bawah, dua arah'),
            (vF.p(0.004,-0.20),'WF 400×200×8×13 BJ37 (tw 8, tf 13)'),(vF.p(0.09,E_GB+0.006),'b eff = 1,125 m (L/4); gelagar @2,00')],440,392,318,wrap=30,fs=3.4)
ptitle(305,300,'8','PENAMPANG KOMPOSIT','1 : 10')

# ================= 9. TAMPAK ATAS BANTALAN 1:10 =================
vI=V(650,360,100.0)
rect(vI,-0.15,0.15,-0.125,0.125,fc='#ddd',ec=INK,lw=PEN['s'],z=6)                              # plat landas
rect(vI,-0.10,0.10,-0.15,0.15,fc='none',ec=INK,lw=PEN['hh'],ls=(0,(3,1.5)),z=6.2)              # elastomer (bawah)
rect(vI,-0.10,0.10,-0.25,0.25,fc='none',ec=STEEL,lw=PEN['s'],z=6.1)                             # sayap bawah WF
for dy in (-0.004,0.004): line([vI.p(-0.10,dy),vI.p(0.10,dy)],c=STEEL,lw=PEN['hh'],z=6.15)
for dx in (-0.12,0.12):
    poly([vI.p(dx-0.0125,-0.03),vI.p(dx+0.0125,-0.03),vI.p(dx+0.0125,0.03),vI.p(dx-0.0125,0.03)],fc='white',ec=INK,lw=PEN['hh'],z=6.3)
    ax.add_patch(Circle(vI.p(dx,0),0.9,fc=INK,ec=INK,zorder=6.4))
dim(vI.p(-0.15,-0.16),vI.p(0.15,-0.16),'300',off=0,fs=3.0); dim(vI.p(0.19,-0.125),vI.p(0.19,0.125),'250',off=0,fs=3.0)
labels_col([(vI.p(0.12,0.03),'lubang slot 25×60 (sisi bebas/timur); bulat Ø24 (sisi jepit/barat)'),(vI.p(-0.05,0.14),'elastomer 300×200 (garis putus)'),
            (vI.p(0.08,0.24),'sayap bawah WF 200')],710,392,330,wrap=30,fs=3.4)
ptitle(612,316,'9','TAMPAK ATAS BANTALAN','1 : 10')

# ================= 10. DETAIL SIAR MUAI 1:5 =================
vJ=V(660,240,200.0)
h_concrete(vJ.pts([(-0.20,0.0),(-0.015,0.0),(-0.015,0.20),(-0.20,0.20)]),seed=101,sp=3.0)
h_concrete(vJ.pts([(0.015,0.0),(0.20,0.0),(0.20,0.20),(0.015,0.20)]),seed=102,sp=3.0)
for sg in (-1,1):
    x0_=sg*0.015; poly(vJ.pts([(x0_,0.20),(x0_+sg*0.10,0.20),(x0_+sg*0.10,0.19),(x0_+sg*0.01,0.19),(x0_+sg*0.01,0.10),(x0_,0.10)]),fc=INK,ec=INK,lw=0.2,z=6.5)
    line([vJ.p(x0_+sg*0.06,0.19),vJ.p(x0_+sg*0.06,0.11)],c=INK,lw=PEN['s'],z=6.4)
rect(vJ,-0.015,0.015,0.02,0.18,fc='#e8e8e8',ec=INK,lw=PEN['hh'],z=6.3); rect(vJ,-0.015,0.015,0.18,0.20,fc='#333',ec=INK,lw=PEN['hh'],z=6.35)
dim(vJ.p(-0.015,0.24),vJ.p(0.015,0.24),'30',off=0,fs=3.0)
labels_col([(vJ.p(0.0,0.19),'sealant poliuretan 20 mm'),(vJ.p(0.0,0.08),'filler busa/karet kompresibel'),(vJ.p(0.07,0.195),'siku L100×100×10 + angkur stud Ø13-300')],710,262,222,wrap=30,fs=3.4)
ptitle(612,206,'10','DETAIL SIAR MUAI','1 : 5')

# ================= tabel (tengah bawah) =================
def table(x,y,title,rows,cw,fs=3.3,rh=4.1):
    ax.text(x,y,title,fontsize=4.6,weight='bold',va='top',zorder=10); y-=6.0
    for i,r_ in enumerate(rows):
        xx=x
        for j,c_ in enumerate(r_): ax.text(xx+0.6,y,c_,fontsize=fs,va='top',weight='bold' if i==0 else 'normal',zorder=10); xx+=cw[j]
        y-=rh
        if i==0: ax.plot([x,x+sum(cw)],[y+1.0,y+1.0],c=INK,lw=PEN['hh'],zorder=10)
    return y
y1_=table(305,290,'JADWAL MATERIAL (perkiraan)',[('Item','Spesifikasi','Jumlah'),
    ('Gelagar','WF 400×200×8×13 BJ37, L 4,90','10 bh ≈ 3.234 kg'),('Stud','Ø19×100 las busur','440 bh'),('Diafragma [STD]','C150×65×20×3,2','27 bh'),
    ('Bantalan','elastomer 300×200×32 + PL 300×250×16','20 set'),('Angkur','M20 L400 galvanis','40 bh'),
    ('Lantai','beton fc\' 25 t 40 (18,66×5,00)','37,3 m³'),('Tulangan lantai','D16-150 ganda dua arah','≈ 4,7 t'),
    ('Kepala abutmen','balok + dinding, fc\' 25','2 × 6,6 m³'),('Pondasi plat','1,50×0,40×18,00, fc\' 25','21,6 m³'),
    ('Pas. batu kali','1pc : 4ps','≈ 47,5 m³'),('Strauss','Ø30 H 8 m, fc\' 20, 6D12','20 titik / 160 m\''),
    ('Railing','pipa Ø3" galvanis','30 m\' + 8 tiang'),('Pelat injak [STD]','3,00×0,20×18,66','2 bh')],[27,62,38])
y2_=table(447,290,'CEK STRUKTUR PENDAHULUAN',[('Item (SNI 1725 / 1729)','Hasil'),
    ('Bentang tumpuan / jarak gelagar',f'{CJ["L"]:.2f} / {CJ["s"]:.2f} m'.replace('.',',')),
    ('Beban mati pelat / gelagar',f'{CJ["qDL"]} kN/m'.replace('.',',')),('Roda truk T rencana',f'{CJ["P_w"]} kN (DF, FBD 30%)'.replace('.',',')),
    ('Mu / Vu',f'{CJ["Mu"]:.0f} kNm / {CJ["Vu"]:.0f} kN'),
    ('WF400 NON-komposit',f'φMn {CJ["phiMn_nc"]:.0f} → rasio {CJ["r_nc"]} ✗'.replace('.',',')),
    ('WF400 KOMPOSIT',f'φMn {CJ["phiMn_c"]:.0f} → rasio {CJ["r_c"]} ✓'.replace('.',',')),
    ('Geser',f'φVn {CJ["phiVn"]:.0f} → rasio {CJ["r_v"]} ✓'.replace('.',',')),
    ('Lendutan hidup',f'{CJ["dLL"]} < L/800 = {CJ["dlim"]} mm ✓'.replace('.',',')),
    ('Stud perlu ½ bentang',f'{CJ["Nst"]} bh → pasang 22'),
    ('Beban tiang (kasar)',f'± {CJ["Npile"]/10:.0f} t/tiang → sondir'.replace('.',','))],[64,86])
ax.text(447,y2_-1.0,'→ gelagar WAJIB komposit (stud). Angka pendahuluan:\n    verifikasi oleh ahli struktur bersertifikat.',fontsize=3.4,color=RED,va='top',weight='bold',zorder=10)
# key plan
from shapely.geometry import Polygon as _SP
LOCk=[(349.18,0.0),(0.0,0.0),(0.13,142.37),(263.57,165.6),(266.33,181.71),(340.61,187.79)]
kx0,ky0,ks=310+349.18*0.30,92,0.30
kp=lambda u,v:(kx0-u*ks,ky0+v*ks)
poly([kp(u,v) for u,v in LOCk],fc='#f3f3f3',ec=INK,lw=PEN['s'],z=5)
poly([kp(0,68.5),kp(349,68.5),kp(349,84.5),kp(0,84.5)],fc='#d9d9d9',ec='none',z=5.1)
poly([kp(1.15,76.5-10.33),kp(-3.85,76.5-10.33),kp(-3.85,76.5+10.33),kp(1.15,76.5+10.33)],fc=RED,ec=RED,lw=0.3,z=5.3)
line([kp(-3.0,-5),kp(-3.0,195)],lw=PEN['s'],z=5); txt(*kp(-9,95),'JALAN RAYA',fs=3.0,rotation=90,bg=False)
txt(*kp(175,76.5),'jalan akses pabrik',fs=3.0,bg=False)
ax.annotate('lokasi jembatan',xy=kp(-1.3,76.5),xytext=(kp(-1.3,76.5)[0]+12,kp(-1.3,76.5)[1]+20),fontsize=3.4,color=RED,weight='bold',zorder=9,arrowprops=dict(arrowstyle='-|>',lw=PEN['s'],color=RED,mutation_scale=4))
ptitle(305,80,'11','KEY PLAN (lembar 4, siteplan)','± 1 : 3.300')

# ================= catatan + legenda (kanan bawah) =================
yc=192; ax.text(612,yc,'CATATAN & SPESIFIKASI',fontsize=4.6,weight='bold',va='top',zorder=10); yc-=6
notes=['Dimensi struktur ikut CAD JEMBATAN1/2; [STD] = tambahan praktik standar (perlu persetujuan perencana struktur).',
       'Bentang 5,00 m sengaja > lebar sungai 2,70 m: abutmen kiri-kanan berdiri di luar alur air (cadangan).',
       'Abutmen timur masuk bahu / tepi jalan raya ±0,85 m → izin & koordinasi dinas PU / pemilik jalan.',
       'Elevasi relatif: ±0,00 = muka atas gelagar; muka lantai +0,40 = muka jalan masuk (siteplan).',
       'Dasar & muka air sungai asumsi: wajib ukur penampang sungai + sondir sebelum pelaksanaan.',
       'Beton lantai/kepala/pondasi fc\' 25, strauss fc\' 20; tulangan BJTS 420 (D) & BJTP 280 (Ø).',
       'Baja BJ37 (ASTM A36), baut A325, las E70xx; sandblast Sa 2½ + zinc primer 75 µm + top coat.',
       'Railing galvanis celup panas; tiang ujung cat kuning-hitam (penanda lebar 20,66 m).',
       'Urugan belakang abutmen sirtu dipadatkan lapis 20 cm (≥ 95% MDD) sebelum pelat injak dicor.',
       'Siar muai 30 mm di kedua ujung lantai; bantalan sisi timur bebas (slot), sisi barat jepit.']
for n_ in notes:
    for j,l_ in enumerate(textwrap.wrap(n_,98)):
        ax.text(612+(0 if j==0 else 2.6),yc,('• ' if j==0 else '')+l_,fontsize=3.5,va='top',zorder=10); yc-=4.3
yl=yc-3; ax.text(612,yl,'LEGENDA',fontsize=4.6,weight='bold',va='top',zorder=10); yl-=8
lg=[('conc','beton'),('stone','pas. batu kali'),('earth','tanah / urugan'),('water','air sungai'),('steel','baja / tulangan')]
for i,(k_,t_) in enumerate(lg):
    x_=612+(i%3)*72; yy_=yl-(i//3)*8; P=[(x_,yy_),(x_+9,yy_),(x_+9,yy_+5),(x_,yy_+5)]
    if k_=='conc': h_concrete(P,seed=5,sp=1.2,z=10)
    elif k_=='stone': h_stone(P,seed=6,r=1.2,z=10)
    elif k_=='earth': h_earth(P,z=10,sp=1.2); poly(P,ec=INK,lw=PEN['hh'],z=10.2)
    elif k_=='water': h_water(P,z=10); poly(P,ec=INK,lw=PEN['hh'],z=10.2)
    else: poly(P,fc=STEEL,ec=INK,lw=PEN['hh'],z=10)
    ax.text(x_+11,yy_+2.5,t_,fontsize=3.5,va='center',zorder=10)

out=os.environ.get('OUTJ','/home/claude/work/out/STR-01 Detail Jembatan LOD400.pdf')
if os.environ.get('TXTCHK','1')=='1':
    import textcheck as TC
    ov=TC.overlaps(fig); print(f'TEXT-OVERLAP STR-01: {len(ov)}')
    for ar,a_,b_ in ov[:60]: print(f'  {ar:6.2f} @({a_[0]:.0f},{a_[1]:.0f}) [{a_[4]}] x [{b_[4]}]')
fig.savefig(out); fig.savefig('/tmp/str01.png',dpi=70); print('OK',out)
