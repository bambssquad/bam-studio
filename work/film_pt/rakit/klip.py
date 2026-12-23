# klip.py <folder render_inscom> <adegan|semua> : bingkai render -> sisipan gerak -> gradasi -> klip 1080p24 (crf 8). Aman diulang: potongan yang sudah jadi dilewati.
import sys,os,json,cv2,numpy as np,subprocess,time
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import sisip3,gradasi; cv2.setNumThreads(1)
R=sys.argv[1]; F=os.path.join(R,'hasil/final3/film'); O=os.path.join(R,'hasil/final3/klip'); os.makedirs(O,exist_ok=True)
LU=dict(sat=1.05,kon=.36,putih=.12,hitam=.0); IN=dict(sat=1.02,kon=.40,putih=.40,hitam=.030); MA=dict(sat=1.05,kon=.34,putih=.10,hitam=.0)
G={'00_pov':None,'01_udara':{**LU,'kon':.42,'hitam':.03},'02_gerbang':LU,'04_jalan':LU,'08_rapat':IN,'10_direksi':IN,'09_direktur':IN,'06_pantri':IN,'11_kantin':IN,'12_musholla':IN,'13_dispatch':{**IN,'hitam':.045},'14_repacking':{**IN,'hitam':.045},'15_malam':MA,'20_susur':{**LU,'kon':.42,'hitam':.03},**{n:LU for n in ('21_a','22_b','23_jalan','24_jeda','25_tepi')},**{n:{**IN,'hitam':.040} for n in ('31_a1','32_a2','33_a3','34_a11','35_b3')},'16_udara_malam':{**MA,'sat':.92,'kon':.40}}
from jadwal import susun
import jadwal
PJ={n:b-a for n,(a,b) in susun()[0].items()}; PJ.update({n:max(b[1]+b[2] for b in k['bid']) for n,k in jadwal.K.items()})
BT={n:[(b[1],b[1]+b[2]) for b in k['bid']] for n,k in jadwal.K.items()} # bidikan dalam satu klip: jangan menyisip antar bidikan
def lintas(n,i,j): return n in BT and sum(a<=i for a,_ in BT[n])!=sum(a<=j for a,_ in BT[n])
S=lambda x,a,b:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
def g(n,i):
    if n!='00_pov': return G[n]
    w=S(i,300,360); return {k:LU[k]*(1-w)+IN[k]*w for k in LU}
_J={}
def JL(n): # jalur kamera adegan
    if n not in _J: _J[n]=json.load(open(os.path.join(R,'jalur',n+'_jalur.json')))
    return _J[n]
zp=lambda n,i: os.path.join(R,'z',n,'z_%04d.exr'%i)
adaz=lambda n,i: os.path.exists(zp(n,i)) or os.path.exists(zp(n,i)[:-4]+'.npz')
def jalur(n,i): # PNG asli, atau JPEG q96 hasil kemas.py
    p=f'{F}/{n}/{i:05d}'; return p+'.png' if os.path.exists(p+'.png') else p+'.jpg'
def baca(n,i):
    p=jalur(n,i)
    for _ in range(3):
        a=cv2.imread(p)
        if a is not None: return a
        time.sleep(1)
    raise RuntimeError(p)
def potong(a):
    n,ks,akhir,out=a
    if os.path.exists(out): return out
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','fast','-crf','8','-pix_fmt','yuv420p','-g','24','-x264-params','keyint=24:scenecut=0','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-threads','1',out+'.tmp.mp4'],stdin=subprocess.PIPE)
    A=baca(n,ks[0])
    for i,j in zip(ks,ks[1:]):
        B=baca(n,j); X=[A]
        if lintas(n,i,j): X+=[A]*(j-i-1)
        elif j-i>1: zi,zj=sisip3.bacaz(zp(n,i)),sisip3.bacaz(zp(n,j))
        for q in (range(i+1,j) if not lintas(n,i,j) else ()): X.append(sisip3.satu(A,B,zi,zj,sisip3.turunkan(zi,zj,JL(n)[i],JL(n)[j],JL(n)[q]),JL(n)[i],JL(n)[j],JL(n)[q],(q-i)/(j-i),j-i)); open(f'{O}/ragu_{n}.txt','a').write('%d %d %d %.1f\n'%(q,i,j,sisip3.RAGU))
        for q,f in zip(range(i,j),X): ff.stdin.write(gradasi.gradasi(f,q,**g(n,q)).tobytes())
        A=B
    if akhir: ff.stdin.write(gradasi.gradasi(A,ks[-1],**g(n,ks[-1])).tobytes())
    ff.stdin.close(); ff.wait(); os.replace(out+'.tmp.mp4',out); return out
def adegan(n,k,a,b,P,sebagian=False):
    ks=[i for i in range(a,b+1) if (i-a)%k==0 or i==b]; pj=PJ[n]; ks=ks[:next((e+1 for e,i in enumerate(ks) if i>=pj-1),len(ks))]; b=ks[-1]; ada=[i for i in ks if os.path.exists(jalur(n,i)) and os.path.getsize(jalur(n,i))>2000]
    if len(ada)<len(ks) and not sebagian: return None
    L=8; J=[]; SA=set(ada)
    for c in range(0,len(ks)-1,L):
        s=ks[c:c+L+1]
        if all(i in SA for i in s) and all(v-u==1 or (adaz(n,u) and adaz(n,v)) for u,v in zip(s,s[1:])): J.append((n,s,s[-1]==b,f'{O}/{n}_{s[0]:05d}.mp4'))
    r=P.map(potong,J,1)
    if len(ada)==len(ks):
        open(f'{O}/{n}.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in r)); subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{O}/{n}.txt','-c','copy',f'{O}/{n}.mp4'],check=True)
    return len(J)
if __name__=='__main__':
    A=[t for t in json.load(open(os.path.join(R,'paket2/antre.json'))) if t['jenis']=='film']; mau=sys.argv[2:]; bg='--sebagian' in mau; mau=[m for m in mau if m[0]!='-']
    with Pool(int(os.environ.get('INTI','4'))) as P:
        for t in A:
            if (mau and t['n'] not in mau) or os.path.exists(f"{O}/{t['n']}.mp4"): continue
            t0=time.time(); r=adegan(t['n'],t.get('langkah',1),*t['bingkai'],P,bg); print(t['n'],r,'%.0fs'%(time.time()-t0),flush=True)
