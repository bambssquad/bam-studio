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

def draw_pos_lod400(pax,GL,PEN,S,title):
    """Denah pos satpam 2 ruang LOD 400 — outline = poligon massa siteplan (pos), orientasi siteplan (utara atas, timur kanan).
    Dinding = cincin 15 cm hasil offset massa; bukaan dipotong dari poché; semua posisi parametrik (berlaku jembatan 20 m & 24 m)."""
    import textwrap
    from shapely.geometry import LineString as LS_, Point as PT_
    G_=pos_geom(); O=G_['O']; W_=G_['W']; H_=G_['H']; XK=G_['XK']; XJ=G_['XJ']; SL=G_['SL']; DY=G_['DY']; t=G_['t']; YM=G_['YM']; th=G_['th']; L=G_['L']
    sc=GL.get('Csc',100.0); kk=1000.0/sc; cx,cy=GL['C']; ox,oy=W_/2,H_/2+0.6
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
    for xx in (-0.30,-2.30): ln((xx,-2.4),(xx,H_+0.9),c='#9a9a9a',lw=PEN['hh'],ls=(0,(5,2)),zorder=4.6)
    pax.annotate('',xy=m(-0.90,H_+0.6),xytext=m(-0.90,H_-1.4),arrowprops=dict(arrowstyle='-|>',mutation_scale=4,lw=PEN['hh'],color='#777'),zorder=4.7)
    pax.annotate('',xy=m(-1.90,-1.9),xytext=m(-1.90,0.1),arrowprops=dict(arrowstyle='-|>',mutation_scale=4,lw=PEN['hh'],color='#777'),zorder=4.7)
    TL(-1.40,H_/2+0.6,'LAJUR MOTOR  2,00',fs=1.9,rotation=90,zorder=4.8); TL(-0.90,H_-1.9,'masuk',fs=1.3,rotation=90); TL(-1.90,0.7,'keluar',fs=1.3,rotation=90)
    # gerbang: tiang 40, pintu swing 108 (engsel selatan, buka ke dalam), tiang tengah, daun geser (terputus)
    rc(-0.20,0.20,-TP,0.0,fc=INK,ec=INK,lw=PEN['h'],zorder=6.3)
    ys0=-TP-P['GATE_SW']; rc(-0.20,0.20,ys0-TPM,ys0,fc=INK,ec=INK,lw=PEN['h'],zorder=6.3)
    ln((0,ys0),(-P['GATE_SW'],ys0),c=INK,lw=PEN['m'],zorder=6.3); arc(0,ys0,P['GATE_SW'],90,180,lw=PEN['hh'],ls=(0,(1.5,1)),zorder=6.3)
    ln((0,ys0-TPM),(0,ys0-TPM-0.9),c=INK,lw=PEN['b'],ls=(0,(5,1.5)),zorder=6.3)
    ln((-0.25,ys0-TPM-1.0),(0.25,ys0-TPM-0.85),c=INK,lw=PEN['hh'],zorder=6.3)
    TL(-0.75,ys0+0.55,'pintu swing 1,08',fs=1.4); TL(0.95,ys0-TPM-0.5,'pagar geser 11,08 →',fs=1.4)
    ln((0,0.0),(0,-2.6),c='#777',lw=PEN['hh'],ls=(0,(8,2,1.5,2)),zorder=4.7); TL(0.0,-2.85,'as gerbang',fs=1.3)
    # corong luar (lantai jalan) + garis tepi jembatan
    TL(XJ-0.2,DY-1.35,'CORONG MASUK (luar gerbang)',fs=1.5)
    # pagar batas timur (12 cm) — dinding timur pos menempel
    rc(W_,W_+0.12,DY,H_+0.9,fc='#8a8a8a',ec=INK,lw=PEN['h'],zorder=5.9)
    for yy in np.arange(DY+0.2,H_+0.9,0.35): ln((W_,yy),(W_+0.12,yy+0.12),c='white',lw=PEN['hh']*0.6,zorder=5.95)
    TL(W_+0.06,H_+1.25,'tembok pagar batas t=12',fs=1.4)
    # overstek dak 60 (tidak melewati pagar)
    ov=O.buffer(0.60,join_style=2).intersection(box(-5,-5,W_,H_+5)).difference(O)
    for gg in (getattr(ov.boundary,'geoms',None) or [ov.boundary]):
        q=[m(*p) for p in gg.coords]; pax.plot(*zip(*q),c='#666',lw=PEN['hh'],ls=(0,(4,2)),zorder=4.9)
    TL(W_/2,H_+0.30,'overstek dak 60',fs=1.3,zorder=5)
    # trap masuk P1 (lantai +0,20 → paving ±0,00)
    rc(-0.30,0.0,P1[0]-0.15,P1[1]+0.15,fc='white',ec=INK,lw=PEN['hh'],zorder=5.5); TL(-0.15,P1[1]+0.45,'trap +0,10',fs=1.2)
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
    ln((0,P1[1]),(t+0.90,P1[1]),c=INK,lw=PEN['m'],zorder=6.45); arc(t,P1[1],0.90,270,360,lw=PEN['hh'],ls=(0,(2,1)),zorder=6.4)
    for yy in P1: ln((0,yy),(t,yy),c=INK,lw=PEN['s'],zorder=6.4)
    ln((P2[0],yA),(P2[0],yA-0.90),c=INK,lw=PEN['m'],zorder=6.45); arc(P2[0],yA,0.90,270,360,lw=PEN['hh'],ls=(0,(2,1)),zorder=6.4)
    for xx in P2: ln((xx,yA),(xx,yB),c=INK,lw=PEN['s'],zorder=6.4)
    # ---- R. POS / JAGA ----
    rc(WIX,WIX+0.60,yd0,yd1,**FUR); ln((WIX+0.45,yd0),(WIX+0.45,yd1),**FIN)                   # meja loket 60x180 + laci
    chair(WIX+1.00,(yd0+yd1)/2)
    sh0,sh1=J1[0]-0.10,J1[1]+0.10; poly([sp(sh0,t),sp(sh1,t),sp(sh1,t+0.35),sp(sh0,t+0.35)],**FUR)   # meja registrasi 35 di bawah J1 (ikut miring)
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
    T(1.80,(DY+t+yA)/2+0.30,'R. POS / JAGA',fs=2.7,weight='bold'); T(1.80,(DY+t+yA)/2+0.08,f'{RP.area:.1f} m² • FL +0,20'.replace('.',',',1),fs=1.7)
    yI=(J3[1]+by0)/2+0.35 if by0-J3[1]>0.6 else (yB+by0)/2
    T(1.55,HI-0.85,'R. ISTIRAHAT',fs=2.7,weight='bold'); T(1.55,HI-1.07,f'{RI.area:.1f} m² • FL +0,20'.replace('.',',',1),fs=1.7)
    TL(WIX+0.30,(yd0+yd1)/2,'MEJA LOKET',rotation=90,fs=1.5); TL(*sp((sh0+sh1)/2,t+0.18),'registrasi',rotation=math.degrees(th),fs=1.4)
    TL(EIX-0.30,yc0+0.60,'CCTV',rotation=90,fs=1.5); TL((rk0+rk1)/2,yA-0.15,'rak HT/kunci',fs=1.3); TL(WIX+0.48,P1[0]-0.35,'APAR',fs=1.3)
    TL((bx0+bx1)/2,by0+0.85,'KASUR 90×200',rotation=90,fs=1.5); TL((lx0+lx1)/2,HI-0.22,'LOKER',fs=1.4); TL(WIX+0.25,(J3[0]+J3[1])/2,'MEJA',rotation=90,fs=1.3); TL(bx0-0.225,by1-0.58,'nakas',fs=1.2)
    def tg(x,y,s_):
        p=m(x,y); pax.add_patch(MPoly([(p[0]-2.2,p[1]),(p[0]-1.3,p[1]+1.2),(p[0]+1.3,p[1]+1.2),(p[0]+2.2,p[1]),(p[0]+1.3,p[1]-1.2),(p[0]-1.3,p[1]-1.2)],closed=True,fc='white',ec=INK,lw=PEN['hh'],zorder=7.3))
        pax.text(*p,s_,fontsize=2.2,ha='center',va='center',zorder=7.4,weight='bold')
    tg(-0.75,(P1[0]+P1[1])/2+0.45,'P1'); tg((P2[0]+P2[1])/2+0.15,yB+0.30,'P2')
    tg(-0.75,(J2[0]+J2[1])/2,'J2'); tg(-0.75,(J3[0]+J3[1])/2,'J3'); tg((J5[0]+J5[1])/2,H_+0.65,'J5')
    tg(*sp((J1[0]+J1[1])/2,-0.50),'J1'); tg(*sp((J6[0]+J6[1])/2,-0.50),'J6')
    # ---- as kolom ----
    yb=H_+1.75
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
            if abs(b_-a_)>0.04: pax.text(mm_[0]+(-1.2 if vert else 0),mm_[1]+(0 if vert else 1.1),f'{(b_-a_)*100:.0f}',fontsize=fs,ha='center',va='center',rotation=90 if vert else 0,zorder=7.1,bbox=dict(fc='white',ec='none',pad=0.02,alpha=0.8))
    def dal(s_pts,o=-1.05,fs=1.7):                                                            # dimensi sejajar dinding miring
        for a_,b_ in zip(s_pts[:-1],s_pts[1:]):
            p0,p1=m(*sp(a_,o)),m(*sp(b_,o)); pax.plot([p0[0],p1[0]],[p0[1],p1[1]],c=INK,lw=PEN['hh'],zorder=7)
            for q_ in (p0,p1): pax.plot([q_[0]-0.7,q_[0]+0.7],[q_[1]-0.7,q_[1]+0.7],c=INK,lw=PEN['h'],zorder=7)
            c_=m(*sp((a_+b_)/2,o-0.17)); pax.text(*c_,f'{(b_-a_)*100:.0f}',fontsize=fs,ha='center',va='center',rotation=math.degrees(th),zorder=7.1)
        for s_ in (0,L): ln(sp(s_,-0.05),sp(s_,o-0.08),c=INK,lw=PEN['hh']*0.7,zorder=7)
    dal([0,J1[0],J1[1],J6[0],J6[1],L])
    dch(sorted(set([0,round(XJ,3),round(W_,3)])),y=-0.75); dch([0,W_],y=-1.35)
    dch(sorted(set([0,round(yW0,3),J2[0],J2[1],P1[0],P1[1],round(YM,3),J3[0],J3[1],H_])),x=-0.55,fs=1.6)
    dch([round(DY,3),round(YM,3),H_],x=W_+0.75); dch([0,round(DY,3),H_],x=W_+1.40)
    dch([0,P2[0],P2[1],J5[0],J5[1],W_],y=H_+1.05,fs=1.6)
    nx_,ny_=m(W_+2.3,H_+0.6); pax.annotate('',xy=(nx_,ny_+4.5),xytext=(nx_,ny_-1.5),arrowprops=dict(arrowstyle='-|>',lw=PEN['s'],color=INK)); pax.text(nx_,ny_+6.0,'U',fontsize=3.2,ha='center',va='center',weight='bold')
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
         'Stasiun jaga: 1 kursi melihat loket motor (J2), gerbang & pintu swing (J1), corong/jembatan (J6).',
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

