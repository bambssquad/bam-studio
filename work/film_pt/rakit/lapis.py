# lapis.py <folder render_inscom> <adegan> [bingkai uji,...] : lapisan informasi di atas klip gudang: massing menyala, garis ukur, nomor, denah kecil.
# Semua posisi dihitung dari jalur kamera + peta jarak, jadi menempel di bangunan dan tertutup benda di depannya.
import sys,os,json,math,subprocess,cv2,numpy as np,cairocffi as cairo,numba as nb
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_); import sisip3
from jadwal import P
W,H=1920,1080; BIRU=(0.13,0.62,0.93)
U=json.load(open(os.path.join(D_,'unit.json'))); UN={u['k']:u for u in U}; HE,HR=7.75,11.1
ur=lambda i:[f'{b}{i}' for b in 'AB']
@nb.njit(fastmath=True,cache=True)
def _nyala(im,z,M,f,B,sw,al,C): # B: kotak unit, sw: batas sapuan dari sisi jalan (0..1), al: kuat warna
    h,w=z.shape; n=B.shape[0]
    for y in range(h):
        b=-(y+.5-h/2)/f
        for x in range(w):
            q=z[y,x]
            if q>900: continue
            px=(x+.5-w/2)/f*q; py=b*q; X=M[0,0]*px+M[0,1]*py-M[0,2]*q+M[0,3]; Y=M[1,0]*px+M[1,1]*py-M[1,2]*q+M[1,3]; Z=M[2,0]*px+M[2,1]*py-M[2,2]*q+M[2,3]
            if Y<.25: continue
            for k in range(n):
                if al[k]<=.002 or X<B[k,0] or X>B[k,1] or Z<B[k,2] or Z>B[k,3]: continue
                u=(Z-B[k,2])/(B[k,3]-B[k,2]); u=u if B[k,4]>0 else 1-u; d=sw[k]*1.12-.02-u
                if d<0: break
                a=al[k]*min(1.,d/.03); g=math.exp(-d/.055)*(1-min(1.,sw[k]))*1.2
                L=(.11*im[y,x,0]+.59*im[y,x,1]+.30*im[y,x,2])/255.
                for c in range(3):
                    v=im[y,x,c]*(1-a)+255*a*C[c]*(.16+1.05*L)+255*g*C[c]*.8; im[y,x,c]=min(255.,v)
                break
class Kam:
    def __init__(s,j): s.M=np.array(j['m'],float).reshape(4,4).T; s.V=np.linalg.inv(s.M); s.f=(H/2)/math.tan(math.radians(j['fov'])/2)
    def p(s,X): # titik dunia -> piksel, jarak
        q=np.atleast_2d(np.asarray(X,float)); c=(s.V[:3,:3]@q.T).T+s.V[:3,3]; Z=-c[:,2]; Zz=np.where(Z>.05,Z,.05); return np.stack([c[:,0]/Zz*s.f+W/2,-c[:,1]/Zz*s.f+H/2],1),Z
S=lambda x:(lambda v:v*v*(3-2*v))(min(1.,max(0.,x)))
E3=lambda x:1-(1-min(1.,max(0.,x)))**3
class Lapis:
    def __init__(s): s.sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); s.c=cairo.Context(s.sf); s.ada=False
    def bersih(s): s.c.set_operator(cairo.OPERATOR_CLEAR); s.c.paint(); s.c.set_operator(cairo.OPERATOR_OVER); s.ada=False
    def garis(s,K,z,a,b,al,lw=2.4,warna=(1,1,1),sembunyi=.16,n=70,sd=1.): # garis dunia dengan bagian tertutup dipudarkan
        if al<=.004: return
        s.ada=True; t=np.linspace(0,sd,n+1)[:,None]; Q=np.asarray(a,float)*(1-t)+np.asarray(b,float)*t; q,Z=K.p(Q); ok=Z>.6; c=s.c; c.set_line_cap(cairo.LINE_CAP_BUTT); c.set_line_join(cairo.LINE_JOIN_ROUND)
        xi=np.clip(q[:,0].astype(int),0,W-1); yi=np.clip(q[:,1].astype(int),0,H-1); zz=z[yi,xi]; tm=(Z<zz*1.012+.45)
        for kel in (0,1):
            c.set_source_rgba(*warna,al*(1 if kel else sembunyi)); c.set_line_width(lw if kel else lw*.7); buka=False
            for i in range(n):
                v=ok[i] and ok[i+1] and (tm[i] and tm[i+1])==bool(kel) and abs(q[i,0])<9000 and abs(q[i+1,0])<9000 and abs(q[i,1])<9000 and abs(q[i+1,1])<9000
                if v:
                    if not buka: c.move_to(*q[i]); buka=True
                    c.line_to(*q[i+1])
                elif buka: c.stroke(); buka=False
            if buka: c.stroke()
    def tempel(s,im,w=1.): # lapisan cairo + kilau halus
        if not s.ada: return im
        s.sf.flush(); a=np.frombuffer(s.sf.get_data(),np.uint8).reshape(H,W,4); g=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),2.6),(W,H),interpolation=cv2.INTER_LINEAR); al=a[...,3:4].astype(np.float32)/255; o=im.astype(np.float32)*(1-al*w)+a[...,:3].astype(np.float32)*w+g[...,:3].astype(np.float32)*.42*w; return np.clip(o+.5,0,255).astype(np.uint8)
def prisma(u,g=.12):
    x0,x1,z0,z1=u['x0']+g,u['x1']-g,u['z0']+g,u['z1']-g; d,b=(z0,z1) if u['d']>0 else (z1,z0); xm=(x0+x1)/2; mu=[[x0,.1],[x0,HE],[xm,HR],[x1,HE],[x1,.1]]
    return [((*p[:1],p[1],d),(*q[:1],q[1],d)) for p,q in zip(mu,mu[1:])]+[((x0,.1,d),(x1,.1,d))],[((p[0],p[1],d),(p[0],p[1],b)) for p in mu],[((p[0],p[1],b),(q[0],q[1],b)) for p,q in zip(mu,mu[1:])]+[((x0,.1,b),(x1,.1,b))]
def tulis(nm,s): # huruf ke gambar alfa
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype(os.path.join(D_,nm),s); return lambda d,x,y,t,sp=0:[(d.text((x+sum(d.textlength(c,font=f)+sp for c in t[:i]),y),c,font=f,fill=255)) for i,c in enumerate(t)] if sp else d.text((x,y),t,font=f,fill=255)
_C={}
def cap(kunci,ls,w,h): # ls: (font,ukuran,x,y,teks)
    if kunci not in _C:
        from PIL import Image,ImageDraw
        im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im); [tulis(f,s)(d,x,y,t) for f,s,x,y,t in ls]; _C[kunci]=np.asarray(im).astype(np.float32)/255
    return _C[kunci]
def bidang(im,K,m,Q,al,warna=(255,255,255),z=None,tol=.5): # tempel gambar alfa m pada segi empat dunia Q (kiri-atas, kanan-atas, kanan-bawah, kiri-bawah)
    q,Z=K.p(Q)
    if Z.min()<1. or al<=.004: return im
    h,w=m.shape; 
    x0,y0=np.floor(q.min(0)).astype(int)-2; x1,y1=np.ceil(q.max(0)).astype(int)+2; x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
    if x1-x0<8 or y1-y0<4: return im
    k=max(1.,min(4.,w/max(20.,np.linalg.norm(q[1]-q[0])),)); mm=cv2.GaussianBlur(m,(0,0),max(.01,.42*(k-1)+.01)) if k>1.15 else m
    T=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(q-[x0,y0])); a=cv2.warpPerspective(mm,T,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)*al
    if z is not None: # tertutup benda di depannya
        n=np.cross(Q[1]-Q[0],Q[3]-Q[0]); n/=np.linalg.norm(n); C=K.M[:3,3]; X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5); d=np.stack([(X-W/2)/K.f,-(Y-H/2)/K.f,-np.ones_like(X)],-1)@K.M[:3,:3].T; t=((Q[0]-C)@n)/(d@n); a=a*np.clip(1-(t-z[y0:y1,x0:x1]*1.012-tol)/.3,0,1)
    a=a[...,None]; r=im[y0:y1,x0:x1].astype(np.float32); b=cv2.GaussianBlur(a,(0,0),5)[...,None]*.38 if min(a.shape[:2])>6 else 0; r=r*(1-b)*(1-a)+np.array(warna,np.float32)*a; im[y0:y1,x0:x1]=np.clip(r+.5,0,255).astype(np.uint8); return im
# ---- denah kecil di kanan bawah: 24 petak, yang sedang dilihat terisi
DX,DY,DK=1472,84,1.0 # skala seragam, utara di atas dan timur di kanan (sama dengan siteplan gambar kerja)
TAPAK=[(-202,84.5),(-194,-103),(-120,-97),(-117,-81),(146.4,-58),(146.4,84.5)] # batas lahan
def denah(L,isi,al,jalan=0.,jeda=(),tepi=0.,kam=None):
    if al<=.004: return
    c=L.c; L.ada=True; pt=lambda x,z:(DX+(x+202)*DK,DY+(z+104)*DK)
    def kt(x0,x1,z0,z1): a=pt(x0,z0); b=pt(x1,z1); return a[0],a[1],b[0]-a[0],b[1]-a[1]
    def batas():
        for k,(x,z) in enumerate(TAPAK): (c.line_to if k else c.move_to)(*pt(x,z))
        c.close_path()
    c.set_source_rgba(.02,.05,.09,.34*al); c.rectangle(DX-14,DY-14,350*DK+28,188.5*DK+28); c.fill()
    c.set_line_width(1.1); c.set_source_rgba(1,1,1,.55*al); batas(); c.stroke()
    if jalan>0: c.set_source_rgba(*BIRU[::1],.95*al*jalan); c.rectangle(*kt(-199,142,0,16)); c.fill()
    for u in U:
        q=kt(u['x0'],u['x1'],u['z0'],u['z1']); v=isi.get(u['k'],0.)
        c.set_source_rgba(1,1,1,.10*al); c.rectangle(*q); c.fill()
        if v>0: c.set_source_rgba(*BIRU,.95*al*v); c.rectangle(*q); c.fill()
        c.set_source_rgba(1,1,1,.60*al); c.set_line_width(1.); c.rectangle(*q); c.stroke()
    for g,v in jeda: c.set_source_rgba(*BIRU,al*v); c.rectangle(*kt(*g)); c.fill()
    if tepi>0: c.set_source_rgba(*BIRU,al*tepi); c.set_line_width(3.2); batas(); c.stroke()
    ux,uy=DX+334*DK,DY+4*DK; c.set_source_rgba(1,1,1,.9*al); c.move_to(ux,uy); c.line_to(ux+6,uy+19); c.line_to(ux,uy+14.5); c.line_to(ux-6,uy+19); c.close_path(); c.fill() # panah utara
    c.set_line_width(1.7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(ux-3.6,uy+24.5); c.line_to(ux-3.6,uy+30.4); c.arc_negative(ux,uy+30.4,3.6,math.pi,0); c.line_to(ux+3.6,uy+24.5); c.stroke(); c.set_line_cap(cairo.LINE_CAP_BUTT) # huruf U
    if kam is not None: x,y=pt(kam[0],kam[2]); c.set_source_rgba(1,1,1,al); c.arc(x,y,3.6,0,6.3); c.fill()
def layar(im,m,x,y,al): # teks layar + bayangan lembut
    if al<=.004: return im
    h,w=m.shape; k=(m.shape,float(m.sum())); 
    if ('b',k) not in _C: _C[('b',k)]=np.clip(cv2.GaussianBlur(m,(0,0),14)*.9+cv2.GaussianBlur(m,(0,0),4)*.35,0,.62)[...,None]
    b=_C[('b',k)]; r=im[y:y+h,x:x+w].astype(np.float32); r=r*(1-b*al*.85); a=m[...,None]*al; im[y:y+h,x:x+w]=np.clip(r*(1-a)+250*a+.5,0,255).astype(np.uint8); return im
uk=lambda u:'%g x %g m'%(round(u['x1']-u['x0'],1),round(u['z1']-u['z0'],1))
ls=lambda u:'{:,.0f} m²'.format((u['x1']-u['x0'])*(u['z1']-u['z0'])).replace(',','.')
def kartu(u): return cap('k'+u['k'],[('ar_m.ttf',118,54,30,u['k']),('ar_r.ttf',36,58,176,u['f']),('ar_r.ttf',28,58,226,uk(u)+'   '+ls(u))],900,310)
def atap(u): # tulisan di atas atap: nomor besar, fungsi, ukuran ; 20 px = 1 m ; blok A rata kanan ke jalan, blok B rata kiri
    from PIL import ImageFont
    f='Retur, RMA & servis' if u['k']=='B12' else u['f'].split(',')[0]; t=[('ar_m.ttf',250,-28,u['k']),('ar_m.ttf',62,268,f),('ar_r.ttf',54,344,uk(u)+'   '+ls(u))]; pj=[ImageFont.truetype(os.path.join(D_,a),s).getlength(x) for a,s,_,x in t]; w=int(max(pj))+24
    return cap('a'+u['k'],[(a,s,(w-12-p) if u['d']>0 else 12,y,x) for (a,s,y,x),p in zip(t,pj)],w,430)
KT=P*24
def susur(im,i,K,z,L): # adegan 20: tiap 3 ketukan sepasang gudang menyala
    al=np.zeros(24); sw=np.zeros(24); isi={}; B=np.array([[u['x0'],u['x1'],u['z0']-.35,u['z1']+.35,u['d']] for u in U],float); L.bersih(); im=im.astype(np.float32)
    for k,u in enumerate(U):
        n=int(u['k'][1:])-1; t=(i-n*3*KT)/KT; sw[k]=E3(t/1.3); al[k]=0 if t<0 else .62-.40*S((t-2.2)/1.6); isi[u['k']]=S(t/.4)*(1-.45*S((t-3)/1.))
    _nyala(im,z,K.M,K.f,B,sw,al,np.array(BIRU[::-1])); im=np.clip(im+.5,0,255).astype(np.uint8)
    for k,u in enumerate(U):
        n=int(u['k'][1:])-1; t=(i-n*3*KT)/KT
        if t<0: continue
        kuat=1-.62*S((t-2.4)/1.4); dk,pj,bl=prisma(u); [L.garis(K,z,a,b,kuat*S(t/.25),2.6) for a,b in dk]; [L.garis(K,z,a,b,kuat*S(t/.25),2.6,sd=E3(t/1.3),n=110) for a,b in pj]; [L.garis(K,z,a,b,kuat*S((t-1.)/.4),2.6) for a,b in bl]
    denah(L,isi,S(i/20)*S((573-i)/14),kam=K.M[:3,3]); im=L.tempel(im)
    for u in U:
        n=int(u['k'][1:])-1; t=(i-n*3*KT)/KT; a=S((t-.45)/.5)*(1-S((t-6.)/1.5))
        if a<=0: continue
        m=atap(u); wm=m.shape[1]/20; hm=m.shape[0]/20; d=u['d']; y=HE+1.9; x_=(u['x0']+u['x1'])/2-hm/2; g=(1-E3((t-.45)/.9))*4
        z0=u['z0']+1.6+g+wm if d>0 else u['z1']-1.6-g; Q=np.array([[x_,y,z0],[x_,y,z0-wm],[x_+hm,y,z0-wm],[x_+hm,y,z0]]); im=bidang(im,K,m,Q,a)
    return im
_X,_Y=np.meshgrid(np.arange(1100,dtype=np.float32),np.arange(520,dtype=np.float32)); RD=(1-.50*np.exp(-((_X-120)/520)**2-((400-_Y)/200)**2))[...,None].astype(np.float32); RD=1-(1-RD)*np.clip((1100-_X)/300,0,1)[...,None]*np.clip(_Y/120,0,1)[...,None]
def redup(im): im[560:1080,0:1100]=(im[560:1080,0:1100].astype(np.float32)*RD).astype(np.uint8); return im # sudut kiri bawah digelapkan halus supaya kartu terbaca
def satuan(ks): # adegan 21/22: garis massing menyapu lalu memudar, kartu nomor
    def f(im,i,K,z,L,b,n):
        u=UN[b[1:]]; q=i-b_(b); t=q/KT; L.bersih(); dk,pj,bl=prisma(u,-.02); a=1-S((t-.75)/.7); [L.garis(K,z,p,r,a,3.2,sd=E3((t+.25)/.55),sembunyi=.0) for p,r in dk]; [L.garis(K,z,p,r,a*.8,2.4,sd=E3((t+.1)/.8),sembunyi=.0) for p,r in pj]
        denah(L,{u['k']:1.},1.); im=L.tempel(im); return layar(redup(im),kartu(u),64,748,S((t+.18)/.22))
    return f
def ukur(L,im,K,z,a,b,teks,al,arah,tinggi=1.5,sd=1.,lw=3.,tegak=False): # garis ukur di lantai antara a-b + tulisan rebah; arah = vektor "atas" tulisan
    a,b=np.array(a,float),np.array(b,float); v=(b-a)/np.linalg.norm(b-a); n=np.array(arah,float); m_=(a+b)/2; w_=cap('u'+teks,[('ar_m.ttf',150,20,6,teks)],int(150*.60*len(teks))+40,190); hh=tinggi*190/150; ww=hh*w_.shape[1]/190; ce=ww/2+.12*tinggi; Lb=np.linalg.norm(b-a); pen=Lb/2-ce>.1*Lb
    if pen: L.garis(K,z,m_-v*ce,m_-v*(ce+(Lb/2-ce)*sd),al,lw,sembunyi=0,n=30); L.garis(K,z,m_+v*ce,m_+v*(ce+(Lb/2-ce)*sd),al,lw,sembunyi=0,n=30)
    else: L.garis(K,z,m_-v*Lb/2*sd,m_+v*Lb/2*sd,al,lw,sembunyi=0,n=40)
    g=.30*tinggi
    for e in (a,b): L.garis(K,z,e-n*g,e+n*g,al*S((sd-.8)/.2),lw,sembunyi=0,n=6); L.garis(K,z,e-(n+v)*g*.55,e+(n+v)*g*.55,al*S((sd-.8)/.2),lw*1.3,sembunyi=0,n=6)
    o=m_ if pen else m_+n*tinggi*.95
    if tegak: n=np.array([0.,1.,0.]); o=m_+n*(hh/2-.12*tinggi)
    Q=np.array([o-v*ww/2+n*hh/2,o+v*ww/2+n*hh/2,o+v*ww/2-n*hh/2,o-v*ww/2-n*hh/2]); return lambda im:bidang(im,K,w_,Q,al*S(sd*2-1),z=z,tol=.35)
def jalan(im,i,K,z,L): # adegan 23
    L.bersih(); X=K.M[0,3]; J=[]
    for x in (74,16,-46,-104,-158):
        d=X-x; a=S((52-d)/14)*S((d-7)/6)
        if a>0: J.append(ukur(L,im,K,z,(x,.06,16),(x,.06,0),'16 m',a,(-1,0,0),2.6,E3((52-d)/22),3.4))
    denah(L,{},S(i/16)*S((382-i)/12),jalan=.8,kam=K.M[:3,3]); im=L.tempel(im)
    for f in J: im=f(im)
    return im
JD={'jeda1':(2.24,12.24,16,82),'jeda2':(2.24,12.24,-66,0),'jeda3':(-76.76,-66.76,16,82),'jeda4':(-99.76,-89.76,-72,0)}
def jeda(im,i,K,z,L,b,n): # adegan 24
    t=(i-b_(b))/KT; x0,x1,z0,z1=JD[b]; s=1 if z0>0 else -1; L.bersih(); sd=E3((t-.25)/1.); a=S((t-.2)/.4)
    zc=K.M[2,3]+s*(11. if b!='jeda3' else 22.); zc=(17.5+(6 if b=='jeda1' else 0)) if s>0 else -8.; 
    if b=='jeda1': zc=30.
    if b=='jeda3': zc=36.
    if b=='jeda4': zc=-13.
    if b=='jeda2': zc=-15.
    ar=(0,0,s); k1=(x0,.09,zc) if s<0 else (x1,.09,zc); k2=(x1,.09,zc) if s<0 else (x0,.09,zc); J=[ukur(L,im,K,z,k1,k2,'10 m',a,ar,1.05 if b!='jeda3' else 2.0,sd,tegak=b!='jeda3')]
    [L.garis(K,z,(x,.1,z0),(x,.1,z1),.85*a,2.6,warna=BIRU,sembunyi=.0,sd=E3(t/1.6),n=120) for x in (x0,x1)]
    denah(L,{},1.,jeda=[(q,1. if k==b else .35) for k,q in JD.items()]); im=L.tempel(im)
    for f in J: im=f(im)
    return im
def tepi(im,i,K,z,L,b,n): # adegan 25
    t=(i-b_(b))/KT; L.bersih(); a=S((t-.2)/.4); sd=E3((t-.25)/1.); J=[]; x={'tepi1':80.,'tepi2':78.,'tepi3':-166.}[b]; ar=(-1,0,0) if b!='tepi3' else (1,0,0); k1,k2=(x,.12,84.5),(x,.12,82.0)
    if b=='tepi3': k1,k2=k2,k1
    if b=='tepi1': J=[ukur(L,im,K,z,k1,k2,'2,5 m',a,ar,.42,sd,tegak=True)]
    else: # dilihat dari luar pagar: garis biru di atas pagar sampai dinding, angka rebah di rumput supaya terbaca
        y=2.78; [L.garis(K,z,p,q,a,lw,warna=w,sembunyi=0,n=16,sd=sd) for p,q,lw,w in (((x,y,84.62),(x,y,82.02),4.6,BIRU),((x-.7,y,84.62),(x+.7,y,84.62),4.6,BIRU),((x-.7,y,82.06),(x+.7,y,82.06),4.6,BIRU),((x,.14,84.8),(x,.14,85.9),3.2,(1,1,1)))]
        m=cap('u2,5 m',[('ar_m.ttf',150,20,6,'2,5 m')],490,190); hh=2.0*190/150; ww=hh*m.shape[1]/190; A,B=(86.1+ww,86.1) if b=='tepi2' else (86.1,86.1+ww); u=ar[0]*hh/2
        Q=np.array([[x+u,.14,A],[x+u,.14,B],[x-u,.14,B],[x-u,.14,A]]); J=[lambda im:bidang(im,K,m,Q,a*S(sd*2-1),z=z,tol=.35)]
    [L.garis(K,z,(146,2.6 if w==84.5 else .15,w),(-203,2.6 if w==84.5 else .15,w),.85*a,2.6,warna=BIRU,sembunyi=0,n=400,sd=1) for w in (84.45,)]
    denah(L,{},1.,tepi=1.); im=L.tempel(im)
    for f in J: im=f(im)
    return im
def dalam(k):
    def f(im,i,K,z,L):
        if z is None: g=1.22 # lampu gudang: bagian dalam yang jauh diangkat halus supaya sampai ujung tetap terbaca
        else: t=np.clip((cv2.resize(z,(480,270),interpolation=cv2.INTER_AREA)-14)/40,0,1); g=cv2.resize(cv2.GaussianBlur((1.2+1.25*t*t*(3-2*t)).astype(np.float32),(0,0),3),(W,H))[...,None]
        im=np.clip(255*(1-(1-im.astype(np.float32)/255)**g)+.5,0,255).astype(np.uint8); L.bersih(); denah(L,{k:1.},S(i/10)*S((126-i)/10)); return L.tempel(im)
    return f
AW={}
def b_(b): return AW[b]
def jalankan(R,n,uji=None):
    G=json.load(open(os.path.join(D_,'kerja_g.json'))).get(n) or json.load(open(os.path.join(D_,'kerja_lama.json')))[n]; J=json.load(open(os.path.join(R,'jalur',n+'_jalur.json'))); B=[tuple(b) for b in G['bid']]; [AW.__setitem__(b[0],b[1]) for b in B]; k=G['langkah']; L=Lapis(); C=cv2.VideoCapture(os.path.join(R,'hasil/final3/klip',n+'.mp4')) if not os.environ.get('POLOS') else None; O=os.path.join(R,'hasil/final3/klip2'); os.makedirs(O,exist_ok=True); ada_z=n[:2] in ('20','21','22','23','24','25')
    fn={'20':susur,'21':satuan(0),'22':satuan(0),'23':jalan,'24':jeda,'25':tepi}.get(n[:2]) or dalam({'31':'A1','32':'A2','33':'A3','34':'A11','35':'B3','13':'B1','14':'A8'}[n[:2]]); per=n[:2] in ('21','22','24','25'); zp=lambda i: os.path.join(R,'z',n,'z_%04d.exr'%i); _z={}
    def bz(i):
        if i not in _z:
            if len(_z)>3: _z.clear()
            _z[i]=sisip3.bacaz(zp(i))
        return _z[i]
    ff=None
    if uji is None: ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','fast','-crf','8','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',os.path.join(O,n+'.tmp.mp4')],stdin=subprocess.PIPE)
    i=-1; akhir=max(b[1]+b[2] for b in B)
    while i<akhir-1:
        i+=1; ok,im=(C.read() if C else (1,None))
        if uji is not None and i not in uji: continue
        if C and not ok: break
        if im is None: im=np.full((H,W,3),110,np.uint8)
        b=next((q for q in B if q[1]<=i<q[1]+q[2]),None); K=Kam(J[i]); z=None
        if b is None:
            if ff: ff.stdin.write(im.tobytes()); 
            continue
        if ada_z: a=i//k*k; z=bz(i) if i%k==0 else sisip3.turunkan(bz(a),bz(a+k),J[a],J[a+k],J[i])
        im=fn(im,i,K,z,L,b[0],b[2]) if per else fn(im,i,K,z,L)
        if ff: ff.stdin.write(im.tobytes())
        else: cv2.imwrite(f'/tmp/lap_{n}_{i:04d}.jpg',im,[1,92])
    if ff: ff.stdin.close(); ff.wait(); os.replace(os.path.join(O,n+'.tmp.mp4'),os.path.join(O,n+'.mp4')); print('lapis',n,i+1)
if __name__=='__main__': jalankan(sys.argv[1],sys.argv[2],{int(x) for x in sys.argv[3].split(',')} if len(sys.argv)>3 else None)
