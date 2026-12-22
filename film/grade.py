# grade akhir (levels + bahu + kurva S + sorotan hangat + saturasi). Rumus SAMA dengan gd() di app/src/post.js.
# frame di film/fr selalu tanpa grade (render.py mematikan uGd); comp.py dan hero.sh memakainya di sini.
import numpy as np, cv2, sys
B,WP,KS,SAT=5.,226.,.45,1.16
def curve(v):
    x=np.clip((v-B)/(WP-B),0,1.12); x=np.where(x>.86,.86+(1-np.exp(-(x-.86)/.16))*.16,x); x=np.minimum(x,1); return x+KS*(x-.42)*x*(1-x)*1.6
_y=curve(np.arange(256.)); _L=np.zeros((1,256,3),np.uint8)
for _c,_m in enumerate((-5.,0.,4.)): _L[0,:,_c]=np.clip(_y*255+_m*np.maximum(_y,0)**1.5+.5,0,255)
def grade(im):
    im=cv2.LUT(im,_L); g=cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); return cv2.addWeighted(im,SAT,g,1-SAT,0)
def cube(path,n=33):   # LUT 3D untuk ffmpeg lut3d
    v=np.linspace(0,255,n); y=curve(v); ch=[np.clip(y+m/255*np.maximum(y,0)**1.5,0,1) for m in (4.,0.,-5.)]
    with open(path,'w') as f:
        f.write(f'LUT_3D_SIZE {n}\n')
        for b in range(n):
            for g in range(n):
                for r in range(n):
                    c=np.array([ch[0][r],ch[1][g],ch[2][b]]); l=c@np.array([.299,.587,.114]); c=np.clip(l+(c-l)*SAT,0,1); f.write('%.5f %.5f %.5f\n'%tuple(c))
if __name__=='__main__': cube(sys.argv[1])
