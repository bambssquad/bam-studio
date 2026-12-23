import cv2,numpy as np,sys
p,n,kol=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
c=cv2.VideoCapture(p); N=int(c.get(7)); I=[]; w=set(int((k+.5)*N/n) for k in range(n)); i=0
while True:
    ok=c.grab()
    if not ok: break
    if i in w: _,x=c.retrieve(); I.append(cv2.resize(x,(800,450),interpolation=cv2.INTER_AREA))
    i+=1
while len(I)%kol: I.append(I[-1]*0)
cv2.imwrite(sys.argv[4],np.vstack([np.hstack(I[q:q+kol]) for q in range(0,len(I),kol)]),[1,86]); print(i)
