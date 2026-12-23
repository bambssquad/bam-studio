# film.py <folder klip> <film.wav> <keluar.mp4> [crf] : rangkai klip pada ketukan, judul tipis, label ruang, suara
import sys,os,json,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_); from jadwal import susun,sumber
K,WAV,OUT=sys.argv[1:4]; CRF=sys.argv[4] if len(sys.argv)>4 else '15'; O,D=susun(); W,H=1920,1080
f=lambda n,s: ImageFont.truetype(os.path.join(D_,n),s)
def teks(baris): # baris: (x,y,teks,font,warna,jarak huruf) ; bayangan lembut supaya terbaca di langit terang
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); 
    for x,y,s,ft,sp in baris:
        for c in s: d.text((x,y),c,font=ft,fill=255); x+=d.textlength(c,font=ft)+sp
    m=np.asarray(im).astype(np.float32)/255; b=cv2.GaussianBlur(m,(0,0),14)*.9+cv2.GaussianBlur(m,(0,0),4)*.35; ys,xs=np.where((m>0)|(b>.004)); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; return m[y0:y1,x0:x1,None],np.clip(b,0,.62)[y0:y1,x0:x1,None],y0,x0
LB={'02_gerbang':'Gerbang dan pos jaga','23_jalan':'Jalan 16 m, dari gerbang sampai ujung belakang','jeda1':'Jeda api 10 m, jalur damkar 8 m, antara A4 dan A5','jeda2':'Jeda api 10 m, antara B4 dan B5','jeda3':'Jeda api 10 m, antara A7 dan A8','jeda4':'Jeda api 10 m, antara B8 dan B9','tepi1':'Strip pinggir lahan 2,5 m: pagar, saluran, jalur pejalan','tepi2':'Strip pinggir lahan, sisi blok A','tepi3':'Strip pinggir lahan, dari sudut belakang','31_a1':'A1, receiving dan inspeksi masuk','32_a2':'A2, QC lab dan uji fungsi','33_a3':'A3, gudang bahan impor','14_repacking':'A8, lini repacking lampu dan PJU','34_a11':'A11, gudang kemasan dan label','35_b3':'B3, gudang barang jadi','13_dispatch':'B1, dispatch dan staging','08_rapat':'Ruang rapat besar, lantai 2','10_direksi':'Ruang rapat direksi, lantai 3','09_direktur':'Ruang direktur, lantai 3','06_pantri':'Pantri dan ruang makan','11_kantin':'Kantin','12_musholla':'Musholla'}
T=[(20,150,teks([(118,820,'Pabrik INScom',f('ar_m.ttf',92),-1),(122,934,'Mojowiryo, Kemlagi, Mojokerto',f('ar_r.ttf',34),.6)]))]
a,b=O['20_susur']; T.append((a+4,a+104,teks([(116,84,'24 gudang',f('ar_m.ttf',72),-.6),(120,172,'Dua blok, 38.364 m², satu jalan 16 m',f('ar_r.ttf',32),.3)])))
a,b=O['16_udara_malam']; T.append((a+40,b-8,teks([(118,838,'Pabrik INScom Mojowiryo',f('ar_m.ttf',64),-.5),(121,922,'PT Selaras Adhi Perkasa',f('ar_r.ttf',32),.6)])))
for n,s in LB.items(): a,b=O[n]; T.append((a+(10 if b-a>70 else 5),min(b-(8 if b-a>70 else 4),a+92),teks([(118,952,s,f('ar_r.ttf',32),.3)])))
if os.environ.get('HANYA'): # cuplikan: dari potongan a sampai b
    a_,b_=os.environ['HANYA'].split('-'); L_=list(O); O={n:O[n] for n in L_[L_.index(a_):L_.index(b_)+1]}
MU=min(a for a,b in O.values())/24; SL=max(b for a,b in O.values())/24-MU
S=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-ss','%.4f'%MU,'-t','%.4f'%SL,'-i',WAV,'-c:v','libx264','-preset',os.environ.get('PRE','medium'),'-crf',CRF,'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
buka=None
for n,(a,b) in O.items():
    sm,o=sumber(n); p=next(q for q in (f'{K}2/{sm}.mp4',f'{K}/{sm}.mp4') if os.path.exists(q)) # klip2 = sudah berlapis informasi
    if sm!=buka: c=cv2.VideoCapture(p); buka=sm; pos=0
    while pos<o: c.grab(); pos+=1
    pos+=b-a
    for q in range(a,b):
        ok,x=c.read()
        if not ok and q>=b-1: x=hi.copy(); ok=True # selisih pembulatan satu bingkai di akhir potongan
        assert ok,(n,q); hi=x.copy() if q>=b-3 else None
        for t0,t1,(m,bb,y0,x0) in T:
            if t0<=q<t1:
                k=S((q-t0)/14)*S((t1-q)/14); h,w=m.shape[:2]; r=x[y0:y0+h,x0:x0+w].astype(np.float32); r=r*(1-bb*k*.85); r=r*(1-m*k)+250*m*k; x[y0:y0+h,x0:x0+w]=np.clip(r+.5,0,255).astype(np.uint8)
        k=S((q+1)/16) if q<16 else S((b-q)/34) if n=='16_udara_malam' and b-q<34 else 1
        if k<1: x=(x.astype(np.float32)*k).astype(np.uint8)
        ff.stdin.write(x.tobytes())
ff.stdin.close(); ff.wait(); print('ok',OUT,os.path.getsize(OUT)//1000,'kB')
