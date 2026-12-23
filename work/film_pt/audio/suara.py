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
# susunan 91 bar: 0-4 pembuka, 5-13 massing menyala, 14-25 dua puluh empat gudang, 26-31 jalan (tenang), 32-38 jeda api + pinggir lahan (naik lagi), 39-52 isi gudang, 53-71 jalan masuk kantor, 72-79 ruang kantor, 80-83 kantin + musholla, 84-90 malam
def urut(dst,at,L,g=1.): [bar(dst,b,TB(at+i),g=g) for i,b in enumerate(L)]
bar(pen,0,TB(0),5); bar(pen,5,TB(5),8); bar(pen,4,TB(13),1,g=1.1)
bar(pen,5,TB(14),8); bar(pen,5,TB(22),4)
urut(red,26,(1,2,3,1,2,3),1.35); bar(pen,9,TB(32),4); bar(pen,9,TB(36),2); bar(pen,4,TB(38),1,g=1.1)
bar(pen,5,TB(39),8); bar(pen,5,TB(47),4); bar(pen,9,TB(51),2)
Z0=48 # bagian kantor memakai susunan film pertama, digeser 48 bar
bar(pen,5,TB(Z0+5),4); bar(pen,7,TB(Z0+9),2); urut(red,Z0+11,(1,2,1,2,3,1,2,3)); bar(pen,0,TB(Z0+19),5)
bar(pen,5,TB(72),8); urut(red,80,(1,2,1,3),1.25); urut(red,84,(1,2,3,1,2,3,13),1.35)
red=np.stack([lp(red[:,c],1100,3) for c in (0,1)],1); red*=1.25
t=np.arange(N)/SR
def saring(a,b,c0,c1,fc,g=1.1): # antara bar a-b: campuran suara penuh bergerak dari c0 ke c1 (0 = teredam)
    global pen
    i,j=I(TB(a)),I(TB(b)); q=np.stack([lp(pen[max(0,i-SR//4):j,c],fc,2) for c in (0,1)],1)[i-max(0,i-SR//4):]; k=np.linspace(c0,c1,j-i)[:,None]; pen[i:j]=pen[i:j]*k+q*(1-k)*g
saring(32,36,.0,.75,900); saring(36,38,.75,1.,1400); saring(Z0+10.5,Z0+11,1,0,650); saring(Z0+19,Z0+22.5,0,1,900)
# pad Bm-G-D-A buatan sendiri mengisi bagian tenang
f=lambda m:440*2**((m-69)/12); AK=[(47,54,59,62,66),(43,55,59,62,69),(50,57,62,66,69),(45,57,61,64,69)]; pad=np.zeros((N,2))
for i in range(91):
    v={**{b:.10 for b in range(0,5)},**{b:.30 for b in range(26,32)},**{b:.18 for b in range(32,38)},**{b:.24 for b in range(59,67)},**{b:.17 for b in range(67,71)},**{b:.12 for b in range(72,80)},**{b:.24 for b in range(80,84)},**{b:.28 for b in range(84,91)}}.get(i,0.)
    if not v: continue
    d=BAR*1.9; n=int(d*SR); tt=np.arange(n)/SR; e=np.minimum(1,tt/1.1)*np.minimum(1,(d-tt)/1.6); s=np.zeros((n,2))
    for j,m in enumerate(AK[(i//2)%4]):
        for c,dt in ((0,-.0016),(1,.0016)): ph=2*np.pi*f(m)*(1+dt)*tt+j; s[:,c]+=(np.sin(ph)+.28*np.sin(2*ph)+.10*np.sin(3*ph))*(1. if j else .9)
    j0=I(TB(i)); n=min(n,N-j0); pad[j0:j0+n]+=s[:n]*e[:n,None]*v*.085
# petikan (Bm pentatonik), pengocok, tepuk: bikin tiap bagian beda walau lagunya pendek
PEN=(59,62,64,66,69,71,74,76,78,81); lap=np.zeros((N,2)); ru=np.zeros(N)
def petik(at,m,g,pan=.5,d=.55,ker=9.,rv=.35,tr=0.):
    n=int(d*SR); tt=np.arange(n)/SR; f0=f(m); x=(np.sin(2*np.pi*f0*tt)+.45*np.sin(2*np.pi*2*f0*tt)*np.exp(-tt*14)+.22*np.sin(2*np.pi*3.01*f0*tt)*np.exp(-tt*24))*np.exp(-tt*ker)*np.minimum(1,tt/.003)*g; j=I(at); n=min(n,N-j)
    if n>0: lap[j:j+n,0]+=x[:n]*np.sqrt(1-pan); lap[j:j+n,1]+=x[:n]*np.sqrt(pan); ru[j:j+n]+=x[:n]*rv
def desis(at,g,d=.05,lo=6500,pan=.5): n=int(d*SR); x=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),rng.standard_normal(n))*np.exp(-np.arange(n)/SR*(4/d))*g; j=I(at); n=min(n,N-j); (n>0) and (lap.__setitem__((slice(j,j+n),0),lap[j:j+n,0]+x[:n]*np.sqrt(1-pan)),lap.__setitem__((slice(j,j+n),1),lap[j:j+n,1]+x[:n]*np.sqrt(pan)))
def tepuk(at,g):
    for k,o in enumerate((0,.011,.021)): desis(at+o,g*(.6 if k<2 else 1),.16 if k==2 else .012,1300,.5)
def pola(b0,b1,isi,kocok=0.,tp=0.,g=.05,rapat=2):
    for i in range(int(b0*4*rapat),int(b1*4*rapat)):
        at=i*P/rapat; k=isi[i%len(isi)]
        if k is not None: petik(at,PEN[k],g*(1.15 if i%rapat==0 else .8),.35+.3*((i*7)%5)/4)
    if kocok: [desis(i*P/2,kocok*(1.25 if i%2 else .6),.045,7000,.42+.16*(i%2)) for i in range(int(b0*8),int(b1*8))]
    if tp: [tepuk(i*P,tp) for i in range(int(b0*4),int(b1*4)) if i%2==1]
for k in range(12): # tiap pasang gudang menyala = satu nada naik
    at=TB(5)+k*3*P; m=(59,62,64,66,69,71,74,76,78,81,83,86)[k]; petik(at,m,.17,.38,1.6,3.2,.9); petik(at+P/2,m+12,.07,.62,1.2,4.,.9); petik(at,m-12,.10,.5,1.4,3.,.5)
pola(14,18,(5,None,7,8,None,7,5,None),.030,.0,.045); pola(18,26,(5,8,7,9,8,7,5,3,4,7,5,8,7,5,4,3),.036,.050,.040,4)
pola(26,31,(0,None,3,None,5,None,3,None,1,None,4,None,3,None,None,None),0,0,.050); pola(32,38,(3,None,5,None,7,None,5,None),.018,0,.035)
pola(39,47,(5,None,None,7,None,None,8,None),.030,.040,.055); pola(47,53,(5,8,None,7,8,None,9,7),.034,.050,.050)
pola(72,80,(3,5,7,5,8,7,5,None),.030,.045,.045); pola(80,84,(1,None,3,None,5,None,4,None),0,0,.035); pola(84,90,(0,None,3,None,5,None,7,None,5,None,3,None,1,None,None,None),0,0,.040)
ir_=rng.standard_normal(int(2.2*SR))*np.exp(-np.arange(int(2.2*SR))/SR*2.8); ir_=lp(ir_,5200); ir_/=np.sqrt((ir_**2).sum()); ek=fftconvolve(ru,ir_)[:N]*.8; lap[:,0]+=ek; lap[:,1]+=np.roll(ek,557)
pad=np.stack([lp(pad[:,c],1800) for c in (0,1)],1); mus=(pen+red)*.92+pad.astype(np.float32)+lap.astype(np.float32)*1.15; mus=np.stack([hp(mus[:,0],28),hp(mus[:,1],28)],1)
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
a,b=M['20_susur']; wind(a,b-a,.085,420); birds(a,b-a,.02,.5)
for k in range(12): whoosh(a+k*3*P+.10,.62,.085,pan=.35 if k%2 else .65)
GD=[f'g{q}{i}' for i in range(1,13) for q in 'AB']; a=M['gA1'][0]; b=M['gB12'][1]; wind(a,b-a,.05); birds(a,b-a,.02,.6); engine(a,5.,25,.06,.35); engine(a+16,6.,23,.05,.7)
for k,n in enumerate(GD): at=M[n][0]; whoosh(at,.30,.10,pan=.25 if k%2 else .75); desis(at,.17,.03,3500,.3 if k%2 else .7); impact(at,.10,70,.5)
a,b=M['23_jalan']; wind(a,b-a,.085); engine(a+.2,b-a-1.5,26,.13,.45); birds(a+2,b-a-2,.045,1.0); beeps(a+7,2.2,.018,.75,.3); clank(a+5.2,.05,.3,.6,.9)
for k in range(1,5): a,b=M[f'jeda{k}']; wind(a,b-a,.05,520); birds(a,b-a,.055,1.6); desis(a+P*.55,.10,.05,2500,.4); clank(a+P*1.0,.045,.6,.5,2.4)
for k in range(1,4):
    a,b=M[f'tepi{k}']; wind(a,b-a,.05,520); birds(a,b-a,.06,1.7); clank(a+P*1.0,.045,.4,.5,2.4)
    if k==1: n=int((b-a)*SR); x=bp(noise(b-a),500,2600)[:n]*(.6+.4*np.sin(2*np.pi*3.1*np.arange(n)/SR)*np.sin(2*np.pi*.7*np.arange(n)/SR)); add(x*env(n,.2,.3)*.10,a,.35,.35) # air di saluran
a,b=M['31_a1']; room(a,b-a,.10); roll(a+.5,3.,.13,.3,.4); clank(a+3.7,.08,.62,.7,.7); beeps(a+2.2,1.8,.025,.7,.6)
a,b=M['32_a2']; room(a,b-a,.08); [clank(a+.6+k*.92,.030,.3+.1*k,.5,3.1+.3*(k%3)) for k in range(5)]; tone_bed(a,b-a,120,.035,.6,harm=(1,.4,.2),noi=.1); ketik(a+.4,b-a-.8,.035,.35)
a,b=M['33_a3']; room(a,b-a,.10); roll(a+.4,3.8,.15,.6,.4); clank(a+4.2,.09,.4,.7,.75); beeps(a+.8,2.6,.028,.35,.6)
a,b=M['14_repacking']; room(a,b-a,.10); rattle(a+.9,.5,.10,.35); rattle(a+2.7,.45,.10,.66); rattle(a+4.0,.5,.08,.5)
a,b=M['34_a11']; room(a,b-a,.09); rattle(a+.7,.6,.08,.4); rattle(a+2.4,.5,.08,.6); tone_bed(a,b-a,86,.04,.5,harm=(1,.5,.25),noi=.12); clank(a+3.9,.05,.35,.6,1.5)
a,b=M['35_b3']; room(a,b-a,.10); roll(a+.6,3.4,.14,.4,.4); clank(a+4.3,.08,.6,.7,.8)
a,b=M['13_dispatch']; room(a,b-a,.10); roll(a+.6,3.6,.16,.35,.4); beeps(a+1.4,2.4,.035,.68,.6); clank(a+4.1,.10,.4,.6,.8); engine(a+1.,b-a-1,26,.07,.6)
a,b=M['15_malam']; wind(a,b-a,.05); crickets(a+.6,b-a,.055); a,b=M['16_udara_malam']; wind(a,b-a+.5,.09); crickets(a,b-a-1,.035)
impact(TB(5),.46,54,1.8); impact(TB(14),.55,54,1.8); impact(TB(39),.50,54,1.7); impact(TB(53),.32,56,1.6); impact(TB(72),.50,54,1.7); impact(M['15_malam'][0],.18,60,1.8)
riser(TB(4),BAR,.17); riser(TB(12.5),1.5*BAR,.24); riser(TB(31),BAR,.09); riser(TB(37),2*BAR,.22); riser(TB(70),2*BAR,.24); whoosh(TB(5),.6,.16); whoosh(TB(14)-.1,.7,.2); whoosh(TB(39)-.1,.7,.2); whoosh(TB(72)-.1,.7,.18)
for nm,(a,b) in M.items():
    if nm[0]!='g' and nm not in ('01_udara','20_susur','00_pov','08_rapat','12_musholla','15_malam'): whoosh(a,.45,.07)
ir=rng.standard_normal(int(1.6*SR))*np.exp(-np.arange(int(1.6*SR))/SR*3.8); ir=lp(ir,4800); ir/=np.sqrt((ir**2).sum()); rv=fftconvolve(RV,ir)[:N]*.7; L+=rv; R+=np.roll(rv,431)
sfx=np.stack([hp(L,30),hp(R,30)],1).astype(np.float32); tg=np.full(N,2.6); tg[I(p0+15.8):I(p1-.4)]=4.2; tg=lp(lp(tg,1.5),1.5); sfx*=tg[:,None].astype(np.float32)
e=np.sqrt(np.convolve((sfx**2).mean(1),np.ones(int(.05*SR))/int(.05*SR),'same')); e=lp(e,4); ref=np.percentile(e[e>1e-5],95); gr=1-.35*np.clip(e/ref,0,1); mus*=lp(gr,3)[:,None].astype(np.float32)
mix=mus*.95+sfx*1.0; fo=np.ones(N); k2=int(2.4*SR); end=I(D); fo[end-k2:end]=np.linspace(1,0,k2)**1.4; fo[end:]=0; mix*=fo[:,None]; mix=np.tanh(mix/np.abs(mix).max()*1.45)*.9
wavfile.write('mentah.wav',SR,(mix[:end]*32767).astype(np.int16)); np.save('/tmp/bus.npy',np.stack([mus[:end].mean(1),sfx[:end].mean(1)])); print('ok',round(D,2))
