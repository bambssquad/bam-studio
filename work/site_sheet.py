def sheet_site(pdf):
    import style as S
    PEN=S.PEN
    fig=plt.figure(figsize=A3)
    kop(fig,'SITUASI / SITEPLAN\nRENCANA TAPAK','ARS-01','1 : 1000','01 / 02')
    ax=fig.add_axes([14/420,52/297,392/420,231/297])
    ax.set_xlim(-367,25); ax.set_ylim(-36,195); ax.set_aspect('equal'); ax.axis('off')
    T=lambda g: toP(g)
    def poly_pts(g): return [l2p(*c) for c in g.exterior.coords]
    def geoms(g): return [x for x in getattr(g,'geoms',[g]) if x.geom_type=='Polygon' and x.area>1]
    # ---- konteks luar persil ----
    S.stipple(ax,T(CTX['jalan']),sp=0.55,s=0.10,seed=11)                 # aspal
    ax.add_patch(MPoly(T(CTX['jalan']),closed=True,fill=False,ec=INK,lw=PEN['s'],zorder=4))
    S.stipple(ax,T(CTX['bahu']),sp=2.0,s=0.10,seed=12)
    ax.add_patch(MPoly(T(CTX['bahu']),closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=4))
    S.water(ax,T(CTX['sal']),sp=1.4)
    ax.add_patch(MPoly(T(CTX['sal']),closed=True,fill=False,ec=INK,lw=PEN['m'],zorder=4))
    c=[l2p(*p) for p in CL]; ax.plot([c[0][0],c[1][0]],[c[0][1],c[1][1]],ls=(0,(14,3,2,3)),c=INK,lw=PEN['h'],zorder=4)
    jb=T(CTX['jemb']); ax.add_patch(MPoly(jb,closed=True,fc='white',ec=INK,lw=PEN['s'],zorder=5))
    S.lines(ax,jb,angle=0,sp=0.9,lw=PEN['hh'],c=S.LIGHT,z=5.1)
    for vv in (P['V_R0']-1.5,P['V_R1']+1.5):   # railing
        a=l2p(-11.5,vv);b=l2p(0,vv); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['b'],zorder=5.2,solid_capstyle='butt')
    # ---- hijau & perkerasan ----
    for g in geoms(green): S.grass(ax,poly_pts(g),sp=3.4,seed=int(g.area)%97)
    for g in geoms(paved.difference(parkir)): S.concrete(ax,poly_pts(g),sp=2.8,seed=int(g.area)%89)
    S.paving(ax,T(parkir),w=1.0,h=0.5)
    # sambungan/dilatasi jalan pabrik tiap 6 m
    for uu in np.arange(P['U0'],umax,6.0):
        a=l2p(uu,P['V_R0']);b=l2p(uu,P['V_R1']); ax.plot([a[0],b[0]],[a[1],b[1]],c=S.LIGHT,lw=PEN['hh'],zorder=2.5)
    a=l2p(P['U0'],70);b=l2p(umax,70); ax.plot([a[0],b[0]],[a[1],b[1]],c=S.LIGHT,lw=PEN['hh'],ls=(0,(6,4)),zorder=2.5)
    # ---- bayangan bangunan ----
    for x in units:
        if not x.get('arsir'): S.shadow(ax,T(R(x['u0'],x['u1'],x['v0'],x['v1'])))
    for g in [kantor,pos,gardu,util_gwt,util_ipal]: S.shadow(ax,T(g),dx=0.8,dy=-0.8)
    # ---- gudang: denah atap ----
    for x in units:
        g=R(x['u0'],x['u1'],x['v0'],x['v1']); pts=T(g)
        if x.get('arsir'):
            ax.add_patch(MPoly(pts,closed=True,fc='white',ec='none',zorder=3.5))
            S.grass(ax,pts,sp=2.6,seed=x['no']*7,z=3.6)
            ax.add_patch(MPoly(pts,closed=True,fill=False,ec=INK,lw=PEN['h'],ls=(0,(4,2)),zorder=6))
            for k_,vv in enumerate(np.arange(x['v0']+6,x['v1']-3,11)):
                S.tree(ax,*l2p(x['u0']+6.5,vv),r=3.0,seed=k_+x['no']); S.tree(ax,*l2p(x['u1']-6.5,vv+5),r=3.0,seed=k_+x['no']+3)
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
    # ---- bangunan kecil ----
    for g,lab in [(kantor,'KANTOR\n12×15'),(pos,'POS\n4×6'),(gardu,'GARDU\nPLN'),(util_gwt,'R.POMPA +\nGWT HYDRANT'),(util_ipal,'IPAL /\nTPS')]:
        pts=T(g); ax.add_patch(MPoly(pts,closed=True,fc='white',ec='none',zorder=4))
        S.lines(ax,pts,angle=45,sp=0.8,lw=PEN['hh'],c=S.LIGHT,z=4.1)
        ax.add_patch(MPoly(pts,closed=True,fill=False,ec=INK,lw=PEN['b'],zorder=6))
        ctr=g.centroid; ax.text(*l2p(ctr.x,ctr.y),lab,fontsize=3.3,ha='center',va='center',zorder=8,
                                bbox=dict(fc='white',ec='none',pad=0.4))
    ax.add_patch(MPoly(T(parkir),closed=True,fill=False,ec=INK,lw=PEN['s'],zorder=6))
    for j in range(7):
        v=pk[2]+j*2.5
        for u_a,u_b in ((pk[0]+0.3,pk[0]+5.3),(pk[1]-5.3,pk[1]-0.3)):
            a=l2p(u_a,v);b=l2p(u_b,v); ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['h'],zorder=6)
    ax.text(*l2p((pk[0]+pk[1])/2,(pk[2]+pk[3])/2),'PARKIR\n15×20',fontsize=3.3,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.4))
    # ---- pohon peneduh ----
    for vv in np.arange(4,140,8.5):
        if P['V_R0']-3<vv<P['V_R1']+3 or abs(vv-(ps[2]+ps[3])/2)<5 or abs(vv-(gd[2]+gd[3])/2)<4: continue
        S.tree(ax,*l2p(2.6,vv),r=2.3,seed=int(vv))
    for uu in np.arange(52,umax,12):
        nv=north_v(uu);
        if nv-P['V_NB1']>7: S.tree(ax,*l2p(uu,P['V_NB1']+(nv-P['V_NB1'])/2),r=2.6,seed=int(uu))
    for vv in np.arange(15,180,14):
        wu=west_u(vv);
        if wu-umax>16: S.tree(ax,*l2p(wu-13,vv),r=3.0,seed=int(vv)+5)
    # ---- batas lahan + GSB ----
    bp=[l2p(*p) for p in LOC]
    ax.add_patch(MPoly(bp,closed=True,fill=False,ec=INK,lw=PEN['xx'],ls=(0,(16,2.5,2.5,2.5)),zorder=9))
    for p in bp: ax.add_patch(Rectangle((p[0]-1.2,p[1]-1.2),2.4,2.4,fc='white',ec=INK,lw=PEN['s'],zorder=9.5))
    gsb=[l2p(P['GSB'],-2),l2p(P['GSB'],150)]
    ax.plot([gsb[0][0],gsb[1][0]],[gsb[0][1],gsb[1][1]],c=INK,lw=PEN['f'],ls=(0,(8,2,1.5,2,1.5,2)),zorder=8)
    t=l2p(P['GSB']-1.2,18); ax.text(*t,'GSB 12,00 m',rotation=90,fontsize=4.2,ha='left',va='bottom',zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    # ---- label unit ----
    for x in units:
        cu=(x['u0']+x['u1'])/2; cv=(x['v0']+x['v1'])/2; lab=f"{x['blok']}{x['no']}"
        if x.get('arsir'):
            ax.text(*l2p(cu,cv),f"RTH / JEDA API\n{x['L']:.0f} × {x['W']:.0f} m",fontsize=3.6,ha='center',va='center',rotation=90,zorder=10,
                    bbox=dict(fc='white',ec=INK,lw=PEN['hh'],pad=0.8))
        else:
            ax.text(*l2p(cu,cv),f"GUDANG {lab}\n{x['L']:.0f} × {x['W']:.0f} m  •  {x['luas']:,.0f} m²".replace(',','.'),fontsize=3.9,ha='center',va='center',rotation=90,zorder=10,
                    bbox=dict(fc='white',ec='none',pad=0.7))
    # tag nomor gudang (lingkaran) di depan pintu
    for x in units:
        if x.get('arsir'): continue
        vv=(x['v1']-5) if x['blok']=='A' else (x['v0']+5); c_=l2p((x['u0']+x['u1'])/2,vv)
        ax.add_patch(Circle(c_,2.0,fc='white',ec=INK,lw=PEN['h'],zorder=10)); ax.text(*c_,f"{x['blok']}{x['no']}",fontsize=3.4,ha='center',va='center',weight='bold',zorder=10.5)
    # label area
    ax.text(*l2p(25,32),'HALAMAN / APRON\nMANUVER TRUK',fontsize=4.6,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.6))
    ax.text(*l2p(185,70),'JALAN AKSES PABRIK  —  lebar 15,00 m  (perkerasan rigid K-350)',fontsize=4.6,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.6))
    for uu in [70,140,250]:
        a=l2p(uu,66.5); b=l2p(uu-8,66.5); ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=PEN['h'],color=INK),zorder=8)
        a=l2p(uu-8,73.5); b=l2p(uu,73.5); ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',lw=PEN['h'],color=INK),zorder=8)
    ax.text(*l2p(-15.1+2.0,100),'JALAN RAYA   CL +52,575',fontsize=4.6,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.4))
    ax.text(*l2p(-4.2,25),'SALURAN / KALI',fontsize=3.8,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    ax.text(*l2p(-5.7,52),'JEMBATAN  lebar 18,00',fontsize=3.4,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    ctr=rear_road.centroid; ax.text(*l2p(ctr.x+1,ctr.y+20),'JALAN BELAKANG 6,00 m',fontsize=3.6,ha='center',va='center',rotation=90,zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    # elevasi titik
    for (uu,vv,txt) in [(20,70,'+53,075'),(185,58,'±0,00 = +53,075'),(-15.1,-25,'CL +52,575')]:
        p_=l2p(uu,vv); ax.plot(*p_,marker='v',ms=2.2,c=INK,zorder=9); ax.text(p_[0]+1.5,p_[1]+0.4,txt,fontsize=3.4,zorder=9)
    # ---- dimensi batas (data ukur) ----
    sides=[('349,181 m',0,1,5),('142,370 m',1,2,24),('264,457 m',2,3,-4),('16,338 m',3,4,4),('74,532 m',4,5,5),('187,989 m',5,0,5)]
    cen=np.array(SITE.centroid.coords[0])
    for txt,i,j,off in sides:
        a=np.array(LOC[i]);b=np.array(LOC[j]); m=(a+b)/2; dv=b-a; n=np.array([-dv[1],dv[0]])/np.linalg.norm(dv)
        if np.dot(n,m-cen)<0: n=-n
        pt=m+n*off
        A_=np.array(l2p(*a));B_=np.array(l2p(*b)); ang=math.degrees(math.atan2(B_[1]-A_[1],B_[0]-A_[0]))
        ang = ang-180 if ang>90 else (ang+180 if ang<-90 else ang)
        ax.text(*l2p(*pt),txt,fontsize=4.8,ha='center',va='center',rotation=ang,weight='bold',zorder=10,bbox=dict(fc='white',ec='none',pad=0.3))
    def dimline(p0,p1,txt,fs=3.6):
        a=l2p(*p0);b=l2p(*p1)
        ax.plot([a[0],b[0]],[a[1],b[1]],c=INK,lw=PEN['hh'],zorder=9)
        ang=math.atan2(b[1]-a[1],b[0]-a[0])
        for q in (a,b):  # tick 45°
            ax.plot([q[0]-0.9*math.cos(ang+math.pi/4),q[0]+0.9*math.cos(ang+math.pi/4)],[q[1]-0.9*math.sin(ang+math.pi/4),q[1]+0.9*math.sin(ang+math.pi/4)],c=INK,lw=PEN['f'],zorder=9)
        m=((a[0]+b[0])/2,(a[1]+b[1])/2); d=math.degrees(ang); d = d-180 if d>90 else (d+180 if d<-90 else d)
        ax.text(m[0],m[1],txt,fontsize=fs,ha='center',va='center',rotation=d,zorder=9.5,bbox=dict(fc='white',ec='none',pad=0.2))
    U4=P['U0']-4
    dimline((U4,0),(U4,P['V_SB0']),'2,5',fs=2.8); dimline((U4,P['V_SB0']),(U4,P['V_SB1']),'60,00')
    dimline((U4,P['V_R0']),(U4,P['V_R1']),'15,00'); dimline((U4,P['V_NB0']),(U4,P['V_NB1']),'66,00')
    for k_ in range(0,6):
        dimline((P['U0']+23*k_,-9),(P['U0']+23*(k_+1),-9),'23,00')
    dimline((0,-9),(P['GSB'],-9),'12,00'); dimline((P['GSB'],-9),(P['U0'],-9),'32,00')
    dimline((P['GSB'],P['KANTOR_V0']-3),(P['GSB']+P['PARKIR_D'],P['KANTOR_V0']-3),'20,00')
    dimline((P['GSB']+P['PARKIR_D'],P['KANTOR_V0']-3),(P['U0'],P['KANTOR_V0']-3),'12,00')
    # ---- utara + skala ----
    nu=float(np.array([0,1])@ux); nv_=float(np.array([0,1])@vy); nd=np.array([-nu,nv_]); nd/=np.linalg.norm(nd)
    nx,ny=-8,176
    ax.add_patch(Circle((nx,ny),7,fill=False,ec=INK,lw=PEN['h'],zorder=9))
    tip=(nx+nd[0]*9,ny+nd[1]*9); bl=(nx-nd[0]*6+nd[1]*3,ny-nd[1]*6-nd[0]*3); br=(nx-nd[0]*6-nd[1]*3,ny-nd[1]*6+nd[0]*3)
    ax.add_patch(MPoly([tip,(nx,ny),bl],closed=True,fc=INK,ec=INK,lw=PEN['h'],zorder=9.5))
    ax.add_patch(MPoly([tip,(nx,ny),br],closed=True,fc='white',ec=INK,lw=PEN['h'],zorder=9.5))
    ax.text(nx+nd[0]*12,ny+nd[1]*12,'U',ha='center',va='center',fontsize=7,weight='bold',zorder=9.5)
    sx,sy=-75,-31
    for i in range(5):
        ax.add_patch(Rectangle((sx+i*10,sy),10,1.4,fc=INK if i%2==0 else 'white',ec=INK,lw=PEN['h'],zorder=9))
        ax.text(sx+i*10,sy+2.4,str(i*10),fontsize=3.6,ha='center')
    ax.text(sx+50,sy+2.4,'50 m',fontsize=3.6,ha='center')
    # ---- legenda material ----
    lx,ly=-365,-33
    items=[('roof','Atap metal gelombang (gudang)'),('rth','RTH / jeda kebakaran'),('grass','Rumput / taman'),
           ('conc','Perkerasan rigid beton'),('pav','Paving block (parkir)'),('water','Saluran / kali'),
           ('asp','Aspal jalan raya'),('small','Atap beton (kantor/utilitas)')]
    for i,(k_,t_) in enumerate(items):
        col=i//3; row=i%3; xx=lx+col*80; yy=ly+19-row*7; sq=[(xx,yy),(xx+8,yy),(xx+8,yy+4.5),(xx,yy+4.5)]
        if k_=='roof': S.lines(ax,sq,0,0.9,c=S.LIGHT,z=9)
        if k_=='rth': S.grass(ax,sq,sp=2.2,z=9)
        if k_=='grass': S.grass(ax,sq,sp=3.0,z=9)
        if k_=='conc': S.concrete(ax,sq,sp=2.2,z=9)
        if k_=='pav': S.paving(ax,sq,z=9)
        if k_=='water': S.water(ax,sq,sp=1.4,z=9)
        if k_=='asp': S.stipple(ax,sq,sp=0.55,s=0.1,z=9)
        if k_=='small': S.lines(ax,sq,45,0.8,c=S.LIGHT,z=9)
        ax.add_patch(MPoly(sq,closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=9.5))
        ax.text(xx+10,yy+2.2,t_,fontsize=4,va='center')
    xx=lx+240
    ax.plot([xx,xx+8],[ly+21,ly+21],c=INK,lw=PEN['xx'],ls=(0,(16,2.5,2.5,2.5))); ax.text(xx+10,ly+21,'Batas lahan (data ukur)',fontsize=4,va='center')
    ax.plot([xx,xx+8],[ly+14,ly+14],c=INK,lw=PEN['f'],ls=(0,(8,2,1.5,2,1.5,2))); ax.text(xx+10,ly+14,'Garis sempadan bangunan',fontsize=4,va='center')
    ax.plot([xx+1,xx+7],[ly+7,ly+7],c=INK,lw=PEN['xx']*2.2,solid_capstyle='butt'); ax.text(xx+10,ly+7,'Pintu loading + kanopi',fontsize=4,va='center')
    # ---- data tapak + catatan ----
    tx,ty=-152,190
    rows=[('Luas lahan',f"{A_SITE:,.0f} m²"),('Gudang ('+str(len(gud))+' unit)',f"{A_GUD:,.0f} m²"),
          ('Total lantai dasar',f"{A_BLD:,.0f} m²"),('KDB  (maks 60%)',f"{KDB*100:.1f} %"),('KDH  (min 20%)',f"{KDH*100:.1f} %"),
          ('KLB  (maks 7)',f"{KLB:.2f}"),('Peil ±0,00 gudang','+53,075 (CL+0,50)')]
    ax.text(tx,ty+3,'DATA TAPAK',fontsize=5,weight='bold')
    ax.plot([tx,tx+58],[ty+1.5,ty+1.5],c=INK,lw=PEN['s'])
    for i,(a_,b_) in enumerate(rows):
        yy=ty-i*4.6
        ax.text(tx,yy,a_,fontsize=4.4,va='top'); ax.text(tx+58,yy,b_.replace(',','#').replace('.',',').replace('#','.'),fontsize=4.4,va='top',ha='right',weight='bold')
        ax.plot([tx,tx+58],[yy-3.9,yy-3.9],c=S.LIGHT,lw=PEN['hh'])
    notes=('CATATAN:\n1. Batas & luas dari Gambar Ukur Lahan Sawah/Tebu Mojowiryo (UTM WGS84 49S).\n'
           '2. GSB 12,00 m dari batas persil = asumsi; final ikut KKPR/KRK & rekomendasi sempadan saluran.\n'
           '3. Unit arsir pada sketsa dijadikan RTH/jeda kebakaran agar KDB ≤ 60%.\n'
           '4. Peil & urugan: acuan CL jalan +52,575; elevasi final ikut rekomendasi peil banjir.')
    ax.text(-88,193,notes,fontsize=3.7,va='top',linespacing=1.45)
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-01_preview.png',dpi=110); plt.close(fig)

