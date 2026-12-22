import json,os,subprocess,sys,re,numpy as np,cv2
HERE=os.path.dirname(os.path.abspath(__file__)); PJF=json.load(open('proj.json')) if os.path.exists('proj.json') else {}; SONG=json.load(open('song.json')) if os.path.exists('song.json') else None
from PIL import Image,ImageDraw,ImageFont
src=open('shots.js').read(); SH=[]
for m in re.finditer(r"\{n:'(\w+)',(.*?)\},\n",src+'\n',re.S):
    if 'aux:1' in m[2]: continue
    d=float(re.search(r'd:([\d.]+)',m[2])[1]); c=re.search(r"cap:\['(\d+)','([^']*)','([^']*)'\]",m[2]); SH.append((m[1],d,(c[2],c[3]) if c else None))
W,H,FPS=1920,816,24; F=lambda n,s: ImageFont.truetype(f'{HERE}/ar_{n}.ttf',s)
def cap(t,d):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(im); g.text((84,H-150),t,font=F('m',54),fill=(241,242,238,255)); g.text((86,H-82),d,font=F('r',26),fill=(223,225,219,255)); return np.array(im).astype(np.float32)/255
grad=np.zeros((H,W,1),np.float32); yy=np.linspace(0,1,H)[:,None]; xx=np.linspace(0,1,W)[None]; grad[:,:,0]=np.clip((yy-.55)/.45,0,1)**1.5*np.clip(1.15-xx*1.1,0,1)*.72
es=lambda x:(lambda x:1-(1-x)**3)(min(1,max(0,x)))
INTRO=PJF.get('intro')
RR=(350,478,1462,1918,170); RL=(374,448,146,484,90)   # (y0,y1,x0,x1,geser sumber patch ke bawah)
def _ov(lines,x,y,gap,sz,wmax=440):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(im)
    for i,t in enumerate(lines):
        z=sz
        while z>12 and g.textlength(t,font=F('m' if i==0 else 'r',z))>wmax: z-=1
        g.text((x,y+i*gap),t,font=F('m' if i==0 else 'r',z),fill=(241,242,238,255))
    return np.array(im).astype(np.float32)/255
_IOV=_ov(INTRO[:3],1478,366,29,25) if INTRO else None
_LOV=_ov([PJF.get('kopL','Selaras Adhi Perkasa'),f"{PJF.get('pendek',PJF.get('nama','Gudang'))} ©2026"],158,384,28,24,318) if INTRO else None
def _patch(fr):
    if _IOV is None: return fr
    fr=fr.copy()
    for (y0,y1,x0,x1,dy),O in ((RR,_IOV),(RL,_LOV)):
        reg=fr[y0:y1,x0:x1].max(axis=2).astype(np.int16); bg=np.median(reg); a=float(np.clip((reg>bg+55).mean()/.03,0,1))
        if a<0.02: continue
        ring=np.concatenate([fr[y0-6:y0,x0:x1].reshape(-1,3),fr[y1:y1+6,x0:x1].reshape(-1,3),fr[y0:y1,x0-6:x0].reshape(-1,3)]).astype(np.float32)
        src=fr[y0+dy:y1+dy,x0:x1].astype(np.float32); src+=np.median(ring,0)-np.median(src.reshape(-1,3),0); fr[y0:y1,x0:x1]=np.clip(src,0,255).astype(np.uint8)
        if True:
            sl=(slice(y0,y1),slice(x0,x1)); al=O[sl][:,:,3:4]*a; x=fr[sl].astype(np.float32); x=x*(1-al)+O[sl][:,:,2::-1]*255*al; fr[sl]=np.clip(x,0,255).astype(np.uint8)
    return fr
def intro(a,b):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'{HERE}/intro/sap_l.mp4','-vf',f'trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,crop=1280:544,scale={W}:{H}:flags=lanczos','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE); out=[]
    while True:
        r=p.stdout.read(W*H*3)
        if len(r)<W*H*3: break
        yield _patch(np.frombuffer(r,np.uint8).reshape(H,W,3))
BP,BP0,DD=(SONG['P'],SONG['P0'],SONG['d']) if SONG else (0.67296875,0.58211796875,19); TDROP=BP0+DD*BP; TOUT=BP0+(DD+32)*BP; BAR=4*BP
S0=9.0-BP0-(DD-15)*BP   # lagu mulai di tengah adegan kawasan; cb1 tepat di ketukan 4, drop 1 (ketukan 19) = kolom pertama berdiri
BEATS={'cb1':8,'cb2':6,'cb3':8,'cb4':8,'cb5':6,'cb6':6,'cb7':5,'jalan':6,'gerbang':8}   # drop 1 = 32 ketukan (cb3..cb7), jeda 14 ketukan (jalan+gerbang)
GB=lambda n: S0+BP0+n*BP
TD1=GB(DD); TD2=GB(DD+46)
def sched():
    f=96; out=[]; beat=lambda t: S0+BP0+np.floor((t-S0-BP0)/BP+1e-6)*BP; K=None; tg=None
    for i,(n,d,c) in enumerate(SH):
        N=round(d*FPS); t0=f/FPS
        if n=='kawasan': N=round(9.0*FPS)-f; tg=9.0
        elif n in BEATS: tg=tg+BEATS[n]*BP; N=round(tg*FPS)-f
        elif n=='malam':
            base=TD2; K=min((k for k in range(0,40) if base+(8+k)*BAR>t0+3),key=lambda k:abs(base+(8+k)*BAR-t0-d)); te=base+(8+K)*BAR; N=round(te*FPS)-f
        else:
            te=beat(t0+d); N=min(N,round(te*FPS)-f)
        out.append((n,N,c,f)); f+=N
    return out,K,f
CJ=json.load(open('spek2.json')); CCOL={'kolom':'#5cc8ff','kuda':'#4aa3ff','dinding':'#f1c89b','clad':'#c7d3ea','gording':'#8affc1','dak':'#7ee0b6'}
def _an():
    A={}
    for q in ('fr/spek2_an0.json','fr/spek2_an96.json'):
        if os.path.exists(q): A.update({int(k):v for k,v in json.load(open(q)).items()})
    return A
_WC={}
def wimg(t,font,col):
    k=(t,font,col)
    if k not in _WC:
        f=F(*font); x0,y0,x1,y1=f.getbbox(t); im=Image.new('RGBA',(x1+4,f.size+12),(0,0,0,0)); ImageDraw.Draw(im).text((0,2),t,font=f,fill=col); _WC[k]=(im,f.getlength(t))
    return _WC[k]
FT,FP=('m',29),('r',24)
def put_words(ov,txt,font,col,x,y,a0,a,sp=.045,out=None):
    ws=txt.split(' '); cx=x; spc=F(*font).getlength(' ')
    for i,w in enumerate(ws):
        im,wl=wimg(w,font,col); e=es((a-a0-i*sp)/.4)
        if out is not None: e=1-es((out-i*.02)/.2) if out>=0 else e
        if e>0.003:
            dy=int(round((1-e)*10)) if out is None or out<0 else -int(round((1-e)*8))
            b=im.copy(); b.putalpha(b.getchannel('A').point(lambda v:int(v*e))); ov.alpha_composite(b,(int(cx),int(y+dy)))
        cx+=wl+spc
def callouts(im,t,f,AN,dact):
    if f not in AN: return im
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(ov); drew=False
    for j,q in enumerate(CJ['cl']):
        t0,t1=q['t']; t1=min(t1,dact-.15); a=t-t0
        if a<0 or t>t1+.05: continue
        x,y,_v=AN[f][j]
        if not(30<x<W-30 and 30<y<H-30): continue
        fo=1-es((t-(t1-.32))/.32); col=tuple(int(CCOL[q['c']][k:k+2],16) for k in (1,3,5))
        ox,oy=q['o']; ds=es(a/.22)*fo
        if ds<=0: continue
        drew=True
        # glow + titik
        r=18*ds; g.ellipse((x-r,y-r,x+r,y+r),fill=col+(int(70*fo),)); r=10*ds; g.ellipse((x-r,y-r,x+r,y+r),fill=(17,19,18,int(150*fo))); r=7*ds; g.ellipse((x-r,y-r,x+r,y+r),fill=col+(int(255*fo),))
        le=es((a-.08)/.35)
        if le>0: g.line((x,y,x+ox*le,y+oy*le),fill=(241,242,238,int(215*fo)),width=2)
        be=es((a-.22)/.35)*fo
        if be<=0: continue
        P=q['P']; tw=max([wimg(q['T'],FT,(0,)*4)[1]]+[F(*FP).getlength(p_) for p_ in P]); bw=int(tw+18+22+12); bh=29+8+24+30
        bx=x+ox if ox>0 else x+ox-bw; by=(y+oy-bh if oy<0 else y+oy)+int((1-es((a-.22)/.35))*10)
        bx=max(12,min(W-12-bw,bx))
        box=Image.new('RGBA',(bw,bh),(0,0,0,0)); bd=ImageDraw.Draw(box); bd.rounded_rectangle((0,0,bw-1,bh-1),14,fill=(17,19,18,int(222*be)),outline=(241,242,238,int(32*be)),width=2)
        bd.rounded_rectangle((18,17,22,17+24),2,fill=col+(int(255*be),)); ov.alpha_composite(box,(int(bx),int(by)))
        put_words(ov,q['T'],FT,(241,242,238,255),bx+32,by+11,.3,a); 
        sw=1.95; pa=a
        if len(P)>1 and a>=sw:
            if a<sw+.24: put_words(ov,P[0],FP,(185,190,184,255),bx+32,by+48,0,a,out=a-sw)
            put_words(ov,P[1],FP,(185,190,184,255),bx+32,by+48,sw+.22,a)
        else: put_words(ov,P[0],FP,(185,190,184,255),bx+32,by+48,.45,a)
        if fo<1:
            A_=np.array(ov.crop((int(bx),int(by),int(bx)+bw,int(by)+bh))); A_[:,:,3]=(A_[:,:,3]*fo).astype(np.uint8); ov.paste(Image.fromarray(A_),(int(bx),int(by)))
    if not drew: return im
    O=np.array(ov).astype(np.float32)/255; al=O[:,:,3:4]; x=im.astype(np.float32); x=x*(1-al)+O[:,:,2::-1]*255*al; return np.clip(x,0,255).astype(np.uint8)
TBJ=json.load(open('tb.json')); CAT=TBJ['col']; CLDP_OK=set(TBJ['tb'])
CLDP={'kolom':('Kolom WF 300',['12 batang, tinggi 12 m','Level +1,00 sampai +13,00']),'kuda':('Kuda-kuda WF 250',['Bentang 21 m','Kemiringan 14°']),'gording':('Gording CNP 125',['Jarak 1,2 m','Panjang 32 m']),'atap':('Penutup atap',['±758 m², 2 sisi','Bubungan +16,08']),'dinding':('Dinding 15 cm',['Tinggi 6 m','Naik per lapis']),'clad':('Cladding',['+6,00 sampai bidang atap']),'kanopi':('Sosoran 21 × 5 m',['Tepi bawah +9,45']),'pintu':('Pintu geser 2 daun',['Bukaan 6 × 5 m']),'dak':('Dak mezzanine B7',['12 × 24 m, lantai +4,00']),'pedestal':('Pedestal beton',['0,45 × 0,30 m','−1,00 sampai +1,00']),'strauss':('Strauss Ø30',['2 per pondasi','−1,40 sampai −5,40']),'sloof':('Sloof 25 × 40 cm',['Level atas ±0,00']),'lantai':('Lantai gudang',['21 × 30 m = 630 m²'])}
CLDP.update({k:tuple(v) for k,v in PJF.get('cldp',{}).items()}); CCOL.update(PJF.get('ccol',{}))
def _ancb():
    A={}
    for n in BEATS:
        if n.startswith('cb'):
            for q in (f'fr/{n}_an0.json',):
                if os.path.exists(q): A[n]={int(k):v for k,v in json.load(open(q)).items()}
    return A
_CC={}
def capc(t,d):
    if (t,d) not in _CC: _CC[(t,d)]=cap(t,d)
    return _CC[(t,d)]
class CBState: cur=None; prev=None; tch=-9; cat=None; ctch=-9; cpv=None; cptch=-9
CBS=CBState()
def callout1(ov,g,q,x,y,a,fo,T):
    title,P=CLDP[q]; col=tuple(int(CAT.get(q,'#ee7d33')[k:k+2],16) for k in (1,3,5)); ds=es(a/.22)*fo
    if ds<=0: return
    ox,oy=(54,-86); 
    tw=max([wimg(title,FT,(0,)*4)[1]]+[F(*FP).getlength(p_) for p_ in P]); bw=int(tw+18+22+12); bh=29+8+24+30
    if x+ox+bw>W-40: ox=-54
    if y+oy-bh<40: oy=70
    bx=x+ox if ox>0 else x+ox-bw; by=(y+oy-bh if oy<0 else y+oy)
    if by+bh>H-180 and bx<1050: oy=-86; by=y+oy-bh
    r=18*ds; g.ellipse((x-r,y-r,x+r,y+r),fill=col+(int(70*fo),)); r=10*ds; g.ellipse((x-r,y-r,x+r,y+r),fill=(17,19,18,int(150*fo))); r=7*ds; g.ellipse((x-r,y-r,x+r,y+r),fill=col+(int(255*fo),))
    le=es((a-.08)/.35)
    if le>0: g.line((x,y,x+ox*le,y+oy*le),fill=(241,242,238,int(215*fo)),width=2)
    be=es((a-.22)/.35)*fo
    if be<=0: return
    by+=int((1-es((a-.22)/.35))*10); bx=max(12,min(W-12-bw,bx))
    box=Image.new('RGBA',(bw,bh),(0,0,0,0)); bd=ImageDraw.Draw(box); bd.rounded_rectangle((0,0,bw-1,bh-1),14,fill=(17,19,18,int(222*be)),outline=(241,242,238,int(32*be)),width=2); bd.rounded_rectangle((18,17,22,41),2,fill=col+(int(255*be),)); ov.alpha_composite(box,(int(bx),int(by)))
    sub=Image.new('RGBA',(W,H),(0,0,0,0)); put_words(sub,title,FT,(241,242,238,255),bx+32,by+11,.3,a)
    k=int(max(0,a-.45)//1.8)%len(P); ak=a-.45-k*1.8 if a>.45 else a; a0=.45 if k==0 and a<2.25 else .0
    put_words(sub,P[k],FP,(185,190,184,255),bx+32,by+48,a0,ak if k else a)
    if fo<1 or be<1: A_=np.array(sub); A_[:,:,3]=(A_[:,:,3]*min(fo,be)).astype(np.uint8); sub=Image.fromarray(A_)
    ov.alpha_composite(sub)
def cbover(im,T,row,first,last,tin,tout):
    cat,x,y,vis,ph,dt,clk=row
    CBS.dts=getattr(CBS,'dts',{}); CBS.dts[ph]=dt
    if ph!=CBS.cur: CBS.prev=CBS.cur; CBS.cur=ph; CBS.tch=T
    x_=im.astype(np.float32); gfa=min(es((T-tin)/.5) if first else 1, es((tout-T)/.4) if last else 1); x_*=1-grad*gfa
    for key,al,dy in ((CBS.prev,(1-es((T-CBS.tch)/.25))*gfa,-int(es((T-CBS.tch)/.25)*14)),(CBS.cur,es((T-CBS.tch-.1)/.45)*gfa,int((1-es((T-CBS.tch-.1)/.6))*16))):
        if not key or al<=0: continue
        A=capc(key, CBS.dts.get(key,'')); A=np.roll(A,dy,0) if dy else A; a_=A[:,:,3:4]*al; x_=x_*(1-a_)+A[:,:,2::-1]*255*a_
    im=np.clip(x_,0,255).astype(np.uint8)
    if cat in CLDP and vis and 40<x<W-40 and 40<y<H-40:
        if cat!=CBS.cat: CBS.cat=cat; CBS.ctch=T
        a=T-CBS.ctch; fo=min(1,es((tout-T)/.3)) if last else 1
        ov=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(ov); callout1(ov,g,cat,x,y,a,fo,T)
        O=np.array(ov).astype(np.float32)/255; al=O[:,:,3:4]; im=np.clip(im.astype(np.float32)*(1-al)+O[:,:,2::-1]*255*al,0,255).astype(np.uint8)
    else: CBS.cat=None
    return im
GRADE=(lambda im:im) if PJF.get('mode')=='legacy-kig' or os.environ.get('GRADE')=='0' else __import__('grade').grade
def frames():
    for f in intro(0,30): yield f            # film terbakar + S berputar
    for f in intro(100,166): yield f         # A, P, teks
    SC,_,_=sched(); tot=len(SC); AN=_an(); ACB=_ancb(); cbn=[q[0] for q in SC if q[0].startswith('cb')]
    for si,(n,N,c,_f) in enumerate(SC):
        d=N/FPS; C=cap(*c) if c and not n.startswith('cb') else None
        NS=round(dict((q[0],q[1]) for q in SH)[n]*FPS)
        for f in range(N):
            if n=='malam' or N>NS:
                u=1+f*(NS-2)/max(1,N-1); fs=int(u); w_=u-fs; im=cv2.imread(f'fr/{n}_{fs:04d}.jpg')
                if w_>.02 and fs+1<NS: im=cv2.addWeighted(im,1-w_,cv2.imread(f'fr/{n}_{fs+1:04d}.jpg'),w_,0)
            else: fs=f; im=cv2.imread(f'fr/{n}_{max(1,fs):04d}.jpg')
            if im is None: raise SystemExit(f'hilang {n} {f}')
            if n=='renov' and f>=156:
                b_=cv2.imread(f'fr/renovB_{f:04d}.jpg'); x_=min(1,(f-156)/26); x_=x_*x_*(3-2*x_); im=cv2.addWeighted(im,1-x_,b_,x_,0)
            if n=='malam' and fs>50: g_=1+.42*min(1,(fs-50)/45); im=cv2.LUT(im,(255*(np.arange(256)/255)**(1/g_)).astype(np.uint8))
            im=GRADE(im)
            if n=='spek2': im=callouts(im,f/FPS,f,AN,d)
            if n.startswith('cb') and n in ACB and fs in ACB[n]: T=(_f+f)/FPS; im=cbover(im,T,ACB[n][fs],n==cbn[0],n==cbn[-1],SC[[q[0] for q in SC].index(cbn[0])][3]/FPS,(SC[[q[0] for q in SC].index(cbn[-1])][3]+SC[[q[0] for q in SC].index(cbn[-1])][1])/FPS)
            if C is not None:
                t=f/FPS; a=min(es((t-.35)/.5),es((d-.35-t)/.4)); 
                if a>0:
                    x=im.astype(np.float32); g=grad*a; x*=1-g; dy=int(round((1-es((t-.35)/.7))*16)); A=np.roll(C,dy,0) if dy else C; al=A[:,:,3:4]*a; x=x*(1-al)+A[:,:,2::-1]*255*al; im=np.clip(x,0,255).astype(np.uint8)
            k=1
            if si==tot-1: k=min(1,(N-1-f)/16)
            if si==0: k=min(1,(f+1)/8)
            if k<1: im=(im*k).astype(np.uint8)
            yield im
    L=list(intro(138,166)); 
    for f in range(58): im=L[min(f,f%2+26) if f>27 else f]; k=min(1,(f+1)/6,(57-f)/16); yield (im*max(0,k)).astype(np.uint8)
if __name__=='__main__':
    SC,K,f=sched(); marks={n:(round(f0/FPS,3),round((f0+N)/FPS,3)) for n,N,c,f0 in SC}; D=(f+58)/FPS; print('durasi',round(D,2),'K',K,marks,flush=True)
    json.dump({'D':D,'marks':marks,'K':K,'S0':S0,'P':BP,'P0':BP0,'d':DD,'TD1':TD1,'TD2':TD2},open('sched.json','w'))
    if len(sys.argv)>1 and sys.argv[1]=='info': raise SystemExit
    subprocess.run(['python3',f'{HERE}/snd2.py'],check=True)
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','snd2.wav','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-af','loudnorm=I=-14:TP=-1.5:LRA=9,alimiter=limit=0.87:level=false','-ar','48000','-movflags','+faststart','-shortest','film_1080.mp4'],stdin=subprocess.PIPE)
    for im in frames(): ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait(); print('selesai')
