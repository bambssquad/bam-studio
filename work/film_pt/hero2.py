# hero2.py : putaran video halaman depan (lanskap + potret) + poster dari klip film v6
import cv2,numpy as np,subprocess,os
K='/home/claude/film_r/hasil/final3/klip/'; V='/home/claude/eng/projects/mojowiryo/assets/vid/'
S=[('23_jalan',14,100,.5),('20_susur',96,176,.5),('21_a',200,232,.5),('21_a',121,153,.34),('22_b',441,473,.60),('24_jeda',2,62,.5),('31_a1',16,88,.5),('33_a3',16,76,.5),('15_malam',50,150,.44)] # klip, awal, akhir, pusat potong potret
def baca(n,a,b):
    c=cv2.VideoCapture(K+n+'.mp4'); 
    for _ in range(a): c.grab()
    return [c.read()[1] for _ in range(b-a)]
def ff(o,w,h,crf): return subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-c:v','libx264','-preset','slow','-crf',str(crf),'-maxrate','2600k','-bufsize','5200k','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-an','-movflags','+faststart',o],stdin=subprocess.PIPE)
L=ff(V+'hero_l.mp4',1600,900,27); P=ff(V+'hero_p.mp4',720,1280,27); aw=baca(S[0][0],S[0][1]-12,S[0][1]); n=0
for i,(nm,a,b,cx) in enumerate(S):
    X=baca(nm,a,b)
    for j,x in enumerate(X):
        if i==len(S)-1 and j>=len(X)-12: k=(j-(len(X)-12)+1)/12; x=cv2.addWeighted(x,1-k,aw[j-(len(X)-12)],k,0); cx=cx*(1-k)+.5*k
        L.stdin.write(cv2.resize(x,(1600,900),interpolation=cv2.INTER_AREA).tobytes()); q=int(np.clip(cx*1920-304,0,1920-608)); y=cv2.resize(x[:,q:q+608],(720,1280),interpolation=cv2.INTER_CUBIC); P.stdin.write(y.tobytes())
        if n==0: cv2.imwrite(V+'hp_l.webp',cv2.resize(x,(1600,900),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,80]); cv2.imwrite(V+'hp_p.webp',y,[cv2.IMWRITE_WEBP_QUALITY,80])
        n+=1
for f in (L,P): f.stdin.close(); f.wait()
x=baca('15_malam',110,111)[0]; cv2.imwrite(V+'f_l.webp',cv2.resize(x,(1280,720),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,78]); cv2.imwrite(V+'f_p.webp',cv2.resize(x[:,560:1168],(540,960),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,78]); print('hero',n/24,'dtk',{f:os.path.getsize(V+f)//1024 for f in os.listdir(V)})
