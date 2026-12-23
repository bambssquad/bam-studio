# film.py <folder klip> <film.wav> <keluar.mp4> [crf] : rangkai klip pada ketukan, judul tipis, label ruang, suara
import sys,os,json,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_); from jadwal import susun
K,WAV,OUT=sys.argv[1:4]; CRF=sys.argv[4] if len(sys.argv)>4 else '15'; O,D=susun(); W,H=1920,1080
f=lambda n,s: ImageFont.truetype(os.path.join(D_,n),s)
def teks(baris): # baris: (x,y,teks,font,warna,jarak huruf) ; bayangan lembut supaya terbaca di langit terang
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); 
    for x,y,s,ft,sp in baris:
        for c in s: d.text((x,y),c,font=ft,fill=255); x+=d.textlength(c,font=ft)+sp
    m=np.asarray(im).astype(np.float32)/255; b=cv2.GaussianBlur(m,(0,0),14)*.9+cv2.GaussianBlur(m,(0,0),4)*.35; ys,xs=np.where((m>0)|(b>.004)); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; return m[y0:y1,x0:x1,None],np.clip(b,0,.62)[y0:y1,x0:x1,None],y0,x0
LB={'02_gerbang':'Gerbang dan pos jaga','08_rapat':'Ruang rapat besar, lantai 2','10_direksi':'Ruang rapat direksi, lantai 3','09_direktur':'Ruang direktur, lantai 3','06_pantri':'Pantri dan ruang makan','11_kantin':'Kantin','12_musholla':'Musholla','04_jalan':'Jalan akses 16 m','13_dispatch':'Gudang dispatch B1','14_repacking':'Lini repacking A8'}
T=[(20,150,teks([(118,820,'Pabrik INScom',f('ar_m.ttf',92),-1),(122,934,'Mojowiryo, Kemlagi, Mojokerto',f('ar_r.ttf',34),.6)]))]
a,b=O['16_udara_malam']; T.append((a+40,b-8,teks([(118,838,'Pabrik INScom Mojowiryo',f('ar_m.ttf',64),-.5),(121,922,'PT Selaras Adhi Perkasa',f('ar_r.ttf',32),.6)])))
for n,s in LB.items(): a,b=O[n]; T.append((a+10,min(b-8,a+92),teks([(118,952,s,f('ar_r.ttf',32),.3)])))
S=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-i',WAV,'-c:v','libx264','-preset',os.environ.get('PRE','medium'),'-crf',CRF,'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for n,(a,b) in O.items():
    c=cv2.VideoCapture(f'{K}/{n}.mp4'); ada=int(c.get(7)); assert ada>=b-a,(n,ada,b-a); hi=None
    for q in range(a,b):
        ok,x=c.read(); assert ok,(n,q); hi=x
        for t0,t1,(m,bb,y0,x0) in T:
            if t0<=q<t1:
                k=S((q-t0)/14)*S((t1-q)/14); h,w=m.shape[:2]; r=x[y0:y0+h,x0:x0+w].astype(np.float32); r=r*(1-bb*k*.85); r=r*(1-m*k)+250*m*k; x[y0:y0+h,x0:x0+w]=np.clip(r+.5,0,255).astype(np.uint8)
        k=S((q+1)/16) if q<16 else S((b-q)/34) if n=='16_udara_malam' and b-q<34 else 1
        if k<1: x=(x.astype(np.float32)*k).astype(np.uint8)
        ff.stdin.write(x.tobytes())
ff.stdin.close(); ff.wait(); print('ok',OUT,os.path.getsize(OUT)//1000,'kB')
