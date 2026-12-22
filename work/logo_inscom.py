"""Logo INScom hasil trace (potrace) dari logo resmi inscom.co.id -> path vektor matplotlib / DXF."""
import json, os
import numpy as np
from matplotlib.path import Path
from matplotlib.patches import PathPatch
HERE=os.path.dirname(os.path.abspath(__file__)); JS=os.path.join(HERE,'logo','inscom_paths.json')
COL={'blue':'#0093dd','orange':'#e67817'}
def _build():
    from svgelements import SVG, Path as SPath, Move, Close
    out={}
    for nm in ('blue','orange'):
        svg=SVG.parse(os.path.join(HERE,'logo',f'{nm}.svg'),reify=True); rings=[]
        for el in svg.elements():
            if not isinstance(el,SPath): continue
            cur=[]
            for seg in el:
                if isinstance(seg,Move):
                    if len(cur)>2: rings.append(cur)
                    cur=[(seg.end.x,seg.end.y)]
                elif isinstance(seg,Close):
                    if len(cur)>2: rings.append(cur)
                    cur=[]
                else:
                    n=max(2,int(seg.length()/6)) if hasattr(seg,'length') else 2
                    for t in np.linspace(0,1,n)[1:]:
                        p=seg.point(t); cur.append((p.x,p.y))
            if len(cur)>2: rings.append(cur)
        out[nm]=[[ (round(x,2),round(y,2)) for x,y in r] for r in rings]
    allp=np.array([p for v in out.values() for r in v for p in r])
    x0,y0=allp.min(0); x1,y1=allp.max(0)
    norm={k:[[((x-x0)/(x1-x0),(y1-y)/(x1-x0)) for x,y in r] for r in v] for k,v in out.items()}   # lebar=1, y ke atas
    json.dump(dict(aspect=(y1-y0)/(x1-x0),paths=norm),open(JS,'w'))
def load():
    if not os.path.exists(JS): _build()
    return json.load(open(JS))
def draw(ax,x,y,w,z=12,mono=None):
    """gambar logo, pojok kiri-bawah (x,y), lebar w (satuan sumbu)."""
    d=load(); asp=d['aspect']
    for nm,rings in d['paths'].items():
        verts=[];codes=[]
        for r in rings:
            pts=[(x+px*w,y+py*w) for px,py in r]
            verts+=pts+[pts[0]]; codes+=[Path.MOVETO]+[Path.LINETO]*(len(pts)-1)+[Path.CLOSEPOLY]
        ax.add_patch(PathPatch(Path(verts,codes),fc=mono or COL[nm],ec='none',lw=0,zorder=z))
    return w*asp
