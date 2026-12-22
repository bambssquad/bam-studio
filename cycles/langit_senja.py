# langit_senja.py <hdr masuk> <hdr keluar> <lebar> [api] : foto langit CC0 (Poly Haven) diolah jadi senja tropis: kaki langit jingga, tengah merah muda, atas ungu; bentuk awan tetap dari foto
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1],-1).astype(np.float32); W=int(sys.argv[3]); H=W//2; a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA) if a.shape[1]!=W else a; mode=sys.argv[4] if len(sys.argv)>4 else 'mawar'
el=90-(np.arange(H,dtype=np.float32)+.5)/H*180; h2=H//2; L=a@np.float32([.0722,.7152,.2126])
if mode=='api': # the_sky_is_on_fire: gedung dan bukit di kaki langit ditutup dengan langit tepat di atasnya
    s=cv2.GaussianBlur(np.log(L[:h2]+1e-3),(0,0),W/4096*2); y0=int(h2*.80); top=np.full(W,h2-int(.012*H)); step=max(1,int(W/2048))
    ref=s[int(h2*.76):y0].mean(0)
    for x in range(W):
        c=s[y0:h2,x]; up=np.maximum.accumulate(c*0+ref[x]); r=np.convolve(c,np.ones(9)/9,'same'); q=np.where(c<np.minimum(ref[x],cv2.blur(c[:,None],(1,61))[:,0].max())-.42)[0]
        if len(q): top[x]=min(top[x],y0+q[0]-6*step)
    top=cv2.erode(top.astype(np.float32)[None],np.ones((1,W//160|1)))[0]; top=cv2.GaussianBlur(np.r_[top[-400:],top,top[:400]][None],(0,0),W/300)[0,400:-400]
    b=a.copy(); k=int(H*.012)
    for x in range(W): t=int(top[x]); v=a[t-k:t,x].mean(0); n=h2+int(.03*H)-t; b[t:t+n,x]=v
    m=(np.arange(H)[:,None]>=top[None]-2)[...,None]; bl=cv2.GaussianBlur(np.concatenate([b[:,-600:],b,b[:,:600]],1),(0,0),W/220)[:,600:-600]; f=np.clip((np.arange(H)[:,None]-top[None])/(H*.02),0,1)[...,None]; a=np.where(m,b*(1-f)+bl*f,a); L=a@np.float32([.0722,.7152,.2126])
cap=np.percentile(L[:h2],98.5)*1.3; a=a*np.minimum(1,cap/np.maximum(L,1e-6))[...,None] # matahari dipotong, diganti lampu matahari
med=np.median(L[int(h2*.45):int(h2*.9)]); a=a*(.30/med) # terang tengah diseragamkan
# warna menurut ketinggian (bgr, linear)
P={'mawar':((-90,(.62,.98,1.52)),(0,(.62,.98,1.52)),(7,(.66,.96,1.44)),(16,(.86,.90,1.32)),(30,(1.06,.84,1.16)),(50,(1.22,.86,1.02)),(90,(1.25,.90,.92))),'api':((-90,(.80,1.02,1.18)),(0,(.80,1.02,1.18)),(10,(.88,1.0,1.12)),(30,(1.05,.95,1.0)),(90,(1.18,.96,.92))),'pagi':((-90,(.86,1.0,1.10)),(0,(.86,1.0,1.10)),(8,(.92,1.0,1.05)),(20,(1.0,1.0,1.0)),(90,(.97,1.0,1.03)))}[mode]
X=[p[0] for p in P]; g=np.stack([np.interp(el,X,[p[1][c] for p in P]) for c in range(3)],-1).astype(np.float32)[:,None]; a*=g
L=(a@np.float32([.0722,.7152,.2126]))[...,None]; a=np.maximum(L+(a-L)*{'mawar':1.30,'api':1.12,'pagi':1.05}[mode],0) # jenuh
lo=cv2.GaussianBlur(np.log(L[...,0]+1e-4),(0,0),W/60)[...,None]; d=np.log(L+1e-4)-lo; a*=np.exp(d*{'mawar':.45,'api':.3,'pagi':.55}[mode]) # tekstur awan
a[h2+int(.03*H):]=a[h2-int(.01*H):h2].mean((0,1))*.55 # bawah kaki langit
cv2.imwrite(sys.argv[2],a.astype(np.float32)); print(mode,a[:h2].mean((0,1)).round(3),float(a.max()))
def tm(v): v=v*(2.51*v+.03)/(v*(2.43*v+.59)+.14); return (np.clip(v,0,1)**(1/2.2)*255).astype(np.uint8)
cv2.imwrite(sys.argv[2][:-4]+'.jpg',cv2.resize(tm(a[int(H*.05):int(H*.52)]*1.2),(1400,int(1400*.47/2)),interpolation=3))
