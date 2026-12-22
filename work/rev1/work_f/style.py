"""Gaya gambar teknik: hierarki garis (pen) + hatch material (clip ke poligon). Satuan plot = meter = mm @1:1000."""
import re, math
import numpy as np
from matplotlib.collections import LineCollection, PatchCollection
from matplotlib.patches import Polygon as MPoly, Circle, PathPatch
from matplotlib.path import Path

MM = 72/25.4          # mm -> pt
PEN = dict(xx=0.70*MM, b=0.50*MM, m=0.35*MM, s=0.25*MM, f=0.18*MM, h=0.13*MM, hh=0.09*MM)
INK = '#000000'; HAT = '#3a3a3a'; LIGHT = '#8a8a8a'

def _clip(ax, pts, lw=0, ec='none', fc='none', z=1):
    if isinstance(pts, Path): p = PathPatch(pts, fc=fc, ec=ec, lw=lw, zorder=z)
    else: p = MPoly(pts, closed=True, fc=fc, ec=ec, lw=lw, zorder=z)
    ax.add_patch(p); return p

def _bbox(pts):
    a = np.array(pts.vertices if isinstance(pts, Path) else pts); return a[:,0].min(), a[:,1].min(), a[:,0].max(), a[:,1].max()

def holed(g, f):
    """shapely Polygon (dg lubang) -> matplotlib Path; f = transform (u,v)->(x,y)."""
    from shapely.geometry.polygon import orient
    g = orient(g, 1.0); verts=[]; codes=[]
    rings = [g.exterior] + list(g.interiors)
    for r in rings:
        pts = [f(*c) for c in r.coords]
        verts += pts; codes += [Path.MOVETO]+[Path.LINETO]*(len(pts)-2)+[Path.CLOSEPOLY]
    return Path(verts, codes)

def lines(ax, pts, angle=0, sp=1.0, lw=PEN['hh'], c=HAT, z=2, dash=None):
    clip = _clip(ax, pts, z=z)
    x0,y0,x1,y1 = _bbox(pts); cx,cy = (x0+x1)/2,(y0+y1)/2; R = math.hypot(x1-x0,y1-y0)/2+sp
    t = math.radians(angle); d = np.array([math.cos(t), math.sin(t)]); n = np.array([-d[1], d[0]])
    segs = [[(cx+n[0]*k-d[0]*R, cy+n[1]*k-d[1]*R), (cx+n[0]*k+d[0]*R, cy+n[1]*k+d[1]*R)] for k in np.arange(-R, R, sp)]
    lc = LineCollection(segs, lw=lw, colors=c, zorder=z, linestyles=dash or 'solid'); lc.set_clip_path(clip); ax.add_collection(lc)

def concrete(ax, pts, sp=2.6, seed=1, z=2, c=None):
    """AR-CONC: titik + segitiga kecil acak."""
    clip = _clip(ax, pts, z=z); rng = np.random.default_rng(seed)
    x0,y0,x1,y1 = _bbox(pts); segs=[]; dots=[]
    for x in np.arange(x0, x1, sp):
        for y in np.arange(y0, y1, sp):
            px, py = x+rng.uniform(0,sp), y+rng.uniform(0,sp)
            if rng.random() < 0.22:
                s = rng.uniform(0.22, 0.38); a = rng.uniform(0, 2*math.pi)
                tri = [(px+s*math.cos(a+k*2.1), py+s*math.sin(a+k*2.1)) for k in range(3)]
                segs += [[tri[0],tri[1]],[tri[1],tri[2]],[tri[2],tri[0]]]
            else:
                dots.append((px,py))
                if rng.random()<0.5: dots.append((px+rng.uniform(-.6,.6), py+rng.uniform(-.6,.6)))
    lc = LineCollection(segs, lw=PEN['hh'], colors=c or HAT, zorder=z); lc.set_clip_path(clip); ax.add_collection(lc)
    if dots:
        d = np.array(dots); sc = ax.scatter(d[:,0], d[:,1], s=0.18, c=c or HAT, lw=0, zorder=z); sc.set_clip_path(clip)

def stipple(ax, pts, sp=0.9, s=0.12, seed=2, z=2, c=HAT):
    clip = _clip(ax, pts, z=z); rng = np.random.default_rng(seed)
    x0,y0,x1,y1 = _bbox(pts)
    n = int((x1-x0)*(y1-y0)/(sp*sp)); d = np.c_[rng.uniform(x0,x1,n), rng.uniform(y0,y1,n)]
    sc = ax.scatter(d[:,0], d[:,1], s=s, c=c, lw=0, zorder=z); sc.set_clip_path(clip)

def grass(ax, pts, sp=3.2, seed=3, z=2, c=None):
    """Rumput: tuft 3 garis pendek."""
    clip = _clip(ax, pts, z=z); rng = np.random.default_rng(seed)
    x0,y0,x1,y1 = _bbox(pts); segs=[]
    for x in np.arange(x0, x1, sp):
        for y in np.arange(y0, y1, sp):
            px, py = x+rng.uniform(0,sp*.8), y+rng.uniform(0,sp*.8)
            for a,l in [(-38,.5),(-13,.55),(13,.55),(38,.5)]:
                t = math.radians(90+a); segs.append([(px,py),(px+l*math.cos(t), py+l*math.sin(t))])
            segs.append([(px-.45,py),(px+.45,py)])
    lc = LineCollection(segs, lw=PEN['hh'], colors=c or HAT, zorder=z); lc.set_clip_path(clip); ax.add_collection(lc)

def paving(ax, pts, w=1.0, h=0.5, z=2, c=None):
    """Paving block: pola bata selang-seling."""
    clip = _clip(ax, pts, z=z); x0,y0,x1,y1 = _bbox(pts); segs=[]
    j=0
    for y in np.arange(y0, y1+h, h):
        segs.append([(x0,y),(x1,y)]); off = (w/2)*(j%2)
        for x in np.arange(x0-off, x1, w): segs.append([(x,y),(x,y+h)])
        j+=1
    lc = LineCollection(segs, lw=PEN['hh']*0.8, colors=c or LIGHT, zorder=z); lc.set_clip_path(clip); ax.add_collection(lc)

def water(ax, pts, sp=1.6, z=2, vertical=True, c=None):
    clip = _clip(ax, pts, z=z); x0,y0,x1,y1 = _bbox(pts); segs=[]
    if vertical:
        for x in np.arange(x0+sp/2, x1, sp):
            ys = np.arange(y0, y1, 0.5); xs = x+0.22*np.sin(ys*1.3+x)
            segs.append(np.c_[xs, ys])
    lc = LineCollection(segs, lw=PEN['hh'], colors=c or HAT, zorder=z); lc.set_clip_path(clip); ax.add_collection(lc)

def tree(ax, x, y, r=2.6, z=6, seed=0):
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2*math.pi, 19); rr = r*(1+0.08*np.sin(a*5+seed))
    ax.add_patch(MPoly(np.c_[x+rr*np.cos(a), y+rr*np.sin(a)], closed=True, fc='white', ec=INK, lw=PEN['h'], zorder=z))
    segs=[[(x,y),(x+0.62*r*math.cos(t), y+0.62*r*math.sin(t))] for t in np.linspace(0,2*math.pi,7)[:-1]+rng.uniform(0,1)]
    ax.add_collection(LineCollection(segs, lw=PEN['hh'], colors=INK, zorder=z+0.1))
    ax.add_patch(Circle((x,y), 0.18, fc=INK, ec='none', zorder=z+0.2))

def shadow(ax, pts, dx=1.8, dy=-1.8, z=3, fc='#c9c9c9'):
    p = np.array(pts); s = p+[dx,dy]
    ax.add_patch(MPoly(s, closed=True, fc=fc, ec='none', zorder=z))

# ---- logo SAP (trace vektor 692x165) ----
SAP_D = open('/home/claude/work_f/assets/sap-logo.svg').read()
SAP_SUBS = [[tuple(map(float,p)) for p in re.findall(r'(-?\d+\.?\d*)\s+(-?\d+\.?\d*)', s)]
            for s in re.search(r' d="([^"]+)"', SAP_D).group(1).split('Z') if s.strip()]
def logo(ax, x, y, w, color=INK, z=10):
    """gambar logo dg kiri-bawah di (x,y), lebar w (satuan axes)."""
    k = w/692.0; verts=[]; codes=[]
    for sub in SAP_SUBS:
        pts = [(x+px*k, y+(165-py)*k) for px,py in sub]
        verts += pts+[pts[0]]; codes += [Path.MOVETO]+[Path.LINETO]*(len(pts)-1)+[Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), fc=color, ec='none', zorder=z))
    return 165*k

def grassblock(ax, pts, sp=1.4, z=2, seed=4):
    """Grass block / paving rumput: grid beton + rumput di lubang."""
    clip = _clip(ax, pts, z=z); x0,y0,x1,y1 = _bbox(pts); segs=[]
    for x in np.arange(x0, x1, sp): segs.append([(x,y0),(x,y1)])
    for y in np.arange(y0, y1, sp): segs.append([(x0,y),(x1,y)])
    lc = LineCollection(segs, lw=PEN['hh'], colors=LIGHT, zorder=z); lc.set_clip_path(clip); ax.add_collection(lc)
    rng = np.random.default_rng(seed); gs=[]
    for x in np.arange(x0+sp/2, x1, sp*2):
        for y in np.arange(y0+sp/2, y1, sp*2):
            gs += [[(x-.25,y-.2),(x,y+.25)],[(x,y+.25),(x+.25,y-.2)]]
    lc = LineCollection(gs, lw=PEN['hh'], colors=HAT, zorder=z); lc.set_clip_path(clip); ax.add_collection(lc)
