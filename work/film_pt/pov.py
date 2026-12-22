# pov.py : jalur kamera genggam menyatu: halaman -> pintu -> lobi -> tangga -> kantor terbuka lantai 2
import json,numpy as np,math
FPS=24; MATA=1.63
# (x,z,lantai y) titik jalan ; kecepatan m/dtk ; berhenti dtk di titik itu
W=[(129.5,-13.2,0,1.15,0),(129.4,-18.5,0,1.2,0),(129.2,-23.4,0,1.15,0),(127.4,-25.1,0,1.05,0),(123.6,-25.0,.15,1.0,0),(122.5,-26.2,.3,.95,0),(122.45,-28.6,.3,.95,1.6),(120.2,-28.6,.3,1.0,.5),(118.2,-28.25,.3,1.0,0),(117.35,-28.45,.3,.85,0),(117.34,-29.1,.45,.72,0),(117.34,-33.6,4.1,.72,0),(117.32,-34.6,4.1,.9,.4),(117.0,-37.5,4.1,1.1,0),(117.0,-40.6,4.1,1.0,0),(117.6,-41.65,4.1,.85,0),(119.3,-41.7,4.1,.8,.6),(120.3,-41.2,4.1,.7,2.8)]
P=[np.array([x,y+MATA,z]) for x,z,y,_,_ in W]
# waktu tiap titik
T=[0.]; 
for i in range(1,len(W)): T.append(T[-1]+W[i-1][4]+np.linalg.norm(P[i]-P[i-1])/((W[i][3]+W[i-1][3])/2))
END=T[-1]+W[-1][4]; N=int(round(END*FPS))
# arah pandang: (waktu relatif ke titik, target dunia)
A=lambda i,d=0: T[i]+d
V=[(0,(119.8,5.6,-33)),(A(1),(120.5,6.6,-33)),(A(2,-.3),(122.5,5.2,-31)),(A(3,-.2),(120.5,2.6,-28.5)),(A(4,-.2),(121.4,2.2,-31)),(A(5),(121.6,2.4,-34)),(A(6),(119.6,3.6,-34.3)),(A(6,1.1),(117.6,5.6,-34)),(A(7,.1),(117.2,3.0,-33.5)),(A(8,-.1),(117.3,2.2,-34)),(A(9,.2),(117.35,2.6,-34)),(A(10,1.2),(117.35,4.6,-36)),(A(11,-1.6),(120.6,4.6,-31.2)),(A(11,-.3),(117.2,5.5,-38)),(A(12,.4),(116.8,5.5,-42)),(A(13),(117.0,5.4,-46)),(A(14,-.2),(119.2,5.3,-42.8)),(A(15),(122.5,5.0,-42.6)),(A(16,.2),(125.5,4.9,-46.5)),(A(17,.6),(124.8,4.8,-38.2)),(END,(125.6,4.9,-36.6))]
t=np.arange(N)/FPS
def halus(q,s):
    k=int(s*FPS*3); w=np.exp(-.5*(np.arange(-k,k+1)/(s*FPS))**2); w/=w.sum(); return np.stack([np.convolve(np.pad(q[:,i],(k,k),mode='edge'),w,'valid') for i in range(q.shape[1])],1)
# posisi: linier per ruas dengan berhenti, lalu dihaluskan
pos=np.zeros((N,3))
for n,s in enumerate(t):
    i=max(j for j in range(len(T)) if T[j]<=s+1e-9); a=T[i]+W[i][4]
    if i==len(T)-1 or s<=a: pos[n]=P[i]
    else: u=(s-a)/(T[i+1]-a); pos[n]=P[i]*(1-u)+P[i+1]*u
raw=pos.copy(); pos=halus(pos,.32)
tv=np.array([v[0] for v in V]); tg=np.array([v[1] for v in V],float); tgt=np.stack([np.interp(t,tv,tg[:,i]) for i in range(3)],1); d=tgt-pos; d/=np.linalg.norm(d,axis=1,keepdims=True); yaw=np.unwrap(np.arctan2(d[:,0],-d[:,2])); pit=np.arcsin(d[:,1]); q=halus(np.stack([yaw,pit],1),.38); yaw,pit=q[:,0],q[:,1]
# langkah kaki + tangan
v=np.linalg.norm(np.gradient(pos,axis=0),axis=1)*FPS; lang=np.cumsum(np.clip(v,0,1.4)/.72)/FPS; amp=np.clip(v/1.1,0,1); amp=halus(amp[:,None],.25)[:,0]
rng=np.random.default_rng(7)
def getar(f,s): # derau halus frekuensi rendah
    k=np.zeros(N); 
    for fr,am in ((.35,1),(.8,.55),(1.7,.28),(3.1,.12)): k+=am*np.sin(2*np.pi*(fr*f*t+rng.random()))
    return k*s
pos[:,1]+=.013*amp*np.sin(2*np.pi*lang)+getar(1,.0025); side=.011*amp*np.sin(np.pi*lang)+getar(.8,.003); pos[:,0]+=side*np.cos(yaw); pos[:,2]+=side*np.sin(yaw)
yaw+=np.radians(.35)*amp*np.sin(np.pi*lang+.6)+getar(.9,math.radians(.20)); pit+=np.radians(.28)*amp*np.sin(2*np.pi*lang+.9)+getar(1.1,math.radians(.16)); rol=np.radians(.30)*amp*np.sin(np.pi*lang+.2)+getar(.7,math.radians(.22))
# eksposur otomatis: tujuan per tempat, kamera menyusul pelan
def ev_t(p,y): 
    if p[2]>-26.6: return -.35
    if p[1]<3.6 and p[2]>-34.4: return 1.3
    if p[2]>-34.6: return 1.2
    if p[0]<118.1: return 2.3
    return 1.85
ev=np.zeros(N); e=ev_t(raw[0],0)
for n in range(N): g=ev_t(raw[n],0); e+=(g-e)*(1-math.exp(-1/FPS/(.55 if g>e else .35))); ev[n]=e
O=[]; FV=2*math.atan(math.tan(math.radians(66/2)))
for n in range(N):
    cy,sy,cp,sp=math.cos(yaw[n]),math.sin(yaw[n]),math.cos(pit[n]),math.sin(pit[n]); f=np.array([sy*cp,sp,-cy*cp]); z=-f; x=np.cross([0,1,0],z); x/=np.linalg.norm(x); y=np.cross(z,x); c,s=math.cos(rol[n]),math.sin(rol[n]); x,y=x*c+y*s,-x*s+y*c; M=np.eye(4); M[:3,0]=x; M[:3,1]=y; M[:3,2]=z; M[:3,3]=pos[n]; O.append({'m':M.T.flatten().round(5).tolist(),'fov':56,'ev':round(float(ev[n]),3)})
json.dump(O,open('p/pov_jalur.json','w'),separators=(',',':')); print('bingkai',N,'dtk',round(END,1)); json.dump({'t':[round(x,1) for x in T],'pos':[p.tolist() for p in pos[::24]]},open('pov_cek.json','w'))
