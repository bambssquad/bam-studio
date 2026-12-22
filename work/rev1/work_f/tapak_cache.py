"""Geometri tapak R4b (terkunci) dari make.py -> pickle. Dijalankan sebagai proses terpisah dgn env R4b."""
import os, sys, pickle
os.environ.update(SHIFT6='1',VERSI='TUKAR,K2030',SUMUR_JEDA='1',EAST_ATTACH='1',JEDA='10',MAT='paving')
src=open('/home/claude/work_f/make.py').read(); src=src[:src.index('# ======================= PDF')].replace("OUT='/home/claude/work/out'","OUT='/home/claude/work_f/out'")
g={}; exec(src,g)
KEY='''SITE INNER jalan_pabrik SALJ kantor pos gardu musholla toilet tumum wcn mess util_gwt util_ipal genset tpsb3 gwt_ug ipal_ug JEMB GATE_APRON STRIP PAGAR SAL_K PED built PA RIGID ASPAL PAVM PAVMO WALK WALK_M SELASAR LOBBY JWC green paved GB JLANE GSB_GREEN SAL_JEDA MS_LANE ML_ROAD MS_ZEBRA MS_PED MS_KERB MOT_ROWS MK_AIS MS_AIS SPLAY STALL_ROWS LOC UTM units other P stats
JB0 JB1 G0 GS SWV0 SWV1 CK0 CK1 FU DL PKN AI R2_ EXU FENCE_V MS_U MS_V0 MS_TOP KU0 KU1 KV0 KV1 XS XJ CLX TRUK_L TRUK_V GD FR JW RAIL0 ROAD_U umax A_SITE A_GUD A_BLD A_GRN A_PAV A_GB KDB KLB KDH NA0 NA1 MOT_E MOT_A MOT_W MV0 MV1 MVX'''.split()
d={k:g[k] for k in KEY}; d['STALLS']=g['_STALLS']; SW=g['SW']
d['SWEPT']={'A masuk':SW.swept(g['SIM']['A'][0],SW.SEMI),'A keluar':SW.swept(g['SIM']['A'][1],SW.SEMI),'damkar':SW.swept(g['SIMN']['DAMKAR'][2],g['VD']),'engkel':SW.swept(g['SIMN']['ENGKEL'][2],g['ENGKEL'])}
d['TRACK']=[SW.track(g['SIM']['A'][0]),SW.track(g['SIM']['A'][1])]
d['fire']={(x['blok'],x['no']):g['fire_lane'](x) for x in g['units'] if x.get('arsir')}; d['sal']={(x['blok'],x['no']):g['sal_jeda'](x) for x in g['units'] if x.get('arsir')}
import geom as G; d['sumur']=G.sumur_pt(); us=__import__('numpy').linspace(0.2,340,2000); d['north']=[(float(u),float(G.north_v(u))) for u in us]; d['FUNC']=G.FUNC
# hidran, PJU, pohon: aturan yang sama dengan sheet_site
import math, numpy as np
from shapely.geometry import Point; from shapely.ops import unary_union
P=g['P']; U=g['units']; R=g['R']; built=g['built']
H=[(uu,P['V_R0']-1.2) for uu in (P['U0']-1.0,110,189.5,260)]+[(uu,P['V_R1']+1.2) for uu in (75,145,225,300)]+[(11.5,13.0),((g['KU0']-1.5,g['KV0']+12.0) if g['KU0']-g['R2_'][1]>3.0 else (g['KU1']+1.0,g['KV0']+4.0))]
H+=[((x['u0']+x['u1'])/2, x['v0']+4 if x['blok']=='A' else x['v1']-4) for x in U if x.get('arsir')]; d['HYD']=H
bn=sorted(set([x['u0'] for x in U if not x.get('arsir')]+[x['u1'] for x in U])); J=[]
for uu in bn[::2]:
    if uu<g['CDS_U']-16: J+=[(uu,P['V_R0']+1.4),(uu,P['V_R1']-1.4)]
for vv in list(np.arange(12,58,11))+[110.5,122,134]:
    if not built.buffer(1.2).contains(Point(0.9,vv)) and not g['PAVMO'].buffer(0.6).contains(Point(0.9,vv)): J.append((0.9,vv))
d['PJU']=J
blk=unary_union([R(x['u0'],x['u1'],x['v0'],x['v1']) for x in U]+[built,g['paved']]); TR=[]
def tree(u,v,r):
    if blk.intersects(Point(u,v).buffer(r*0.9)) or not g['SITE'].buffer(-0.5).contains(Point(u,v).buffer(r)): return
    if any(math.hypot(u-a,v-b)<r+rb+0.8 for a,b,rb in TR): return
    TR.append((float(u),float(v),r))
gd=g['gd']
for vv in np.arange(4,140,8.5):
    if P['V_R0']-3<vv<P['V_R1']+3 or abs(vv-83)<5 or abs(vv-(gd[2]+gd[3])/2)<4: continue
    tree(2.6,vv,2.3)
for uu in np.arange(52,g['umax'],12):
    nv=G.north_v(uu)
    if nv-P['V_NB1']>7: tree(uu,P['V_NB1']+(nv-P['V_NB1'])/2,2.6)
for vv in np.arange(15,180,14):
    wu=G.west_u(vv)
    if wu-g['umax']>16: tree(wu-13,vv,3.0)
d['TREE']=TR
# jumlah motor (slot 0,75 x 2,0) persis aturan lama
M=[]
for g0 in g['MOT_ROWS']:
    z=g0.difference(g['SPLAY'].buffer(0.5))
    for q in getattr(z,'geoms',[z]):
        if q.geom_type!='Polygon' or q.area<=1: continue
        b=q.bounds; ns=(b[2]-b[0])<(b[3]-b[1]); L=(b[3]-b[1]) if ns else (b[2]-b[0]); S=[]
        for i in range(int(L/0.75+1e-6)):
            c=(b[1] if ns else b[0])+(i+0.5)*0.75; st=R(b[0]+0.1,b[2]-0.1,c-0.3,c+0.3) if ns else R(c-0.3,c+0.3,b[1]+0.1,b[3]-0.1)
            if q.buffer(0.01).contains(st): S.append(st)
        M.append((q,S))
d['MOTOR']=M; print('pohon',len(TR),'hidran',len(H),'pju',len(J),'motor',sum(len(s) for _,s in M),'mobil',len(d['STALLS']))
pickle.dump(d,open('/home/claude/work_f/out/tapak.pkl','wb'))
