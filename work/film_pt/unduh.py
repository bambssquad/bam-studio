import json,gzip,urllib.request,os,concurrent.futures as cf
P=json.loads(gzip.decompress(urllib.request.urlopen('https://huggingface.co/datasets/allenai/objaverse/resolve/main/object-paths.json.gz',timeout=200).read()))
R=json.load(open('calon.json')); W='a1fedd42 08c8a89f b8ea5f41 7674a3bd bec38f58 f15205a4 0ca0354c ebbe60dc 0a11d748 98b27f2c c551bd5d 5c0007c0 b0b19560 501c2fa5 004bef02 4a169a5d'.split()
os.makedirs('glb',exist_ok=True)
def g(w):
    r=next(r for r in R if r[0].startswith(w)); f=f'glb/{w}.glb'
    if not os.path.exists(f): urllib.request.urlretrieve('https://huggingface.co/datasets/allenai/objaverse/resolve/main/'+P[r[0]],f)
    return w,r[2],round(os.path.getsize(f)/1e6,1),r[8]
with cf.ThreadPoolExecutor(8) as ex:
    for x in ex.map(g,W): print(x)
