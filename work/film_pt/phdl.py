import json,urllib.request,os,sys,concurrent.futures as cf
UA={'User-Agent':'bam-studio/1.0'}
def get(u,f):
    os.makedirs(os.path.dirname(f),exist_ok=True)
    if not os.path.exists(f): open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=300).read())
for a in sys.argv[1:]:
    d=json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.polyhaven.com/files/{a}',headers=UA),timeout=60)); g=d['gltf']['1k']['gltf']; J=[(g['url'],f'{a}/{a}.gltf')]+[(v['url'],f'{a}/{k}') for k,v in g['include'].items()]
    with cf.ThreadPoolExecutor(6) as ex: list(ex.map(lambda x:get(*x),J))
    print(a,sum(os.path.getsize(f) for _,f in J)/1e6)
