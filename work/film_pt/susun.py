# susun paket: dump -> geo gabungan + jalur kamera film + daftar kerja
import json,numpy as np,math,subprocess,os,shutil
from adegan import A
shutil.rmtree('p',ignore_errors=True); print(subprocess.run(['python3','/home/claude/eng/cycles/paket.py','d','p'],capture_output=True,text=True).stdout)
def look(c,t):
    c=np.array(c,float); t=np.array(t,float); z=c-t; z/=np.linalg.norm(z); x=np.cross([0,1,0],z); x/=np.linalg.norm(x); y=np.cross(z,x); M=np.eye(4); M[:3,0]=x; M[:3,1]=y; M[:3,2]=z; M[:3,3]=c; return M.T.flatten().round(6).tolist()
K=[]; FO=lambda q: round(float(np.linalg.norm(np.array(q[0])-np.array(q[1])))*.8,2)
for ix,(n,jd,d,h,f,a,b,e,st) in enumerate(A):
    j=json.load(open(f'p/{n}.json')); q=a if st=='a' else b; j['cam']={'m':look(*q),'fov':f,'fokus':FO(q)}; json.dump(j,open(f'p/{n}.json','w'),separators=(',',':'))
    N=d*24; P=[]; rng=np.random.default_rng(ix+3); ud='udara' in n; ph=rng.random((5,4))*6.283
    gt=lambda t,k,am: am*sum(w*math.sin(6.283*fr*t+ph[k][i]) for i,(fr,w) in enumerate(((.23,1),(.61,.5),(1.4,.22),(2.7,.09))))
    for i in range(N):
        u=i/(N-1); s=.75*u+.25*(u*u*(3-2*u)); t=i/24; L=lambda k:(np.array(a[k],float)*(1-s)+np.array(b[k],float)*s); c=L(0); g=L(1); r=np.linalg.norm(g-c); am=.0012 if ud else .0030 # goyang tangan halus
        g=g+np.array([gt(t,0,am*r),gt(t,1,am*r),gt(t,2,am*r)]); c=c+np.array([gt(t,3,.004),gt(t,4,.004),0])*(0 if ud else 1); P.append({'m':look(c,g),'fov':round(f*.9,3),'fokus':FO((c,g))})
    json.dump(P,open(f'p/{n}_jalur.json','w'),separators=(',',':')); K.append({'n':n,'judul':jd,'bingkai':N,'env':e})
json.dump(K,open('p/kerja.json','w'),indent=1); print(sum(k['bingkai'] for k in K),'bingkai')
