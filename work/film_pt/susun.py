# susun paket: dump -> geo gabungan + jalur kamera film + daftar kerja
import json,numpy as np,math,subprocess,os,shutil
from adegan import A
shutil.rmtree('p',ignore_errors=True); print(subprocess.run(['python3','/home/claude/eng/cycles/paket.py','d','p'],capture_output=True,text=True).stdout)
def look(c,t):
    c=np.array(c,float); t=np.array(t,float); z=c-t; z/=np.linalg.norm(z); x=np.cross([0,1,0],z); x/=np.linalg.norm(x); y=np.cross(z,x); M=np.eye(4); M[:3,0]=x; M[:3,1]=y; M[:3,2]=z; M[:3,3]=c; return M.T.flatten().round(6).tolist()
K=[]
for n,jd,d,h,f,a,b,e in A:
    j=json.load(open(f'p/{n}.json')); j['cam']={'m':look(*(b if n.startswith('12') else a)),'fov':f}; json.dump(j,open(f'p/{n}.json','w'),separators=(',',':'))
    N=d*24; fv=math.degrees(2*math.atan(math.tan(math.radians(f/2))*(16/9)/(1920/816))); P=[]
    for i in range(N):
        s=i/(N-1); L=lambda k:(np.array(a[k])*(1-s)+np.array(b[k])*s); P.append({'m':look(L(0),L(1)),'fov':round(fv,3)})
    json.dump(P,open(f'p/{n}_jalur.json','w'),separators=(',',':')); K.append({'n':n,'judul':jd,'bingkai':N,'env':e})
json.dump(K,open('p/kerja.json','w'),indent=1); print(sum(k['bingkai'] for k in K),'bingkai')
