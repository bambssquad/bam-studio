# sisip3.py : bingkai antara lewat peta jarak (z) + jalur kamera: tiap titik dipindah secara geometris, bagian tertutup diambil dari bingkai yang melihatnya, sisa selisih kecil (pantulan, tepi) dirapikan aliran optik pendek.
import cv2,numpy as np,OpenEXR
_D=None; RAGU=0.
def _dis():
    global _D
    if _D is None: _D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); _D.setFinestScale(1); _D.setPatchSize(8); _D.setPatchStride(4); _D.setGradientDescentIterations(16); _D.setVariationalRefinementIterations(3)
    return _D
def bacaz(p): v=list(OpenEXR.File(p).channels().values())[0].pixels; z=(v[...,0] if v.ndim==3 else v).astype(np.float32); return np.minimum(np.where(np.isfinite(z),z,5000.),5000.)
_X={}
def kisi(W,H):
    if (W,H) not in _X: _X[(W,H)]=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    return _X[(W,H)]
def proyek(zt,jt,ja,W,H): # koordinat piksel di kamera ja untuk tiap piksel kamera jt
    X,Y=kisi(W,H); Mt=np.array(jt['m'],float).reshape(4,4).T; Ma=np.array(ja['m'],float).reshape(4,4).T; ft=np.float32((H/2)/np.tan(np.radians(jt['fov'])/2)); fa=np.float32((H/2)/np.tan(np.radians(ja['fov'])/2)); T=(np.linalg.inv(Ma)@Mt).astype(np.float32)
    x=(X+.5-W/2)/ft*zt; y=-(Y+.5-H/2)/ft*zt; z=-zt; px=T[0,0]*x+T[0,1]*y+T[0,2]*z+T[0,3]; py=T[1,0]*x+T[1,1]*y+T[1,2]*z+T[1,3]; pz=-(T[2,0]*x+T[2,1]*y+T[2,2]*z+T[2,3]); q=np.maximum(pz,1e-3)
    return (px/q*fa+(W/2-.5)).astype(np.float32),(-py/q*fa+(H/2-.5)).astype(np.float32),pz.astype(np.float32)
def lihat(im,z,u,v,pz,W,H): # warna + terlihat atau tidak
    h,w=z.shape; k=w/W; zz=cv2.remap(z,((u+.5)*k-.5).astype(np.float32),((v+.5)*k-.5).astype(np.float32),cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE); C=cv2.remap(im,u,v,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    d=(pz-zz)/np.maximum(pz,.2); vis=np.clip(1-(d-.015)/.03,0,1)*np.clip(1-(-d-.06)/.10,0,1)*((u>-.5)&(u<W-.5)&(v>-.5)&(v<H-.5)&(pz>.03)); return C,vis.astype(np.float32)
def satu(a,b,za,zb,zt,ja,jb,jt,t,jarak=2,rana=.45): # jarak = selisih nomor bingkai a-b, rana = lama bukaan kamera
    global RAGU; H,W=a.shape[:2]; zt=cv2.medianBlur(cv2.medianBlur(cv2.resize(zt,(W,H),interpolation=cv2.INTER_NEAREST),5),5); ua,va,pa=proyek(zt,jt,ja,W,H); ub,vb,pb=proyek(zt,jt,jb,W,H); A,ma=lihat(a,za,ua,va,pa,W,H); B,mb=lihat(b,zb,ub,vb,pb,W,H)
    ma=cv2.erode(ma,np.ones((3,3))); mb=cv2.erode(mb,np.ones((3,3))); m0=np.maximum(ma,mb)
    # sisa gerak pendek antara dua hasil pindahan
    wa=ma[...,None]; wb=mb[...,None]; A1=np.where(ma[...,None]>.5,A,B); B1=np.where(mb[...,None]>.5,B,A); g=lambda x:cv2.cvtColor(x.astype(np.uint8),cv2.COLOR_BGR2GRAY); f=_dis().calc(g(A1),g(B1),None); n=np.linalg.norm(f,axis=-1); f*=np.clip(1-(n-5)/3,0,1)[...,None]; f=cv2.GaussianBlur(f,(0,0),1.2); X,Y=kisi(W,H)
    A2=cv2.remap(a,(ua-f[...,0]*t).astype(np.float32),(va-f[...,1]*t).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); B2=cv2.remap(b,(ub+f[...,0]*(1-t)).astype(np.float32),(vb+f[...,1]*(1-t)).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    s=lambda m:cv2.GaussianBlur(m,(0,0),.9); wa=(1-t)*s(ma)+1e-3*(1-t); wb=t*s(mb)+1e-3*t; w=(wa/(wa+wb))[...,None]; D=np.abs(A2-B2).max(2)*(m0<.5); RAGU=float(cv2.blur(D,(W//13,W//13)).max()); O=np.clip(A2*w+B2*(1-w)+.5,0,255).astype(np.uint8)
    # tepi benda: batas dari peta jarak terlalu tajam; beri kabur gerak sepanjang arah gerak kamera seperti bingkai aslinya
    mx=cv2.dilate(zt,np.ones((3,3))); mn=cv2.erode(zt,np.ones((3,3))); tp=((mx-mn)>.03*mn+.02).astype(np.uint8); gx=cv2.blur((ub-ua)*(rana/jarak),(9,9)); gy=cv2.blur((vb-va)*(rana/jarak),(9,9)); g_=np.hypot(gx,gy); ss=np.maximum(1,g_/60); gx/=ss; gy/=ss; r=int(np.clip(np.percentile(g_[tp>0],80) if tp.any() else 0,2,24)/2)+3
    m=cv2.GaussianBlur(cv2.dilate(tp,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))).astype(np.float32),(0,0),2.)[...,None]; acc=np.zeros((H,W,3),np.float32); K=7; O1=cv2.GaussianBlur(O,(0,0),.8)
    for k in range(K): e=(k/(K-1)-.5); acc+=cv2.remap(O1,(X+gx*e).astype(np.float32),(Y+gy*e).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return np.clip(O*(1-m)+acc/K*m+.5,0,255).astype(np.uint8)
