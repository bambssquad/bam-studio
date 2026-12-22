# gradasi.py masuk.png keluar.jpg [skala] : tampilan kamera nyata: silau halus di kaca terang, hitam sedikit terangkat, warna lebih kaya, vinyet, butir film
import sys,cv2,numpy as np
def gradasi(f,seed=0,sat=1.28,kon=.30,silau=.16,putih=0.): # putih 0..1: kaca terang dibiarkan terbakar seperti kamera nyata (untuk interior)
    if putih>0: x_=np.arange(256,dtype=np.float32)/255; t_=np.clip((x_-.62)/.30,0,1); f=cv2.LUT(f,np.clip((x_+putih*.16*t_*t_*(3-2*t_))*255+.5,0,255).astype(np.uint8)); silau+=.10*putih
    f=f.astype(np.float32)/255; H,W=f.shape[:2]; k=H/1080
    q=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA); t=np.clip((q.max(2,keepdims=True)-.80)/.20,0,1)**1.5*q; b=cv2.GaussianBlur(t,(0,0),6*k)*.5+cv2.GaussianBlur(t,(0,0),22*k)*.32+cv2.GaussianBlur(t,(0,0),70*k)*.18; b=cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR); f=1-(1-f)*(1-np.clip(b*silau*3,0,1))
    s=f*f*(3-2*f); f=f*(1-kon)+s*kon # kontras lembut
    g=f@np.array([.114,.587,.299],np.float32); d=g[...,None]; c=np.abs(f-d).max(2,keepdims=True); f=d+(f-d)*(1+(sat-1)*(1-np.clip(c*1.6,0,1))) # vibrance: warna pucat naik lebih banyak
    f*=np.array([.985,1.0,1.018],np.float32) # sedikit hangat (BGR)
    y,x=np.mgrid[0:H:8,0:W:8].astype(np.float32); v=1-.13*np.clip((((x/W-.5)/.62)**2+((y/H-.5)/.62)**2),0,1.4)**1.3; f*=cv2.resize(v,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
    f=.030+f*(.962+.02*putih); r=np.random.default_rng(seed); n=cv2.GaussianBlur(r.standard_normal((H,W),dtype=np.float32),(0,0),.7*max(k,.6)); f+=(n*.008*(1-.6*g))[...,None]
    return np.clip(f*255+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    a=cv2.imread(sys.argv[1]); cv2.imwrite(sys.argv[2],gradasi(a),[cv2.IMWRITE_JPEG_QUALITY,93])
