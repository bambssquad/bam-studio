import cv2,sys,numpy as np
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); f=[cv2.imread(x) for x in sys.argv[4:]]; f=[cv2.resize(i,(w,int(w*i.shape[0]/i.shape[1])),interpolation=cv2.INTER_AREA) for i in f]; f+=[np.zeros_like(f[0])]*((-len(f))%c)
cv2.imwrite(o,np.vstack([np.hstack(f[i:i+c]) for i in range(0,len(f),c)]),[1,84])
