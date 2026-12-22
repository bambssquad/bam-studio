"""Tag layer CAD untuk artist matplotlib (gid) + penanda hatch (HATCHSPEC) untuk ekspor DXF.
Import SEBELUM menggambar. Tidak mengubah tampilan PDF."""
import contextlib, functools, inspect, json
import matplotlib.axes as MA
from matplotlib.patches import Polygon as MPoly, PathPatch
from matplotlib.path import Path

STACK = ['0']
SKIP = 'HATCHSKIP'
def cur(): return STACK[-1]
def base():
    for n in reversed(STACK):
        if n != SKIP: return n
    return '0'

@contextlib.contextmanager
def layer(n):
    STACK.append(n)
    try: yield
    finally: STACK.pop()

def on(name):
    def deco(fn):
        @functools.wraps(fn)
        def f(*a, **k):
            with layer(name): return fn(*a, **k)
        return f
    return deco

def _tag(r):
    for art in (r if isinstance(r, (list, tuple)) else [r]):
        if hasattr(art, 'get_gid') and art.get_gid() is None: art.set_gid(cur())
    return r

if not getattr(MA.Axes, '_cad_patched', False):
    for _m in ('add_patch', 'add_line', 'add_collection', 'add_artist', 'add_image', '_add_text', 'add_table'):
        _o = getattr(MA.Axes, _m)
        def _mk(o):
            def f(self, *a, **k): return _tag(o(self, *a, **k))
            return f
        setattr(MA.Axes, _m, _mk(_o))
    MA.Axes._cad_patched = True

def spec_patch(ax, pts, spec, z):
    """patch tak terlihat pembawa definisi hatch (boundary + pola)."""
    if isinstance(pts, Path): p = PathPatch(pts, fill=False, ec='none', lw=0, zorder=z)
    else: p = MPoly(pts, closed=True, fill=False, ec='none', lw=0, zorder=z)
    ax.add_patch(p); p.set_gid('HATCHSPEC' + json.dumps(spec)); return p

def hatchwrap(fn, specf, axf, zdef=2):
    """bungkus fungsi hatch: isi aslinya ditandai HATCHSKIP (tetap di PDF), + 1 HATCHSPEC untuk DXF."""
    sig = inspect.signature(fn)
    @functools.wraps(fn)
    def f(*a, **k):
        b = sig.bind(*a, **k); b.apply_defaults(); A = b.arguments
        with layer(SKIP): r = fn(*a, **k)
        sp = specf(A); sp.setdefault('layer', 'HATCH'); sp['host'] = base()
        spec_patch(axf(A), A.get('pts', A.get('P')), sp, A.get('z', zdef))
        return r
    return f

def wrap_style(S):
    if getattr(S, '_cad_wrapped', False): return
    ax_ = lambda A: A['ax']
    W = {
        'lines':     lambda A: dict(layer='HATCH-ARSIR', pat='USER', angle=A['angle'], sp=A['sp'], c=A['c'], dash=bool(A.get('dash'))),
        'concrete':  lambda A: dict(layer='HATCH-BETON', pat='AR-CONC', sp=A['sp'], c=A['c'] or S.HAT),
        'stipple':   lambda A: dict(layer='HATCH-PASIR', pat='AR-SAND', sp=A['sp'], c=A['c']),
        'grass':     lambda A: dict(layer='HATCH-RUMPUT', pat='GRASS', sp=A['sp'], c=A['c'] or S.HAT),
        'paving':    lambda A: dict(layer='HATCH-PAVING', pat='BRICK', sp=A['h'], c=A['c'] or S.LIGHT),
        'water':     lambda A: dict(layer='HATCH-AIR', pat='USER', angle=90, sp=A['sp'], c=A['c'] or S.HAT),
        'grassblock':lambda A: dict(layer='HATCH-GRASSBLOCK', pat='NET', sp=A['sp'], c=S.LIGHT),
    }
    for n, sf in W.items(): setattr(S, n, hatchwrap(getattr(S, n), sf, ax_))
    S.tree = on('POHON')(S.tree); S.shadow = on('HATCH-BAYANGAN')(S.shadow)
    S._cad_wrapped = True
