import cv2,numpy as np,sys; sys.path.insert(0,'/home/claude/work_film/rakit'); from jadwal import susun
p,aw,ak,out=sys.argv[1:5]; O,D=susun(); L=list(O); L=L[L.index(aw):L.index(ak)+1]; o0=O[L[0]][0]; w={O[n][0]-o0+int((O[n][1]-O[n][0])*.55):n for n in L}; c=cv2.VideoCapture(p); I=[]; i=0
while c.grab():
    if i in w: _,x=c.retrieve(); I.append(cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA))
    i+=1
print(i,'bingkai; rencana',O[L[-1]][1]-o0)
while len(I)%4: I.append(I[-1]*0)
cv2.imwrite(out,np.vstack([np.hstack(I[q:q+4]) for q in range(0,len(I),4)]),[1,85])
