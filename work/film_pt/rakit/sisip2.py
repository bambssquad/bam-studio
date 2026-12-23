# sisip2.py : bingkai antara dari dua bingkai render + jalur kamera. Putaran kamera diluruskan persis (homografi), sisanya (geser) dihitung aliran optik.
import cv2,numpy as np
_D=None; RAGU=0.
def _dis():
    global _D
    if _D is None: _D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _D.setFinestScale(0); _D.setPatchSize(8); _D.setPatchStride(3); _D.setGradientDescentIterations(25); _D.setVariationalRefinementIterations(5)
    return _D
def abu(x): return cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY))
def kam(j,H): m=np.array(j['m'],float).reshape(4,4).T; return m[:3,:3],(H/2)/np.tan(np.radians(j['fov'])/2)
def putar(im,ja,jt,W,H): # gambar dari arah ja dilihat dari arah jt (posisi sama)
    Ra,fa=kam(ja,H); Rt,ft=kam(jt,H); F=np.diag([1.,-1,-1]) # kamera three.js melihat ke -z, y ke atas
    K=lambda f:np.array([[f,0,W/2-.5],[0,f,H/2-.5],[0,0,1]]); M=K(ft)@F@Rt.T@Ra@F@np.linalg.inv(K(fa))
    o=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); a=cv2.warpPerspective(np.full((H,W),255,np.uint8),M,(W,H),flags=cv2.INTER_LINEAR,borderValue=0); return o,cv2.erode(a,np.ones((5,5),np.uint8)).astype(np.float32)/255
def satu(a,b,ja,jb,jt,t):
    H,W=a.shape[:2]; X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); A0,ma=putar(a,ja,jt,W,H); B0,mb=putar(b,jb,jt,W,H)
    # daerah luar bingkai diisi dari sisi lain supaya aliran tidak tertarik tepi
    A1=(A0*ma[...,None]+B0*(1-ma[...,None])).astype(np.uint8); B1=(B0*mb[...,None]+A0*(1-mb[...,None])).astype(np.uint8); ga,gb=abu(A1),abu(B1); fab=_dis().calc(ga,gb,None); fba=_dis().calc(gb,ga,None)
    s=lambda f,k,m=cv2.INTER_LINEAR: cv2.remap(f,X+k[...,0],Y+k[...,1],m,borderMode=cv2.BORDER_REPLICATE)
    ka=fab.copy(); kb=fba.copy()
    for _ in range(3): ka=s(fab,-ka*t); kb=s(fba,-kb*(1-t))
    A=s(A1,-ka*t,cv2.INTER_CUBIC).astype(np.float32); B=s(B1,-kb*(1-t),cv2.INTER_CUBIC).astype(np.float32); va=s(ma,-ka*t); vb=s(mb,-kb*(1-t))
    ca=np.linalg.norm(ka+s(fba,ka*(1-t)),axis=-1); cb=np.linalg.norm(kb+s(fab,kb*t),axis=-1); G=lambda c:cv2.GaussianBlur(c,(0,0),1.5)
    wa=(1-t)*np.exp(-np.minimum(G(ca),12)*.9)*va+1e-4*(va+.01); wb=t*np.exp(-np.minimum(G(cb),12)*.9)*vb+1e-4*(vb+.01); w=(wa/(wa+wb))[...,None]
    # ragu: kedua sisi sama-sama tidak konsisten dan gambarnya berbeda -> bingkai ini lebih baik dirender asli
    yk=np.maximum(np.exp(-np.minimum(G(ca),12)*.9)*va,np.exp(-np.minimum(G(cb),12)*.9)*vb); bd=np.abs(A-B).max(2)*(yk<.12); global RAGU; RAGU=float(cv2.blur(bd,(W//13,W//13)).max())
    return np.clip(A*w+B*(1-w)+.5,0,255).astype(np.uint8)
def sisip(a,b,J,i,j): return [satu(a,b,J[i],J[j],J[q],(q-i)/(j-i)) for q in range(i+1,j)]
