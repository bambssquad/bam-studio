# ARS-06 gudang tipikal + ARS-07 lini repacking & mezzanine  (di-exec di dalam make.py)
# PARAMS TERKUNCI (Bam, 03-12-2026): bentang 23 m, portal @6 m, kolom WF 250 h 6 m di atas umpak 1,5 m (atas kolom +7,50),
# kuda-kuda WF 250 i=13°, gording CNP 125, seng 0,40 mm. Lini A8: 4 lini x 10 org + mezzanine QC.
import style as S
from matplotlib.patches import Arc
from matplotlib.collections import LineCollection as _LC
PEN=S.PEN
T13=math.tan(math.radians(13)); EAVE=7.5; RD=0.25/math.cos(math.radians(13)); GH=0.125; SH=0.02
GW,GL=23.0,60.0
def _d(x): return -x if x<0 else (x-GW if x>GW else min(x,GW-x))
def yb(x): return EAVE+_d(x)*T13
def yt(x): return yb(x)+RD
def rs(x): return yt(x)+GH+SH
PARAPET=round(rs(0)+1.0,2); RIDGE=round(rs(GW/2),2)

def _ax(fig,x,y,xr,yr,sc):
    w=(xr[1]-xr[0])*1000/sc; h=(yr[1]-yr[0])*1000/sc
    a=fig.add_axes([x/420,y/297,w/420,h/297]); a.set_xlim(*xr); a.set_ylim(*yr); a.set_aspect('equal'); a.axis('off'); return a
def _title(pax,x,y,code,txt,sc):
    pax.add_patch(Circle((x+4,y),4,fill=False,ec=INK,lw=PEN['s'])); pax.text(x+4,y,code,fontsize=7,ha='center',va='center',weight='bold')
    pax.text(x+11,y+1.2,txt,fontsize=7,weight='bold',va='center'); pax.plot([x+11,x+11+len(txt)*1.95],[y-1.3,y-1.3],c=INK,lw=PEN['s'])
    pax.text(x+11,y-4,f'SKALA {sc}',fontsize=4.8,va='center')
def _rect(ax,x0,y0,x1,y1,lw=PEN['s'],fc='none',ec=INK,z=5,ls='solid'):
    p=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; ax.add_patch(MPoly(p,closed=True,fc=fc,ec=ec,lw=lw,zorder=z,ls=ls)); return p
def _poly(ax,p,lw=PEN['s'],fc='none',ec=INK,z=5,ls='solid'): ax.add_patch(MPoly(p,closed=True,fc=fc,ec=ec,lw=lw,zorder=z,ls=ls)); return p
def _conc(ax,pts,k=0.05,seed=1,z=4):
    clip=S._clip(ax,pts,z=z); rng=np.random.default_rng(seed); a=np.array(pts); (x0,y0),(x1,y1)=a.min(0),a.max(0)
    n=int((x1-x0)*(y1-y0)/(k*k*6))+1; d=np.c_[rng.uniform(x0,x1,n),rng.uniform(y0,y1,n)]
    sc=ax.scatter(d[:,0],d[:,1],s=0.12,c=S.HAT,lw=0,zorder=z); sc.set_clip_path(clip); segs=[]
    for px,py in d[:max(1,n//7)]:
        s=k*rng.uniform(0.8,1.4); aa=rng.uniform(0,6.28); t=[(px+s*math.cos(aa+j*2.1),py+s*math.sin(aa+j*2.1)) for j in range(3)]
        segs+=[[t[0],t[1]],[t[1],t[2]],[t[2],t[0]]]
    lc=_LC(segs,lw=PEN['hh'],colors=S.HAT,zorder=z); lc.set_clip_path(clip); ax.add_collection(lc)
def _h45(ax,p,sp,z=6.1,ang=45,c=None): S.lines(ax,p,ang,sp,lw=PEN['hh'],c=c or S.HAT,z=z)
def _dimh(ax,x0,x1,y,t,fs=4.0,tk=0.25,ext=None,below=False):
    ax.plot([x0,x1],[y,y],c=INK,lw=PEN['hh'],zorder=8)
    for x in (x0,x1):
        ax.plot([x-tk*.6,x+tk*.6],[y-tk*.6,y+tk*.6],c=INK,lw=PEN['s'],zorder=8)
        if ext is not None: ax.plot([x,x],[ext,y+(tk if y>ext else -tk)],c=INK,lw=PEN['hh'],zorder=8)
    ax.text((x0+x1)/2,y+(-tk*.5 if below else tk*.5),t,fontsize=fs,ha='center',va='top' if below else 'bottom',zorder=8)
def _dimv(ax,x,y0,y1,t,fs=4.0,tk=0.25,right=False):
    ax.plot([x,x],[y0,y1],c=INK,lw=PEN['hh'],zorder=8)
    for y in (y0,y1): ax.plot([x-tk*.6,x+tk*.6],[y-tk*.6,y+tk*.6],c=INK,lw=PEN['s'],zorder=8)
    ax.text(x+(tk*.6 if right else -tk*.6),(y0+y1)/2,t,fontsize=fs,rotation=90,ha='left' if right else 'right',va='center',zorder=8)
def _lev(ax,x,y,t,s=0.35,fs=4.0):
    ax.add_patch(MPoly([(x,y),(x-s*.55,y+s*.85),(x+s*.55,y+s*.85)],closed=True,fc='white',ec=INK,lw=PEN['s'],zorder=9))
    ax.plot([x-s*.9,x+s*1.6],[y,y],c=INK,lw=PEN['hh'],zorder=9)
    ax.text(x+s*.75,y+s*.5,t,fontsize=fs,va='bottom',zorder=9,bbox=dict(fc='white',ec='none',pad=0.1))
def _lead(ax,xy,xt,t,fs=3.7):
    ax.annotate(t,xy=xy,xytext=xt,fontsize=fs,va='center',ha='left',annotation_clip=False,zorder=10,
                arrowprops=dict(arrowstyle='-',lw=PEN['hh'],color=INK,shrinkA=0.5,shrinkB=0,connectionstyle='arc3'))
    ax.plot(*xy,'o',ms=1.1,c=INK,zorder=10,clip_on=False)
def _bub(ax,x,y,t,r=0.75,fs=4.2):
    ax.add_patch(Circle((x,y),r,fc='white',ec=INK,lw=PEN['s'],zorder=9)); ax.text(x,y,t,fontsize=fs,ha='center',va='center',zorder=9.5)
def _arr(ax,a,b,ls='solid',lw=None,ms=5):
    ax.annotate('',xy=b,xytext=a,annotation_clip=False,arrowprops=dict(arrowstyle='-|>',mutation_scale=ms,lw=lw or PEN['s'],color=INK,ls=ls),zorder=10)

def _shell(ax,sp=0.35,grid=True,r=0.75,fs=4.2):
    """denah cangkang unit tipikal: X = sepanjang unit (0 belakang → 60 depan/pintu), Y = lebar (A=0, B=23)"""
    L,W=GL,GW
    if grid:
        for i in range(11):
            X=6*i; ax.plot([X,X],[-1.9,W+1.9],c=INK,lw=PEN['hh'],ls=(0,(12,3,2,3)),zorder=2)
            _bub(ax,X,-1.9-r,str(i+1),r,fs); _bub(ax,X,W+1.9+r,str(i+1),r,fs)
        for Y,t in ((0,'A'),(W,'B')):
            ax.plot([-1.9,L+1.0],[Y,Y],c=INK,lw=PEN['hh'],ls=(0,(12,3,2,3)),zorder=2); _bub(ax,-1.9-r,Y,t,r,fs)
    for x0,x1,y0,y1 in [(0,L,-0.075,0.075),(0,L,W-0.075,W+0.075),(L-0.15,L,0.075,6),(L-0.15,L,17,19.5),(L-0.15,L,20.5,W-0.075),
                        (0,0.15,0.075,11),(0,0.15,12,W-0.075)]:
        p=_rect(ax,x0,y0,x1,y1,lw=PEN['m'],fc='white',z=6); _h45(ax,p,sp)
    for X,Y,k in [(6*i,0,'p') for i in range(11)]+[(6*i,W,'p') for i in range(11)]+[(0,6,'g'),(0,17,'g'),(L,6,'g'),(L,17,'g')]:
        _rect(ax,X-0.2,Y-0.2,X+0.2,Y+0.2,fc='#d4d4d4',lw=PEN['s'],z=7)
        dx,dy=(0.0625,0.125) if k=='p' else (0.125,0.0625); _rect(ax,X-dx,Y-dy,X+dx,Y+dy,fc=INK,lw=0,z=7.5)
    # pintu geser 2 daun 11 x 5 m + rel
    ax.plot([L+0.13,L+0.13],[0.4,W-0.4],c=INK,lw=PEN['hh'],ls=(0,(4,2)),zorder=6)
    for y0,y1 in ((6,11.5),(11.5,17)): _rect(ax,L+0.08,y0,L+0.18,y1,fc='white',lw=PEN['s'],z=6.5)
    _arr(ax,(L+0.9,9.6),(L+0.9,7.4),ms=3.5); _arr(ax,(L+0.9,13.4),(L+0.9,15.6),ms=3.5)
    # pintu orang depan (masuk) + pintu darurat belakang (buka keluar)
    ax.plot([L-0.15,L-1.15],[19.5,19.5],c=INK,lw=PEN['s'],zorder=6); ax.add_patch(Arc((L-0.15,19.5),2,2,theta1=90,theta2=180,lw=PEN['hh'],color=INK,zorder=6))
    ax.plot([0,-1.0],[11,11],c=INK,lw=PEN['s'],zorder=6); ax.add_patch(Arc((0,11),2,2,theta1=90,theta2=180,lw=PEN['hh'],color=INK,zorder=6))

# =====================================================================================================
def sheet_gudang(pdf):
    fig=plt.figure(figsize=A3)
    kop(fig,'GUDANG TIPIKAL 23 × 60 m\nDENAH, TAMPAK, POTONGAN','ARS-06','TERTERA','06 / 07')
    pax=fig.add_axes([0,0,1,1]); pax.set_xlim(0,420); pax.set_ylim(0,297); pax.axis('off')
    L,W=GL,GW
    # ---------------- A. DENAH 1:250 ----------------
    ax=_ax(fig,22,147,(-3.6,65.6),(-6.6,28.2),250)
    _shell(ax)
    _rect(ax,L,4,L+4,19,lw=PEN['s'],ls=(0,(5,2)),z=5)                                   # kanopi
    p=_rect(ax,L+0.2,6,L+4,17,lw=0,z=4); S.lines(ax,p,90,0.35,lw=PEN['hh'],c=S.LIGHT,z=4)
    ax.text(L+2.5,11.5,'RAMP 1:8  (±0,00 → −0,50)',fontsize=3.6,rotation=90,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(L+3.4,4.6,'kanopi +5,60',fontsize=3.2,rotation=90,va='bottom',ha='center')
    ax.text(30,12.6,'GUDANG TIPIKAL  23 × 60 m  =  1.380 m²',fontsize=6.4,weight='bold',ha='center',va='bottom',zorder=8)
    ax.text(30,12.0,'lantai ±0,00 (= +53,075)  •  beton K-350 t=20 cm + floor hardener',fontsize=4.2,ha='center',va='top',zorder=8)
    ax.text(30,9.6,'tata letak rak / lini per zona → ARS-05 & ARS-07',fontsize=4.0,style='italic',ha='center',color='#444')
    for Y,va in ((0.35,'bottom'),(W-0.35,'top')):
        ax.text(42,Y,'FIREWALL bata ringan t=15 cm  •  parapet +8,90  •  batas unit sebelah',fontsize=3.4,ha='center',va=va,zorder=8)
    ax.text(0.9,8.9,'pintu darurat\n(buka keluar)',fontsize=3.0,rotation=90,ha='center',va='center')
    ax.text(L-1.3,20.0,'pintu orang',fontsize=3.0,rotation=90,ha='center',va='center')
    ax.text(L+0.9,11.5,'PINTU GESER 2 DAUN\n11,00 × 5,00 m',fontsize=3.0,rotation=90,ha='center',va='center',bbox=dict(fc='white',ec='none',pad=0.15),zorder=9)
    # potongan
    for (a,b),lab in (((-1.2,13.0),'A'),((64.9,13.0),'A')):
        ax.plot([a-0.8 if a<0 else a-0.6, a+0.6 if a<0 else a+0.8],[b,b],c=INK,lw=PEN['b'],zorder=9); _bub(ax,a,b+0.9,lab,0.55,4)
        _arr(ax,(a,b),(a,b-1.3),lw=PEN['s'],ms=4)
    ax.plot([-1.2,64.9],[13,13],c=INK,lw=PEN['hh'],ls=(0,(8,3)),zorder=3)
    for b in (-1.4,24.4):
        ax.plot([27,27],[b-0.5,b+0.5],c=INK,lw=PEN['b'],zorder=9); _bub(ax,28.0,b,'B',0.55,4); _arr(ax,(27,b),(25.7,b),ms=4)
    ax.plot([27,27],[-1.4,24.4],c=INK,lw=PEN['hh'],ls=(0,(8,3)),zorder=3)
    for i in range(10): _dimh(ax,6*i,6*i+6,-4.4,'6,00',fs=3.8)
    _dimh(ax,0,L,-5.9,'60,00',fs=4.4)
    _dimv(ax,-1.2,0,W,'23,00',fs=4.2)
    for y0,y1,t in ((0,6,'6,00'),(6,17,'11,00'),(17,W,'6,00')): _dimv(ax,L+4.9,y0,y1,t,fs=3.6,right=True)
    _dimh(ax,L,L+4,19.6,'4,00',fs=3.4)
    _title(pax,22,142,'A','DENAH GUDANG TIPIKAL (BLOK A 23×60, BLOK B 23×60–84)','1 : 250')

    # ---------------- B. TAMPAK DEPAN 1:300 ----------------
    ax=_ax(fig,312,229,(-2.2,25.2),(-1.2,11.6),300)
    ax.plot([-2.2,25.2],[-0.5,-0.5],c=INK,lw=PEN['b'],zorder=6)
    for x in np.arange(-2.0,25.0,0.6): ax.plot([x,x-0.3],[-0.5,-0.8],c=INK,lw=PEN['hh'])
    _rect(ax,-0.2,-0.5,W+0.2,0,lw=PEN['s'],z=5)
    top=[(0.2,rs(0.2)),(GW/2,rs(GW/2)),(W-0.2,rs(W-0.2))]
    seng=[(0.2,3),(6,3),(6,5.3),(17,5.3),(17,3),(W-0.2,3)]+top[::-1]
    _poly(ax,seng,lw=PEN['s'],fc='white',z=4); S.lines(ax,seng,90,0.18,lw=PEN['hh'],c=S.LIGHT,z=4.1)
    ax.plot([x for x,_ in top],[y+0.14 for _,y in top],c=INK,lw=PEN['m'],zorder=6); ax.plot([x for x,_ in top],[y for _,y in top],c=INK,lw=PEN['s'],zorder=6)
    for x0,x1 in ((0.2,6),(17,W-0.2)):
        p=_rect(ax,x0,0,x1,3,lw=PEN['s'],fc='white',z=4.5); S.lines(ax,p,0,0.25,lw=PEN['hh'],c=S.LIGHT,z=4.6)
    for x0 in (-0.2,W-0.2): _rect(ax,x0,-0.5,x0+0.4,PARAPET,lw=PEN['m'],fc='white',z=6); _rect(ax,x0-0.05,PARAPET-0.12,x0+0.45,PARAPET,lw=PEN['s'],fc='white',z=6.1)
    p=_rect(ax,6,0,17,5.0,lw=PEN['m'],fc='white',z=5); S.lines(ax,p,0,0.5,lw=PEN['hh'],c=S.HAT,z=5.1); ax.plot([11.5,11.5],[0,5],c=INK,lw=PEN['s'],zorder=5.2)
    _rect(ax,6,5.0,17,5.3,lw=PEN['s'],fc='#bbb',z=5.3)
    _rect(ax,19.5,0,20.5,2.1,lw=PEN['s'],fc='white',z=5)
    _rect(ax,4,5.55,19,5.85,lw=PEN['m'],fc='white',z=7)
    _rect(ax,7.0,7.75,16.0,8.95,lw=PEN['s'],fc='white',z=7); ax.text(11.5,8.35,'INScom®',fontsize=7.5,weight='bold',ha='center',va='center',zorder=7.5)
    ax.add_patch(Circle((GW/2,RIDGE+0.42),0.3,fc='white',ec=INK,lw=PEN['s'],zorder=7)); _rect(ax,GW/2-0.12,RIDGE,GW/2+0.12,RIDGE+0.15,fc='white',z=7)
    for y,t in ((-0.5,'−0,50'),(0,'±0,00'),(3.0,'+3,00'),(5.0,'+5,00'),(EAVE,'+7,50'),(PARAPET,f'+{PARAPET:.2f}'.replace('.',',')),(RIDGE,f'+{RIDGE:.2f}'.replace('.',','))):
        _lev(ax,W+0.9,y,t,s=0.42,fs=3.6)
    _title(pax,312,221,'B','TAMPAK DEPAN (SISI PINTU)','1 : 300')

    # spesifikasi
    spec=('SPESIFIKASI GUDANG TIPIKAL\n'
          '• Portal baja bentang 23,00 m, jarak portal 6,00 m (10 bay).\n'
          '• Kolom WF 250×125×6×9 h=6,00 m di atas umpak beton 1,50 m\n   → atas kolom +7,50.\n'
          '• Kuda-kuda WF 250×125×6×9, kemiringan 13°, haunch di joint.\n'
          '• Gording CNP 125×50×20×2,3 @ ±1,00 m + trekstang Ø10.\n'
          '• Atap seng gelombang BJLS t=0,40 mm, skylight ±10%%,\n   ventilator turbin @ 6 m; bubungan +%s.\n'
          '• Firewall bata ringan t=15 cm tiap batas unit, parapet +%s.\n'
          '• Dinding depan/belakang: bata h 3,00 m + seng t=0,40 mm.\n'
          '• Pintu geser baja 11,00 × 5,00 m + pintu orang; pintu\n   darurat belakang buka keluar (Permen PU 26/2008).\n'
          '• Kanopi baja 4,00 m, +5,60; ramp beton 1:8.') % (f'{RIDGE:.2f}'.replace('.',','),f'{PARAPET:.2f}'.replace('.',','))
    pax.text(305,214,spec,fontsize=4.1,va='top',linespacing=1.45)

    # ---------------- C. POTONGAN B-B 1:175 ----------------
    ax=_ax(fig,18,60,(-4.0,24.6),(-2.6,11.3),175)
    X0,X1=-4.0,24.6
    p=_rect(ax,X0,-2.6,X1,-1.05,lw=0,z=1); _h45(ax,p,0.32,z=1.1,c=S.LIGHT)
    p=_rect(ax,X0,-1.05,X1,-0.2,lw=0,z=1); S.stipple(ax,p,sp=0.11,s=0.25,seed=5,z=1.1)
    ax.plot([X0,X1],[-1.05,-1.05],c=INK,lw=PEN['s'],zorder=3,ls=(0,(6,2)))
    p=_rect(ax,X0,-0.2,X1,0,lw=PEN['m'],fc='white',z=3); _conc(ax,p,k=0.045,seed=3,z=3.1)
    for xc in (0,GW):
        _rect(ax,xc-0.8,-2.30,xc+0.8,-1.95,lw=PEN['s'],ls=(0,(4,2)),z=3.5); _rect(ax,xc-0.2,-1.95,xc+0.2,-0.2,lw=PEN['s'],ls=(0,(4,2)),z=3.5)
        ax.plot([xc-0.9,xc+0.9],[-2.35,-2.35],c=INK,lw=PEN['hh'],ls=(0,(4,2)),zorder=3.5)
        p=_rect(ax,xc-0.125,-0.6,xc+0.125,-0.2,lw=PEN['s'],fc='#d8d8d8',z=3.6)
        _rect(ax,xc-0.2,0,xc+0.2,1.5,lw=PEN['s'],fc='white',z=5); _rect(ax,xc-0.125,1.5,xc+0.125,EAVE,lw=PEN['s'],fc='white',z=5)
        ax.plot([xc-0.18,xc+0.18],[1.51,1.51],c=INK,lw=PEN['m'],zorder=5.2)
        p=_rect(ax,xc-0.075,0,xc+0.075,PARAPET,lw=PEN['b'],fc='white',z=6); _h45(ax,p,0.11)
        _rect(ax,xc-0.12,PARAPET-0.08,xc+0.12,PARAPET,lw=PEN['s'],fc=INK,z=6.2)
        for sg in (-1,1):
            ax.plot([xc+sg*0.08,xc+sg*0.08,xc+sg*0.45,xc+sg*0.45],[rs(0)+0.05,7.62,7.62,rs(0)+0.05],c=INK,lw=PEN['s'],zorder=6.3)
    def rafter(a,b):
        xs=[a,b] if (_d(a)<_d(b))==(_d(b)<_d(a)) else [a,b]
        if a<GW/2<b: xs=[a,GW/2,b]
        top=[(x,yt(x)) for x in xs]; bot=[(x,yb(x)) for x in xs[::-1]]
        _poly(ax,top+bot,lw=PEN['s'],fc='white',z=5.5)
    rafter(0.125,GW-0.125); rafter(-4.2,-0.125); rafter(GW+0.125,GW+1.8)
    for xc,sg in ((0.125,1),(GW-0.125,-1),(-0.125,-1),(GW+0.125,1)):
        _poly(ax,[(xc,yb(xc)),(xc+sg*1.5,yb(xc+sg*1.5)),(xc,yb(xc)-0.25)],lw=PEN['s'],fc='white',z=5.5)
    ax.plot([GW/2,GW/2],[yb(GW/2),yt(GW/2)],c=INK,lw=PEN['m'],zorder=5.6)
    gx=list(np.linspace(0.4,11.3,12))+[GW-d for d in np.linspace(0.4,11.3,12)]+[-d for d in np.linspace(0.4,3.9,4)]+[GW+d for d in (0.4,1.4)]
    for x in gx: _rect(ax,x-0.035,yt(x),x+0.035,yt(x)+GH,lw=0,fc=INK,z=5.8)
    xs=np.linspace(X0,X1,900); ys=np.array([rs(x) for x in xs]); ys[(np.abs(xs)<0.45)|(np.abs(xs-GW)<0.45)]=np.nan
    ax.plot(xs,ys,c=INK,lw=PEN['m'],zorder=6)
    ax.plot([13.2,15.6],[rs(13.2)+0.04,rs(15.6)+0.04],c=INK,lw=PEN['b'],zorder=6.1)
    ax.add_patch(Circle((GW/2,RIDGE+0.45),0.3,fc='white',ec=INK,lw=PEN['s'],zorder=7)); _rect(ax,GW/2-0.12,RIDGE,GW/2+0.12,RIDGE+0.16,fc='white',z=7)
    # rak (ilustrasi)
    for x0,x1 in ((0.7,1.8),(4.8,7.2),(10.3,12.7),(15.8,18.2),(21.2,22.3)):
        _rect(ax,x0,0,x1,6.0,lw=PEN['hh'],ec='#777',ls=(0,(3,2)),z=4)
        for y in (1.5,3.0,4.5): ax.plot([x0,x1],[y,y],c='#777',lw=PEN['hh'],ls=(0,(3,2)),zorder=4)
    ax.text(9.0,2.5,'lorong reach truck 3,00',fontsize=3.3,ha='center',color='#555',rotation=90)
    ax.text(3.3,6.15,'rak selektif 4 tingkat h 6,00 (ilustrasi)',fontsize=3.2,color='#555',va='bottom')
    _dimh(ax,0,GW,6.9,'23,00  —  bentang portal (tanpa kolom tengah)',fs=4.0)
    for y,t in ((-2.30,'−2,30'),(-1.05,'−1,05 t.asli'),(0,'±0,00'),(1.5,'+1,50'),(EAVE,'+7,50'),(PARAPET,f'+{PARAPET:.2f}'.replace('.',',')),(RIDGE,f'+{RIDGE:.2f}'.replace('.',','))):
        _lev(ax,-3.2,y,t,s=0.38,fs=3.6)
    labs=[((GW/2,RIDGE+0.75),'Ventilator turbin Ø60 cm @ 6,00 m (bubungan)'),((14.4,rs(14.4)+0.05),'Skylight polycarbonate ±10% luas atap'),
          ((17.5,rs(17.5)),'Atap seng gelombang BJLS t=0,40 mm'),((18.6,yt(18.6)+0.07),'Gording CNP 125×50×20×2,3 @ ±1,00 m'),
          ((20.0,(yb(20)+yt(20))/2),'Kuda-kuda WF 250×125×6×9, i = 13°'),((22.3,yb(22.3)-0.13),'Haunch + pelat ujung (sambungan baut)'),
          ((GW+0.3,7.75),'Talang box galvalum + parapet firewall'),((GW+0.04,5.3),'Firewall bata ringan t=15 cm (≥2 jam)'),
          ((GW+0.1,3.7),'Kolom WF 250×125×6×9, h = 6,00 m'),((GW+0.17,0.9),'Umpak beton 40/40 h=1,50 m (K-300)'),
          ((21.0,-0.1),'Lantai beton K-350 t=20 cm, wiremesh M8 2 lps + floor hardener'),((21.0,-0.65),'Urugan sirtu dipadatkan ≥95%'),
          ((GW+0.6,-2.12),'Footplat + pedestal 40/40 (ikut STR & sondir)')]
    for i,(xy,t) in enumerate(labs): _lead(ax,xy,(24.95,10.9-i*1.0),t,fs=3.5)
    _title(pax,18,54,'C','POTONGAN B-B (MELINTANG)','1 : 175')

    # ---------------- D. POTONGAN A-A 1:400 ----------------
    ax=_ax(fig,228,113,(-2.6,67.0),(-0.9,12.0),400)
    ax.plot([0,L],[0,0],c=INK,lw=PEN['b'],zorder=6); ax.plot([0,L],[-0.2,-0.2],c=INK,lw=PEN['hh'],zorder=6)
    ax.plot([L,L+4,67],[0,-0.5,-0.5],c=INK,lw=PEN['m'],zorder=6); ax.plot([-2.6,0],[-0.15,-0.15],c=INK,lw=PEN['m'],zorder=6)
    for i in range(11):
        X=6*i; _rect(ax,X-0.2,0,X+0.2,1.5,lw=PEN['hh'],fc='white',z=4); ax.plot([X,X],[1.5,EAVE],c=INK,lw=PEN['s'],zorder=4)
        _rect(ax,X-0.07,yb(0)-0.25,X+0.07,yt(GW/2),lw=PEN['hh'],fc='white',z=4.2); _bub(ax,X,11.55,str(i+1),0.5,3)
        if i<10: _dimh(ax,X,X+6,-0.75,'6,00',fs=3.0,tk=0.3,below=True)
    for d in np.linspace(0.4,11.3,12): ax.plot([0.15,L-0.15],[yt(d)+GH]*2,c=S.LIGHT,lw=PEN['hh'],zorder=3)
    for x0 in (0,54):
        ax.plot([x0,x0+6],[1.5,EAVE],c=INK,lw=PEN['hh'],ls=(0,(3,2)),zorder=4); ax.plot([x0,x0+6],[EAVE,1.5],c=INK,lw=PEN['hh'],ls=(0,(3,2)),zorder=4)
    ax.plot([0,L],[RIDGE,RIDGE],c=INK,lw=PEN['m'],zorder=6)
    p=_rect(ax,0,2.1,0.15,3.0,lw=PEN['m'],fc='white',z=6); _h45(ax,p,0.15); _rect(ax,0,3.0,0.15,RIDGE,lw=PEN['m'],fc='white',z=6)
    ax.plot([-0.05,-0.05],[0,2.1],c=INK,lw=PEN['s'],zorder=6)
    _rect(ax,L-0.25,5.0,L,5.3,lw=0,fc=INK,z=6); _rect(ax,L-0.15,5.3,L,RIDGE,lw=PEN['m'],fc='white',z=6)
    ax.plot([L+0.12,L+0.12],[0,5],c=INK,lw=PEN['s'],zorder=6)
    _poly(ax,[(L,5.6),(L+4,5.6),(L+4,5.85),(L,5.85)],lw=PEN['s'],fc=INK,z=6); ax.plot([L+4,L],[5.85,7.3],c=INK,lw=PEN['hh'],zorder=6)
    ax.text(30,8.6,'firewall unit (latar)  •  ikatan angin Ø16 + turnbuckle di bay ujung',fontsize=3.2,ha='center',color='#444',zorder=7,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(L+0.4,2.6,'pintu geser',fontsize=2.9,rotation=90,va='center'); ax.text(0.5,1.0,'PD',fontsize=2.9)
    for y,t in ((0,'±0,00'),(5.0,'+5,00'),(EAVE,'+7,50'),(RIDGE,f'+{RIDGE:.2f}'.replace('.',','))): _lev(ax,-2.0,y,t,s=0.6,fs=3.3)
    _title(pax,228,106,'D','POTONGAN A-A (MEMANJANG)','1 : 400')

    # ---------------- E. DETAIL UMPAK 1:100 ----------------
    ax=_ax(fig,232,52,(-1.2,1.2),(-2.45,1.9),100)
    p=_rect(ax,-1.2,-2.45,1.2,-1.05,lw=0,z=1); _h45(ax,p,0.12,z=1.1,c=S.LIGHT)
    p=_rect(ax,-1.2,-1.05,1.2,-0.2,lw=0,z=1); S.stipple(ax,p,sp=0.05,s=0.2,seed=8,z=1.1)
    for x0,x1 in ((-1.2,-0.2),(0.2,1.2)):
        p=_rect(ax,x0,-0.2,x1,0,lw=PEN['m'],fc='white',z=3); _conc(ax,p,k=0.03,seed=4,z=3.1)
    p=_rect(ax,0.2,-0.6,1.2,-0.2,lw=PEN['m'],fc='white',z=3); _conc(ax,p,k=0.03,seed=6,z=3.1)
    p=_rect(ax,-0.8,-2.30,0.8,-1.95,lw=PEN['m'],fc='white',z=3); _conc(ax,p,k=0.03,seed=7,z=3.1)
    _rect(ax,-0.9,-2.35,0.9,-2.30,lw=PEN['s'],fc='#ccc',z=3)
    p=_rect(ax,-0.2,-1.95,0.2,1.47,lw=PEN['m'],fc='white',z=3); _conc(ax,p,k=0.03,seed=9,z=3.1)
    for x in (-0.15,0.15): ax.plot([x,x,x+(0.45 if x>0 else -0.45)],[1.42,-2.22,-2.22],c=INK,lw=PEN['s'],zorder=3.3)
    for y in np.arange(-1.85,1.4,0.15): ax.plot([-0.15,0.15],[y,y],c=INK,lw=PEN['hh'],zorder=3.3)
    _rect(ax,-0.19,1.47,0.19,1.50,lw=0,fc='#888',z=3.4); _rect(ax,-0.18,1.50,0.18,1.512,lw=0,fc=INK,z=3.5)
    for x in (-0.1,0.1): ax.plot([x,x],[1.0,1.58],c=INK,lw=PEN['s'],zorder=3.6)
    _rect(ax,-0.125,1.512,0.125,1.85,lw=PEN['s'],fc='white',z=3.5)
    ax.plot([-0.2,-0.05,0.05,0.2],[1.85,1.80,1.90,1.85],c=INK,lw=PEN['s'],zorder=3.7)
    for i,(xy,t) in enumerate([((0.1,1.56),'angkur 4 M19 L=50 cm'),((0.18,1.51),'base plate 12 mm + grout 3 cm'),
                               ((0.2,0.8),'umpak 40/40, 8D16 sk D10-150'),((0.6,-0.1),'lantai beton t=20 cm'),
                               ((0.9,-0.4),'sloof 25/40'),((0.2,-1.3),'pedestal 40/40'),((0.6,-2.12),'footplat t=35 cm'),
                               ((0.85,-2.33),'lantai kerja 5 cm')]):
        _lead(ax,xy,(1.35,1.7-i*0.55),t,fs=3.4)
    pax.text(268,100,'E',fontsize=7,weight='bold'); pax.text(273,100,'DETAIL UMPAK & BASE PLATE  •  1 : 100',fontsize=5.2,weight='bold')
    note=('CATATAN STRUKTUR\n'
          '1. Profil = parameter terkunci: kolom & kuda-kuda WF 250×125×6×9,\n    gording CNP 125×50×20×2,3, atap seng t=0,40 mm.\n'
          '2. (!) Cek kasar: bentang 23 m tanpa kolom tengah dengan WF 250\n'
          '    → momen perlu ±160–390 kNm, kapasitas φMp WF 250×125 ±80 kNm.\n'
          '    Opsi: kolom tengah (2 × 11,50 m) / WF 400×200 / tapered —\n    WAJIB dihitung STR sebelum DED.\n'
          '3. Baja BJ 41 (fy 250 MPa), baut A325, las E70XX, cat zinc chromate.\n'
          '4. Beton struktur K-300, lantai K-350; tulangan BJTS 420.\n'
          '5. Dimensi pondasi menunggu sondir (min. 2 titik / blok).')
    pax.text(300,92,note,fontsize=3.9,va='top',linespacing=1.45)
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-06_preview.png',dpi=110); plt.close(fig)

# =====================================================================================================
def sheet_lini(pdf):
    fig=plt.figure(figsize=A3)
    kop(fig,'LAYOUT LINI REPACKING (UNIT A8)\n& TOILET KARYAWAN','ARS-07','TERTERA','07 / 07')
    pax=fig.add_axes([0,0,1,1]); pax.set_xlim(0,420); pax.set_ylim(0,297); pax.axis('off')
    L,W=GL,GW
    ax=_ax(fig,18,128,(-2.2,66.0),(-4.4,27.0),200)
    _shell(ax,sp=0.3)
    # lampu highbay (latar)
    for X in np.arange(3,60,6):
        for Y in (5.75,11.5,17.25): ax.add_patch(Circle((X,Y),0.28,fill=False,ec='#999',lw=PEN['hh'],zorder=2.5))
    # mezzanine
    p=_rect(ax,0.15,0.075,6,W-0.075,lw=PEN['s'],ls=(0,(5,2)),z=5); _h45(ax,p,0.7,z=4.5,c='#aaa')
    ax.text(3.0,16.2,'BAY BELAKANG ±0,00  (detail B)\ntoilet pria/wanita • loker & ganti ESD\npanel SDP & kompresor',fontsize=3.3,rotation=90,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.3))
    _arr(ax,(5.5,11.5),(0.4,11.5),lw=PEN['s'],ms=4); ax.text(3.0,10.75,'jalur evakuasi',fontsize=2.9,ha='center',va='top',zorder=8)
    # rak line-side (supermarket)
    p=_rect(ax,7,4.6,9,20.4,lw=PEN['s'],fc='white',z=6); S.lines(ax,p,0,0.8,lw=PEN['hh'],c=S.HAT,z=6.1)
    ax.text(8,12.5,'RAK FEEDING (flow rack)',fontsize=3.0,rotation=90,ha='center',va='center',zorder=7,bbox=dict(fc='white',ec='none',pad=0.15))
    # lini
    ST=[(12,17,'S1'),(17,22,'S2'),(22,28,'S3'),(28,33,'S4'),(33,38,'S5'),(38,42,'S6')]
    C=[6.15,10.25,14.35,18.45]
    for k,c in enumerate(C):
        p=_rect(ax,12,c-0.3,42,c+0.3,lw=PEN['s'],fc='white',z=6); S.lines(ax,p,90,0.3,lw=PEN['hh'],c=S.HAT,z=6.1)
        for x0,x1,s in ST:
            for sg in (1,-1):
                _rect(ax,x0+0.15,c+sg*0.3,x1-0.15,c+sg*1.05,lw=PEN['s'],fc='white',z=6)
                if s!='S6':
                    xm=(x0+x1)/2; ax.add_patch(Circle((xm,c+sg*1.42),0.27,fc='white',ec=INK,lw=PEN['s'],zorder=6.5)); ax.add_patch(Circle((xm,c+sg*1.42),0.09,fc=INK,lw=0,zorder=6.6))
            if s=='S3': _rect(ax,24.4,c+0.4,25.4,c+0.95,lw=0,fc=INK,z=6.4)
        ax.add_patch(Circle((40,c+1.42),0.27,fc='#999',ec=INK,lw=PEN['s'],zorder=6.5))
        _rect(ax,42.4,c-0.6,43.6,c+0.6,lw=PEN['s'],fc='white',z=6); ax.plot([42.4,43.6],[c-0.6,c+0.6],c=INK,lw=PEN['hh'],zorder=6.1); ax.plot([42.4,43.6],[c+0.6,c-0.6],c=INK,lw=PEN['hh'],zorder=6.1)
        _bub(ax,10.4,c,f'L{k+1}',0.55,3.4)
        _arr(ax,(13,c),(17.5,c),ms=3.5)
    for x0,x1,s in ST: ax.text((x0+x1)/2,-0.75,s,fontsize=3.8,weight='bold',ha='center',va='center'); ax.plot([x0+0.1,x1-0.1],[-0.3,-0.3],c=INK,lw=PEN['hh'])
    _rect(ax,11.5,4.4,42.6,20.55,lw=PEN['s'],ls=(0,(2,1.5)),z=5)
    ax.text(27,20.3,'AREA ESD — lantai epoxy anti-statik, meja & conveyor di-grounding',fontsize=3.0,ha='center',va='top',zorder=8,bbox=dict(fc='white',ec='none',pad=0.1))
    p=_rect(ax,14,21.6,40,22.4,lw=PEN['s'],fc='white',z=6)
    for x in range(15,40): ax.plot([x,x],[21.6,22.4],c=INK,lw=PEN['hh'],zorder=6.1)
    ax.text(27,21.45,'RAK BURN-IN lampu 2–8 jam (stop kontak + timer)',fontsize=3.0,ha='center',va='top')
    _rect(ax,6,0.6,44,4.1,lw=PEN['hh'],ls=(0,(4,2)),z=5); ax.text(25,2.35,'LORONG FORKLIFT / HAND PALLET 3,50',fontsize=3.4,ha='center',va='center',zorder=8)
    for y0,y1,t in ((0.6,5.6,'STAGING BAHAN MASUK\n(dari gudang bahan A3–A7)'),(17.4,22.4,'STAGING BARANG JADI\n(ke gudang B3–B11 / dispatch)')):
        p=_rect(ax,44.5,y0,59.3,y1,lw=PEN['s'],z=5)
        for xx in np.arange(45.0,58.6,1.5):
            for yy in np.arange(y0+0.4,y1-1.0,1.4): _rect(ax,xx,yy,xx+1.2,yy+1.0,lw=PEN['hh'],ec='#666',z=5.1)
        ax.text(51.9,(y0+y1)/2,t,fontsize=3.2,ha='center',va='center',zorder=8,bbox=dict(fc='white',ec='none',pad=0.2))
    ax.text(52,11.5,'AREA MANUVER\n& BONGKAR MUAT',fontsize=3.6,ha='center',va='center',color='#444')
    _rect(ax,44.6,6.4,46.8,8.6,lw=PEN['s'],fc='#ddd',z=6); ax.text(45.7,7.5,'BALER\nkarton',fontsize=2.7,ha='center',va='center',zorder=7)
    for X in (12,24,36,48):
        for Y,sg in ((0.35,1),(W-0.35,-1)): ax.add_patch(MPoly([(X,Y),(X-0.4,Y+sg*0.7),(X+0.4,Y+sg*0.7)],closed=True,fc=INK,lw=0,zorder=8))
    _arr(ax,(50,3.1),(9.5,3.1),lw=PEN['m'],ms=6); _arr(ax,(9.5,3.1),(8.2,4.4),lw=PEN['m'],ms=5)
    _arr(ax,(43.9,19.0),(46,19.5),lw=PEN['m'],ms=6,ls=(0,(3,1.5)))
    _dimh(ax,0,6,-3.3,'6,00',fs=3.5); _dimh(ax,6,12,-3.3,'6,00',fs=3.5); _dimh(ax,12,42,-3.3,'30,00 — lini repacking',fs=3.5)
    _dimh(ax,42,44.5,-3.3,'2,5',fs=3.2); _dimh(ax,44.5,L,-3.3,'15,50 — staging',fs=3.5)
    for y0,y1,t in ((0.6,4.1,'3,50'),(4.1,8.2,'4,10'),(8.2,12.3,'4,10'),(12.3,16.4,'4,10'),(16.4,20.5,'4,10'),(20.5,22.4,'1,9')): _dimv(ax,L+4.9,y0,y1,t,fs=3.2,right=True)
    # legenda & program
    lx=362
    pax.add_patch(Circle((lx+4,281),4,fill=False,ec=INK,lw=PEN['s'])); pax.text(lx+4,281,'A',fontsize=7,ha='center',va='center',weight='bold')
    pax.text(lx+10,282.2,'DENAH LINI A8',fontsize=6.4,weight='bold',va='center'); pax.text(lx+10,277.6,'SKALA 1 : 200',fontsize=4.6,va='center')
    txt=('PROSES PER LINI (S1 → S6)\n'
         'S1  buka kemasan & inspeksi visual\nS2  uji fungsi, hi-pot / isolasi,\n      burn-in (rak dinding)\n'
         'S3  rebranding: laser marking /\n      label logo INScom®\nS4  label SNI + Bhs. Indonesia,\n      kartu garansi, manual\n'
         'S5  kemas ulang, seal / shrink,\n      strapping karton\nS6  QC akhir AQL, timbang,\n      label barcode → palet FG\n\n'
         'KAPASITAS\n4 lini × 10 operator = 40 org/shift\n+ 4 QC (S6); supervisor & QC lab\n  di unit A2 (QC lab)\n\n'
         'ALOKASI LINI (usulan)\nL1  PJU surya all-in-one\nL2  lampu sorot / flood light\nL3  LED bulb, panel, highbay\nL4  aksesoris: stop kontak,\n      saklar, MCB (mix)\n')
    pax.text(lx,272,txt,fontsize=3.7,va='top',linespacing=1.4)
    ly=150
    items=[('op','operator'),('qc','petugas QC'),('cv','conveyor roller'),('lm','enclosure laser + fume extractor'),
           ('pl','palet barang jadi'),('ap','APAR 6 kg'),('hb','LED highbay INScom 150 W')]
    for i,(k,t) in enumerate(items):
        y=ly-i*4.2; x=lx+2.5
        if k=='op': pax.add_patch(Circle((x,y),1.0,fc='white',ec=INK,lw=PEN['s'])); pax.add_patch(Circle((x,y),0.35,fc=INK,lw=0))
        elif k=='qc': pax.add_patch(Circle((x,y),1.0,fc='#999',ec=INK,lw=PEN['s']))
        elif k=='cv':
            pax.add_patch(Rectangle((x-2,y-0.8),4,1.6,fc='white',ec=INK,lw=PEN['s']))
            for xx in np.arange(x-1.6,x+2,0.6): pax.plot([xx,xx],[y-0.8,y+0.8],c=INK,lw=PEN['hh'])
        elif k=='lm': pax.add_patch(Rectangle((x-1.2,y-0.8),2.4,1.6,fc=INK))
        elif k=='pl': pax.add_patch(Rectangle((x-1.2,y-1),2.4,2,fc='white',ec=INK,lw=PEN['s'])); pax.plot([x-1.2,x+1.2],[y-1,y+1],c=INK,lw=PEN['hh']); pax.plot([x-1.2,x+1.2],[y+1,y-1],c=INK,lw=PEN['hh'])
        elif k=='ap': pax.add_patch(MPoly([(x,y-1),(x-1,y+0.9),(x+1,y+0.9)],closed=True,fc=INK))
        elif k=='hb': pax.add_patch(Circle((x,y),1.0,fill=False,ec='#999',lw=PEN['s']))
        pax.text(lx+6,y,t,fontsize=3.7,va='center')

    # ---------------- MEZZANINE L0 / L1 1:150 ----------------
    def mz(x_mm,lv):
        a=_ax(fig,x_mm,64,(-1.0,24.0),(-1.6,7.6),150)
        P=lambda X,Y:(Y,X)                                   # plot: horizontal = Y (lebar), vertikal = X (dalam)
        def R_(x0,x1,y0,y1,**k): return _poly(a,[P(x0,y0),P(x1,y0),P(x1,y1),P(x0,y1)],**k)
        for y0,y1 in ((-0.075,0.075),(W-0.075,W+0.075)): p=R_(0,6.6,y0,y1,lw=PEN['m'],fc='white',z=6); _h45(a,p,0.18)
        if lv==0:
            for y0,y1 in ((0.075,11),(12,W-0.075)): p=R_(0,0.15,y0,y1,lw=PEN['m'],fc='white',z=6); _h45(a,p,0.18)
            a.plot([11,11],[0,-1.0],c=INK,lw=PEN['s']); a.add_patch(Arc((11,0),2,2,theta1=270,theta2=360,lw=PEN['hh'],color=INK))
        else:
            p=R_(0,0.15,0.075,W-0.075,lw=PEN['m'],fc='white',z=6); _h45(a,p,0.18)
        for X,Y in [(0,0),(0,W),(6,0),(6,W),(0,6),(0,17)]: R_(X-0.2,X+0.2,Y-0.2,Y+0.2,fc='#d4d4d4',lw=PEN['s'],z=7)
        def part(x0,x1,y0,y1): R_(x0,x1,y0,y1,lw=PEN['s'],fc='#bbb',z=6)
        if lv==0:
            for Y in (4.6,10.4,12.6,18.2): part(0.15,6,Y-0.05,Y+0.05)
            for y0,y1 in ((0.075,1.8),(2.7,4.55),(4.65,6.6),(7.5,10.35),(12.65,14.4),(15.4,18.15),(18.25,19.4),(20.3,W-0.075)): part(5.95,6.05,y0,y1)
            for i in range(2): R_(0.15,1.6,0.3+i*1.1,1.3+i*1.1,lw=PEN['hh'],z=6)
            for i in range(3): R_(0.15,0.55,2.7+i*0.6,3.1+i*0.6,lw=PEN['hh'],z=6)
            for i in range(4): R_(0.15,1.6,4.8+i*1.4,6.1+i*1.4,lw=PEN['hh'],z=6)
            for y0 in (12.8,17.6):
                for i in range(12): R_(0.5+i*0.42,0.9+i*0.42,y0,y0+0.45,lw=PEN['hh'],z=6)
            R_(2.2,3.8,14.6,16.0,lw=PEN['hh'],z=6)
            R_(0.4,1.6,18.5,21.0,lw=PEN['s'],fc='#ddd',z=6); R_(2.6,4.4,20.6,22.6,lw=PEN['s'],fc='#ddd',z=6)
            for (x,y,t) in ((3.4,2.3,'TOILET PRIA\n2 WC • 3 urinoir'),(3.6,7.5,'TOILET WANITA\n4 WC • wastafel'),(3.0,11.5,'SELASAR\nEVAKUASI'),
                            (4.6,15.4,'LOKER 48 unit\n+ ganti & jas ESD'),(4.9,20.5,'PANEL SDP\n& KOMPRESOR')):
                a.text(*P(x,y),t,fontsize=3.2,ha='center',va='center',zorder=8)
            _arr(a,P(4.0,11.5),P(0.6,11.5),ms=3.5)
        else:
            for Y in (6.5,13.0): part(0.15,4.8,Y-0.05,Y+0.05)
            a.plot([P(4.8,0)[0],P(4.8,W)[0]],[4.8]*2,c=INK,lw=PEN['s'],zorder=6); a.plot([P(4.8,0)[0],P(4.8,W)[0]],[4.72]*2,c=INK,lw=PEN['hh'],zorder=6)
            for y0,y1 in ((3.6,4.5),(9.3,10.2),(16.8,17.7)): R_(4.68,4.84,y0,y1,lw=0,fc='white',z=6.2)
            a.plot([0.2,W-0.2],[6.0,6.0],c=INK,lw=PEN['m'],zorder=6)
            for Y in np.arange(0.6,W,1.5): a.plot([Y],[6.0],'s',ms=1.2,c=INK,zorder=6)
            R_(0.3,1.0,13.3,22.6,lw=PEN['hh'],z=6); R_(2.0,3.4,15.5,20.5,lw=PEN['hh'],z=6)
            for i in range(3): R_(0.4,1.2,7.0+i*2.0,8.4+i*2.0,lw=PEN['hh'],z=6)
            R_(1.6,3.2,1.2,4.6,lw=PEN['hh'],z=6)
            for (x,y) in [(1.3,1.6),(1.3,2.8),(1.3,4.0),(3.5,1.6),(3.5,2.8),(3.5,4.0)]: a.add_patch(Circle(P(x,y),0.22,fill=False,ec=INK,lw=PEN['hh']))
            for (x,y,t) in ((2.6,5.4,'PANTRY &\nR. ISTIRAHAT'),(2.8,11.5,'SUPERVISOR &\nADMIN PRODUKSI'),(2.9,18.0,'QC AKHIR & LAB UJI (ESD)'),
                            (5.4,11.5,'selasar 1,20 + railing • dinding kaca ke area lini')):
                a.text(*P(x,y),t,fontsize=3.2,ha='center',va='center',zorder=8)
            a.text(*P(6.9,21.8),'tangga ↓',fontsize=3.0,ha='center',va='center')
        for y0,y1,t in (((0,4.6,'4,60'),(4.6,10.4,'5,80'),(10.4,12.6,'2,2'),(12.6,18.2,'5,60'),(18.2,W,'4,80')) if lv==0 else
                        ((0,6.5,'6,50'),(6.5,13,'6,50'),(13,W,'10,00'))):
            _dimh(a,y0,y1,-0.9,t,fs=3.2,tk=0.22,below=True)
        _dimv(a,-0.4,0,6,'6,00',fs=3.2,tk=0.22)
        a.text(W,6.9,'↑ sisi lini / produksi  •  ↓ dinding belakang (grid 1)',fontsize=2.8,ha='right')
        return a
    mz(18,0)
    _title(pax,18,58,'B','BAY BELAKANG A8 — TOILET, LOKER & PANEL (±0,00)','1 : 150')
    # ---------------- C. DENAH TOILET UMUM 8x7,5 1:150 ----------------
    a=_ax(fig,215,62,(-1.0,9.2),(-1.3,8.3),150)          # horizontal = v (8 m), vertikal = u (7,5 m, 0 = sisi plaza)
    def R_(x0,x1,y0,y1,**k): return _rect(a,x0,y0,x1,y1,**k)
    for x0,x1,y0,y1 in ((0,8,-0.15,0),(0,8,7.5,7.65),(-0.15,0,-0.15,7.65),(8,8.15,-0.15,7.65)):
        p=R_(x0,x1,y0,y1,lw=PEN['m'],fc='white',z=6); _h45(a,p,0.12)
    for X in (3.2,4.8): R_(X-0.05,X+0.05,0,7.5,lw=PEN['s'],fc='#bbb',z=6)
    for X0,X1 in ((1.1,2.0),(5.9,6.8),(3.55,4.45)): R_(X0,X1,-0.15,0,lw=0,fc='white',z=6.5)
    for i in range(3): R_(0.05+i*1.03,1.03+i*1.03,5.9,7.5,lw=PEN['s'],z=6); a.text(0.55+i*1.03,6.7,'WC',fontsize=2.8,ha='center',va='center')
    for i in range(3): R_(0.3+i*0.85,0.7+i*0.85,4.2,4.6,lw=PEN['hh'],z=6)
    for i in range(2): R_(2.2+i*0.5,2.6+i*0.5,0.0,0.45,lw=PEN['hh'],z=6)
    for i in range(3): R_(4.9+i*1.03,5.88+i*1.03,5.9,7.5,lw=PEN['s'],z=6); a.text(5.39+i*1.03,6.7,'WC',fontsize=2.8,ha='center',va='center')
    for i in range(2): R_(6.9+i*0.5,7.3+i*0.5,0.0,0.45,lw=PEN['hh'],z=6)
    R_(3.25,4.75,4.3,7.45,lw=PEN['s'],z=6); R_(3.25,4.75,1.0,4.2,lw=PEN['s'],z=6)
    a.text(4.0,5.9,'SHOWER\nsopir',fontsize=2.7,ha='center',va='center'); a.text(4.0,2.6,'WC\ndifabel',fontsize=2.7,ha='center',va='center')
    a.text(1.6,2.6,'PRIA\n3 WC • 3 urinoir',fontsize=3.0,ha='center',va='center'); a.text(6.4,2.6,'WANITA\n3 WC',fontsize=3.0,ha='center',va='center')
    _dimh(a,0,3.2,-0.9,'3,20',fs=3.0,tk=0.2,below=True); _dimh(a,3.2,4.8,-0.9,'1,60',fs=3.0,tk=0.2,below=True); _dimh(a,4.8,8,-0.9,'3,20',fs=3.0,tk=0.2,below=True)
    _dimv(a,-0.55,0,7.5,'7,50',fs=3.0,tk=0.2)
    a.text(4.0,7.95,'↑ pagar depan   •   ↓ pintu ke plaza / parkir',fontsize=2.7,ha='center')
    _title(pax,215,57,'C','TOILET UMUM KARYAWAN & SOPIR 8×7,5','1 : 150')
    pax.text(300,118,('CATATAN\n• Mezzanine dihapus; supervisor &\n  QC akhir pindah ke unit A2 (QC lab).\n'
                      '• Toilet bay belakang A8 = operator lini\n  (40 org/shift).\n'
                      '• Toilet umum = karyawan gudang lain\n  + sopir truk (shower), dekat parkir.\n'
                      '• Kebutuhan sanitasi dihitung ulang\n  saat jumlah karyawan final.'),fontsize=3.8,va='top',linespacing=1.45)
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-07_preview.png',dpi=110); plt.close(fig)
