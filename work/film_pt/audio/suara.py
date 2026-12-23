# suara.py : musik (lagu bawaan, disusun ulang per bar) + suara tempat buatan sendiri (langkah, pintu, ruang, gudang, malam) -> film.wav
import numpy as np,wave,json,sys
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
sys.path.insert(0,'.'); from jadwal import susun,P,P0
M_,D=susun(); M={n:(a/24,b/24) for n,(a,b) in M_.items()}; SR=48000; N=int(D*SR)+3*SR; rng=np.random.default_rng(7)
bp=lambda x,a,b,o=2: sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
lp=lambda x,c,o=2: sosfilt(butter(o,c,fs=SR,output='sos'),x)
hp=lambda x,c,o=2: sosfilt(butter(o,c,'high',fs=SR,output='sos'),x)
I=lambda t:int(max(0,t)*SR); BAR=4*P
w=wave.open('song/src.wav'); song=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
def bar(dst,b,at,n=1,g=1.,ekor=0.): # tempel n bar mulai bar ke-b lagu pada waktu at
    x=.010; a0=P0+b*BAR; s=song[I(max(0,a0-x)):I(min(len(song)/SR,a0+n*BAR+x+ekor))].copy()*g; L_=len(s); k=int(2*x*SR); e=np.ones(L_,np.float32)
    if a0-x>0: e[:k]=np.linspace(0,1,k)
    e[-k:]*=np.linspace(1,0,k); j=I(max(0,at-x) if a0-x>0 else at-a0); m=min(L_,N-j); dst[j:j+m]+=(s*e[:,None])[:m]
TB=lambda b:b*BAR # waktu bar film ke-b
pen=np.zeros((N,2),np.float32); red=np.zeros((N,2),np.float32) # penuh / redam (dalam gedung)
# 0-4 pembuka (udara, gerbang), 5-10 jatuh pertama (jalan ke kantor)
bar(pen,0,TB(0),5); bar(pen,5,TB(5),4); bar(pen,7,TB(9),2)
# 11-18 di dalam: potongan tenang, diredam ; 19-23 naik lagi menuju jatuh kedua
for i,b in enumerate((1,2,1,2,3,1,2,3)): bar(red,b,TB(11+i))
bar(pen,0,TB(19),5)
# 24-31 jatuh kedua penuh ; 32-35 jeda (kantin, musholla) ; 36-43 jatuh ketiga ; 44-48 penutup
bar(pen,5,TB(24),8); [bar(red,b,TB(32+i),g=1.25) for i,b in enumerate((1,2,1,3))]; bar(pen,5,TB(36),4); bar(pen,7,TB(40),2); bar(pen,9,TB(42),2); [bar(red,b,TB(44+i),g=1.3) for i,b in enumerate((1,2,1,2,3))]
red=np.stack([lp(red[:,c],1100,3) for c in (0,1)],1); red*=1.25
# sapuan: jatuh pertama meredam saat masuk pintu
t=np.arange(N)/SR; buka=np.interp(t,[TB(10)+BAR*.5,TB(11)],[1,0]); q=np.stack([lp(pen[:,c],650,2) for c in (0,1)],1); mk=(t>TB(10))&(t<TB(11)+.05); k=np.where(mk,buka,1.)[:,None]; pen=pen*k+q*(1-k)*1.1
buka2=np.interp(t,[TB(19),TB(22.5)],[0,1]); mk=(t>=TB(19)-.02)&(t<TB(22.5)); q=np.stack([lp(pen[:,c],900,2) for c in (0,1)],1); k=np.where(mk,buka2,1.)[:,None]; pen=pen*k+q*(1-k)*1.05
# pad Bm-G-D-A buatan sendiri mengisi bagian tenang
f=lambda m:440*2**((m-69)/12); AK=[(47,54,59,62,66),(43,55,59,62,69),(50,57,62,66,69),(45,57,61,64,69)]; pad=np.zeros((N,2))
for i in range(49):
    v={**{b:.10 for b in range(0,5)},**{b:.24 for b in range(11,19)},**{b:.17 for b in range(19,23)},**{b:.22 for b in range(32,36)},**{b:.26 for b in range(44,49)}}.get(i,0.)
    if not v: continue
    d=BAR*1.9; n=int(d*SR); tt=np.arange(n)/SR; e=np.minimum(1,tt/1.1)*np.minimum(1,(d-tt)/1.6); s=np.zeros((n,2))
    for j,m in enumerate(AK[(i//2)%4]):
        for c,dt in ((0,-.0016),(1,.0016)): ph=2*np.pi*f(m)*(1+dt)*tt+j; s[:,c]+=(np.sin(ph)+.28*np.sin(2*ph)+.10*np.sin(3*ph))*(1. if j else .9)
    j0=I(TB(i)); n=min(n,N-j0); pad[j0:j0+n]+=s[:n]*e[:n,None]*v*.085
pad=np.stack([lp(pad[:,c],1800) for c in (0,1)],1); mus=(pen+red)*.92+pad.astype(np.float32); mus=np.stack([hp(mus[:,0],28),hp(mus[:,1],28)],1)
J={}; exec(open('sfx.py').read())
def langkah(at,jenis,g=1.):
    n=int(.22*SR); tt=np.arange(n)/SR; ga=.85+.3*rng.random(); pn=.44+.12*rng.random()
    if jenis=='luar': x=lp(noise(.22),1500)[:n]*np.exp(-tt*34)+bp(noise(.22),1800,5200)[:n]*np.exp(-tt*48)*.40; x[int(.05*SR):]+=(bp(noise(.22),1200,4000)[:n]*np.exp(-tt*30)*.28)[:n-int(.05*SR)]; rvb=.03
    elif jenis=='ubin': x=np.sin(2*np.pi*(150+40*np.exp(-tt*60))*tt)*np.exp(-tt*38)*.8+bp(noise(.22),900,3800)[:n]*np.exp(-tt*70)*.9; x[int(.055*SR):]+=(bp(noise(.22),1500,5000)[:n]*np.exp(-tt*80)*.5)[:n-int(.055*SR)]; rvb=.55
    elif jenis=='tangga': x=np.sin(2*np.pi*(118+30*np.exp(-tt*50))*tt)*np.exp(-tt*30)+bp(noise(.22),700,3000)[:n]*np.exp(-tt*60)*.8; rvb=.6
    else: x=lp(noise(.22),520)[:n]*np.exp(-tt*26)*1.5; rvb=.08
    add(x*.32,at,pn,g*ga,rvb)
# langkah kamera berjalan (waktu dari pov.py)
src=open('../pov.py').read(); src=src[:src.index("json.dump(O,open('p/pov_jalur.json'")]; gg={}; exec(src,gg); lang=gg['lang']; z=gg['raw']; p0,p1=M['00_pov']
for n in range(1,gg['N']):
    if int(lang[n])>int(lang[n-1]):
        tt=p0+n/24
        if tt>p1-.1: break
        q=z[n]; jn='luar' if q[2]>-26.0 else 'tangga' if (q[1]>2.0 and q[1]<5.55 and q[2]>-33.6) else 'ubin' if q[1]<3.6 else 'karpet'; langkah(tt,jn,{'luar':.75,'ubin':.70,'tangga':.64,'karpet':1.0}[jn])
pintu=p0+16.0; # pintu kaca kantor
n=int(1.1*SR); tt=np.arange(n)/SR; add(bp(noise(1.1),260,1900)*np.sin(np.pi*np.minimum(1,tt/1.1))**1.4*.30,pintu-.75,.55,.8,.25); clank(pintu-.75,.10,.56,.2,.62)
wind(0,M['01_udara'][1]+.3,.11); birds(1.0,7,.045,1.1); a,b=M['02_gerbang']; wind(a,b-a+.2,.07); birds(a,b-a,.06,1.3); engine(a+.4,4.5,24,.07,.7)
wind(p0,16.2,.06); birds(p0,15.5,.06,1.2); room(p0+15.6,p1-p0-15.4,.075)
def ketik(at,d,g=.05,pan=.6):
    te=at
    while te<at+d:
        for _ in range(int(3+rng.random()*7)):
            n=int(.03*SR); x=bp(noise(.03),1800,6000)[:n]*np.exp(-np.arange(n)/SR*170); add(x,te,pan+.15*(rng.random()-.5),g*(.6+.7*rng.random()),.18); te+=.09+.11*rng.random()
        te+=.4+rng.random()*1.1
ketik(p0+37.5,p1-p0-38,.075,.62); ketik(p0+40,p1-p0-40.5,.05,.35)
for nm in ('08_rapat','10_direksi','09_direktur','06_pantri'): a,b=M[nm]; room(a,b-a,.05)
a,b=M['06_pantri']; tone_bed(a,b-a,98,.05,.2,harm=(1,.4,.2),noi=.1); clank(a+2.1,.05,.6,.5,3.1)
a,b=M['11_kantin']; room(a,b-a,.08); [clank(a+.7+k*1.3,.045,.3+.2*k,.5,2.9+.25*k) for k in range(3)]; a,b=M['12_musholla']; room(a,b-a,.06); birds(a,b-a,.03,.8)
a,b=M['04_jalan']; wind(a,b-a,.07); engine(a,b-a,26,.11,.3); birds(a,b-a,.03,.7)
a,b=M['13_dispatch']; room(a,b-a,.10); roll(a+.6,3.6,.16,.35,.4); beeps(a+1.4,2.4,.035,.68,.6); clank(a+4.1,.10,.4,.6,.8)
a,b=M['14_repacking']; room(a,b-a,.10); rattle(a+.9,.5,.10,.35); rattle(a+2.7,.45,.10,.66); rattle(a+4.0,.5,.08,.5)
a,b=M['15_malam']; wind(a,b-a,.05); crickets(a+.6,b-a,.055); a,b=M['16_udara_malam']; wind(a,b-a+.5,.09); crickets(a,b-a-1,.035)
impact(TB(5),.42,54,1.7); impact(TB(24),.55,54,1.8); impact(TB(36),.42,56,1.6); impact(M['15_malam'][0],.18,60,1.8); riser(TB(4),BAR,.16); riser(TB(22),2*BAR,.24); riser(TB(35),BAR,.13); whoosh(TB(5),.6,.16); whoosh(TB(24)-.1,.7,.2)
for nm,(a,b) in M.items():
    if nm not in ('01_udara','00_pov','08_rapat','12_musholla','15_malam'): whoosh(a,.45,.07)
ir=rng.standard_normal(int(1.6*SR))*np.exp(-np.arange(int(1.6*SR))/SR*3.8); ir=lp(ir,4800); ir/=np.sqrt((ir**2).sum()); rv=fftconvolve(RV,ir)[:N]*.7; L+=rv; R+=np.roll(rv,431)
sfx=np.stack([hp(L,30),hp(R,30)],1).astype(np.float32); tg=np.full(N,2.6); tg[I(p0+15.8):I(p1-.4)]=4.2; tg=lp(lp(tg,1.5),1.5); sfx*=tg[:,None].astype(np.float32)
e=np.sqrt(np.convolve((sfx**2).mean(1),np.ones(int(.05*SR))/int(.05*SR),'same')); e=lp(e,4); ref=np.percentile(e[e>1e-5],95); gr=1-.35*np.clip(e/ref,0,1); mus*=lp(gr,3)[:,None].astype(np.float32)
mix=mus*.95+sfx*1.0; fo=np.ones(N); k2=int(2.4*SR); end=I(D); fo[end-k2:end]=np.linspace(1,0,k2)**1.4; fo[end:]=0; mix*=fo[:,None]; mix=np.tanh(mix/np.abs(mix).max()*1.45)*.9
wavfile.write('mentah.wav',SR,(mix[:end]*32767).astype(np.int16)); np.save('/tmp/bus.npy',np.stack([mus[:end].mean(1),sfx[:end].mean(1)])); print('ok',round(D,2))
