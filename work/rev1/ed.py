# ed.py: penggantian teks presisi. pakai: from ed import R
import sys
def R(path, pairs):
    s=open(path).read()
    for i,(a,b) in enumerate(pairs):
        n=s.count(a)
        if n!=1: print(f'!! {path} #{i}: cocok {n}x: {a[:90]!r}'); sys.exit(1)
        s=s.replace(a,b)
    open(path,'w').write(s); print('ok',path,len(pairs))
