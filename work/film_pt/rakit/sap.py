# sap.py <intro|outro|uji n,n,..|ujio n,..> : intro/outro SAP (desain dari film Gudang KIG, film/intro/sap_l.mp4) digambar ulang 1920x1080 dari vektor logo
# Intro 127 bingkai = 8 ketukan: film terbakar -> S berputar -> A,P masuk (A putih di ketukan 5, P di ketukan 6) -> gelap. Outro 136 bingkai: S,A,P masuk lagi lalu padam.
import sys,os,subprocess,math,numpy as np,cv2,cairocffi as cairo
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
cv2.setNumThreads(2); W,H=1920,1080; BT=.66267796*24; HERE=os.path.dirname(os.path.abspath(__file__)); SRC='/home/claude/eng/film/intro/sap_l.mp4'; NI,NO=127,136
K=1.3916; X0,Y0=477.-18*K,424.5-21*K; px=lambda x:X0+x*K; py=lambda y:Y0+y*K
LUAR=[(18,186),(172,186),(228,145),(228,186),(362,186),(414,145),(414,186),(554,186),(554,150),(661,150),(710,113),(710,21),(554,21),(494,69),(494,21),(345,21),(283,69),(283,21),(102,21),(18,81),(18,126),(128,126),(128,138),(18,138)]
LB=[[(403,124),(332,124),(371,82)],[(128,89),(128,77),(273,77),(228,113),(228,89)],[(554,73),(640,73),(640,102),(554,102)]]
def topeng(wil=None): # topeng logo, dipotong wilayah huruf
    buf=np.zeros((H,W),np.uint8); s=cairo.ImageSurface(cairo.FORMAT_A8,W,H,data=memoryview(buf.reshape(-1)),stride=W); c=cairo.Context(s); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.set_antialias(cairo.ANTIALIAS_BEST)
    if wil: [ (c.line_to if i else c.move_to)(px(x),py(y)) for i,(x,y) in enumerate(wil)]; c.close_path(); c.clip()
    for P in [LUAR]+LB: [(c.line_to if i else c.move_to)(px(x),py(y)) for i,(x,y) in enumerate(P)]; c.close_path()
    c.fill(); s.flush(); return buf.astype(np.float32)/255
MS=topeng([(-50,-50),(283,-50),(283,69),(228,113),(228,300),(-50,300)]); MP=topeng([(554,-50),(900,-50),(900,300),(494,300),(494,69),(554,21)]); MA=np.clip(topeng()-MS-MP,0,1)
xx,yy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); ger=1.5*np.sign(np.sin(2*np.pi*(xx-px(18))/15)); ALUR=.5+.5*np.sin(2*np.pi*(xx-px(18))/7.5)
gerigi=lambda m:cv2.remap(m,xx,yy+ger,cv2.INTER_LINEAR)
GS,GA,GP=(gerigi(m) for m in (MS,MA,MP)); ALUR=ALUR[...,None]
CX,CY=px((18+283)/2),py(103.5); TEBAL=42.; FOK=2600.
TH=PchipInterpolator([0,16,18,20,22,24.5,27,29.5,32,34.5,37,40,42,44,46,48,50.5,53,55.5,58,61,65,200],[0,0,20,62,82,90,102,126,148,164,177,180,190,214,244,260,272,290,314,332,346,360,360])
def hom(th,s):
    c,n=math.cos(th),math.sin(th); c=math.copysign(max(abs(c),.11),c); A=[]; B=[]
    for x,y in ((CX-160,CY-130),(CX+230,CY-130),(CX+230,CY+130),(CX-160,CY+130)): X=(x-CX)*c+s*n; Z=-(x-CX)*n+s*c; q=FOK/(FOK+Z); A.append((x,y)); B.append((CX+X*q,CY+(y-CY)*q))
    return cv2.getPerspectiveTransform(np.float32(A),np.float32(B))
def putar(th): # S tebal berputar: (alfa sisi, alfa muka, terang muka)
    c=math.cos(th); sisi=np.zeros((H,W),np.float32); hd=-1 if c>0 else 1 # muka yang menghadap kamera
    for s in np.linspace(-TEBAL/2,TEBAL/2,26): sisi=np.maximum(sisi,cv2.warpPerspective(MS,hom(th,s),(W,H),flags=cv2.INTER_LINEAR))
    muka=cv2.warpPerspective(MS,hom(th,hd*TEBAL/2),(W,H),flags=cv2.INTER_LINEAR) if abs(c)>.03 else sisi*0
    return gerigi(sisi),gerigi(muka)
F_={}
def font(n,s): return F_.setdefault((n,s),ImageFont.truetype(f'{HERE}/{n}.ttf',s))
def teks(im,x,y,t,f,sp=0.,a=1.): # teks putih + pendar tipis
    if not t: return
    I=Image.new('L',(700,64),0); g=ImageDraw.Draw(I)
    if sp:
        q=4.
        for ch in t: g.text((q,12),ch,font=f,fill=255); q+=f.getlength(ch)+sp
    else: g.text((4,12),t,font=f,fill=255)
    m=np.asarray(I,np.float32)/255*a; j,i=int(y)-12,int(x)-4; m=m[:,:max(0,min(700,W-i))]; r=im[j:j+64,i:i+m.shape[1]]; m3=m[...,None]; gl=cv2.GaussianBlur(m,(0,0),7)[...,None]; r+=gl*np.float32([52,46,44])*(1-m3); r*=1-m3; r+=m3*np.float32([246,248,248])
acak=lambda t,k:''.join(ch if ch==' ' else chr(33+(ord(ch)-33+k)%90) if ord(ch)<127 else ch for ch in t)
_bg={}
def terbakar(n): # latar film terbakar dari intro asli; bekas logo dan teks diisi ulang halus
    if n not in _bg:
        c=cv2.VideoCapture(SRC); c.set(1,n); ok,x=c.read(); s=cv2.resize(x,(160,90),interpolation=cv2.INTER_AREA); s=s.astype(np.float32); ki,ka=s[:,0:3].mean(1,keepdims=True),s[:,84:90].mean(1,keepdims=True); u=np.linspace(0,1,84,dtype=np.float32)[None,:,None]; s[24:62,:84]=(ki*(1-u)+ka*u)[24:62]; s[:,:84]=cv2.GaussianBlur(s,(0,0),3)[:,:84]
        b=cv2.resize(s,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); m=np.zeros((H,W),np.float32); m[230:800,0:1010]=1; m=cv2.GaussianBlur(m,(0,0),45)[...,None]; t=cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); _bg[n]=t*(1-np.clip(m*1.6,0,1))+b*np.clip(m*1.6,0,1)
    return _bg[n].copy()
VG=(1-.35*((xx/W-.5)**2+(yy/H-.5)**2)*2)[...,None]
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
def gambar(f,mode):
    rng=np.random.default_rng(1000*(mode=='outro')+f); I_=mode=='intro'
    im=terbakar(max(0,f)) if I_ and 1<=f<=27 else np.full((H,W,3),11.,np.float32)*VG
    terang=float(np.clip(im.mean()/150,0,1))
    # huruf: S (berputar di intro), A dan P masuk dari kiri ke kanan lalu menyala putih di ketukan
    th=math.radians(float(TH(f))) if I_ else 0.; diam=abs(math.degrees(th)%360)<.05
    col=np.zeros((H,W,3),np.float32); al=np.zeros((H,W),np.float32)
    def tempel(m,warna,alur=9.): nonlocal col,al; w=np.float32(warna)-alur+2*alur*ALUR; col=col*(1-m[...,None])+w*m[...,None]; al=np.maximum(al,m)
    if diam: tempel(GS,(238,243,242))
    else:
        si,mu=putar(th); c=math.cos(th); g=min(1,abs(c)); sudut=math.degrees(th)%360; q=.50+.50*ss(.80,.99,g) if (th%(math.pi))>math.pi/2 else .52+.48*ss(.86,1.,g); tempel(si,(252,248,246),7); tempel(mu,(np.float32([252,246,243])*q+np.float32([14,2,0])*(1-q)),9*q)
    b0=(3.95 if I_ else .25)*BT; b1=(5.35 if I_ else 1.75)*BT; hA=(5 if I_ else 1.0)*BT; hP=(6 if I_ else 2.0)*BT
    X=px(228)-20+(px(710)+70-px(228))*(lambda t:t*(1.25-.25*t))(min(1,max(0,(f-b0)/(b1-b0)))); sapu=np.clip((X-xx)/46,0,1)
    if f>b0:
        for G,h in ((GA,hA),(GP,hP)):
            k=ss(h-7,h,f); panas=math.exp(-max(0,f-h)/5.) if f>=h else k; w=np.float32([186,170,163])*(1-k)+np.float32([238,243,242])*k+np.float32([17,8,5])*panas*k; tempel(G*sapu,w,14-5*k)
    # pendar di belakang huruf
    k8=cv2.resize(al,(W//4,H//4),interpolation=cv2.INTER_AREA); lum=cv2.resize(col.max(2),(W//4,H//4),interpolation=cv2.INTER_AREA)/245; l=k8*lum; gl=cv2.GaussianBlur(l,(0,0),2.6)*.42+cv2.GaussianBlur(l,(0,0),8)*.34+cv2.GaussianBlur(l,(0,0),24)*.20; gl=cv2.resize(gl,(W,H),interpolation=cv2.INTER_LINEAR)
    kd=1+.10*math.sin(f*2.1)*(.5+.5*math.sin(f*.7)); im+=gl[...,None]*np.float32([190,166,158])*(kd*(1+.55*terang))
    geser=lambda a,d:cv2.warpAffine(a,np.float32([[1,0,d],[0,1,0]]),(W,H))
    for ch,d in ((0,1.3),(1,.35),(2,-1.3)): a_=geser(al,d); im[...,ch]=im[...,ch]*(1-a_)+geser(col[...,ch],d)*np.where(al>1e-4,1,1)
    fb,fr=font('ar_xb',25),font('ar_xr',25)
    if I_:
        A,B='Selaras Adhi Perkasa','Pabrik INScom ©2026'; na=int(np.interp(f,[2,16],[0,len(A)])); nb=int(np.interp(f,[14,40],[0,len(B)])); h0=4.35*BT
        nb-=int(np.interp(f,[h0,h0+9],[0,len(B)])); na-=int(np.interp(f,[h0+7,h0+20],[0,len(A)])); xg=54
        teks(im,xg,501,A[:max(0,na)],fb); teks(im,xg+(10*(1-ss(30,40,f))),531,B[:max(0,nb)],fr)
    if I_: ket=('Mojowiryo, Kemlagi','24 gudang, 38.364 m²','INScom'); t0=4.2*BT
    else: ket=('Selaras Adhi Perkasa','Pabrik INScom Mojowiryo','©2026'); t0=1.0*BT
    if f>=t0:
        k=max(0,5-int((f-t0)/3)); u=max(0.,1-(f-t0)/16)
        for i,t in enumerate(ket): teks(im,1490+i*18*u*u,486+i*31,acak(t,k),fb if i==0 else fr,2.6*u)
    # debu, goresan, butir film
    for _ in range(rng.integers(1,6)): x,y,r=rng.integers(0,W),rng.integers(0,H),rng.random()*1.5+.5; cv2.circle(im,(int(x),int(y)),1,(200,205,205),-1,cv2.LINE_AA)
    if rng.random()<.10: x,y=int(rng.integers(0,W)),int(rng.choice([rng.integers(20,330),rng.integers(740,1040)])); p=np.int32([[x,y],[x+int(rng.integers(-9,9)),y+12],[x+int(rng.integers(-16,16)),y+26]]); cv2.polylines(im,[p],False,(150,155,155),1,cv2.LINE_AA)
    n=cv2.resize(rng.standard_normal((H//2,W//2)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)*2.0+rng.standard_normal((H,W)).astype(np.float32)*1.3; im+=n[...,None]*(.75+.5*terang)
    k=1.
    if I_: k=1 if f<NI-9 else max(0,(NI-1-f)/8)**1.3; k*=min(1,(f+1)/2)
    else:
        k=min(1,(f+1)/5); e=NO-26
        if f>e: k*=max(0.,(NO-6-f)/20)**1.2
        k*=1-.10*(f%2)*(f>e-10)
    return np.clip(im*k,0,255).astype(np.uint8)
if __name__=='__main__':
    m=sys.argv[1]
    if m in('uji','ujio'): [cv2.imwrite(f'/tmp/sap_{m}_{n:03d}.png',gambar(n,'intro' if m=='uji' else 'outro')) for n in map(int,sys.argv[2].split(','))]
    else:
        from concurrent.futures import ProcessPoolExecutor
        N=NI if m=='intro' else NO; ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','12288','-movflags','+faststart',sys.argv[2]],stdin=subprocess.PIPE)
        with ProcessPoolExecutor(2) as E: [ff.stdin.write(x.tobytes()) for x in E.map(gambar,range(N),[m]*N,chunksize=4)]
        ff.stdin.close(); ff.wait(); print(m,N,sys.argv[2])
