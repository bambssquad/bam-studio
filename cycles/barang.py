# barang.py <dir dump> : taruh barang bekas dipakai (kertas, botol, jaket, helm, ransel) di kantor; hasil <dir>/<adegan>_barang.json, dibaca cyc.py
import json,sys,os,math,random,numpy as np
D=sys.argv[1].rstrip('/')+'/'; G=np.memmap(D+'geo.bin',np.uint8,'r'); arr=lambda o,n,t: np.frombuffer(G[o:o+n*np.dtype(t).itemsize].tobytes(),t)
KT=(104.5,129,-58,-25.5) # batas gedung kantor
UK={'kertas':(.27,.34),'tumpuk':(.23,.31),'a3':(.43,.31),'botol_air':(.075,.075),'tumbler':(.09,.09),'mug':(.12,.10),'helm':(.26,.31),'binder_a':(.18,.21),'binder_b':(.37,.21),'koran':(.22,.31)}
uk=lambda n: UK[n] if n in UK else UK[n.rsplit('_',1)[0]]
def adegan(f):
    J=json.load(open(D+f,encoding='utf-8')); I=[]; GE={}
    def geo(g):
        if g not in GE: q=J['geo'][g]; p=arr(q['p'],q['n']*3,np.float32).reshape(-1,3); GE[g]=(p,arr(q['ix'],q['ni'],np.uint32).astype(np.int64).reshape(-1,3),p.min(0),p.max(0)) if q['ni'] else None
        return GE[g]
    for o in J['obj']:
        nm=J['mat'][o['m']]['name']; F=arr(o['o'],o['k']*19,np.float32).reshape(-1,19)
        if nm.startswith(('grass','npc_','worker_','tree','canopy')) or o['k']>4000: continue
        g=geo(o['g'])
        if g is None: continue
        q=np.array([[a,b_,c_,1] for a in (g[2][0],g[3][0]) for b_ in (g[2][1],g[3][1]) for c_ in (g[2][2],g[3][2])]) 
        for r in F:
            M=r[:16].reshape(4,4).astype(float); c=q@M
            if c[:,0].max()>KT[0] and c[:,0].min()<KT[1] and c[:,2].max()>KT[2] and c[:,2].min()<KT[3]: I.append((nm,o['g'],M,c.min(0),c.max(0)))
    def jatuh(x,z,y): # tinggi permukaan pertama di bawah titik
        b=-1e9
        for nm,g,M,ca,cb in I:
            if not(ca[0]<=x<=cb[0] and ca[2]<=z<=cb[2] and ca[1]<y and cb[1]>b): continue
            p,t=GE[g][:2]
            w=np.c_[p,np.ones(len(p))]@M; A,B,C=(w[t[:,i]] for i in (0,1,2)); d=(B[:,2]-C[:,2])*(A[:,0]-C[:,0])+(C[:,0]-B[:,0])*(A[:,2]-C[:,2]); d=np.where(abs(d)<1e-12,1e-12,d); u=((B[:,2]-C[:,2])*(x-C[:,0])+(C[:,0]-B[:,0])*(z-C[:,2]))/d; v=((C[:,2]-A[:,2])*(x-C[:,0])+(A[:,0]-C[:,0])*(z-C[:,2]))/d; m=(u>=0)&(v>=0)&(u+v<=1); h=(u*A[:,1]+v*B[:,1]+(1-u-v)*C[:,1])[m]; h=h[h<y]
            if len(h): b=max(b,h.max())
        return b
    H=[]; GS=[]; KR={}
    for nm,g,M,_a,_b in I: # kursi rapat digeser dan diputar sedikit, seperti habis dipakai
        if nm!='kulit': continue
        k=tuple(np.round(M[3,:3],2)); rn=random.Random(int(abs(M[3,0]*97+M[3,2]*41)*10)); w,b=(rn.uniform(-7,7),rn.uniform(0,.13)) if rn.random()<.8 else (rn.choice((-1,1))*rn.uniform(16,26),rn.uniform(.20,.30)); a=math.radians(w); R=np.eye(4); R[0,0]=R[2,2]=math.cos(a); R[0,2]=-math.sin(a); R[2,0]=math.sin(a); N=R@M; N[3,:3]=M[3,:3]-M[2,:3]*b; KR[k]=N; GS.append([*[float(v) for v in k],*[float(v) for v in N.ravel()]])
    KJ=[M for nm,g,M,_a,_b in I if nm=='jaring']
    for M in KJ: # kursi dua baris yang saling menembus: masing-masing didorong ke bawah mejanya
        if any(N is not M and abs(N[3,1]-M[3,1])<.1 and math.hypot(N[3,0]-M[3,0],N[3,2]-M[3,2])<.62 for N in KJ): k=tuple(np.round(M[3,:3],2)); N=M.copy(); N[3,:3]=M[3,:3]+M[2,:3]*.37; KR[k]=N; GS.append([*[float(v) for v in k],*[float(v) for v in N.ravel()]])
    for lt in range(3): lantai(J,I,GE,jatuh,H,lt,KR)
    json.dump({'barang':H,'geser':GS},open(D+f[:-5]+'_barang.json','w')); print(f,'barang',len(H),{k[4:]:sum(h['n']==k for h in H) for k in sorted({h['n'] for h in H})})
def lantai(J,I,GE,jatuh,H,lt,KR):
    Y0,Y1=((.2,3.9),(4.0,7.6),(7.7,11.2))[lt]
    def taruh(n,x,z,y,yaw,**k): # y = ketinggian mulai jatuh, atau 'tepat'
        h=k.pop('tepat',None); bebas=k.pop('lantai',0); h=jatuh(x,z,y) if h is None else h
        if h<Y0-.1: return
        if not bebas and n.split('_')[0] not in ('ransel','tas') and h<Y0+.3: return # harus di atas meja atau kursi, bukan lantai
        H.append({'n':'brg_'+n,'p':[round(float(v),4) for v in (x,h+.0008,z)],'yaw':round(yaw,2),**k})
    ruang=lambda M: Y0<=M[3,1]<Y1 and KT[0]<M[3,0]<KT[1] and KT[2]<M[3,2]<KT[3]
    yaw=lambda M: math.degrees(math.atan2(M[2,0],M[2,2]))
    def kursi(M,dalam,atas,n=None,**k):
        M=KR.get(tuple(np.round(M[3,:3],2)),M); n=n or 'jaket_%d'%(int(abs(M[3,0]*10+M[3,2]*7))%3); a=math.radians(yaw(M)); H.append({'n':'brg_'+n,'p':[round(float(v),4) for v in (M[3,0]+math.sin(a)*dalam,M[3,1]+atas-.70,M[3,2]+math.cos(a)*dalam)],'yaw':round(yaw(M),2),'s':[1.0,1.5,1.0],**k})
    # meja kerja: isi acak yang tidak menimpa benda lain
    if not any(ruang(M) and nm in ('jaring','kulit','dining_chair_02') for nm,g,M,_a,_b in I): return
    ada=[(nm,g,M) for nm,g,M,_a,_b in I if nm in('kbmouse_atlas','notepads_atlas','deskset_atlas','laptop_atlas') or (nm=='pal' and abs(GE[g][3][1]-.51)<.012 and GE[g][3][0]<.33)]
    for nm,g,M,_a,_b in I:
        p,t,lo,hi=GE[g]
        if nm!='kayu_l' or not ruang(M) or abs(hi[1]-.74)>.012 or abs(hi[0]-.70)>.02: continue
        rn=random.Random(int(abs(M[3,0]*137+M[3,2]*59+M[3,1]*17)*10)); a=math.radians(yaw(M)); c,s=math.cos(a),math.sin(a); kel=lambda u,v:(M[3,0]+u*c+v*s,M[3,2]-u*s+v*c); isi=[]
        for n2,g2,N in ada:
            d=N[3,:3]-M[3,:3]
            if abs(d[1]-.74)>.05 or np.hypot(d[0],d[2])>.95: continue
            q=GE[g2]; w=np.array([[x,0,z,1] for x in (q[2][0],q[3][0]) for z in (q[2][2],q[3][2])])@N-M[3]; U=w[:,0]*c-w[:,2]*s; V=w[:,0]*s+w[:,2]*c; isi.append((U.min(),U.max(),V.min(),V.max()))
        def coba(n,sud,vs=(-.33,.33)):
            ux,uz=uk(n)
            for _ in range(60):
                r=rn.uniform(-sud,sud); b=math.radians(r); ex=(abs(ux*math.cos(b))+abs(uz*math.sin(b)))/2; ez=(abs(ux*math.sin(b))+abs(uz*math.cos(b)))/2
                if ex>.66 or vs[1]-vs[0]<2*ez: continue
                u=rn.uniform(-.685+ex,.685-ex); v=rn.uniform(vs[0]+ez,vs[1]-ez)
                if any(u-ex<q[1]+.008 and u+ex>q[0]-.008 and v-ez<q[3]+.008 and v+ez>q[2]-.008 for q in isi): continue
                isi.append((u-ex,u+ex,v-ez,v+ez)); x,z=kel(u,v); taruh(n,x,z,0,yaw(M)+r+180,tepat=M[3,1]+.7405); return True
        if rn.random()<.80: coba(rn.choice(('kertas_0','kertas_1','kertas_2','kertas_3','tumpuk_0','tumpuk_1','a3_0','a3_1')),14)
        if rn.random()<.35: coba(rn.choice(('kertas_1','kertas_3','tumpuk_1','binder_a')),24)
        if rn.random()<.45: coba(rn.choice(('botol_air','botol_air','tumbler')),180)
        if rn.random()<.38: coba('mug',180)
        if rn.random()<.05: coba(rn.choice(('helm_a','helm_b')),60)
        if rn.random()<.16: x,z=kel(.47,-.30); taruh(rn.choice(('ransel_0','ransel_1','ransel_2','helm_a')),x,z,0,yaw(M)+rn.uniform(150,210),tepat=M[3,1]+.006,lantai=1)
    # jaket di sandaran kursi kerja, tidak berdekatan
    JT=[(121.5,-36.12),(120.02,-41.58)] if lt==1 else []
    for nm,g,M,_a,_b in I:
        if nm=='jaring' and ruang(M):
            rn=random.Random(int(abs(M[3,0]*71+M[3,2]*113+M[3,1]*7)*10))
            if rn.random()<.12 and not(4<M[3,1]<4.2 and min(math.hypot(M[3,0]-121.5,M[3,2]+36.12),math.hypot(M[3,0]-120.02,M[3,2]+41.58))<.8): (all(math.hypot(M[3,0]-q[0],M[3,2]-q[1])>2.3 for q in JT) and (JT.append((M[3,0],M[3,2])),kursi(M,-.285,1.075)))
    (LANTAI1,LANTAI2,LANTAI3)[lt](taruh,kursi,[(nm,GE[g],M) for nm,g,M,_a,_b in I if ruang(M)])
def cari(L,nm,x,z,r=.12): return next((M for n,g,M in L if n==nm and math.hypot(M[3,0]-x,M[3,2]-z)<r),None)
def rapat(taruh,kursi,L,arah,tepi,y,lewat,rn): # botol air + kertas di tiap kursi rapat
    for nm,g,M in L:
        if nm!='kulit': continue
        a=math.atan2(M[2,0],M[2,2]); x=M[3,0]+math.sin(a)*tepi; z=M[3,2]+math.cos(a)*tepi; sx,sz=math.cos(a),-math.sin(a); k=(round(float(M[3,0]),1),round(float(M[3,2]),1))
        if k in lewat: continue
        q=rn.uniform(.17,.24)*rn.choice((-1,1,1)); w=rn.uniform(-.02,.10); taruh('botol_air',x+sx*q+math.sin(a)*w,z+sz*q+math.cos(a)*w,y,rn.uniform(0,360))
        if rn.random()<.62: q=rn.uniform(-.06,.05); taruh(rn.choice(('kertas_0','kertas_1','kertas_2','kertas_3','binder_a','tumpuk_0')),x+sx*q,z+sz*q,y,math.degrees(a)+180+rn.uniform(-16,16))
def LANTAI1(taruh,kursi,L):
    taruh('koran',125.83,-29.44,1.3,64); taruh('mug',125.02,-29.62,1.3,200); taruh('ransel_1',126.05,-31.0,.9,-30); taruh('helm_b',126.80,-30.93,1.5,-120)
    taruh('tumpuk_0',121.2,-31.62,2.2,172); taruh('helm_a',126.72,-29.2,1.5,-70)
    MJ=[]
    for nm,g,M in L: # meja bundar pantri = titik di depan kursi-kursinya
        if nm!='dining_chair_02': continue
        a=math.atan2(M[2,0],M[2,2]); q=(M[3,0]+math.sin(a)*.72,M[3,2]+math.cos(a)*.72)
        if all(math.hypot(q[0]-w[0],q[1]-w[1])>.7 for w in MJ): MJ.append(q)
    for x,z in MJ:
        rn=random.Random(int(abs(x*31+z*17)*10)); b=rn.uniform(0,6.28)
        for n,r in rn.choice(((('mug',.30),('koran',.26),('botol_air',.36)),(('botol_air',.32),('mug',.30),('mug',.33),('kertas_2',.24)),(('mug',.33),('botol_air',.30),('helm_b',.22)),(('mug',.30),('tumbler',.34),('kertas_0',.22)))): b+=rn.uniform(1.4,2.1); taruh(n,x+math.cos(b)*r,z+math.sin(b)*r,1.6,math.degrees(-b)+90+rn.uniform(-25,25))
    M=cari(L,'dining_chair_02',120.95,-51.48); M is not None and kursi(M,-.25,1.0)
def LANTAI2(taruh,kursi,L):
    for x,z,n in ((121.5,-36.12,0),(120.02,-41.58,2)): # kursi dekat kamera
        M=cari(L,'jaring',x,z,.03); M is not None and kursi(M,-.285,1.075,'jaket_%d'%n)
    taruh('ransel_2',121.0,-41.15,4.5,30)
    rn=random.Random(5); rapat(taruh,kursi,L,0,.86,5.6,set(),rn)
    taruh('a1_0',112.0,-29.72,5.6,-86); taruh('helm_k',112.28,-29.22,5.6,140); taruh('tumbler',111.77,-30.02,5.6,0); taruh('gulung_1',112.35,-32.45,5.6,72); taruh('mug',111.45,-30.55,5.6,20); taruh('mug',112.75,-33.1,5.6,190); taruh('a3_2',111.75,-31.85,5.6,95)
    M=cari(L,'kulit',110.29,-29.9); M is not None and kursi(M,-.26,.975)
    taruh('ransel_0',110.02,-31.25,4.6,110)
def LANTAI3(taruh,kursi,L):
    rn=random.Random(9); rapat(taruh,kursi,L,0,.86,9.3,set(),rn)
    taruh('a1_1',124.3,-52.75,9.3,4); taruh('tumbler',124.62,-52.55,9.3,0); taruh('gulung_0',122.6,-52.7,9.3,12); taruh('mug',123.4,-53.1,9.3,60); taruh('tas',125.02,-51.62,8.4,80)
    M=cari(L,'kulit',122.55,-51.5); M is not None and kursi(M,-.26,.975)
    # ruang direktur
    taruh('a3_1',112.62,-33.75,9.3,174); taruh('gulung_0',112.55,-33.32,9.3,8); taruh('mug',111.80,-34.12,9.3,120); taruh('kertas_1',111.62,-34.3,9.3,10); taruh('tas',113.42,-33.2,8.4,100); taruh('helm_k',110.3,-36.14,9.3,35); taruh('koran',112.25,-29.12,8.9,70); taruh('mug',111.62,-29.28,8.9,0)
    M=cari(L,'jaring',112.14,-34.95); M is not None and kursi(M,-.285,1.075)
if __name__=='__main__':
    P=sys.argv[2:]
    for n in P: adegan(n+'.json')
