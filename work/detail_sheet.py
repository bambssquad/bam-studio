def sheet_detail(pdf):
    import style as S
    PEN=S.PEN
    fig=plt.figure(figsize=A3)
    kop(fig,'DETAIL STRIP KELILING 2,50 m\nPAGAR TEMBOK + SALURAN','ARS-03','1:25 / 1:50','03 / 03')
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
    ax.text(*f(-0.42,-0.80),'LAHAN\nTETANGGA',fontsize=4.4,ha='center',va='center',color='#444')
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
    ax.text(300,72,('CATATAN:\n1. Strip 2,50 m berlaku di sisi utara, selatan & barat; sisi jalan raya pagar di batas persil + gerbang di jembatan.\n'
                    '2. Tinggi pagar 2,40 m dari muka pedestrian = asumsi (sama dg proyek Jetis); konfirmasi sebelum DED.\n'
                    '3. Saluran keliling dialirkan ke saluran kota/kali depan; elevasi invert ikut rekomendasi peil banjir.\n'
                    '4. Mutu & tulangan indikatif — final ikut perhitungan struktur.'),fontsize=4.2,va='top',linespacing=1.5)
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-03_preview.png',dpi=110); plt.close(fig)

