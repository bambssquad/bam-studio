"""ars_sym — blok simbol skala manusia, kendaraan, isi gudang, pohon (koordinat lokal meter)."""
import math, functools, numpy as np
from ars_kit import *
from ars_kit import _gray,_parts,_sh,_cl
VEST='#f2c79c'; TRS='#a9afb9'; SKN='#f6e6d6'; HLM='#f3dc8a'; STEELB='#93a5b8'; ORG='#e8b780'
def _limb(P,r): 
    g=None
    for (a,ra),(b,rb) in zip(list(zip(P,r))[:-1],list(zip(P,r))[1:]):
        q=unary_union([Point(a).buffer(ra),Point(b).buffer(rb)]).convex_hull; g=q if g is None else g.union(q)
    return g
def _sm(g,r=.018): return g.buffer(r).buffer(-2*r).buffer(r)
@functools.lru_cache(None)
def orang(pose='depan',helm=HLM,vest=VEST,trs=TRS):
    """siluet orang ±1,72 m; pose: depan, jalan, bicara, dorong, tulis."""
    b=Blk(); lw=HH
    if pose=='depan':
        for s in (-1,1): b.G(_limb([(s*.09,.86),(s*.105,.46),(s*.11,.08)],[.085,.062,.05]),trs,INK,lw); b.G(_sm(_limb([(s*.11,.045),(s*.17,.035)],[.045,.035])),'#555',INK,lw)
        for s in (-1,1): b.G(_limb([(s*.215,1.36),(s*.27,1.08),(s*.245,.84)],[.058,.045,.036]),SKN,INK,lw); b.G(_limb([(s*.21,1.37),(s*.255,1.14)],[.065,.055]),vest,INK,lw)
        t=_sm(Polygon([(-.2,1.43),(.2,1.43),(.185,1.05),(.17,.84),(-.17,.84),(-.185,1.05)]),.03); b.G(t,vest,INK,lw); b.L([(-.17,1.02),(.17,1.02)],'#fff',SS); b.L([(-.17,.95),(.17,.95)],'#fff',SS); b.L([(0,1.43),(0,.86)],INK,TT)
        b.R(-.045,1.42,.045,1.51,SKN); b.C(0,1.585,.088,SKN,ry=.11); b.G(Polygon([(-.125,1.61)]+[(.125*math.cos(a),1.62+.125*math.sin(a)) for a in np.linspace(math.pi,0,14)]+[(.125,1.61)]),helm)
    elif pose=='jalan':
        b.G(_limb([(0,.88),(-.17,.5),(-.36,.12)],[.085,.062,.046]),_gray(trs,.1)); b.G(_sm(_limb([(-.37,.08),(-.27,.03)],[.042,.032])),'#555')
        b.G(_limb([(-.02,1.36),(-.13,1.12),(-.05,.9)],[.055,.045,.036]),SKN)
        b.G(_limb([(0,.88),(.17,.5),(.24,.09)],[.09,.066,.048]),trs); b.G(_sm(_limb([(.25,.05),(.37,.04)],[.045,.032])),'#555')
        b.G(_sm(Polygon([(-.13,1.44),(.12,1.44),(.15,1.2),(.12,.84),(-.12,.84),(-.13,1.15)]),.03),vest); b.L([(-.115,1.02),(.13,1.02)],'#fff',SS); b.L([(-.115,.95),(.125,.95)],'#fff',SS)
        b.G(_limb([(.01,1.36),(.08,1.1),(.27,.98)],[.06,.046,.036]),SKN); b.G(_limb([(.01,1.37),(.07,1.14)],[.066,.055]),vest)
        b.R(-.03,1.42,.06,1.52,SKN); b.C(.03,1.59,.092,SKN,ry=.11); b.G(Polygon([(-.105,1.61)]+[(.02+.125*math.cos(a),1.62+.125*math.sin(a)) for a in np.linspace(math.pi,0,14)]+[(.19,1.61)]),helm)
    elif pose=='dorong':
        b.G(_limb([(-.12,.88),(-.3,.5),(-.55,.14)],[.085,.062,.046]),_gray(trs,.1)); b.G(_sm(_limb([(-.55,.1),(-.46,.04)],[.042,.032])),'#555')
        b.G(_limb([(-.12,.88),(.05,.5),(-.02,.09)],[.09,.066,.048]),trs); b.G(_sm(_limb([(-.01,.05),(.11,.04)],[.045,.032])),'#555')
        b.G(_sm(Polygon([(-.08,1.4),(.15,1.36),(.08,1.1),(0,.82),(-.23,.84),(-.18,1.15)]),.03),vest); b.L([(-.19,1.02),(.05,1.0)],'#fff',SS); b.L([(-.2,.95),(.03,.93)],'#fff',SS)
        b.G(_limb([(.05,1.31),(.2,1.08),(.46,1.06)],[.06,.046,.036]),SKN); b.G(_limb([(.04,1.31),(.17,1.12)],[.066,.055]),vest)
        b.R(.03,1.38,.11,1.47,SKN); b.C(.11,1.54,.092,SKN,ry=.11); b.G(Polygon([(-.02,1.56)]+[(.1+.125*math.cos(a),1.57+.125*math.sin(a)) for a in np.linspace(math.pi,0,14)]+[(.27,1.56)]),helm)
    elif pose=='bicara':
        for s in (-1,1): b.G(_limb([(s*.06,.86),(s*.07,.46),(s*.08,.08)],[.085,.062,.05]),trs); b.G(_sm(_limb([(s*.08,.045),(s*.08+.09,.035)],[.045,.032])),'#555')
        b.G(_sm(Polygon([(-.15,1.43),(.14,1.43),(.15,1.05),(.14,.84),(-.14,.84),(-.15,1.05)]),.03),vest); b.L([(-.13,1.02),(.14,1.02)],'#fff',SS); b.L([(-.13,.95),(.14,.95)],'#fff',SS)
        b.G(_limb([(.0,1.36),(.1,1.1),(.3,1.2)],[.06,.046,.036]),SKN); b.G(_limb([(.0,1.37),(.08,1.14)],[.066,.055]),vest); b.R(.27,1.17,.31,1.40,'white')
        b.R(-.03,1.42,.05,1.52,SKN); b.C(.02,1.59,.092,SKN,ry=.11); b.G(Polygon([(-.11,1.61)]+[(.01+.125*math.cos(a),1.62+.125*math.sin(a)) for a in np.linspace(math.pi,0,14)]+[(.18,1.61)]),helm)
    return b
@functools.lru_cache(None)
def orang_plan(vest=VEST):
    b=Blk(); b.G(_limb([(-.2,.02),(.2,.02)],[.11,.11]),vest); b.G(_limb([(-.24,.05),(-.17,.28)],[.05,.035]),SKN); b.G(_limb([(.24,.05),(.17,.28)],[.05,.035]),SKN); b.C(0,.03,.12,HLM); return b
def _roda(b,x,y,r,c='#6d6d6d'): b.C(x,y,r,c); b.C(x,y,r*.58,'#d8d8d8'); b.C(x,y,r*.2,'#777')
@functools.lru_cache(None)
def truk40(cont=C_BLU,cab='#f2f2f0'):
    """trailer 40' ±16,5 m tampak samping, hadap kanan."""
    b=Blk(); b.R(.3,1.12,12.6,1.34,'#8b8b8b'); b.R(1.0,.95,6.2,1.12,'#a9a9a9')
    b.R(0,1.36,12.19,4.26,cont,lw=FF)
    for x in np.arange(.28,12.0,.28): b.L([(x,1.52),(x,4.12)],_gray(cont,-.0) if 0 else '#92a9bf',TT)
    b.L([(0,1.5),(12.19,1.5)],lw=TT); b.L([(0,4.14),(12.19,4.14)],lw=TT); b.R(0,1.36,.16,4.26,cont); b.R(12.03,1.36,12.19,4.26,cont)
    b.R(9.0,.25,9.18,1.12,'#777'); b.R(8.9,.12,9.28,.26,'#777')
    b.P([(12.75,.62),(16.35,.62),(16.42,1.1),(16.4,1.75),(16.12,2.95),(15.75,3.35),(14.05,3.45),(13.95,1.2),(12.75,1.12)],cab,lw=FF)
    b.P([(14.0,3.45),(15.7,3.36),(15.4,3.85),(14.1,4.05)],cab); b.P([(14.95,1.95),(16.2,1.95),(15.98,2.95),(14.95,2.95)],'#cfe0ea'); b.P([(14.2,1.0),(15.35,1.0),(15.35,3.05),(14.2,3.05)],'none'); b.R(14.35,1.95,14.85,2.95,'#cfe0ea'); b.L([(14.95,1.8),(15.15,1.8)],lw=SS)
    b.R(16.3,.75,16.46,1.05,'#ffe9a8'); b.R(12.9,.55,13.7,.95,'#cfcfcf'); b.R(16.2,2.2,16.34,2.75,'#555')
    for x in (1.5,2.85,4.2,12.35,13.65 if 0 else 11.05,15.45): _roda(b,x,.52,.52)
    return b
@functools.lru_cache(None)
def truk_plan(L=12.19,cont=C_BLU,cab='#f2f2f0'):
    """trailer/box dari atas, hadap +x, x=0 di belakang."""
    b=Blk(); W=1.22; b.R(L+.45,-.4,L+1.4,.4,'#999')
    b.R(0,-W,L,W,cont,lw=FF)
    for x in np.arange(.5,L-.2,.5): b.L([(x,-W+.08),(x,W-.08)],'#92a9bf',TT)
    b.L([(0,-W+.08),(L,-W+.08)],lw=TT); b.L([(0,W-.08),(L,W-.08)],lw=TT)
    c=L+1.5 if L>9 else L+.25; b.P([(c,-1.22),(c+2.05,-1.2),(c+2.35,-1.0),(c+2.35,1.0),(c+2.05,1.2),(c,1.22)],cab,lw=FF); b.P([(c+1.75,-1.05),(c+2.12,-.92),(c+2.12,.92),(c+1.75,1.05)],'#cfe0ea'); b.R(c+.1,-1.0,c+1.6,1.0,'none')
    for s in (-1,1): b.R(c+1.85,s*1.22,c+2.0,s*1.45,'#777')
    return b
@functools.lru_cache(None)
def truk_blk(cab=C_BLU,door=False):
    """truk boks tampak belakang."""
    b=Blk()
    for s in (-1,1): b.R(s*.72-.26,0,s*.72+.26,1.0,'#6d6d6d'); b.L([(s*.72,0),(s*.72,1.0)],'#aaa',TT)
    b.R(-1.1,.78,1.1,.98,'#8b8b8b'); b.R(-1.22,1.0,1.22,3.7,cab,lw=FF)
    if door:
        b.R(-1.1,1.12,1.1,3.55,'#4c4c4c')
        for i,x in enumerate((-.52,.52)):
            for k in range(2): b.R(x-.48,1.16+k*1.1,x+.48,2.16+k*1.1,C_BOX); b.L([(x-.48,1.66+k*1.1),(x+.48,1.66+k*1.1)],C_BOXL,TT); b.L([(x,1.16+k*1.1),(x,2.16+k*1.1)],C_BOXL,TT)
    else:
        b.R(-1.1,1.12,-.02,3.55,cab); b.R(.02,1.12,1.1,3.55,cab)
        for x in (-.75,-.3,.3,.75): b.L([(x,1.15),(x,3.52)],INK,FF)
    b.R(-1.15,.84,-.85,.95,'#c65b4a'); b.R(.85,.84,1.15,.95,'#c65b4a'); b.R(-.3,.8,.3,.95,'white')
    return b
@functools.lru_cache(None)
def forklift(load=2,mast=1.0,h=0.12):
    """forklift counterbalance tampak samping, hadap kanan; garpu pada h."""
    b=Blk(); T_=2.15*max(1,mast)
    b.P([(-.35,.35),(1.05,.35),(1.05,.62),(.95,1.0),(.45,1.05),(.38,.98),(.0,1.0),(-.32,.95),(-.42,.7)],ORG,lw=FF); b.R(-.42,.38,-.12,.92,'#8a8a8a'); b.R(.05,1.0,.42,1.08,'#444'); b.P([(.0,1.05),(.08,1.05),(.02,1.5),(-.08,1.5)],'#444')
    # operator
    b.G(_limb([(.18,1.12),(.52,1.12),(.62,.75)],[.08,.065,.05]),TRS); b.G(_sm(Polygon([(.06,1.08),(.3,1.08),(.3,1.62),(.08,1.64)]),.03),VEST); b.G(_limb([(.2,1.55),(.42,1.35),(.62,1.38)],[.055,.045,.035]),SKN); b.C(.2,1.78,.09,SKN,ry=.11); b.G(Polygon([(.07,1.8)]+[(.19+.125*math.cos(a),1.81+.125*math.sin(a)) for a in np.linspace(math.pi,0,12)]+[(.36,1.8)]),HLM)
    b.L([(.62,1.05),(.72,1.4)],lw=SS); b.L([(.6,1.42),(.8,1.36)],lw=SS)
    b.P([(-.3,.95),(-.24,.95),(-.12,2.06),(-.18,2.06)],'#555'); b.P([(.92,1.0),(.98,1.0),(.86,2.06),(.8,2.06)],'#555'); b.P([(-.22,2.04),(.94,2.04),(.94,2.12),(-.22,2.12)],'#555')
    for x in np.arange(-.05,.9,.17): b.L([(x,2.04),(x,2.12)],lw=TT)
    b.R(1.08,.12,1.18,T_,'#777'); b.R(1.2,.1,1.28,max(T_-.1,h+1.0),'#999'); b.R(1.28,h,1.34,h+.95,'#666'); b.R(1.3,h,2.4,h+.045,'#444')
    _roda(b,.78,.34,.34); _roda(b,-.12,.27,.27)
    if load:
        y=h+.05; b.add(pallet_f(1.1),1.92,y); y+=.15
        for k in range(load): b.add(kardus(1.05,.55),1.92,y+k*.56)
    return b
def kardus(w,h,fc=C_BOX):
    b=Blk(); b.R(-w/2,0,w/2,h,fc); b.L([(-w/2,h*.5),(w/2,h*.5)],C_BOXL,TT); b.L([(0,0),(0,h)],C_BOXL,TT); b.R(-w*.06,h*.86,w*.06,h,'#d9bf8c',C_BOXL,TT); return b
@functools.lru_cache(None)
def pallet_f(w=1.2):
    b=Blk(); b.R(-w/2,0,w/2,.02,C_WD,C_BOXL); b.R(-w/2,.12,w/2,.145,C_WD,C_BOXL)
    for x in (-w/2,-.07,w/2-.14): b.R(x,.02,x+.14,.12,C_WD,C_BOXL)
    return b
@functools.lru_cache(None)
def muat(seed=0,w=1.15,H=1.25):
    """pallet + susunan karton."""
    r=np.random.default_rng(seed); b=Blk(); b.add(pallet_f(w)); y=.15; n=int(r.integers(2,4)); hh=(H-.15)/3; tint=['#f0dfbd','#ead6b0','#f5e8cd'][int(r.integers(0,3))]
    for k in range(n):
        m=int(r.integers(2,4))
        for i in range(m): x0=-w/2+.02+i*(w-.04)/m; b.R(x0,y,x0+(w-.04)/m,y+hh,tint,C_BOXL,TT); b.L([(x0+(w-.04)/m*.5,y+hh*.78),(x0+(w-.04)/m*.5,y+hh)],C_BOXL,TT)
        y+=hh
    return b
LV=(0.0,1.81,3.51)
@functools.lru_cache(None)
def rak_ujung(seed=0,n=1):
    """rak selektif dilihat dari ujung (dalam 1,00 m) — potongan melintang."""
    b=Blk(); d=.5
    for l,y in enumerate(LV): b.add(muat(seed+l*7,1.02,1.3),0,y+(.0 if l==0 else .06))
    for y in LV[1:]: b.R(-d-.02,y-.06,d+.02,y+.05,ORG,INK,TT)
    for s in (-1,1): b.R(s*d-.045,0,s*d+.045,5.0,STEELB,INK,HH)
    k=0; 
    for y in np.arange(.15,4.8,.78): b.L([(-d,y),(d,y+.7)] if k%2==0 else [(d,y),(-d,y+.7)],STEELB,FF); k+=1
    for s in (-1,1): b.R(s*d-.09,0,s*d+.09,.03,'#555')
    return b
@functools.lru_cache(None)
def rak_muka(n=3,seed=0,skip=0.12):
    """rak selektif tampak muka, n modul 2,78 m."""
    b=Blk(); r=np.random.default_rng(seed); w=2.78
    for i in range(n):
        for l,y in enumerate(LV):
            for k in (-.66,.66):
                if r.random()>skip: b.add(muat(int(r.integers(0,40)),1.15,1.3),i*w+w/2+k,y+(.0 if l==0 else .06))
    for y in LV[1:]: b.R(0,y-.06,n*w,y+.05,ORG,INK,TT)
    for i in range(n+1): b.R(i*w-.045,0,i*w+.045,5.0,STEELB,INK,HH); b.R(i*w-.09,0,i*w+.09,.03,'#555')
    return b
@functools.lru_cache(None)
def highbay():
    b=Blk(); b.L([(0,.32),(0,1.4)],INK,HH); b.R(-.09,.2,.09,.34,'#888'); b.P([(-.09,.2),(.09,.2),(.26,0),(-.26,0)],'#f7f1d6'); b.L([(-.26,0),(.26,0)],INK,SS); return b
@functools.lru_cache(None)
def tangan():
    """hand pallet samping hadap kanan."""
    b=Blk(); b.R(.2,.08,1.35,.14,'#c0554a'); b.R(0,.08,.22,.5,'#c0554a'); b.L([(.08,.5),(-.32,1.12)],INK,SS); b.L([(-.38,1.1),(-.26,1.16)],INK,MD); _roda(b,.1,.09,.09); _roda(b,1.2,.06,.06); return b
@functools.lru_cache(None)
def pohon(seed=1,H=8.0,W=5.2,fc=C_GRN,ec=C_GRNL):
    """pohon peneduh tampak: tajuk dari gabungan gumpal daun, bergaris tipis."""
    r=np.random.default_rng(seed); b=Blk(); ht=H*.36; cy=(ht*.85+H)/2; ry=(H-ht*.85)/2; rx=W/2
    # batang + cabang
    b.P([(-.16,0),(.16,0),(.1,ht),(-.1,ht)],'#d8cfc2',ec)
    C=[]; L=[]
    for k in range(34):
        a=r.uniform(0,2*math.pi); q=math.sqrt(r.uniform(0,1)); x=rx*.78*q*math.cos(a); y=cy+ry*.78*q*math.sin(a); C.append((x,y,r.uniform(.16,.3)*rx))
    g=unary_union([Point(x,y).buffer(R,8) for x,y,R in C]); 
    for k in range(7): x,y,_=C[k]; L.append([(0,ht*.8),(x*.35,(ht+y)/2),(x*.8,y)])
    g=max(_parts(g),key=lambda q:q.area)
    b.G(Polygon(g.exterior),fc,ec,FF)
    for l in L: b.L(l,ec,HH)
    # lengkung daun di dalam
    for x,y,R in C[7:]:
        a0=r.uniform(.6,2.4); P=[(x+R*.9*math.cos(a0+t),y+R*.9*math.sin(a0+t)) for t in np.linspace(0,1.7,8)]
        if all(g.contains(Point(p)) for p in P): b.L(P,ec,TT)
    # sisi teduh
    sh=g.intersection(affinity.translate(g,W*.16,-H*.06)).difference(affinity.translate(g,-W*.2,H*.09))
    return b
@functools.lru_cache(None)
def pohon_plan(seed=1,R=2.2,fc=C_GRN,ec=C_GRNL):
    r=np.random.default_rng(seed); b=Blk(); g=unary_union([Point(R*.62*math.cos(a),R*.62*math.sin(a)).buffer(R*r.uniform(.3,.44),8) for a in np.linspace(0,2*math.pi,9)[:-1]]+[Point(0,0).buffer(R*.6)]); b.G(Polygon(g.exterior),fc,ec,FF)
    for a in np.linspace(0,2*math.pi,8)[:-1]: b.L([(0,0),(R*.75*math.cos(a+.2),R*.75*math.sin(a+.2))],ec,TT)
    b.C(0,0,.12,ec,ec); return b
@functools.lru_cache(None)
def perdu(seed=1,W=1.4,H=.9):
    r=np.random.default_rng(seed); g=unary_union([Point(r.uniform(-W*.35,W*.35),r.uniform(.2,H*.6)).buffer(r.uniform(.18,.3)*W*.7,6) for _ in range(9)]).intersection(box(-5,0,5,5)); b=Blk(); b.G(g,C_GRN,C_GRNL,HH); return b
@functools.lru_cache(None)
def hidran():
    b=Blk(); b.R(-.12,0,.12,.08,'#b33a2c'); b.R(-.075,.08,.075,.72,'#c94b3b'); b.R(-.2,.5,.2,.6,'#c94b3b'); b.C(0,.76,.09,'#c94b3b'); b.R(-.03,.84,.03,.9,'#b33a2c'); return b
# ---------- denah ----------
@functools.lru_cache(None)
def forklift_plan(load=True):
    """hadap +y."""
    b=Blk(); b.R(-.42,1.05,-.28,2.1,'#666'); b.R(.28,1.05,.42,2.1,'#666')
    if load: b.R(-.55,1.15,.55,2.15,C_BOX,C_BOXL); b.L([(-.55,1.65),(.55,1.65)],C_BOXL,TT); b.L([(0,1.15),(0,2.15)],C_BOXL,TT)
    b.R(-.5,.95,.5,1.08,'#777')
    for s in (-1,1): b.R(s*.56-.1,.35,s*.56+.1,.95,'#6d6d6d'); b.R(s*.5-.08,-.75,s*.5+.08,-.3,'#6d6d6d')
    b.P([(-.5,.95),(.5,.95),(.52,-.5),(.4,-.98),(-.4,-.98),(-.52,-.5)],ORG,lw=FF); b.R(-.4,-.45,.4,.62,'#fff')
    for y in np.arange(-.3,.6,.18): b.L([(-.4,y),(.4,y)],'#999',TT)
    b.C(0,.05,.13,HLM); return b
@functools.lru_cache(None)
def pal_plan(seed=0):
    r=np.random.default_rng(seed); b=Blk(); b.R(-.6,-.5,.6,.5,['#f0dfbd','#ead6b0','#f5e8cd'][int(r.integers(0,3))],C_BOXL,HH); k=int(r.integers(2,4))
    for i in range(1,k): x=-.6+1.2*i/k; b.L([(x,-.5),(x,.5)],C_BOXL,TT)
    b.L([(-.6,0),(.6,0)],C_BOXL,TT); return b
@functools.lru_cache(None)
def rak_plan(seed=0):
    """modul 2,78 × 1,10 (dalam), panjang searah y."""
    r=np.random.default_rng(seed); b=Blk(); w=2.78; d=.55
    b.R(-d,-w/2,d,w/2,'white','#6f7f90',HH)
    for y in (-.66,.66):
        if r.random()<.85: b.add(pal_plan(int(r.integers(0,30))),0,y)
    for s in (-1,1): b.R(s*d-.06,-w/2,s*d+.06,w/2,ORG,'#8a6a3a',TT)
    for y in (-w/2,w/2):
        for s in (-1,1): b.R(s*d-.07,y-.06,s*d+.07,y+.06,'#4f6377','#4f6377',TT)
        b.L([(-d,y),(d,y)],'#4f6377',HH)
    return b
@functools.lru_cache(None)
def meja_plan(k='bench',kursi=True):
    """meja 1,80 × 0,80; panjang searah y, pekerja di sisi −x."""
    b=Blk()
    if kursi: b.C(-.72,0,.2,'#dfe4ea'); b.L([(-.9,-.13),(-.94,0),(-.9,.13)],INK,HH)
    b.R(-.4,-.9,.4,.9,'white')
    if k=='qc': b.R(.02,-.7,.34,-.12,'#cfd9e4'); b.R(.02,.1,.34,.68,'#cfd9e4'); b.C(-.18,0,.09,'#efe0b8')
    elif k=='serv': b.R(-.1,-.6,.3,.2,'#cfd9e4')
    else: b.R(0,-.6,.32,-.1,C_BOX,C_BOXL); b.R(.02,.15,.3,.55,C_BOX,C_BOXL)
    return b
@functools.lru_cache(None)
def conv_plan(L=3.0):
    b=Blk(); b.R(-.35,-L/2,.35,L/2,'#eef0f2')
    for y in np.arange(-L/2+.12,L/2,.16): b.L([(-.3,y),(.3,y)],'#8c96a0',TT)
    b.L([(-.3,-L/2),(-.3,L/2)],INK,TT); b.L([(.3,-L/2),(.3,L/2)],INK,TT); b.R(-.22,-.28,.22,.2,C_BOX,C_BOXL); return b
@functools.lru_cache(None)
def raks_plan(L=2.0):
    b=Blk(); b.R(-.25,-L/2,.25,L/2,'white','#6f7f90'); b.L([(-.25,-L/2),(.25,L/2)],'#a9b4bf',TT); b.L([(.25,-L/2),(-.25,L/2)],'#a9b4bf',TT); return b
@functools.lru_cache(None)
def hp_plan():
    b=Blk(); b.R(-.27,.1,-.11,1.25,'#c0554a'); b.R(.11,.1,.27,1.25,'#c0554a'); b.R(-.27,-.12,.27,.12,'#c0554a'); b.L([(0,-.12),(0,-.75)],INK,SS); b.L([(-.14,-.75),(.14,-.75)],INK,MD); return b
def tata(zona,seed,L=66.0):
    """isi unit (sama dengan web 3D / fungsi layout). kembali: daftar (blok,dx,s,rot), jalur [(dx0,dx1,s0,s1)], orang."""
    r=np.random.default_rng(seed); it=[]; lane=[]; org=[]
    pal=lambda dx,s: it.append((pal_plan(int(r.integers(0,30))),dx,s,0))
    def racks(dx,s0,s1):
        s=s0+1.39
        while s+1.39<=s1+1e-6: it.append((rak_plan(int(r.integers(0,60))),dx,s,0)); s+=2.78
    if zona=='RM':
        for sd in (-1,1):
            for a in (4.95,6.2,10.5): racks(sd*a,8,L-1.4)
            lane.append((sd*4.0,sd*9.8,1.6,6.6)); 
            for a in (4.9,6.4,7.9,9.0):
                for s in (2.8,4.4,5.8):
                    if r.random()>.35 and a<9: pal(sd*a,s)
        it.append((hp_plan(),3.0,5.2,.3)); org+= [(-3.2,6.2,1.2),(2.7,21,3.1),(8.35,24,0)]; it.append((forklift_plan(),-8.35,33,0)); it.append((forklift_plan(False),1.2,17,math.pi))
    elif zona=='IN':
        for sd in (-1,1):
            for j in range(3):
                s0=3+j*4.6; lane.append((sd*3.4,sd*10.4,s0,s0+3.4))
                for a in np.arange(4.3,10,1.45):
                    if r.random()>.25: pal(sd*a,s0+1.7)
            for k,s in enumerate(np.arange(20,37,3.4)): it.append((meja_plan(),sd*6.6,s,0 if sd>0 else math.pi)); it.append((meja_plan(),sd*4.2,s,math.pi if sd>0 else 0)); org.append((sd*5.35,s+.3,-sd*1.57)) if k%2==0 else None
            for s in np.arange(20.5,40,3.0): it.append((conv_plan(),sd*8.6,s,0))
            for s in np.arange(20,39,2): it.append((raks_plan(),sd*10.85,s,0))
            racks(sd*4.95,42,L-1.4); racks(sd*10.5,42,L-1.4)
        it.append((forklift_plan(),1.0,20,0)); it.append((hp_plan(),-2.6,14,2.8)); org+=[(-2.4,11.8,.2),(2.2,45,0)]
    elif zona=='QC':
        for sd in (-1,1):
            for k,s in enumerate(np.arange(8,40,3.6)):
                it.append((meja_plan('qc'),sd*4.8,s,0 if sd>0 else math.pi)); it.append((meja_plan('qc'),sd*8.4,s,0 if sd>0 else math.pi))
                if k%3==0: org.append((sd*3.95,s,-sd*1.57))
            for s in np.arange(7,40,2): it.append((raks_plan(),sd*10.85,s,0))
            for s in np.arange(43.5,54,3): it.append((conv_plan(),sd*9.6,s,0))
            for s in np.arange(43,55,2.4): it.append((meja_plan(),sd*7.0,s,0 if sd>0 else math.pi))
            racks(sd*4.95,L-10.2,L-1.4); racks(sd*10.5,L-10.2,L-1.4)
        it.append((hp_plan(),1.5,14,.2)); org+=[(1.4,12.4,0),(-1.6,47,3.0)]
    return it,lane,org
# ---------- kendaraan kecil ----------
@functools.lru_cache(None)
def mobil(c='#e9ebee'):
    """MPV tampak samping ±4,5 m hadap kanan."""
    b=Blk(); b.P([(.05,.42),(.0,.85),(.08,1.02),(.45,1.08),(1.05,1.62),(1.4,1.7),(2.7,1.68),(3.0,1.58),(3.55,1.08),(4.25,.96),(4.48,.78),(4.5,.42)],c,lw=FF)
    b.P([(.72,1.1),(1.15,1.56),(1.85,1.6),(1.85,1.1)],'#cfe0ea'); b.P([(1.93,1.1),(1.93,1.6),(2.68,1.58),(2.92,1.48),(3.35,1.1)],'#cfe0ea'); b.L([(1.89,.45),(1.89,1.62)],lw=TT); b.L([(.85,.45),(.85,1.05)],lw=TT); b.L([(3.2,.45),(3.2,1.08)],lw=TT); b.R(1.6,.92,1.8,.95,'#888'); b.R(2.85,.92,3.05,.95,'#888'); b.R(4.32,.72,4.48,.86,'#ffe9a8'); b.R(.0,.75,.1,.95,'#c65b4a')
    _roda(b,.95,.33,.33); _roda(b,3.6,.33,.33); return b
@functools.lru_cache(None)
def mobil_plan(c='#e9ebee'):
    """hadap +x, titik 0 di belakang; 4,50 × 1,75."""
    b=Blk(); q=box(.12,-.76,4.38,.76).buffer(.12); b.G(q,c,lw=FF); b.P([(1.15,-.68),(1.45,-.6),(1.45,.6),(1.15,.68)],'#cfe0ea'); b.P([(3.0,-.62),(3.45,-.72),(3.45,.72),(3.0,.62)],'#cfe0ea'); b.R(1.5,-.62,2.95,.62,'none'); [b.R(3.05,s*.9-.06,3.2,s*.9+.06,'#999') for s in (-1,1)]; return b
@functools.lru_cache(None)
def motor(rider=True):
    """sepeda motor + pengendara tampak samping hadap kanan ±1,9 m."""
    b=Blk(); _roda(b,.3,.29,.29); _roda(b,1.55,.29,.29); b.P([(.2,.62),(.85,.5),(1.1,.42),(1.25,.75),(1.32,.98),(1.2,1.0),(1.05,.7),(.8,.78),(.25,.8)],'#c65b4a'); b.L([(1.55,.29),(1.28,1.02),(1.12,1.08)],INK,SS); b.R(1.3,.82,1.42,.95,'#ffe9a8'); b.R(.12,.66,.22,.74,'#c65b4a'); b.L([(.55,.3),(1.0,.3)],INK,SS)
    if rider:
        b.G(_limb([(.62,.86),(1.0,.8),(.98,.36)],[.09,.07,.05]),TRS); b.G(_sm(Polygon([(.5,.84),(.74,.84),(.86,1.36),(.62,1.4)]),.03),'#d8dde3'); b.G(_limb([(.76,1.3),(.98,1.08),(1.16,1.06)],[.055,.045,.035]),SKN); b.C(.78,1.55,.13,'#f4f4f4'); b.P([(.8,1.5),(.92,1.5),(.9,1.6),(.8,1.6)],'#7d8791')
    return b
@functools.lru_cache(None)
def motor_plan():
    """hadap +x, titik 0 di belakang; 1,90 × 0,70."""
    b=Blk(); b.R(0,-.05,.55,.05,'#777'); b.R(1.35,-.05,1.9,.05,'#777'); b.G(Point(.75,0).buffer(.2).union(box(.35,-.12,1.3,.12)).buffer(.03),'#c65b4a'); b.L([(1.35,-.34),(1.42,0),(1.35,.34)],INK,SS); b.G(_limb([(.8,-.2),(.8,.2)],[.1,.1]),'#d8dde3'); b.C(.85,0,.13,'#f4f4f4'); return b
@functools.lru_cache(None)
def truk_depan(cab='#f2f2f0',cont=C_BLU):
    """truk kontainer tampak depan, lebar 2,50."""
    b=Blk()
    for s in (-1,1): b.R(s*.95-.17,0,s*.95+.17,.9,'#6d6d6d')
    b.R(-1.22,1.3,1.22,4.26,cont,lw=FF); b.R(-1.2,.45,1.2,3.4,cab,lw=FF); b.P([(-1.08,1.95),(1.08,1.95),(1.02,2.95),(-1.02,2.95)],'#cfe0ea',lw=FF); b.L([(-.5,1.95),(.1,2.35)],'#777',HH); b.L([(.2,1.95),(.8,2.35)],'#777',HH)
    b.R(-.75,1.05,.75,1.65,'#d9dce0'); [b.L([(-.75,y),(.75,y)],'#888',TT) for y in (1.2,1.35,1.5)]; b.R(-1.2,.45,1.2,.85,'#c9ccd0'); [b.R(s*.95-.17,.55,s*.95+.17,.75,'#ffe9a8') for s in (-1,1)]; b.R(-.26,.5,.26,.62,'white'); [b.R(s*1.38-.07,1.9,s*1.38+.07,2.6,'#666') for s in (-1,1)]; return b
@functools.lru_cache(None)
def motor_blk():
    """pengendara motor dari belakang."""
    b=Blk(); b.R(-.06,0,.06,.62,'#6d6d6d'); b.P([(-.16,.6),(.16,.6),(.12,.86),(-.12,.86)],'#c65b4a'); b.R(-.1,.62,.1,.7,'#e05b4a')
    for s in (-1,1): b.G(_limb([(s*.12,.85),(s*.24,.72),(s*.22,.36)],[.08,.065,.05]),TRS)
    b.G(_sm(Polygon([(-.21,1.38),(.21,1.38),(.17,.84),(-.17,.84)]),.03),'#d8dde3')
    for s in (-1,1): b.G(_limb([(s*.22,1.3),(s*.33,1.08),(s*.34,1.02)],[.06,.045,.035]),'#d8dde3')
    b.L([(-.38,1.04),(.38,1.04)],INK,SS); b.C(0,1.55,.13,'#f4f4f4'); return b
