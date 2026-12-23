# adegan film v2 (120 dtk) + gambar 4K: nama, judul, durasi, jam, fov tegak 16:9, a(cam,tgt), b(cam,tgt), env, [pose gambar diam 'a'/'b']
import json
DAY={'PUSTAKA':'pustaka.blend','HDRI':'kloofendal_48d_partly_cloudy_puresky.hdr','HDRIK':'1.6','MATAHARI':'12','LAMPU':'.3','KABUR':'.45'}
def L(ev,su,**k): return {**DAY,'EV':str(ev),'SURYA':su,**{a:str(b) for a,b in k.items()}}
def D(ev,su,**k): return L(ev,su,**{'FSTOP':2.8,**k})
M={'PUSTAKA':'pustaka.blend','HDRI':'qwantani_dusk_2_puresky.hdr','HDRIAZ':'-40','SURYA':'165,3','KABUR':'.45','LAMPU':'1'}
A=[ # durasi 0 = hanya gambar 4K
('01_udara','Kawasan dari udara, pagi',9,7.4,40,[[206,58,-108],[60,0,4]],[[170,35,-72],[92,2,-6]],L(-.42,'-35,27',POHON=230,BEVEL=0,KABUT=7500,KABUTW='1.55,1.72,1.95',KAKI=.24,MATAHARI=16,HDRIK=1.1),'b'),
('02_gerbang','Gerbang dan pos jaga',7,7.6,46,[[166,2.8,10.8],[128,4.0,6.6]],[[156.5,2.5,9.0],[118,4.4,7]],L(-.55,'20,34'),'b'),
('03_luar','Kantor dari halaman, pagi',0,8.2,44,[[139.4,2.6,-13.2],[119.5,5.9,-36]],[[134.4,2.3,-16.0],[118.8,7.3,-36]],L(-.35,'20,34'),'a'),
('04_jalan','Jalan akses 16 m',7,15.0,48,[[122,2.9,8.6],[60,4.6,8]],[[111,2.5,8.5],[50,4.9,8]],L(-.4,'150,32',BASAH=.3),'a'),
('05_lobi','Lobi dan resepsionis',0,8.2,70,[[127.1,1.85,-27.9],[119.2,2.6,-34.4]],[[125.2,2.0,-28.5],[118.2,3.1,-34.3]],D(.8,'16,28',LAMPU=.16,HDRIK=2.1),'a'),
('06_pantri','Pantri dan ruang makan',6,8.2,66,[[126.9,1.75,-48.9],[120.4,1.2,-54.6]],[[124.4,1.7,-48.9],[119.4,1.2,-54.6]],D(1.6,'14,26',LAMPU=.15,HDRIK=2.2),'a'),
('07_terbuka','Kantor terbuka, lantai 2',0,8.2,66,[[118.6,5.7,-35.0],[126,5.0,-46]],[[118.65,5.7,-38.4],[126,5.0,-49.0]],D(1.85,'16,26',LAMPU=.15,HDRIK=2.2),'a'),
('08_rapat','Ruang rapat besar',7,8.2,66,[[108.9,5.75,-27.6],[114.2,4.9,-34]],[[111.4,5.7,-27.4],[114.7,4.9,-34.5]],D(1.95,'20,30',LAMPU=.2,HDRIK=2.2),'a'),
('09_direktur','Ruang direktur, lantai 3',6,15.6,66,[[109.0,9.35,-27.5],[113.6,8.6,-34]],[[110.5,9.3,-27.4],[113.7,8.6,-34.4]],D(1.8,'150,30',LAMPU=.2,HDRIK=2.2),'a'),
('10_direksi','Ruang rapat direksi',6,8.2,66,[[127.2,9.35,-49.9],[121,8.5,-55.4]],[[125.0,9.3,-49.8],[120.2,8.5,-55.4]],D(1.55,'16,26',LAMPU=.15,HDRIK=2.2),'a'),
('11_kantin','Kantin',5,10.5,66,[[109.0,1.7,80.7],[117,1.1,77]],[[110.8,1.65,80.5],[118.4,1.1,77]],D(.8,'60,48'),'a'),
('12_musholla','Musholla',6,15.6,64,[[130.8,1.6,80.9],[124.8,1.7,77.2]],[[128.8,1.6,80.4],[124.0,1.75,77.2]],D(.9,'140,34'),'a'),
('13_dispatch','Dispatch B1',7,15.0,58,[[93.0,1.9,-5],[91.6,2.9,-49]],[[92.8,2.0,-14.5],[91.6,3.0,-58]],L(.95,'150,40',GUDANG=1.3),'a'),
('14_repacking','Lini repacking A8',7,15.0,58,[[-88,1.9,18.0],[-89,2.2,60]],[[-87.4,2.1,27.0],[-89.6,2.0,62]],L(1.0,'150,40',GUDANG=1.8),'a'),
('15_malam','Kantor, senja ke malam',10,18.1,44,[[134.4,2.1,-16.0],[118.8,7.3,-36]],[[140.0,2.4,-12.8],[119.6,6.2,-36]],{**M,'HDRIK':'.075','RONA':'.62,.86,1.35','EV':'1.15','BASAH':'.9'},'b'),
('16_udara_malam','Kawasan dari udara, malam',9,18.15,40,[[164,20,-36],[92,3,4]],[[190,38,-76],[74,0,4]],{**M,'HDRIK':'.05','RONA':'.60,.85,1.4','EV':'1.75','POHON':'230','BASAH':'.5','BEVEL':'0','KABUT':'2600','KABUTW':'.035,.05,.085'},'a'),
]
if __name__=='__main__':
    json.dump([[x[0],*(x[5] if x[8]=='a' else x[6]),x[4],"()=>{KIG.setHour(%s)}"%x[3]] for x in A],open('pose.json','w')); print(sum(x[2] for x in A),'dtk',len(A),'adegan')

# ---- tampilan v5 (23-12-2026): acuan menit pertama video Edwin Arbus: matahari rendah hangat, langit biru pucat berawan kecil, bayangan sejuk, bahan berbekas pakai
PAGI={'HDRI':'pagi.hdr','HDRIAZ':'-38','NYATA':'1','MATAHARI':'19','HDRIK':'1.05','LANGITK':'2.0,1.92,1.85','WARNAM':'1,.62,.32','WARNAL':'1,.74,.44','LAMPU':'1.6'}
DLM={**PAGI,'HDRIK':'1.5','MATAHARI':'17','LANGITK':'1.35,1.32,1.28','WARNAM':'1,.64,.36','WARNAL':'1,.88,.75','LAMPU':'.24','LAYAR':'.28'}
# PUTAR 0 = silau matahari di langit searah dengan lampu matahari
V5={
'01_udara':{**PAGI,'EV':'-.38','SURYA':'-28,12','PUTAR':'0','KABUT':'5200','KABUTW':'1.35,1.33,1.36','KAKI':'.10','LAMPU':'1'},
'02_gerbang':{**PAGI,'EV':'-.30','SURYA':'-50,11','PUTAR':'0','BASAH':'.35','GOBO':'155,-29,1.1;164,-24,1.2;148,-33,1.1','DAUN':'126,157,-17,-2,800'},
'03_luar':{**PAGI,'EV':'.02','SURYA':'-28,10','PUTAR':'66','BASAH':'.35','GOBO':'157,3,1.15;158,30,1.1;150,-1,1.1;163,-6,1.2','DAUN':'108,150,8,25,900;130,150,25,57,400'},
'04_jalan':{**PAGI,'EV':'-.05','SURYA':'150,14','PUTAR':'-25','BASAH':'.4','DAUN':'60,121,-18,0,600'},
'05_lobi':{**DLM,'EV':'1.0','SURYA':'16,12'},'06_pantri':{**DLM,'EV':'1.5','SURYA':'14,12'},'07_terbuka':{**DLM,'EV':'1.6','SURYA':'16,13'},'08_rapat':{**DLM,'EV':'1.7','SURYA':'20,13'},'09_direktur':{**DLM,'EV':'1.65','SURYA':'150,14'},'10_direksi':{**DLM,'EV':'1.45','SURYA':'16,13'},
'11_kantin':{**DLM,'EV':'.9','SURYA':'60,20','LAMPU':'.5'},'12_musholla':{**DLM,'EV':'1.0','SURYA':'140,16','LAMPU':'.5'},
'13_dispatch':{**DLM,'EV':'.95','SURYA':'150,20','LAMPU':'.4'},'14_repacking':{**DLM,'EV':'1.0','SURYA':'150,20','LAMPU':'.4'},
'15_malam':{'NYATA':'1','WARNAL':'1,.80,.56'},'16_udara_malam':{'NYATA':'1','WARNAL':'1,.80,.56'}}
A=[(*x[:7],{**x[7],**V5.get(x[0],{})},*x[8:]) for x in A]
POV5={**PAGI,'PUSTAKA':'pustaka.blend','KABUR':'.45','EV':'0','SURYA':'-28,10','PUTAR':'66','LAMPU':'.5','HDRIK':'1.15','WARNAL':'1,.84,.68','LAYAR':'.3','BASAH':'.35','GOBO':V5['03_luar']['GOBO'],'DAUN':V5['03_luar']['DAUN']}
