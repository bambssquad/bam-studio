def sheet_gate(pdf):
    import style as S
    PEN=S.PEN
    fig=plt.figure(figsize=A3)
    kop(fig,'DETAIL GERBANG, POS SATPAM\n& PERKERASAN','ARS-04','1:250 / 1:100 / 1:25','04 / 04')
    pax=fig.add_axes([0,0,1,1]); pax.set_xlim(0,420); pax.set_ylim(0,297); pax.axis('off')
    def title(x,y,code,txt,sc):
        pax.add_patch(Circle((x+4,y),4,fill=False,ec=INK,lw=PEN['s'])); pax.text(x+4,y,code,fontsize=7,ha='center',va='center',weight='bold')
        pax.text(x+11,y+1.2,txt,fontsize=7,weight='bold',va='center'); pax.plot([x+11,x+11+len(txt)*2.0],[y-1.3,y-1.3],c=INK,lw=PEN['s'])
        pax.text(x+11,y-4,f'SKALA {sc}',fontsize=4.8,va='center')

    # ================= A. DENAH GERBANG 1:250 =================
    SC=250.0; U0_,U1_=-19.0,33.0; V0_,V1_=45.0,99.0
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
    c=[l2p(-15.1,V0_),l2p(-15.1,V1_)]; ax.plot([c[0][0],c[1][0]],[c[0][1],c[1][1]],ls=(0,(14,3,2,3)),c=INK,lw=PEN['h'],zorder=4)
    for key,rr,a_,b_ in (('jemb',FR,JB0,JB1),('jembk',3.0,E0,E1)):
        for g in gs(CTX[key]):
            ax.add_patch(MPoly(P_(g),closed=True,fc='white',ec=INK,lw=PEN['m'],zorder=5)); S.lines(ax,P_(g),0,0.5,c=S.LIGHT,z=5.1)
        for vv in (a_,b_):
            p0=l2p(-11.5+rr,vv);p1=l2p(0,vv); ax.plot([p0[0],p1[0]],[p0[1],p1[1]],c=INK,lw=PEN['xx'],zorder=5.3,solid_capstyle='butt')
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
    for q in [(GD,G0),(GD,G1),(0,E0),(0,E1)]:
        p=l2p(*q); ax.add_patch(Rectangle((p[0]-0.35,p[1]-0.35),0.7,0.7,fc=INK,ec=INK,zorder=7.5))
    # pintu geser 2 daun + ruang simpan
    for s0,s1 in ((G1,G1-JW/2),(G0,G0+JW/2)):
        a=l2p(GD,s0);b=l2p(GD,s1); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['s'],zorder=7)
    for s0,s1 in ((G1,G1+JW/2),(G0,G0-JW/2)):
        a=l2p(GD+0.5,s0);b=l2p(GD+0.5,s1); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],ls=(0,(2,1)),zorder=7)
    a=l2p(0.25,E0);b=l2p(0.25,E1); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['s'],ls=(0,(2,1)),zorder=7)
    # trailer 40' contoh di area tunggu
    tr=R(-11.0,5.5,VC-1.25,VC+1.25)
    ax.add_patch(MPoly(P_(tr),closed=True,fill=False,ec=INK,lw=PEN['s'],ls=(0,(4,1.5)),zorder=8))
    ax.add_patch(MPoly(P_(R(-11.0,-8.0,VC-1.25,VC+1.25)),closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=8))
    ax.text(*l2p(-2.8,VC),'TRAILER 40\'  ±16,5 m',fontsize=4.8,ha='center',va='center',zorder=8.5,bbox=dict(fc='white',ec='none',pad=0.2))
    # sirkulasi
    def flow(pts,style,lw):
        P2=[l2p(*p) for p in pts]
        for p0,p1 in zip(P2[:-1],P2[1:]):
            ax.annotate('',xy=p1,xytext=p0,arrowprops=dict(arrowstyle='-|>,head_width=0.4,head_length=0.9',mutation_scale=5,lw=lw,color=INK,ls=style,shrinkA=0,shrinkB=0),zorder=9)
    flow([(-17,90.2),(-6,90.2),(4,90.2),(16,90.2),(30,90.2)],(0,(3,1.5)),PEN['h'])
    flow([(5,97),(5,94.5),(3,92.8),(-6,92.8),(-17,92.8)],(0,(3,1.5)),PEN['h'])
    flow([(-17,67),(-6,67),(GD+2,67),(30,67)],'solid',PEN['s']); flow([(30,73.5),(GD+2,73.5),(-6,73.5),(-17,73.5)],'solid',PEN['s'])
    # dimensi
    def dim(p0,p1,txt,fs=5.4,off=0):
        a=l2p(*p0);b=l2p(*p1); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=9)
        ang=math.atan2(b[1]-a[1],b[0]-a[0])
        for q in (a,b): ax.plot([q[0]-0.6*math.cos(ang+math.pi/4),q[0]+0.6*math.cos(ang+math.pi/4)],[q[1]-0.6*math.sin(ang+math.pi/4),q[1]+0.6*math.sin(ang+math.pi/4)],c=INK,lw=PEN['f'],zorder=9)
        d=math.degrees(ang); d=d-180 if d>90 else (d+180 if d<-90 else d)
        ax.text((a[0]+b[0])/2,(a[1]+b[1])/2,txt,fontsize=fs,ha='center',va='center',rotation=d,zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    dim((-17.8,JB0),(-17.8,JB1),'JEMBATAN TRUK 24,00')
    dim((-17.8,E0),(-17.8,E1),'6,00')
    dim((GD+2.2,G0),(GD+2.2,G1),'PINTU GESER 16,00')
    dim((0,G1+GD+1.0),(GD,G1+GD+1.0),'8,00',fs=5)
    dim((-11.5,VC+4.5),(GD,VC+4.5),'19,50 (tepi jalan → pintu)',fs=5)
    dim((-11.5,47.5),(0,47.5),'11,50',fs=5)
    ax.text(*l2p(-8.5,JB0-3.2),'lengkung R5',fontsize=5,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(-8.5,E1+2.8),'R3',fontsize=5,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(3.6,G0-4.6),'sayap 45°',fontsize=4,rotation=-45,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(GD/2,VC+7.5),'AREA TUNGGU\nKONTAINER',fontsize=5,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(-15.1+1.6,57),'JALAN RAYA',fontsize=5.6,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(-4.2,51),'SALURAN',fontsize=5.2,rotation=90,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(*l2p(20,70),'JALAN AKSES PABRIK 15,00',fontsize=5.6,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(10,91.5),'JALUR KARYAWAN 6,00',fontsize=5.2,ha='center',va='center',zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.3))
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
    pax.plot([f(-0.6,0)[0],f(17.2,0)[0]],[f(0,0)[1]]*2,c=INK,lw=PEN['b'])
    S.lines(pax,rect(-0.6,-0.3,17.2,0),45,0.9,c=S.HAT,z=2)
    for x0 in (0,16.2):
        pax.add_patch(MPoly(rect(x0,0,x0+0.4,2.6),closed=True,fc='white',ec=INK,lw=PEN['m'],zorder=4)); S.concrete(pax,rect(x0,0,x0+0.4,2.6),sp=1.1,z=4.1)
        pax.add_patch(MPoly(rect(x0-0.05,2.6,x0+0.45,2.7),closed=True,fc=INK,ec=INK,zorder=4.2))
    for d0,d1 in ((0.4,8.3),(8.3,16.2)):
        pax.add_patch(MPoly(rect(d0,0.08,d1,2.4),closed=True,fill=False,ec=INK,lw=PEN['m'],zorder=5))
        pax.add_patch(MPoly(rect(d0+0.08,0.16,d1-0.08,2.32),closed=True,fill=False,ec=INK,lw=PEN['hh'],zorder=5))
        for x in np.arange(d0+0.3,d1-0.1,0.15):
            pax.plot([f(x,0.16)[0]]*2,[f(x,0.16)[1],f(x,2.32)[1]],c=INK,lw=PEN['hh']*0.7,zorder=5)
        for zz in (0.9,1.7):
            pax.plot([f(d0+0.08,zz)[0],f(d1-0.08,zz)[0]],[f(0,zz)[1]]*2,c=INK,lw=PEN['h'],zorder=5.1)
        for x in (d0+0.6,d1-0.6): pax.add_patch(Circle(f(x,0.04),0.6,fc='white',ec=INK,lw=PEN['hh'],zorder=5.2))
    pax.plot([f(0.4,0.02)[0],f(16.2,0.02)[0]],[f(0,0.02)[1]]*2,c=INK,lw=PEN['s'],zorder=5)
    for a_,b_,t in ((0.4,8.3,'7,90'),(8.3,16.2,'7,90'),(0,16.6,'16,60 (as tiang)')):
        zz=3.15 if 'as' not in t else 3.6
        pax.plot([f(a_,zz)[0],f(b_,zz)[0]],[f(0,zz)[1]]*2,c=INK,lw=PEN['hh'])
        for q in (a_,b_): pax.plot([f(q,zz)[0]]*2,[f(0,zz-0.12)[1],f(0,zz+0.12)[1]],c=INK,lw=PEN['hh'])
        pax.text(f((a_+b_)/2,zz)[0],f(0,zz+0.15)[1],t,fontsize=4.2,ha='center',va='bottom')
    pax.plot([f(17.0,0)[0]]*2,[f(0,0)[1],f(0,2.4)[1]],c=INK,lw=PEN['hh']); pax.text(f(17.3,1.2)[0],f(0,1.2)[1],'2,40',fontsize=4.2,rotation=90,va='center')
    pax.text(f(8.3,-0.9)[0],f(0,-0.9)[1],'Daun geser rangka hollow 50×100 + jeruji 40×40, rel V + roda, motor otomatis; tiang beton 40/40',fontsize=4,ha='center',va='center')
    title(230,214,'B','TAMPAK PINTU GESER 2 DAUN','1 : 100')

    # ================= C. DENAH POS SATPAM 1:100 =================
    K=1000/150.0
    pf=lambda u,v:(378+(-(u-5.0))*K, 180+(v-82.4)*K)
    pp=[pf(*q) for q in ps]
    pax.add_patch(MPoly(pp,closed=True,fc='white',ec=INK,lw=PEN['xx'],zorder=5))
    from shapely.geometry import Polygon as _Pg
    inner=_Pg(ps).buffer(-0.15,join_style=2)
    pax.add_patch(MPoly([pf(*c) for c in inner.exterior.coords],closed=True,fc='white',ec=INK,lw=PEN['m'],zorder=5.1))
    S.lines(pax,pp,45,0.8,c=S.LIGHT,z=5.05)
    pax.add_patch(MPoly([pf(*c) for c in inner.exterior.coords],closed=True,fc='white',ec='none',zorder=5.06))
    # jendela (kaca) sisi miring & utara
    for (a_,b_) in ((ps[0],ps[1]),((2.8,86.0),(7.2,86.0))):
        A=np.array(a_);B=np.array(b_); d=B-A; L=np.linalg.norm(d); t0,t1=0.15,0.85
        p0=A+d*t0; p1=A+d*t1
        pax.plot([pf(*p0)[0],pf(*p1)[0]],[pf(*p0)[1],pf(*p1)[1]],c='white',lw=PEN['xx']*1.4,zorder=5.2)
        pax.plot([pf(*p0)[0],pf(*p1)[0]],[pf(*p0)[1],pf(*p1)[1]],c=INK,lw=PEN['hh'],zorder=5.3)
    # pintu di sisi dalam (u=7.2)
    d0=pf(7.2,82.4); d1=pf(7.2,83.3)
    pax.plot([d0[0],d1[0]],[d0[1],d1[1]],c='white',lw=PEN['xx']*1.6,zorder=5.2)
    pax.add_patch(matplotlib.patches.Arc(d0,1.8*K,1.8*K,theta1=90,theta2=180,lw=PEN['hh'],zorder=5.3))
    pax.text(*pf(5.2,84.0),'R. JAGA\n±18 m²',fontsize=4.4,ha='center',va='center',zorder=6)
    pax.text(*pf(2.2,79.4),'loket kaca →\narea tunggu',fontsize=3.8,ha='center',va='center',rotation=0,zorder=6)
    pax.text(*pf(5.0,87.1),'kaca → pintu karyawan',fontsize=3.8,ha='center',va='center',zorder=6)
    title(296,182,'C','DENAH POS SATPAM','1 : 150')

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
    pax.text(232,74,('SIRKULASI:\n• Truk: jembatan 24 m → pintu geser 16 m → jalan akses pabrik 15 m (2 arah) → apron/loading.\n'
                     '• Karyawan: jembatan & pintu 6 m → jalur 6 m → parkir mobil (1 arah ke utara) → jalur silang →\n'
                     '   parkir motor → jalur keluar sejajar pagar → pintu karyawan. Tidak bersilangan dengan truk.\n'
                     '• Pos satpam di antara kedua gerbang: loket kaca ke area tunggu kontainer & ke pintu karyawan.'),
             fontsize=4.2,va='top',linespacing=1.5)
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-04_preview.png',dpi=110); plt.close(fig)

