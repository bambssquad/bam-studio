# uji_g.py <antre.json> <folder> adegan:bingkai,bingkai ... : sisipkan bingkai uji di depan antrean
import json,sys
K=json.load(open('/home/claude/work_film/pg/kerja_g.json')); q=json.load(open(sys.argv[1])); T=[]
for a in sys.argv[3:]:
    n,f=a.split(':'); k=K[n]
    for i in f.split(','): T.append({'jenis':'film','dir':'pg2' if n[:2] in ('21','22','23') else 'pg','n':n,'out':sys.argv[2]+'/'+n,'w':1920,'h':1080,'spp':32,'bingkai':[int(i),int(i)],'env':{**k['env'],'PUSTAKA':'pustaka.blend','HDRI':'pagi.hdr'},'langkah':1})
json.dump(T+q,open(sys.argv[1],'w'),indent=1); print(len(T),'uji')
