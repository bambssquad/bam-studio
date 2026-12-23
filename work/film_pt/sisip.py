# sisip.py : bingkai antara dihitung dari gerakan kamera (aliran optik dua arah), bukan dirender
import cv2,numpy as np
_D=None
def aliran(a,b):
    global _D
    if _D is None: _D=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _D.setFinestScale(0); _D.setPatchSize(8); _D.setPatchStride(3); _D.setGradientDescentIterations(25); _D.setVariationalRefinementIterations(5)
    ga,gb=(cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)) for x in (a,b)); return _D.calc(ga,gb,None)
def sisip(a,b,T=(.5,),fab=None,fba=None):
    H,W=a.shape[:2]; X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); fab=aliran(a,b) if fab is None else fab; fba=aliran(b,a) if fba is None else fba; O=[]
    r=lambda im,f,k: cv2.remap(im,X+f[...,0]*k,Y+f[...,1]*k,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    for t in T:
        # aliran di waktu t didekati dari dua sisi (titik tetap dua putaran)
        fa=fab*t; fb=fba*(1-t)
        ga=fba*t; gb=fab*(1-t)
        ka=cv2.remap(fab,X-fab[...,0]*t,Y-fab[...,1]*t,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); kb=cv2.remap(fba,X-fba[...,0]*(1-t),Y-fba[...,1]*(1-t),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        A=r(a,ka,-t); B=r(b,kb,-(1-t)); a_,b_=A.astype(np.float32),B.astype(np.float32)
        # ragu = dua sisi tidak sepakat: pilih sisi yang alirannya bolak-balik konsisten
        ca=np.linalg.norm(ka+cv2.remap(fba,X+ka[...,0]*(1-t),Y+ka[...,1]*(1-t),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),axis=-1); cb=np.linalg.norm(kb+cv2.remap(fab,X+kb[...,0]*t,Y+kb[...,1]*t,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),axis=-1)
        wa=(1-t)*np.exp(-np.minimum(cv2.GaussianBlur(ca,(0,0),1.5),12)*.9)+1e-4; wb=t*np.exp(-np.minimum(cv2.GaussianBlur(cb,(0,0),1.5),12)*.9)+1e-4; w=(wa/(wa+wb))[...,None]; O.append(np.clip(a_*w+b_*(1-w)+.5,0,255).astype(np.uint8))
    return O
