# python3 test/jahit.py nama ... : enam sisi -> equirect 4096x2048 webp
import sys,numpy as np,cv2,os
from PIL import Image
O='/root/allaun/media/pano/'; W,H=4096,2048; T=1.08; V=lambda *a:np.array(a,np.float32)
F={'n':(V(0,0,-1),V(0,1,0)),'e':(V(1,0,0),V(0,1,0)),'s':(V(0,0,1),V(0,1,0)),'w':(V(-1,0,0),V(0,1,0)),'u':(V(0,1,0),V(0,0,1)),'d':(V(0,-1,0),V(0,0,-1))}
a=(np.arange(W,dtype=np.float32)+.5)/W*2*np.pi-np.pi; l=(.5-(np.arange(H,dtype=np.float32)+.5)/H)*np.pi; dx=np.cos(l)[:,None]*np.sin(a)[None]; dy=np.repeat(np.sin(l)[:,None],W,1); dz=-np.cos(l)[:,None]*np.cos(a)[None]
os.makedirs('/root/allaun/app/assets_luar/pano',exist_ok=True)
for k in sys.argv[1:]:
    A=np.zeros((H,W,3),np.float32); S=np.zeros((H,W),np.float32)
    for s,(f,u) in F.items():
        im=cv2.imread(f'{O}{k}_{s}.jpg'); n=im.shape[0]; r=np.cross(f,u); q=dx*f[0]+dy*f[1]+dz*f[2]; m=q>.35; qq=np.where(m,q,1); x=(dx*r[0]+dy*r[1]+dz*r[2])/qq; y=(dx*u[0]+dy*u[1]+dz*u[2])/qq; e=np.maximum(np.abs(x),np.abs(y)); w=np.where(m,np.clip((1.065-e)/.13,0,1),0).astype(np.float32); px=((x/T*.5+.5)*n-.5).astype(np.float32); py=((.5-y/T*.5)*n-.5).astype(np.float32)
        A+=cv2.remap(im,px,py,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*w[...,None]; S+=w
    o=np.clip(A/np.maximum(S,1e-4)[...,None],0,255).astype(np.uint8); Image.fromarray(o[:,:,::-1]).save(f'/root/allaun/app/assets_luar/pano/{k}.webp',quality=78,method=5); cv2.imwrite(f'/tmp/pano_{k}.jpg',cv2.resize(o,(1400,700),interpolation=cv2.INTER_AREA)); print(k,S.min(),os.path.getsize(f'/root/allaun/app/assets_luar/pano/{k}.webp')//1024,'KB')
