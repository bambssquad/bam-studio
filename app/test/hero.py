# python3 test/hero.py l|p : kolase hal. 33 -> model 3D -> malam -> kolase, 10 dtk 24 fps, mulus berulang
import sys,math,cv2,numpy as np,subprocess,os,glob
K=sys.argv[1]; W,H=(1280,720) if K=='l' else (576,1024); HO=720 if K=='l' else 948; O=f'/root/allaun/media/hero_{K}'; V='/root/allaun/app/assets_luar/vid'; os.makedirs(V,exist_ok=True); FPS=24; N=240
def pas(i):
    z=1+.05*.5*(1-math.cos(2*math.pi*i/N)); s0=(1280/2296 if K=='l' else .70)*1.012; s=s0*z; cx,cy=1224,843; X,Y=(cx*1280/2296,300) if K=='l' else (300,400); return s,X-cx*s,Y-(cy-192)*s
pg=cv2.imread('/root/work/pa3/hi/h-33.jpg'); k=pg.shape[1]/2296
def kolase(i):
    s,L,T=pas(i); M=np.float32([[s/k,0,L],[0,s/k,T-192*s]]); src=pg; 
    if s/k<.62: src=cv2.resize(pg,None,fx=.7,fy=.7,interpolation=cv2.INTER_AREA) if not hasattr(kolase,'c') else kolase.c; kolase.c=src; M=np.float32([[s/k/.7,0,L],[0,s/k/.7,T-192*s]])
    return cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def tambal(b,s,L,T,dx=31): # celah tanggul lama (sudah ditutup di model)
    x0,x1,y0,y1=[int(round(v)) for v in (L+305*s,L+335*s,T+(1197-192)*s,T+(1271-192)*s)]; d=int(round(dx*s))
    if x0<1 or x1+d>=b.shape[1]: return b
    src=b[y0:y1,x0+d:x1+d].astype(np.float32); m=np.zeros((y1-y0,x1-x0),np.float32); m[2:-2,2:-2]=1; m=cv2.GaussianBlur(m,(0,0),1.1)[...,None]; b[y0:y1,x0:x1]=(b[y0:y1,x0:x1]*(1-m)+src*m).astype(np.uint8); return b
E=lambda p:(lambda x:4*x**3 if x<.5 else 1-(-2*x+2)**3/2)(min(1,max(0,p)))
G=O
if K=='p': # 12 fps -> 24 fps
    G='/tmp/hp'; os.makedirs(G,exist_ok=True); [os.remove(f) for f in glob.glob(G+'/*')]
    subprocess.run(f"ffmpeg -y -loglevel error -framerate 12 -pattern_type glob -i '{O}/*.jpg' -vf minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1 -q:v 2 -start_number 40 {G}/%04d.jpg",shell=True,check=True)
ad=sorted(int(os.path.basename(f)[:4]) for f in glob.glob(G+'/*.jpg')); print('bingkai',ad[0],ad[-1],len(ad))
ff=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{HO} -r {FPS} -i - -c:v libx264 -profile:v high -preset slow -crf {25 if K=='l' else 25} -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=in_range=pc:out_range=tv:out_color_matrix=bt709 -movflags +faststart {V}/hero_{K}.mp4",shell=True,stdin=subprocess.PIPE)
for i in range(N):
    t=i/FPS; x=W
    if t>=1.9: x=W*(1-E((t-1.9)/1.4))
    if t>=8.7: x=W*E((t-8.7)/1.28)
    x=int(round(x)); a=kolase(i) if x>0 else None
    if x<W: b=tambal(cv2.imread(f'{G}/{min(max(i,ad[0]),ad[-1]):04d}.jpg'),*pas(i))
    if x>=W: o=a
    elif x<=0: o=b
    else: o=b.copy(); o[:,:x]=a[:,:x]; cv2.rectangle(o,(x-1,0),(x+1,H),(54,30,200),-1)
    o=o[:HO]
    if i==0: cv2.imwrite(f'{V}/hero_{K}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,86])
    if i in (0,52,66,100,150,170,200,215,225): cv2.imwrite(f'/tmp/hero_{K}_{i:03d}.jpg',o)
    ff.stdin.write(o[:,:,::-1].tobytes())
ff.stdin.close(); ff.wait(); print(os.path.getsize(f'{V}/hero_{K}.mp4')//1024,'KB')
