# tukar_lod.py <dir dump> <adegan tujuan...> : mobil, motor, truk yang di dump masih versi jauh (kotak) diganti versi rinci dari adegan lain di dump yang sama
import json,sys,os,numpy as np
D=sys.argv[1].rstrip('/')+'/'; G=np.memmap(D+'geo.bin',np.uint8,'r'); arr=lambda o,n,t: np.frombuffer(G[o:o+n*np.dtype(t).itemsize].tobytes(),t)
RINCI=('paint_car','paint_bike','paint_truck','tyre')
def grup(J): # kelompok objek dengan jumlah dan posisi instans yang sama
    H={}
    for i,o in enumerate(J['obj']):
        f=arr(o['o'],o['k']*19,np.float32).reshape(-1,19); H.setdefault((o['k'],tuple(np.round(f[0,12:15],2)),tuple(np.round(f[-1,12:15],2))),[]).append(i)
    return H
S=[(n,json.load(open(D+n))) for n in sorted(os.listdir(D)) if n[:2].isdigit() and n.endswith('.json') and '_jalur' not in n and '_barang' not in n]
B={}
for n,J in S:
    for k,I in grup(J).items():
        if any(J['mat'][J['obj'][i]['m']]['name'] in RINCI for i in I): t=sum(J['geo'][J['obj'][i]['g']]['ni'] for i in I); (k not in B or t>B[k][0]) and B.__setitem__(k,(t,n,I))
JS=dict(S)
for n in sys.argv[2:]:
    J=JS[n+'.json']; H=grup(J); buang=set(); baru=[]; c=0; GG={}
    for k,I in H.items():
        if k not in B or B[k][1]==n+'.json' or sum(J['geo'][J['obj'][i]['g']]['ni'] for i in I)>=B[k][0]*.7: continue
        if any(J['mat'][J['obj'][i]['m']]['name'] for i in I): continue
        Q=JS[B[k][1]]; buang|=set(I); c+=k[0]
        for i in B[k][2]:
            o=dict(Q['obj'][i]); kg=(B[k][1],o['g']); kg in GG or (J['geo'].append(Q['geo'][o['g']]),GG.__setitem__(kg,len(J['geo'])-1)); o['g']=GG[kg]; m='x'+str(o['m']); J['mat'].setdefault(m,Q['mat'][o['m']]); o['m']=m; baru.append(o)
    J['obj']=[o for i,o in enumerate(J['obj']) if i not in buang]+baru; json.dump(J,open(D+n+'.json','w'),separators=(',',':')); print(n,'kendaraan diganti',c,'objek',len(baru))
