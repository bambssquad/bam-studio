# paket.py <folder dump> <folder keluar> : gabungkan geometri kembar antar adegan jadi satu geo.bin (hemat ukuran kirim)
import sys,json,glob,os,hashlib,shutil
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); H={}; off=0; f=open(O+'/geo.bin','wb'); TX=set(); S={'p':12,'uv':8,'nr':6,'c':4}; asal=0
def put(b):
    global off
    k=hashlib.blake2b(b,digest_size=16).digest()
    if k in H: return H[k]
    f.write(b); H[k]=off; q=off; off+=len(b); p=(4-off%4)%4; f.write(b'\0'*p); off+=p; return q
pju=json.load(open(D+'/pju.json')) if os.path.exists(D+'/pju.json') else []
unit=json.load(open(D+'/unit.json')) if os.path.exists(D+'/unit.json') else []
for j in sorted(glob.glob(D+'/[0-9]*.json')):
    J=json.load(open(j)); B=open(j[:-5]+'.bin','rb').read()[4:]; asal+=len(B)
    for g in J['geo']:
        for k,s in S.items():
            if g[k]>=0: g[k]=put(B[g[k]:g[k]+g['n']*s])
        g['ix']=put(B[g['ix']:g['ix']+g['ni']*4])
    TX|={m[k] for m in J['mat'].values() for k in ('map','nmap','rmap') if m[k]}
    for o in J['obj']: o['o']=put(B[o['o']:o['o']+o['k']*76])
    J['gabung']=1; J['pju']=pju; J['unit']=unit; json.dump(J,open(f'{O}/{os.path.basename(j)}','w'),separators=(',',':'))
f.close(); shutil.copy(D+'/im.json',O); os.makedirs(O+'/tx',exist_ok=True); [shutil.copy(f'{D}/tx/{t}.png',O+'/tx') for t in TX if os.path.exists(f'{D}/tx/{t}.png')]; print('asal %.0f MB -> %.0f MB'%(asal/1e6,off/1e6))
