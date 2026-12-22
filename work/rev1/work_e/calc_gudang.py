"""Cek pendahuluan portal gudang Mojowiryo (SNI 1727:2020, SNI 1729:2020 LRFD).
Portal gable multi-bentang 23 m, kolom tengah bersama, as 6,00 m, kolom +1,50 s/d +7,50, bubungan +10,83.
Perletakan sendi di atas pedestal. Analisis matriks kekakuan 2D (balok-kolom). Hasil -> calc_gudang.json."""
import json, math, numpy as np
E=200e6  # kN/m2
WF={  # d,bf,tw,tf [m], A [m2], Ix [m4], Zx [m3], Sx, ry [m], rx, Iy, J, kg/m
 'WF 250×125×6×9':  dict(d=.250,bf=.125,tw=.006,tf=.009,A=37.66e-4,Ix=4050e-8,Zx=352e-6,Sx=324e-6,rx=.1040,ry=.0279,Iy=294e-8,J=7.4e-8,kg=29.6),
 'WF 300×150×6,5×9':dict(d=.300,bf=.150,tw=.0065,tf=.009,A=46.78e-4,Ix=7210e-8,Zx=522e-6,Sx=481e-6,rx=.1240,ry=.0329,Iy=508e-8,J=10.0e-8,kg=36.7),
 'WF 350×175×7×11': dict(d=.350,bf=.175,tw=.007,tf=.011,A=63.14e-4,Ix=13600e-8,Zx=841e-6,Sx=775e-6,rx=.1470,ry=.0395,Iy=984e-8,J=20.4e-8,kg=49.6),
 'WF 400×200×8×13': dict(d=.400,bf=.200,tw=.008,tf=.013,A=84.12e-4,Ix=23700e-8,Zx=1290e-6,Sx=1190e-6,rx=.1680,ry=.0454,Iy=1740e-8,J=35.7e-8,kg=66.0),
}
FY=240e3; BAY=6.0; SPAN=23.0; H0=1.50; HE=7.50; HR=10.83; NS=2
def frame(prof_c,prof_r,ns,loads):
    pc,pr=WF[prof_c],WF[prof_r]
    nodes=[]; els=[]
    def nd(x,y):
        for i,(a,b) in enumerate(nodes):
            if abs(a-x)<1e-6 and abs(b-y)<1e-6: return i
        nodes.append((x,y)); return len(nodes)-1
    cols=[]; rafs=[]
    for c in range(ns+1):
        x=c*SPAN; a=nd(x,H0); b=nd(x,HE); els.append((a,b,pc,'col',c)); cols.append(len(els)-1)
    NSEG=8
    for s in range(ns):
        x0=s*SPAN; xm=x0+SPAN/2; x1=x0+SPAN
        for (xa,ya,xb,yb,side) in ((x0,HE,xm,HR,'L'),(xm,HR,x1,HE,'R')):
            prev=nd(xa,ya)
            for k in range(1,NSEG+1):
                t=k/NSEG; cur=nd(xa+(xb-xa)*t,ya+(yb-ya)*t); els.append((prev,cur,pr,'raf',s)); rafs.append(len(els)-1); prev=cur
    n=len(nodes); K=np.zeros((3*n,3*n)); F=np.zeros(3*n); FEM={}
    def kloc(L,A,I):
        k=np.zeros((6,6)); a=E*A/L; b=12*E*I/L**3; c=6*E*I/L**2; d=4*E*I/L; e=2*E*I/L
        k[[0,3],[0,3]]=a; k[0,3]=k[3,0]=-a
        k[1,1]=k[4,4]=b; k[1,4]=k[4,1]=-b; k[1,2]=k[2,1]=k[1,5]=k[5,1]=c; k[4,2]=k[2,4]=k[4,5]=k[5,4]=-c
        k[2,2]=k[5,5]=d; k[2,5]=k[5,2]=e; return k
    T={}
    for ie,(i,j,p,typ,g) in enumerate(els):
        (x1,y1),(x2,y2)=nodes[i],nodes[j]; L=math.hypot(x2-x1,y2-y1); c=(x2-x1)/L; s=(y2-y1)/L
        t=np.zeros((6,6)); r=np.array([[c,s,0],[-s,c,0],[0,0,1]]); t[:3,:3]=r; t[3:,3:]=r; T[ie]=(t,L)
        kg=t.T@kloc(L,p['A'],p['Ix'])@t; dof=[3*i,3*i+1,3*i+2,3*j,3*j+1,3*j+2]
        K[np.ix_(dof,dof)]+=kg
        # beban: global gaya per panjang (wx,wy) per horisontal-proyeksi / per panjang batang
        wx,wy=loads(typ,g,(x1+x2)/2,ie,els[ie],L,(x2-x1),(y2-y1))
        # ubah ke lokal (per panjang batang)
        wl=r@np.array([wx,wy,0]); qa,qt=wl[0],wl[1]
        fl=np.array([qa*L/2,qt*L/2,qt*L**2/12,qa*L/2,qt*L/2,-qt*L**2/12]); FEM[ie]=fl
        F[dof]+=t.T@fl
    fixed=[]
    for c in range(ns+1): b=nodes.index((c*SPAN,H0)); fixed+= [3*b,3*b+1]   # sendi
    free=[k for k in range(3*n) if k not in fixed]
    u=np.zeros(3*n); u[free]=np.linalg.solve(K[np.ix_(free,free)],F[free])
    res=[]
    for ie,(i,j,p,typ,g) in enumerate(els):
        t,L=T[ie]; dof=[3*i,3*i+1,3*i+2,3*j,3*j+1,3*j+2]
        f=kloc(L,p['A'],p['Ix'])@(t@u[dof])-FEM[ie]
        # momen di dalam batang (parabola): ambil max |M| ujung & tengah
        qt=FEM[ie][1]*2/L
        Mi=-f[2]; Mj=f[5]; Mmid=(Mi+Mj)/2+qt*L**2/8
        res.append(dict(typ=typ,g=g,N=-f[0],V=f[1],M=max(abs(Mi),abs(Mj),abs(Mmid)),Mi=Mi,Mj=Mj,p1=nodes[i],p2=nodes[j]))
    drift=max(abs(u[3*nodes.index((c*SPAN,HE))]) for c in range(ns+1))
    sag=max(-u[3*nodes.index((s*SPAN+SPAN/2,HR))+1] for s in range(ns))
    return res,drift,sag
def loadcase(D,Lr,Wh_w,Wh_l,Wroof,prof_r):
    sw=WF[prof_r]['kg']*9.81/1000
    def f(typ,g,xm,ie,el,L,dx,dy):
        if typ=='raf':
            wy=-(D+Lr)*BAY*abs(dx)/L - sw + Wroof*BAY   # gravitasi per panjang batang (proyeksi horisontal)
            return 0.0,wy
        # kolom: angin lateral
        if g==0: return Wh_w*BAY,0.0
        if g==NS_[0]: return Wh_l*BAY,0.0
        return 0.0,0.0
    return f
NS_=[NS]
def check(prof_c,prof_r,ns=NS):
    NS_[0]=ns
    D=0.14; Lr=0.96*0.6; qz=0.613*0.9*0.85*30**2/1000*0.85  # kN/m2 (V 30 m/s, Kz .9, Kd .85, G .85)
    combos={'1,4D':(1.4*D,0,0,0,0,1.4),'1,2D+1,6Lr':(1.2*D,1.6*Lr,0,0,0,1.2),
            '1,2D+1,0W+0,5Lr':(1.2*D,0.5*Lr,0.8*qz,0.5*qz,-0.0,1.2),'0,9D+1,0W':(0.9*D,0,0.8*qz,0.5*qz,0.7*qz,0.9)}
    out={}; pc,pr=WF[prof_c],WF[prof_r]
    phMr=0.9*FY*pr['Zx']; phMc=0.9*FY*pc['Zx']
    for k,(d,l,ww,wl,wr,fs) in combos.items():
        def ld(typ,g,xm,ie,el,L,dx,dy,_d=d,_l=l,_ww=ww,_wl=wl,_wr=wr,_fs=fs):
            if typ=='raf':
                sw=pr['kg']*9.81/1000*_fs
                return 0.0,-(_d+_l)*BAY*abs(dx)/L - sw + _wr*BAY*abs(dx)/L
            if g==0: return _ww*BAY,0.0
            if g==ns: return _wl*BAY,0.0
            return 0.0,0.0
        r,dr,sg=frame(prof_c,prof_r,ns,ld)
        Mr=max(x['M'] for x in r if x['typ']=='raf'); Mc=max(x['M'] for x in r if x['typ']=='col')
        Nc=max(abs(x['N']) for x in r if x['typ']=='col')
        # kolom: tekuk lentur KL = 2,0 x 6,0 (portal bergoyang, sendi) bidang; 1,5 m luar bidang (leger/girt)
        def phPn(p,KL_x,KL_y):
            lam=max(KL_x/p['rx'],KL_y/p['ry']); Fe=math.pi**2*E/lam**2
            Fcr=(0.658**(FY/Fe))*FY if FY/Fe<=2.25 else 0.877*Fe
            return 0.9*Fcr*p['A']
        Pc=phPn(pc,2.0*(HE-H0),1.5)
        rc=(Nc/Pc+8/9*Mc/phMc) if Nc/Pc>=0.2 else (Nc/(2*Pc)+Mc/phMc)
        out[k]=dict(Mr=round(Mr,1),Mc=round(Mc,1),Nc=round(Nc,1),r_raf=round(Mr/phMr,2),r_col=round(rc,2),drift_mm=round(dr*1000,1),sag_mm=round(sg*1000,1))
    gov_r=max(v['r_raf'] for v in out.values()); gov_c=max(v['r_col'] for v in out.values())
    # lendutan layan Lr saja
    def ldL(typ,g,xm,ie,el,L,dx,dy):
        return (0.0,-Lr*BAY*abs(dx)/L) if typ=='raf' else (0.0,0.0)
    _,_,sgL=frame(prof_c,prof_r,ns,ldL)
    return dict(prof_c=prof_c,prof_r=prof_r,phMr=round(phMr,1),phMc=round(phMc,1),combos=out,r_raf=gov_r,r_col=gov_c,
                sagLr_mm=round(sgL*1000,1),sag_lim_mm=round(SPAN/240*1000,1),D=D,Lr=round(Lr,3),qz=round(qz,3))
if __name__=='__main__':
    R={'gambar':check('WF 250×125×6×9','WF 250×125×6×9',2)}
    for p in ['WF 300×150×6,5×9','WF 350×175×7×11','WF 400×200×8×13']:
        R[p]=check(p,p,2)
    usul=next((p for p in ['WF 300×150×6,5×9','WF 350×175×7×11','WF 400×200×8×13'] if R[p]['r_raf']<=1 and R[p]['r_col']<=1 and R[p]['sagLr_mm']<=R[p]['sag_lim_mm']),None)
    R['usul']=usul
    # gording lipped channel h×b×c×t, bentang 6 m, trekstang 2 bh (lemah 2 m); Lr 0,96 (R1=1 utk A<18,6 m2)
    def lipC(h,b,c,t):
        segs=[((t/2,h/2-t/2),(t/2,-h/2+t/2)),((t/2,h/2-t/2),(b-t/2,h/2-t/2)),((t/2,-h/2+t/2),(b-t/2,-h/2+t/2)),
              ((b-t/2,h/2-t/2),(b-t/2,h/2-c)),((b-t/2,-h/2+t/2),(b-t/2,-h/2+c))]
        A=0;Sx_=0;xs=0
        for (a_,b_) in segs:
            L=math.hypot(b_[0]-a_[0],b_[1]-a_[1]); A+=L*t; xs+=L*t*(a_[0]+b_[0])/2
        xc=xs/A; Ix=0; Iy=0
        for (a_,b_) in segs:
            L=math.hypot(b_[0]-a_[0],b_[1]-a_[1]); ym=(a_[1]+b_[1])/2; xm=(a_[0]+b_[0])/2
            dy=abs(b_[1]-a_[1]); dx=abs(b_[0]-a_[0])
            Ix+=t*L*(ym**2)+t*dy**3/12; Iy+=t*L*((xm-xc)**2)+t*dx**3/12
        return dict(A=A,Ix=Ix,Sx=Ix/(h/2),Iy=Iy,Sy=Iy/max(xc,b-xc),kg=A*7850)
    a=math.radians(16.15); G={}
    for nm,(h,b,c,t) in {'CNP 125×50×20×2,0':(.125,.05,.02,.002),'CNP 150×50×20×2,3':(.150,.05,.02,.0023),'CNP 150×65×20×3,2':(.150,.065,.02,.0032)}.items():
        pp=lipC(h,b,c,t); q=1.2*(0.04*1.2+pp['kg']*9.81/1000)+1.6*0.96*1.2
        Mx=q*math.cos(a)*6**2/8; My=q*math.sin(a)*2**2/10
        G[nm]=dict(Sx_cm3=round(pp['Sx']*1e6,1),Sy_cm3=round(pp['Sy']*1e6,2),kg=round(pp['kg'],2),q=round(q,2),Mx=round(Mx,2),My=round(My,2),
                   ratio=round(Mx/(0.9*FY*pp['Sx'])+My/(0.9*FY*pp['Sy']),2),lend_mm=round(5*0.96*1.2*math.cos(a)*6**4/(384*E*pp['Ix'])*1000,1))
    R['gording']=G; R['gording_usul']=next((k for k,v in G.items() if v['ratio']<=1 and v['lend_mm']<=6000/180),None)
    json.dump(R,open('/home/claude/work_e/calc_gudang.json','w'),indent=1,ensure_ascii=False)
    for k,v in R.items():
        if isinstance(v,dict) and 'r_raf' in v: print(k,'raf',v['r_raf'],'col',v['r_col'],'sagLr',v['sagLr_mm'],'/',v['sag_lim_mm'],{c:(x['Mr'],x['drift_mm']) for c,x in v['combos'].items()})
    print('usul',usul); [print(k,v) for k,v in R['gording'].items()]; print('gording usul',R['gording_usul'])
