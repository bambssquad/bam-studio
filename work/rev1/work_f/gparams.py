"""PARAMS gudang Mojowiryo (terkunci 2026-12-21) — sumber: DWG Kemlagi + PDF 23x60/23x66 + layout lembar 4 (geom)."""
import os, json
SPAN=23.0; BAY=6.0
E_PB=-5.90; E_FB=-1.90; E_FT=-1.50; E_PED=1.50; E_LT=0.0; E_BATA=3.00; E_EAVE=7.50; E_RIDGE=10.83
OVH=0.60                      # overstek atap
SLOPE=(E_RIDGE-E_EAVE)/(SPAN/2)   # 0,2896 -> 16,15 deg
PED=(0.60,0.40)               # pedestal 40x60 (60 searah bentang)
FOOT=(1.50,1.50,0.40); STRAUSS=dict(n=2,d=0.30,sp=0.90,L=4.0)
SLOOF=(0.20,0.40)
DOOR=dict(w=5.0,h=6.0,leaf=2,canopy=(8.0,1.20,6.30))
PROF=dict(kolom='WF 250×125×6×9',kuda='WF 250×125×6×9',gording='CNP 125×50×20×2,0',gjar=1.20,trek='Ø12',angin='Ø16',
          leger='CNP 125×50×20×2,0 + isian besi beton Ø10',atap='Galvalume 0,40 mm',dinding='Seng 0,35 mm',bata='Bata ringan t 10 cm')
WF=dict(d=0.250,bf=0.125,tw=0.006,tf=0.009)
LEGER_E=[3.00,4.50,6.00]      # [STD] girt seng
CJ=json.load(open('/home/claude/work_f/calc_gudang.json')) if os.path.exists('/home/claude/work_f/calc_gudang.json') else {}

def units():
    os.environ.update(SHIFT6='1',VERSI='TUKAR,K2030',SUMUR_JEDA='1',EAST_ATTACH='1',JEDA='10')
    import geom as G
    u,o=G.build(); return u,o,G
def blocks():
    """kelompok unit bersebelahan (bentang ganda) per blok."""
    u,_,_=units(); out=[]
    for b in ('A','B'):
        us=sorted([x for x in u if x['blok']==b and not x.get('arsir')],key=lambda x:x['u0'])
        grp=[]
        for x in us:
            if grp and abs(grp[-1]['u1']-x['u0'])<0.05 and abs((grp[-1]['v1']-grp[-1]['v0'])-(x['v1']-x['v0']))<0.05: grp.append(x)
            else:
                if grp: out.append(grp)
                grp=[x]
        if grp: out.append(grp)
    return out
AX_LET='ABCDEFGHIJKLMNOPQR'
