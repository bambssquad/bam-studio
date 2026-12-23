# adegan_g.py : adegan gudang film v6 (23-12-2026). Koordinat web: x panjang tapak (depan 104 -> belakang -192), z 0..16 jalan 16 m, blok A z>16, blok B z<0.
# Satu berkas jalur bisa berisi banyak bidikan: BID[adegan] = [(nama klip, indeks awal, jumlah bingkai)], jarak antar bidikan diberi bantalan supaya kabur gerak tidak bocor.
import json,math,numpy as np
from adegan import PAGI,DLM
U=json.load(open('/home/claude/eng/projects/mojowiryo/project.json'))['kompleks']['unit']; UN={u['k']:u for u in U}
P={'PUSTAKA':'pustaka.blend','KABUR':'.45'}; EX={**PAGI,**P,'PUTAR':'0','RUMPUT':'1'}
def look(c,t):
    c=np.array(c,float); t=np.array(t,float); z=c-t; z/=np.linalg.norm(z); x=np.cross([0,1,0],z); x/=np.linalg.norm(x); y=np.cross(z,x); M=np.eye(4); M[:3,0]=x; M[:3,1]=y; M[:3,2]=z; M[:3,3]=c; return M.T.flatten().round(6).tolist()
S=lambda u:u*u*(3-2*u)
def kurva(T,V,t): # Catmull-Rom di waktu tak seragam
    V=np.array(V,float); i=max(0,min(len(T)-2,int(np.searchsorted(T,t,'right'))-1)); h=T[i+1]-T[i]; u=(t-T[i])/h; g=lambda k:(V[min(k+1,len(V)-1)]-V[max(k-1,0)])/(T[min(k+1,len(T)-1)]-T[max(k-1,0)]); m0,m1=g(i)*h,g(i+1)*h
    return (2*u**3-3*u*u+1)*V[i]+(u**3-2*u*u+u)*m0+(-2*u**3+3*u*u)*V[i+1]+(u**3-u*u)*m1
def goyang(i,ph,am): t=i/24; return am*sum(w*math.sin(6.283*f*t+ph*(k+1)) for k,(f,w) in enumerate(((.23,1),(.61,.5),(1.4,.22))))
def lurus(a,b,n,fov,am=.0022,ph=1.): # a,b = (kamera, sasaran); bingkai -3..n+3 (ekstrapolasi)
    O={}
    for i in range(-3,n+4):
        u=i/(n-1); c=np.array(a[0],float)*(1-u)+np.array(b[0],float)*u; g=np.array(a[1],float)*(1-u)+np.array(b[1],float)*u; r=np.linalg.norm(g-c); g=g+np.array([goyang(i,ph,am*r),goyang(i,ph+2,am*r),goyang(i,ph+4,am*r)]); O[i]={'m':look(c,g),'fov':fov,'fokus':round(r*.8,2)}
    return O
def gabung(L,k): # L=[(klip,O,n)] ; tiap bidikan mulai di kelipatan k
    J=[]; B=[]; 
    for nm,O,n in L:
        n2=-(-(n-1)//k)*k; s=len(J)
        while s%k or (J and s<B[-1][1]+B[-1][3]+6): s+=1
        while len(J)<s-3: J.append(J[-1])
        for i in range(-3,n2+4):
            if s+i<0: continue
            q=O.get(i) or O[max(O)]; (J.append(q) if s+i>=len(J) else J.__setitem__(s+i,q))
        B.append((nm,s,n,n2))
    return J,B
def ujung(O,n,n2,f): # pastikan bingkai sampai n2+3 tersedia
    return O
cx=lambda k:(UN[k]['x0']+UN[k]['x1'])/2
A12=['A%d'%i for i in range(1,13)]; B12=['B%d'%i for i in range(1,13)]
def muka(k,i,n): # bidikan satu gudang ; i menentukan gaya
    gaya=0 if k in ('A8','A12') else i%4 # A8 tertutup tiang PJU, A12 menembus pohon -> dari sisi timur
    x=cx(k); a=k[0]=='A'; s=1 if a else -1; z=16. if a else 0.; W=lambda q:(x+q[0],q[1],z-s*q[2]) # q = (geser x, tinggi, jarak di depan muka)
    G=[((( 13.5,2.3,12.6),(-1.5,4.7,0)),((11.2,2.5,11.8),(-1.8,4.8,0)),50),
       (((  .8,1.5,14.6),(0,4.6,0)),((.3,1.7,12.6),(0,4.9,0)),60),
       ((( 17.,15.5,20.),(0,3.0,-26)),((13.5,17.,17.),(0,3.0,-28)),48),
       (((-13.2,2.0,12.8),(1.2,4.6,0)),((-10.8,2.3,12.0),(1.6,4.8,0)),50)][gaya]
    return lurus((W(G[0][0]),W(G[0][1])),(W(G[1][0]),W(G[1][1])),n,G[2],ph=i*1.7),n
def bangun():
    R={}
    # 20 susur massing dari udara: 36 ketukan
    n=574; T=[0,80,500,573]; C=[[158,34,20],[124,49,10],[-84,53,7],[-106,55,8]]; G=[[60,4,9],[4,0,8],[-212,0,8],[-246,4,8]]; F={i:{'m':look(kurva(T,C,min(max(i,0),573)),kurva(T,G,min(max(i,0),573))+np.array([goyang(i,2,.10),goyang(i,4,.08),0])),'fov':46,'fokus':80} for i in range(-3,n+12)}
    R['20_susur']=([(('susur'),F,n)],8,{**EX,'EV':'-.36','SURYA':'-28,16','KABUT':'5200','KABUTW':'1.35,1.33,1.36','KAKI':'.10','LAMPU':'1','POHON':'260'})
    # 21/22 satu gudang satu bidikan: 2 ketukan = 32 bingkai
    R['21_a']=([('g'+k,)+muka(k,i,33) for i,k in enumerate(A12)],8,{**EX,'EV':'-.12','SURYA':'52,25','BASAH':'.3','POHON':'420','HBR':'420','DAUN':'-190,120,-15,-1,500','GUDANG':'4.5','NYALA':'2.4','SUDUTG':'150','LAMPUR':'420','LAMPUZ':'44'})
    R['22_b']=([('g'+k,)+muka(k,(i+1) if i else 0,33) for i,k in enumerate(B12)],8,{**EX,'EV':'-.12','SURYA':'-52,25','BASAH':'.3','POHON':'420','HBR':'420','DAUN':'-190,120,-15,-1,500','GUDANG':'4.5','NYALA':'2.4','SUDUTG':'150','LAMPUR':'420','LAMPUZ':'44'})
    # 23 jalan 16 m sampai belakang: 24 ketukan
    n=383; T=[0,70,170,300,382]; C=[[128,7.2,8.6],[78,6.4,8.4],[-4,5.1,7.4],[-122,3.2,7.4],[-181,6.6,8.0]]; G=[[70,4.4,8.2],[20,4.4,8],[-60,3.6,7.6],[-178,3.6,8],[-214,2.4,8]]; F={i:{'m':look(kurva(T,C,min(max(i,0),382)),kurva(T,G,min(max(i,0),382))+np.array([0,goyang(i,1,.05),goyang(i,3,.07)])),'fov':54,'fokus':40} for i in range(-3,n+8)}
    R['23_jalan']=([('jalan',F,n)],2,{**EX,'EV':'-.05','SURYA':'150,16','PUTAR':'-25','BASAH':'.4','POHON':'420','DAUN':'-190,121,-15,-1,900','GUDANG':'4.5','NYALA':'2.4','SUDUTG':'150','LAMPUR':'420','LAMPUZ':'44'})
    # 24 empat jeda api, 4 ketukan
    j1,j2,j3=7.24,-71.76,-94.76; n=64
    R['24_jeda']=([('jeda1',lurus(((j1,2.3,7.5),(j1,2.6,52)),((j1,2.2,17.5),(j1,2.4,60)),n,52),n),('jeda2',lurus(((j1+2.6,1.5,2.5),(j1-.6,2.4,-40)),((j1+2.0,1.6,-6.5),(j1-.4,2.3,-46)),n,52,ph=2.),n),('jeda3',lurus(((j2+9,24,2),(j2,0,42)),((j2+3,20,8),(j2,0,50)),n,48,ph=3.),n),('jeda4',lurus(((j3,3.4,9.),(j3,2.4,-46)),((j3,2.4,-3.),(j3,2.2,-56)),n,52,ph=4.),n)],4,{**EX,'EV':'.10','SURYA':'60,34','BASAH':'.2','POHON':'420'})
    # 25 strip 2,5 m di pinggir lahan, 4 ketukan
    R['25_tepi']=([('tepi1',lurus(((101,3.5,83.75),(76,.5,83.05)),((90,3.1,83.7),(64,.6,83.05)),n,54),n),('tepi2',lurus(((118,13,95),(66,1,82)),((96,11,93),(44,1,82)),n,46,ph=2.),n),('tepi3',lurus(((-207,15,99),(-160,1,81)),((-190,12,96),(-140,1,81)),n,48,ph=3.),n)],4,{**EX,'EV':'-.24','SURYA':'-42,24','BASAH':'.2','POHON':'420'})
    # isi gudang: 8 ketukan = 127 bingkai
    n=128
    def dalam(k,fx=0.): x=cx(k); a=k[0]=='A'; s=1 if a else -1; z=16. if a else 0.; W=lambda dx,y,d:(x+dx,y,z+s*d); return lurus((W(fx,1.9,2.6),W(fx*.2-.6,2.7,46)),(W(fx*.4-.3,2.1,12.5),W(-.8,2.4,56)),n,58,am=.0016),n
    IN={**DLM,**P,'EV':'.82','SURYA':'150,20','LAMPU':'.4','KOTOR':'.2','NYALA':'2.4','GUDANG':'2.2','SUDUTG':'140'}
    for nm,k in (('31_a1','A1'),('32_a2','A2'),('33_a3','A3'),('34_a11','A11'),('35_b3','B3')):
        x=cx(k); a=k[0]=='A'; R[nm]=([('dlm_'+k,)+dalam(k,.5 if k in('A1','A3') else -.5)],4,{**IN,'GUDANG':{'A1':'2.7','A2':'2.8','A11':'3.6'}.get(k,'4.4'),'EV':'1.12' if k in('A3','B3') else '.90','BERKAS':('%.1f,-16.8,2.6,-64,9,6.5,4.4,430'%(x-4.7)) if a else ('%.1f,.8,2.6,113,9,6.5,4.4,330'%(x+4.3))})
    return R
DUMP={'20_susur':[[20,60,8],[-60,0,8],50],'21_a':[[-40,5,4],[-60,5,20],50],'22_b':[[-40,5,12],[-60,5,-4],50],'23_jalan':[[-20,3.4,8],[-80,3.6,8],54],'24_jeda':[[-30,4,8],[-60,3,30],52],'25_tepi':[[0,14,95],[-40,0,82],50],
 '31_a1':[[cx('A1'),1.9,19],[cx('A1'),2.6,60],58],'32_a2':[[cx('A2'),1.9,19],[cx('A2'),2.6,60],58],'33_a3':[[cx('A3'),1.9,19],[cx('A3'),2.6,60],58],'34_a11':[[cx('A11'),1.9,19],[cx('A11'),2.6,60],58],'35_b3':[[cx('B3'),1.9,-3],[cx('B3'),2.6,-45],58]}
if __name__=='__main__':
    import sys
    json.dump([[n,*v,"()=>{KIG.setHour(8)}"]+(["()=>{KIG.scene.traverse(o=>{if(/^isi-/.test(o.name))for(let q=o;q;q=q.parent)q.visible=true})}"] if n[:2] in ('21','22','23') else []) for n,v in DUMP.items()],open('pose_g.json','w')); R=bangun(); K={}; t=0
    for n,(L,k,e) in R.items():
        J,B=gabung(L,k); json.dump(J,open(f'pg/{n}_jalur.json','w'),separators=(',',':')); ks=[b[1]+i for b in B for i in range(0,b[3]+1,k)]; K[n]={'langkah':k,'env':e,'bid':[(b[0],b[1],b[2]) for b in B],'kunci':ks,'n':len(J)}; t+=len(ks); print(n,'bingkai',len(J),'dirender',len(ks),[(b[0],b[1],b[2]) for b in B][:3])
    json.dump(K,open('pg/kerja_g.json','w'),indent=1); print('total dirender',t)
