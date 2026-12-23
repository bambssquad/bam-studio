# pano_olah.py <folder jpg/png pano> [uji] : gradasi film -> webp besar (layar lebar), kecil (HP), petak (perspektif) + titik.json
import cv2,numpy as np,glob,os,sys,json
sys.path.insert(0,'/home/claude/work_film/rakit'); import gradasi
D='/home/claude/eng/projects/mojowiryo/assets/pano/'; F=sys.argv[1]; UJI=len(sys.argv)>2; T={t['k']:t for t in json.load(open('/home/claude/work_film/pano_titik.json'))}
LU=dict(sat=1.05,kon=.36,putih=.12,hitam=.0); IN=dict(sat=1.02,kon=.40,putih=.40,hitam=.030); MA=dict(sat=1.05,kon=.34,putih=.10,hitam=.0)
def gr(x,n): # tanpa vinyet: dikalikan balik supaya sambungan kiri-kanan dan langit tidak bergaris
    g=T[n]['g']; H,W=x.shape[:2]; p=W//16; y=np.concatenate([x[:,-p:],x,x[:,:p]],1); q=gradasi.gradasi(y,3,**(MA if n=='malam' else LU if g=='Luar' else IN)); H2,W2=q.shape[:2]; a,b=np.mgrid[0:H2:8,0:W2:8].astype(np.float32); v=1-.13*np.clip((((b/W2-.5)/.62)**2+((a/H2-.5)/.62)**2),0,1.4)**1.3; v=cv2.resize(v,(W2,H2),interpolation=cv2.INTER_LINEAR)[...,None]; q=np.clip(((q.astype(np.float32)/255-.03)/v+.03)*255+.5,0,255).astype(np.uint8); return q[:,p:-p]
def lihat(x,w,h,fov,yaw=0,pit=-2): # petak perspektif, tengah gambar = arah awal
    H,W=x.shape[:2]; f=(h/2)/np.tan(np.radians(fov)/2); X,Y=np.meshgrid(np.arange(w)+.5-w/2,np.arange(h)+.5-h/2); d=np.stack([X,-Y,-np.full_like(X,f)],-1); d/=np.linalg.norm(d,axis=-1,keepdims=True); p=np.radians(pit); c,s=np.cos(p),np.sin(p); y=d[...,1]*c-d[...,2]*s; z=d[...,1]*s+d[...,2]*c; u=(np.arctan2(d[...,0],-z)/(2*np.pi)+.5+yaw/360)%1*W; v=(.5-np.arcsin(np.clip(y,-1,1))/np.pi)*H; return cv2.remap(x,(u-.5).astype(np.float32),(v-.5).astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
tot=0; AN={'halaman':1.5,'gerbang':1.38} # titik yang banyak bayangan diangkat halus
HA=os.environ.get('HANYA','').split(',') if os.environ.get('HANYA') else None
for p in sorted(glob.glob(F+'/*.jpg')+glob.glob(F+'/*.png')):
    n=os.path.basename(p)[:-4]
    if n not in T or (HA and n not in HA): continue
    x=gr(cv2.imread(p),n); k=AN.get(n); x=x if not k else cv2.LUT(x,(255*(1-(1-np.arange(256)/255)**k)+.5).astype(np.uint8)); W=x.shape[1]; o=lambda s:D+n+s
    if UJI: cv2.imwrite(o('_b.webp'),x,[cv2.IMWRITE_WEBP_QUALITY,80]); cv2.imwrite(o('_k.webp'),x,[cv2.IMWRITE_WEBP_QUALITY,76])
    else: cv2.imwrite(o('_b.webp'),cv2.resize(x,(5760,2880),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,82]); cv2.imwrite(o('_k.webp'),cv2.resize(x,(4096,2048),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,74])
    t=lihat(cv2.resize(x,(3072,1536),interpolation=cv2.INTER_AREA) if W>3072 else x,1280,800,70,T[n]['r']-T[n]['a'],T[n]['b']); cv2.imwrite(o('_t.webp'),cv2.resize(t,(640,400),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,78]); s=[os.path.getsize(o(q))//1024 for q in ('_b.webp','_k.webp','_t.webp')]; tot+=sum(s); print(n,s,flush=True)
print('total MB',tot/1024)
