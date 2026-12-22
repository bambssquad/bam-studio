"""Ekspor figure matplotlib -> DXF R2018 (mm kertas 1:1) dengan layer CAD.
- gid artist (cadlayer) -> layer; HATCHSPEC -> entitas HATCH asli (pola AutoCAD), isi hatch asli dilewati.
- Painter -> planar: geometri yang tertutup isian/hatch di atasnya dipotong; hatch tidak saling tumpang.
- Teks = MTEXT di urutan paling atas, hatch dilubangi di bawah teks, teks ber-bbox diberi background mask."""
import os, math, json, numpy as np
import ezdxf
from ezdxf import colors as ezc
from ezdxf.enums import MTextEntityAlignment as MA
import matplotlib.colors as mcol
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.text import Text
from matplotlib.collections import PathCollection, LineCollection, PatchCollection, PolyCollection, Collection
from matplotlib.image import AxesImage
from shapely.geometry import LineString, Polygon, MultiPolygon, box, Point
from shapely.validation import make_valid
from shapely.ops import unary_union
from shapely.strtree import STRtree
from shapely.prepared import prep

LW=[0,5,9,13,15,18,20,25,30,35,40,50,53,60,70,80,90,100,106,120,140,158,200,211]
def _lw(pt): mm=pt*0.3528*100; return min(LW,key=lambda v:abs(v-mm))
def _rgb(c):
    r,g,b,a=mcol.to_rgba(c); return (int(r*255),int(g*255),int(b*255)),a
def _white(rgb): return min(rgb)>=245
def _polys(g):
    if g is None or g.is_empty: return []
    if g.geom_type=='Polygon': return [g]
    return [x for x in getattr(g,'geoms',[]) for x in _polys(x)]
def _lines(g):
    if g is None or g.is_empty: return []
    if g.geom_type in ('LineString','LinearRing'): return [g]
    return [x for x in getattr(g,'geoms',[]) for x in _lines(x)]

PAT_UNIT={'AR-CONC':190.0,'AR-SAND':40.0,'GRASS':25.4,'BRICK':6.35,'NET':3.175,'EARTH':12.7,'GRAVEL':300.0,'ANSI31':3.175}

class Exp:
    def __init__(s,fig):
        s.fig=fig; s.k=25.4/fig.dpi
        s.doc=ezdxf.new('R2018',setup=True); s.doc.units=ezdxf.units.MM
        s.doc.header['$INSUNITS']=4; s.doc.header['$MEASUREMENT']=1
        st=s.doc.styles.get('Standard'); st.dxf.font='arial.ttf'
        s.doc.styles.add('BOLD',font='arialbd.ttf')
        s.msp=s.doc.modelspace(); s.items=[]; s.idx=0; s.renderer=fig.canvas.get_renderer()
        s.n=dict(line=0,fill=0,hatch=0,text=0,pt=0)
    # ---------- util ----------
    def mm(s,P): return np.asarray(P,float)*s.k
    def layer(s,name,color=7):
        if name not in s.doc.layers: s.doc.layers.add(name,color=color)
        return name
    def clipgeom(s,art):
        g=None
        if not art.get_clip_on(): return None
        cb=art.get_clip_box()
        if cb is not None: g=box(cb.x0*s.k,cb.y0*s.k,cb.x1*s.k,cb.y1*s.k)
        cp=art.get_clip_path()
        if cp is not None:
            path,tr=cp.get_transformed_path_and_affine(); pg=s.pathpoly(path,tr)
            if pg is not None: g=pg if g is None else g.intersection(pg)
        return g
    def pathpoly(s,path,tr):
        rings=[s.mm(p) for p in path.to_polygons(transform=tr)]
        g=None
        for r in rings:
            if len(r)<3: continue
            try: pg=make_valid(Polygon(r))
            except Exception: continue
            g=pg if g is None else g.symmetric_difference(pg)
        return g
    def gid(s,a):
        g=a.get_gid(); return g if g else '0'
    def add(s,kind,**kw):
        kw['kind']=kind; kw['i']=s.idx; s.idx+=1; s.items.append(kw)
    # ---------- kumpul ----------
    def do_line(s,a):
        xy=a.get_xydata()
        if len(xy)<2 or a.get_linestyle() in ('None',' ',''): return
        P=s.mm(a.get_transform().transform(xy)); P=P[np.isfinite(P).all(1)]
        if len(P)<2: return
        g=LineString(P); c=s.clipgeom(a)
        if c is not None: g=g.intersection(c)
        s.add('line',g=g,gid=s.gid(a),color=a.get_color(),lw=a.get_linewidth(),ls=a.get_linestyle())
    def do_patch(s,a,axclip=None):
        gid=s.gid(a)
        if gid.startswith('HATCHSPEC'):
            spec=json.loads(gid[9:]); tr=a.get_transform(); pg=s.pathpoly(a.get_path(),tr)
            c=s.clipgeom(a)
            if pg is not None and c is not None: pg=pg.intersection(c)
            A=tr.transform([(0,0),(1,0),(0,1)]); sc=math.sqrt(abs((A[1][0]-A[0][0])*(A[2][1]-A[0][1])-(A[1][1]-A[0][1])*(A[2][0]-A[0][0])))*s.k
            s.add('hatch',g=pg,spec=spec,scale=sc,gid=spec.get('layer','HATCH'),opaque=bool(spec.get('opaque')))
            return
        if gid==ezSKIP: return
        tr=a.get_transform(); clip=s.clipgeom(a)
        if axclip is not None:
            bb=axclip.bbox; g_=box(bb.x0*s.k,bb.y0*s.k,bb.x1*s.k,bb.y1*s.k); clip=g_ if clip is None else clip.intersection(g_)
        fc=a.get_facecolor(); ec=a.get_edgecolor(); lw=a.get_linewidth()
        frgb,fa=_rgb(fc); ergb,ea=_rgb(ec)
        if a.get_fill() and fa>0.05:
            pg=s.pathpoly(a.get_path(),tr)
            if pg is not None:
                if clip is not None: pg=pg.intersection(clip)
                s.add('fill',g=pg,gid=gid,rgb=frgb,white=_white(frgb))
        if ea>0.05 and lw>0:
            for P in [s.mm(p) for p in a.get_path().to_polygons(transform=tr,closed_only=False)]:
                if len(P)<2: continue
                closed=a.get_fill() or np.allclose(P[0],P[-1])
                if closed and not np.allclose(P[0],P[-1]): P=np.vstack([P,P[:1]])
                g=LineString(P)
                if clip is not None: g=g.intersection(clip)
                s.add('line',g=g,gid=gid,color=ec,lw=lw,ls=a.get_linestyle())
    def do_coll(s,a):
        gid=s.gid(a)
        if gid==ezSKIP: return
        clip=s.clipgeom(a)
        if isinstance(a,PathCollection) and a.get_offsets().shape[0]>=1 and len(a.get_paths())==1:
            offs=s.mm(a.get_offset_transform().transform(a.get_offsets())); fc=a.get_facecolor()
            rgb,_=_rgb(fc[0] if len(fc) else '#555'); pc=prep(clip) if clip is not None else None
            pts=[tuple(o) for o in offs if pc is None or pc.contains(Point(o))]
            s.add('pts',pts=pts,gid=gid,rgb=rgb); return
        tr=a.get_transform(); paths=a.get_paths(); ecs=a.get_edgecolor(); lws=a.get_linewidths(); fcs=a.get_facecolor(); lss=a.get_linestyle()
        for i,p in enumerate(paths):
            ec=ecs[i%len(ecs)] if len(ecs) else '#000'; lw=lws[i%len(lws)] if len(lws) else 0.3
            if len(fcs) and not isinstance(a,LineCollection):
                rgb,fa=_rgb(fcs[i%len(fcs)])
                if fa>0.05:
                    pg=s.pathpoly(p,tr)
                    if pg is not None:
                        if clip is not None: pg=pg.intersection(clip)
                        s.add('fill',g=pg,gid=gid,rgb=rgb,white=_white(rgb))
            if _rgb(ec)[1]>0.05 and lw>0:
                for P in [s.mm(q) for q in p.to_polygons(transform=tr,closed_only=False)]:
                    if len(P)<2: continue
                    g=LineString(P)
                    if clip is not None: g=g.intersection(clip)
                    s.add('line',g=g,gid=gid,color=ec,lw=lw,ls='-' if (not lss or lss[i%len(lss)][1] is None) else '--')
    def do_text(s,a):
        t=a.get_text()
        if not t.strip() or not a.get_visible(): return
        x,y=a.get_transform().transform(a.get_position())
        axx=getattr(a,'axes',None)
        if axx is not None:
            bb=axx.bbox
            if not (bb.x0-3<=x<=bb.x1+3 and bb.y0-3<=y<=bb.y1+3): return
        try:
            e=a.get_window_extent(s.renderer); bx=box(e.x0*s.k-0.35,e.y0*s.k-0.35,e.x1*s.k+0.35,e.y1*s.k+0.35)
        except Exception: bx=None
        s.add('text',x=x*s.k,y=y*s.k,t=t,h=a.get_fontsize()*25.4/72*0.72,rot=a.get_rotation(),color=a.get_color(),
              ha=a.get_horizontalalignment(),va=a.get_verticalalignment(),ls=a.get_linespacing(),bbox=bx,
              mask=a.get_bbox_patch() is not None,gid=s.gid(a),weight=a.get_fontweight())
    def walk(s,artist):
        for c in sorted(artist.get_children(),key=lambda c:c.get_zorder()):
            if not c.get_visible(): continue
            try:
                if isinstance(c,Line2D):
                    if s.gid(c)!=ezSKIP: s.do_line(c)
                elif isinstance(c,Text):
                    s.do_text(c)
                    if getattr(c,'arrow_patch',None) is not None: s.do_patch(c.arrow_patch,axclip=getattr(c,'axes',None))
                elif isinstance(c,AxesImage): pass
                elif isinstance(c,Collection): s.do_coll(c)
                elif isinstance(c,Patch):
                    if c is getattr(artist,'patch',None): continue
                    s.do_patch(c)
                elif hasattr(c,'get_children') and c.get_children(): s.walk(c)
            except Exception as ex: print('skip',type(c).__name__,ex)
    # ---------- tulis ----------
    def L(s,kind,gid):
        if kind=='text':
            if gid=='KOP': return s.layer('KOP-TEKS')
            if gid.startswith('SIM'): return s.layer('SIM-TEKS',4)
            if gid=='DIMENSI': return s.layer('DIMENSI-TEKS',3)
            return s.layer('TEKS')
        if kind in ('fill',):
            if gid.startswith(('HATCH','SIM','KOP')): return s.layer(gid if gid.startswith('HATCH') else gid,8)
            return s.layer('HATCH-ISIAN',9)
        if kind=='hatch': return s.layer(gid,8)
        if kind=='pts': return s.layer('HATCH-TITIK',8)
        if gid in ('0',''): return s.layer('A-GARIS')
        return s.layer(gid, 4 if gid.startswith('SIM') else 3 if gid=='DIMENSI' else 7)
    def finish(s):
        it=s.items
        # occluder: isian opak & region hatch (beserta urutan gambar)
        occ=[(o['i'],g) for o in it if o['kind'] in ('fill','hatch') and (o['kind']=='fill' or True)
             for g in _polys(o['g'])]
        geoms=[g for _,g in occ]; ords=np.array([i for i,_ in occ]); tree=STRtree(geoms) if geoms else None
        tbox=[o['bbox'] for o in it if o['kind']=='text' and o['bbox'] is not None]
        ttree=STRtree(tbox) if tbox else None
        def above(g,i,only_fill=False):
            if tree is None or g is None or g.is_empty: return None
            idx=[j for j in tree.query(g,predicate='intersects') if ords[j]>i]
            if only_fill: idx=[j for j in idx if s._opq[ords[j]]]
            if not idx: return None
            return unary_union([geoms[j] for j in idx])
        s._opq={o['i']:(o['kind']=='fill' or (o['kind']=='hatch' and (o['opaque'] or o['spec'].get('bg')))) for o in it}
        fills=[o for o in it if o['kind']=='fill' and not o['white']]
        # isian: dipotong isian/hatch di atasnya
        for o in it:
            if o['kind']=='fill' and not o['white']:
                g=o['g']; u=above(g,o['i'])
                if u is not None: g=g.difference(u)
                for pg in _polys(g):
                    if pg.area<0.02: continue
                    h=s.msp.add_hatch(dxfattribs={'layer':(s.layer('A-ISIAN-HITAM') if max(o['rgb'])<80 and not o['gid'].startswith('KOP') else s.L('fill',o['gid'])),'true_color':ezc.rgb2int(o['rgb'])})
                    h.set_solid_fill(rgb=o['rgb']); s._paths(h,pg); s.n['fill']+=1
        # hatch pola: dipotong isian/hatch di atasnya + dilubangi teks; bg = isian terbesar di bawahnya
        for o in it:
            if o['kind']!='hatch' or o['g'] is None: continue
            g=o['g']; u=above(g,o['i'])
            if u is not None: g=g.difference(u)
            if ttree is not None:
                tb=[tbox[j] for j in ttree.query(g)]
                if tb: g=g.difference(unary_union(tb))
            sp=o['spec']; bg=sp.get('bg')
            if not bg and o['g'] is not None and o['g'].area>0:
                best=None; ba=0
                for f in fills:
                    if f['i']<o['i'] and f['g'] is not None and f['g'].intersects(o['g']):
                        a_=f['g'].intersection(o['g']).area
                        if a_>ba: ba,best=a_,f
                if best is not None and ba>0.5*o['g'].area: bg='#%02x%02x%02x'%best['rgb']
            for pg in _polys(g):
                if pg.area<0.05: continue
                h=s.msp.add_hatch(dxfattribs={'layer':s.L('hatch',o['gid'])})
                rgb,_=_rgb(sp.get('c','#3a3a3a')); h.dxf.true_color=ezc.rgb2int(rgb)
                s._pattern(h,sp,o['scale']); s._paths(h,pg)
                if bg: h.bgcolor=_rgb(bg)[0]
                s.n['hatch']+=1
        # garis: dipotong isian/hatch opak di atasnya
        for o in it:
            if o['kind']!='line': continue
            g=o['g']
            if g is None or g.is_empty: continue
            u=above(g,o['i'],only_fill=True)
            if u is not None: g=g.difference(u)
            rgb,_=_rgb(o['color']); at={'layer':s.L('line',o['gid']),'true_color':ezc.rgb2int(rgb),'lineweight':_lw(o['lw'])}
            if o['ls'] not in (None,'-','solid'): at['linetype']='DASHED'; at['ltscale']=0.08
            for ln in _lines(g):
                c=list(ln.coords)
                if len(c)>=2: s.msp.add_lwpolyline(c,dxfattribs=at); s.n['line']+=1
        for o in it:
            if o['kind']=='pts':
                for p in o['pts']:
                    s.msp.add_circle(p,0.12,dxfattribs={'layer':s.L('pts',o['gid']),'true_color':ezc.rgb2int(o['rgb'])}); s.n['pt']+=1
        # teks paling akhir = paling atas
        for o in it:
            if o['kind']=='text': s._mtext(o)
    def _paths(s,h,pg):
        h.paths.add_polyline_path(list(pg.exterior.coords)[:-1],is_closed=True,flags=1)
        for r in pg.interiors: h.paths.add_polyline_path(list(r.coords)[:-1],is_closed=True)
    def _pattern(s,h,sp,scale):
        pat=sp.get('pat','USER'); smm=sp.get('sp',1.0)*scale
        if pat=='USER':
            ang=sp.get('angle',0)
            h.set_pattern_fill('_USER',color=7,angle=0,scale=1.0,pattern_type=0,
                               definition=[[ang,(0,0),(-smm*math.sin(math.radians(ang)),smm*math.cos(math.radians(ang))),[]]])
        else:
            h.set_pattern_fill(pat,color=7,scale=max(smm/PAT_UNIT.get(pat,1.0),0.01))
    def _mtext(s,o):
        lines=o['t'].split('\n'); txt='\\P'.join(l.replace('\\','\\\\').replace('{','\\{').replace('}','\\}') for l in lines)
        va={'top':'TOP','bottom':'BOTTOM','baseline':'BOTTOM','center':'MIDDLE','center_baseline':'MIDDLE'}.get(o['va'],'MIDDLE')
        ha={'left':'LEFT','right':'RIGHT','center':'CENTER'}.get(o['ha'],'LEFT')
        rgb,_=_rgb(o['color'])
        m=s.msp.add_mtext(txt,dxfattribs={'layer':s.L('text',o['gid']),'char_height':o['h'],'style':'BOLD' if str(o['weight']) in ('bold','700','heavy','semibold','600') else 'Standard',
                                         'true_color':ezc.rgb2int(rgb),'line_spacing_factor':_lsf(o['ls'])})
        m.set_location((o['x'],o['y']),rotation=o['rot'],attachment_point=MA[f'{va}_{ha}'])
        if o['mask']: m.set_bg_color('canvas',scale=1.15)
        s.n['text']+=1

ezSKIP='HATCHSKIP'
def _lsf(v):
    try: return max(0.25,min(4.0,float(v)/1.2))
    except Exception: return 1.0

def export(fig,path):
    fig.canvas.draw()
    e=Exp(fig)
    for axx in fig.axes: e.walk(axx)
    for t in fig.texts: e.do_text(t)
    e.finish()
    W,H=fig.get_size_inches()*25.4
    e.doc.header['$EXTMIN']=(0,0,0); e.doc.header['$EXTMAX']=(W,H,0); e.doc.header['$LTSCALE']=1.0
    e.doc.set_modelspace_vport(height=H*1.05,center=(W/2,H/2))
    e.doc.saveas(path); print('DXF',path,e.n,'layers',len(e.doc.layers)); return e.n
