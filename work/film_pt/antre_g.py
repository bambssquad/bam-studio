# antre_g.py <keluar.json> [adegan..] : daftar tugas laptop: bingkai kunci + peta jarak tiap adegan gudang
import json,sys
K=json.load(open('/home/claude/work_film/pg/kerja_g.json')); T=[]
for n in (sys.argv[2:] or K):
    k=K[n]; g=k['langkah']; b={'jenis':'film','dir':'pg2' if n[:2] in ('21','22','23') else 'pg','n':n,'w':1920,'h':1080,'bingkai':[0,max(k['kunci'])],'langkah':g}; e={**k['env'],'PUSTAKA':'pustaka.blend','HDRI':'pagi.hdr'}
    T.append({**b,'out':'final3/film/'+n,'spp':56,'env':e})
    if n!='20_susur': T.append({**b,'out':'final3/zp/'+n,'spp':1,'z':1,'env':{**e,'ZSAJA':'1'}})
json.dump(T,open(sys.argv[1],'w'),indent=1); print([(t['out'],t['bingkai'],t['langkah']) for t in T])
