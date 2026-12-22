"""Gambar parametrik gudang (denah, potongan, tampak) di atas draftkit. Satuan model m."""
import math, numpy as np
import draftkit as D
from draftkit import V, poly, rect, line, txt, dim, chain, level, lead, labels_col, brkmark, cutmark, INK, RED, BLU, STEEL, GRY, PEN, CADL
from gparams import *

def wf_plan(v,x,y,rot=0,fc=INK):
    """kolom WF di denah: badan searah sumbu x (rot=0)."""
    d,b,tw,tf=WF['d'],WF['bf'],WF['tw'],WF['tf']
    if rot: d,b=b,d
    s=v.sc; cx,cy=v.p(x,y)
    if rot==0:
        P=[(-d/2,-b/2),(-d/2+tf,-b/2),(-d/2+tf,-tw/2),(d/2-tf,-tw/2),(d/2-tf,-b/2),(d/2,-b/2),(d/2,b/2),(d/2-tf,b/2),(d/2-tf,tw/2),(-d/2+tf,tw/2),(-d/2+tf,b/2),(-d/2,b/2)]
    else:
        P=[(-b/2,-d/2),(b/2,-d/2),(b/2,-d/2+tf),(tw/2,-d/2+tf),(tw/2,d/2-tf),(b/2,d/2-tf),(b/2,d/2),(-b/2,d/2),(-b/2,d/2-tf),(-tw/2,d/2-tf),(-tw/2,-d/2+tf),(-b/2,-d/2+tf)]
    with CADL.layer('S-KOLOM'): poly([(cx+px*s,cy+py*s) for px,py in P],fc=fc,ec=INK,lw=PEN['hh'],z=7)

def grid_bubble(x,y,t,r=3.0,fs=4.6):
    with CADL.layer('A-GRID'):
        D.ax.add_patch(D.Circle((x,y),r,fc='white',ec=INK,lw=PEN['s'],zorder=8))
        D.ax.text(x,y,t,fontsize=fs,ha='center',va='center',zorder=8.1,weight='bold')

def gridlines(v,xs,ys,xl,yl,ext=3.0,bub=True,r=3.0,fs=4.4,sides='bl'):
    """xs: as melintang (angka) di x; ys: as memanjang (huruf) di y."""
    with CADL.layer('A-GRID'):
        x0,x1=min(xs),max(xs); y0,y1=min(ys),max(ys)
        for x,t in zip(xs,xl):
            a=v.p(x,y0); b=v.p(x,y1); line([(a[0],a[1]-ext-r*2),(b[0],b[1]+ext)],c=GRY,lw=PEN['hh'],ls=(0,(12,2,2,2)),z=3)
            if bub: grid_bubble(a[0],a[1]-ext-r*2-r,t,r,fs)
        for y,t in zip(ys,yl):
            a=v.p(x0,y); b=v.p(x1,y); line([(a[0]-ext-r*2,a[1]),(b[0]+ext,b[1])],c=GRY,lw=PEN['hh'],ls=(0,(12,2,2,2)),z=3)
            if bub: grid_bubble(a[0]-ext-r*2-r,a[1],t,r,fs)

def plan_block(v,ns,L,door='top',names=None,detail=True,walls=True,ped=True,lab_fs=5.0):
    """denah satu blok: x 0..ns*SPAN (as kolom), y 0..L (as A..). door: sisi pintu 'top'/'bottom'."""
    W=ns*SPAN; nb=int(round(L/BAY))
    xs=[i*SPAN for i in range(ns+1)]; ys=[j*BAY for j in range(nb+1)]
    # lantai
    with CADL.layer('A-LANTAI'):
        poly(v.pts([(-0.25,-0.25),(W+0.25,-0.25),(W+0.25,L+0.25),(-0.25,L+0.25)]),fc='#f6f6f6',ec='none',z=1.5)
    # dinding bata keliling (luar as 0,15..0,25)
    if walls:
        t0,t1=0.13,0.25
        segs=[((-t1,-t1),(W+t1,-t0)),((-t1,L+t0),(W+t1,L+t1)),((-t1,-t1),(-t0,L+t1)),((W+t0,-t1),(W+t1,L+t1))]
        holes=[]
        yd=L+t0 if door=='top' else -t1
        for i in range(ns):
            cx=i*SPAN+SPAN/2; holes.append((cx-DOOR['w']/2,cx+DOOR['w']/2))
        with CADL.layer('A-DINDING'):
            for k,((ax0,ay0),(ax1,ay1)) in enumerate(segs):
                if (k==1 and door=='top') or (k==0 and door=='bottom'):
                    xx=[ax0]+[q for h in holes for q in h]+[ax1]
                    for a_,b_ in zip(xx[0::2],xx[1::2]):
                        P=v.pts([(a_,ay0),(b_,ay0),(b_,ay1),(a_,ay1)]); D.h_lines(P,ang=45,sp=0.9,c='#777',z=4.8,layer='HATCH-DINDING'); poly(P,ec=INK,lw=PEN['m'],z=5)
                else:
                    P=v.pts([(ax0,ay0),(ax1,ay0),(ax1,ay1),(ax0,ay1)]); D.h_lines(P,ang=45,sp=0.9,c='#777',z=4.8,layer='HATCH-DINDING'); poly(P,ec=INK,lw=PEN['m'],z=5)
        # pintu geser 2 daun + rel
        with CADL.layer('A-PINTU'):
            for (a_,b_) in holes:
                yy=(L+t1+0.08) if door=='top' else (-t1-0.08); sg=1 if door=='top' else -1
                cx=(a_+b_)/2
                for k,(p0,p1) in enumerate(((a_-0.10,cx),(cx,b_+0.10))):
                    rect(v,p0,p1,yy,yy+sg*0.06,fc='#555',ec=INK,lw=PEN['hh'],z=6)
                line([v.p(a_-2.6,yy+sg*0.12),v.p(b_+2.6,yy+sg*0.12)],c=INK,lw=PEN['hh'],ls=(0,(3,1.5)),z=6)
                for xx_ in (a_-2.5,b_+2.5): line([v.p(xx_,yy-sg*0.02),v.p(xx_,yy+sg*0.30)],lw=PEN['hh'],z=6)
                if detail:
                    D.ax.annotate('',xy=v.p(a_-1.6,yy+sg*0.55),xytext=v.p(cx-0.6,yy+sg*0.55),arrowprops=dict(arrowstyle='->',lw=0.4),zorder=6)
                    D.ax.annotate('',xy=v.p(b_+1.6,yy+sg*0.55),xytext=v.p(cx+0.6,yy+sg*0.55),arrowprops=dict(arrowstyle='->',lw=0.4),zorder=6)
    # pedestal + kolom
    for x in xs:
        for y in ys:
            if ped:
                with CADL.layer('S-PEDESTAL'): rect(v,x-PED[0]/2,x+PED[0]/2,y-PED[1]/2,y+PED[1]/2,fc='none',ec=INK,lw=PEN['hh'],ls=(0,(2,1)),z=6.5)
            wf_plan(v,x,y,rot=0)
    # talang lembah + pipa turun
    with CADL.layer('A-DRAINASE'):
        for x in xs:
            for y in ys[::2]:
                if 0<x<W or True:
                    off=0.0 if 0<x<W else (-0.45 if x==0 else 0.45)
                    D.ax.add_patch(D.Circle(v.p(x+off,y+(0.45 if y<L else -0.45)),max(0.5,0.11*v.sc),fill=False,ec=BLU,lw=PEN['hh'],zorder=7))
    if names:
        for i,nm in enumerate(names):
            cx=i*SPAN+SPAN/2
            txt(*v.p(cx,L/2+1.5),nm,fs=lab_fs,bg=True,weight='bold')
            txt(*v.p(cx,L/2-2.2),f'{SPAN:.0f} × {L:.0f} m  •  {SPAN*L:,.0f} m²'.replace(',','.'),fs=lab_fs-1.2,bg=True)
            txt(*v.p(cx,L/2-5.2),'±0,00  lantai beton',fs=lab_fs-1.6,bg=True)
    return xs,ys

# ---------------- potongan melintang ----------------
def corrug(v,x0,x1,e0,e1,sp=0.25,c='#666',z=5.1):
    with CADL.layer(CADL.SKIP):
        for x in np.arange(x0+sp/2,x1,sp): line([v.p(x,e0),v.p(x,e1)],c=c,lw=PEN['hh']*0.6,z=z)
    CADL.spec_patch(D.ax,v.pts([(x0,e0),(x1,e0),(x1,e1),(x0,e1)]),dict(layer='HATCH-SENG',pat='USER',angle=90,sp=sp,c=c),z)

def section_x(v,ns,xa=None,xb=None,brk_pile=True,walls=(True,True),detail=1,gord=True):
    """potongan melintang ns bentang, x 0..ns*SPAN. v harus V dengan brk elevasi (opsional)."""
    W=ns*SPAN; xa=-1.6 if xa is None else xa; xb=W+1.6 if xb is None else xb
    # tanah
    D.h_earth(v.pts([(xa,E_FB-0.6),(xb,E_FB-0.6),(xb,-0.15),(xa,-0.15)]),sp=1.6)
    if v.brk:
        D.h_earth(v.pts([(xa,E_PB-0.4),(xb,E_PB-0.4),(xb,v.brk[1]),(xa,v.brk[1])]),sp=1.6)
    # lantai beton + urug
    with CADL.layer('S-LANTAI'):
        D.h_concrete(v.pts([(0.13,-0.15),(W-0.13,-0.15),(W-0.13,0.0),(0.13,0.0)]),seed=3,sp=max(0.8,1.0*v.sc/10))
    for i in range(ns+1):
        x=i*SPAN
        with CADL.layer('S-PONDASI'):
            D.h_concrete(v.pts([(x-FOOT[0]/2,E_FB),(x+FOOT[0]/2,E_FB),(x+FOOT[0]/2,E_FT),(x-FOOT[0]/2,E_FT)]),seed=10+i,sp=max(0.8,v.sc/10))
            D.h_concrete(v.pts([(x-PED[0]/2,E_FT),(x+PED[0]/2,E_FT),(x+PED[0]/2,E_PED),(x-PED[0]/2,E_PED)]),seed=20+i,sp=max(0.8,v.sc/10))
            for k in (-1,1):
                xp=x+k*STRAUSS['sp']/2
                if v.brk:
                    for (e0,e1) in ((E_FB,v.brk[0]),(v.brk[1],E_PB)): rect(v,xp-0.15,xp+0.15,e1,e0,fc='white',ec=INK,lw=PEN['s'],z=5.4)
                    brkmark(v,xp-0.35,xp+0.35,v.brk[0]); brkmark(v,xp-0.35,xp+0.35,v.brk[1])
                else: rect(v,xp-0.15,xp+0.15,E_PB,E_FB,fc='white',ec=INK,lw=PEN['s'],z=5.4)
        # kolom WF (tampak badan, tinggi d)
        with CADL.layer('S-KOLOM'):
            rect(v,x-WF['d']/2,x+WF['d']/2,E_PED,E_EAVE,fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
            for dx in (-WF['d']/2+WF['tf'],WF['d']/2-WF['tf']): line([v.p(x+dx,E_PED),v.p(x+dx,E_EAVE)],c=STEEL,lw=PEN['hh'],z=6.1)
            rect(v,x-0.18,x+0.18,E_PED,E_PED+0.016,fc=INK,ec=INK,lw=0.2,z=6.2)
    # sloof (tampak di belakang) + dinding
    with CADL.layer('S-SLOOF'):
        for i in range(ns):
            rect(v,i*SPAN+PED[0]/2,(i+1)*SPAN-PED[0]/2,-SLOOF[1],0,fc='none',ec=INK,lw=PEN['hh'],ls=(0,(4,2)),z=5.6)
    for side,x in ((0,0.0),(1,W)):
        if not walls[side]: continue
        sg=-1 if side==0 else 1; xo=x+sg*0.25; xi=x+sg*0.13
        with CADL.layer('A-DINDING'):
            P=v.pts([(min(xo,xi),0),(max(xo,xi),0),(max(xo,xi),E_BATA),(min(xo,xi),E_BATA)]); D.h_brick(P,h=0.20*v.sc/10*2,w=0.6*v.sc/10*2,bg='#eceae4'); poly(P,ec=INK,lw=PEN['s'],z=5.2)
            rect(v,min(xo,xi)-0.02,max(xo,xi)+0.02,-SLOOF[1],0,fc='#ccc',ec=INK,lw=PEN['hh'],z=5.3)
            line([v.p(xo,E_BATA),v.p(xo,E_EAVE)],c=INK,lw=PEN['m'],z=5.3)
            for e in LEGER_E+[E_EAVE-0.1]:
                with CADL.layer('S-LEGER'): rect(v,min(xo,x+sg*0.125),max(xo,x+sg*0.125),e-0.0625,e+0.0625,fc='white',ec=INK,lw=PEN['hh'],z=5.35)
    # kuda-kuda + haunch + gording + atap + talang
    for s in range(ns):
        x0=s*SPAN; xm=x0+SPAN/2; x1=x0+SPAN
        for (xa_,xb_) in ((x0,xm),(x1,xm)):
            sgn=1 if xb_>xa_ else -1
            ang=math.atan(SLOPE); nx,ny=-math.sin(ang)*sgn,math.cos(ang)
            def off(x,e,o): return (x+nx*o*(-1 if sgn<0 else 1)*0, e+o)  # gelagar di bawah garis atas
            top=lambda x: E_EAVE+SLOPE*abs(x-xa_)+WF['d']*0.0
            # rafter: tepi atas = garis kerja + d/2
            d=WF['d']/math.cos(ang)
            xe=xa_+sgn*WF['d']/2
            P=[(xe,top(xe)+d/2),(xb_,E_RIDGE+d/2),(xb_,E_RIDGE-d/2),(xe,top(xe)-d/2)]
            with CADL.layer('S-KUDA'):
                poly(v.pts(P),fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6)
                # haunch 1,5 m, tinggi tambah 0,20
                hl=1.5; xh=xe+sgn*hl
                poly(v.pts([(xe,top(xe)-d/2),(xh,top(xh)-d/2),(xe,top(xe)-d/2-0.22)]),fc='#f2c4bd',ec=STEEL,lw=PEN['s'],z=6.05)
            # gording @ GJAR dari bubungan
            if gord:
                with CADL.layer('S-GORDING'):
                    n=int((SPAN/2/math.cos(ang))//PROF['gjar'])
                    for k in range(n+1):
                        sl=k*PROF['gjar']; xx=xb_-sgn*sl*math.cos(ang)
                        if (xx-xa_)*sgn< -0.01: continue
                        yy=top(xx)+d/2
                        rect(v,xx-0.025,xx+0.025,yy,yy+0.125,fc='white',ec=INK,lw=PEN['hh']*0.8,z=6.3)
            # atap + overstek
            with CADL.layer('A-ATAP'):
                xs_=xa_-sgn*(OVH if (s==0 and sgn>0) or (s==ns-1 and sgn<0) else 0.0)
                line([v.p(xs_,top(xa_)+d/2+0.125+SLOPE*(-OVH if xs_!=xa_ else 0)),v.p(xb_,E_RIDGE+d/2+0.125)],c=INK,lw=PEN['m'],z=6.4)
        with CADL.layer('A-ATAP'):   # nok
            poly(v.pts([(xm-0.25,E_RIDGE+WF['d']/2/math.cos(math.atan(SLOPE))+0.125-0.07),(xm,E_RIDGE+0.32),(xm+0.25,E_RIDGE+WF['d']/2/math.cos(math.atan(SLOPE))+0.125-0.07)]),fc='none',ec=INK,lw=PEN['s'],z=6.5,closed=False)
            with CADL.layer('S-KUDA'): rect(v,xm-0.01,xm+0.01,E_RIDGE-0.18,E_RIDGE+0.18,fc=INK,ec=INK,lw=0.2,z=6.6)
    # talang luar & talang lembah
    with CADL.layer('A-TALANG'):
        for xo,sg in ((-OVH,-1),(W+OVH,1)):
            e=E_EAVE+0.125+WF['d']/2-SLOPE*OVH
            poly(v.pts([(xo,e+0.02),(xo+sg*0.22,e+0.02),(xo+sg*0.22,e-0.16),(xo,e-0.16)]),fc='white',ec=INK,lw=PEN['s'],z=6.6)
        for i in range(1,ns):
            x=i*SPAN; e=E_EAVE+WF['d']/2+0.05
            poly(v.pts([(x-0.30,e+0.10),(x-0.30,e-0.15),(x+0.30,e-0.15),(x+0.30,e+0.10)]),fc='white',ec=BLU,lw=PEN['s'],z=6.7,closed=False)
    return W

def elev_end(v,ns,doors=True,hatch=True,sp=0.5):
    """tampak ujung (gable) blok ns bentang."""
    W=ns*SPAN; ang=math.atan(SLOPE)
    with CADL.layer('A-TANAH'): line([v.p(-3,0),v.p(W+3,0)],lw=PEN['b'],z=7)
    for s in range(ns):
        x0=s*SPAN; xm=x0+SPAN/2; x1=x0+SPAN
        outline=[(x0,0),(x1,0),(x1,E_EAVE),(xm,E_RIDGE),(x0,E_EAVE)]
        with CADL.layer('A-DINDING'):
            P=v.pts([(x0,0),(x1,0),(x1,E_BATA),(x0,E_BATA)]); D.h_solid(P,'#c9c6bc',z=4.2,layer='HATCH-BATA'); poly(P,ec=INK,lw=PEN['s'],z=5)
            G=[(x0,E_BATA),(x1,E_BATA),(x1,E_EAVE),(xm,E_RIDGE),(x0,E_EAVE)]
            if hatch:
                pt=poly(v.pts(G),fc='none',ec='none',z=4.3)
                with CADL.layer(CADL.SKIP):
                    for x in np.arange(x0+sp/2,x1,sp):
                        etop=E_EAVE+SLOPE*(SPAN/2-abs(x-xm)); l_,=D.ax.plot(*zip(v.p(x,E_BATA),v.p(x,etop)),c='#555',lw=PEN['hh']*0.7,zorder=4.4)
                CADL.spec_patch(D.ax,v.pts(G),dict(layer='HATCH-SENG',pat='USER',angle=90,sp=sp,c='#555'),4.4)
            poly(v.pts(G),ec=INK,lw=PEN['s'],z=5)
        with CADL.layer('A-ATAP'):
            for (xa_,xb_) in ((x0-(OVH if s==0 else 0),xm),(x1+(OVH if s==ns-1 else 0),xm)):
                sg=1 if xb_>xa_ else -1; ea=E_EAVE-SLOPE*(abs(xa_-(x0 if sg>0 else x1)))
                line([v.p(xa_,ea+0.40),v.p(xb_,E_RIDGE+0.40)],lw=PEN['m'],z=5.5); line([v.p(xa_,ea+0.25),v.p(xb_,E_RIDGE+0.25)],lw=PEN['hh'],z=5.5)
        if doors:
            with CADL.layer('A-PINTU'):
                a_,b_=xm-DOOR['w']/2,xm+DOOR['w']/2
                for (p0,p1) in ((a_,xm),(xm,b_)):
                    P=v.pts([(p0,0),(p1,0),(p1,DOOR['h']),(p0,DOOR['h'])]); D.h_solid(P,'#9aa0aa',z=5.6,layer='HATCH-PINTU'); poly(P,ec=INK,lw=PEN['s'],z=5.7)
                    for e in np.arange(0.6,DOOR['h'],0.6): line([v.p(p0+0.05,e),v.p(p1-0.05,e)],c='#666',lw=PEN['hh']*0.6,z=5.75)
                cw,cd,ce=DOOR['canopy']
                P=v.pts([(xm-cw/2,ce),(xm+cw/2,ce),(xm+cw/2,ce+0.25),(xm-cw/2,ce+0.25)]); D.h_solid(P,'#666',z=5.8,layer='HATCH-KANOPI'); poly(P,ec=INK,lw=PEN['s'],z=5.85)
    with CADL.layer('A-TALANG'):
        for xo,sg in ((-OVH,-1),(W+OVH,1)): rect(v,min(xo,xo+sg*0.22),max(xo,xo+sg*0.22),E_EAVE+0.05,E_EAVE+0.25,fc='white',ec=INK,lw=PEN['hh'],z=6)
        for x in (0,W): rect(v,x-0.06,x+0.06,0.0,E_EAVE+0.1,fc='white',ec=BLU,lw=PEN['hh'],z=6.1)
    return W

def elev_side(v,L,hatch=True,sp=0.5,ns=1):
    """tampak samping (memanjang) panjang L."""
    with CADL.layer('A-TANAH'): line([v.p(-3,0),v.p(L+3,0)],lw=PEN['b'],z=7)
    with CADL.layer('A-DINDING'):
        P=v.pts([(0,0),(L,0),(L,E_BATA),(0,E_BATA)]); D.h_solid(P,'#c9c6bc',z=4.2,layer='HATCH-BATA'); poly(P,ec=INK,lw=PEN['s'],z=5)
        G=[(0,E_BATA),(L,E_BATA),(L,E_EAVE),(0,E_EAVE)]
        if hatch:
            with CADL.layer(CADL.SKIP):
                for x in np.arange(sp/2,L,sp): line([v.p(x,E_BATA),v.p(x,E_EAVE)],c='#555',lw=PEN['hh']*0.7,z=4.4)
            CADL.spec_patch(D.ax,v.pts(G),dict(layer='HATCH-SENG',pat='USER',angle=90,sp=sp,c='#555'),4.4)
        poly(v.pts(G),ec=INK,lw=PEN['s'],z=5)
    with CADL.layer('A-ATAP'):
        P=v.pts([(-OVH,E_EAVE+0.25),(L+OVH,E_EAVE+0.25),(L+OVH,E_RIDGE+0.40),(-OVH,E_RIDGE+0.40)])
        D.h_lines(P,ang=90,sp=max(0.3,0.0),c='#999',z=4.5,layer='HATCH-ATAP'); poly(P,ec=INK,lw=PEN['s'],z=5.2)
        line([v.p(-OVH,E_RIDGE+0.40),v.p(L+OVH,E_RIDGE+0.40)],lw=PEN['m'],z=5.3)
    with CADL.layer('A-TALANG'):
        rect(v,-OVH,L+OVH,E_EAVE+0.05,E_EAVE+0.25,fc='white',ec=INK,lw=PEN['hh'],z=6)
        for x in np.arange(0,L+0.01,2*BAY): rect(v,x-0.06,x+0.06,0.0,E_EAVE+0.1,fc='white',ec=BLU,lw=PEN['hh'],z=6.1)
