# pano.py <keluar.json> : titik 360 derajat mutu film. Posisi web (x,y,z), arah awal derajat (0 = -z, 90 = -x), paket geometri, lingkungan cahaya diambil dari adegan film di tempat yang sama
import json,sys
sys.path.insert(0,'.'); from adegan import A
Q=json.load(open('/mnt/user-data/outputs/k9/antre_v14.json')); G=json.load(open('pg/kerja_g.json'))
def env(n):
    if n in G: return dict(G[n]['env'])
    return dict(next(t['env'] for t in reversed(Q) if t['n']==n))
# kunci, nama, kelompok, x,y,z, arah, dir paket, adegan sumber, ganti env
T=[('gerbang','Gerbang utama','Luar',153.5,1.75,8.6,90,'p','02_gerbang',{}),
('halaman','Halaman depan kantor','Luar',136.5,1.75,-15.0,55,'p','03_luar',{}),
('jalan_depan','Jalan 16 m, sisi depan','Luar',112.5,1.75,8.2,90,'pg2','23_jalan',{'EV':'.05'}),
('jalan_tengah','Jalan 16 m, tengah tapak','Luar',-32.0,1.75,8.0,90,'pg2','23_jalan',{'EV':'.10'}),
('jalan_belakang','Jalan 16 m, ujung belakang','Luar',-176.0,1.75,8.0,270,'pg2','21_a',{'EV':'.02'}),
('jeda_a','Jeda api blok A, 10 m','Luar',7.24,1.75,30.0,180,'pg','24_jeda',{}),
('jeda_b','Jeda api blok B, 10 m','Luar',-94.76,1.75,-16.0,0,'pg','24_jeda',{}),
('tepi','Strip pinggir lahan 2,5 m','Luar',72.0,1.75,82.75,90,'pg','25_tepi',{'EV':'-.10'}),
('udara','Dari udara, 60 m','Luar',118.0,60.0,-30.0,70,'pg','20_susur',{'EV':'-.30','SURYA':'-28,14'}),
('a1','A1, receiving dan inspeksi','Gudang',92.0,1.75,27.0,180,'pg','31_a1',{}),
('a2','A2, QC lab dan uji fungsi','Gudang',69.0,1.75,27.0,180,'pg','32_a2',{}),
('a3','A3, bahan impor','Gudang',46.0,1.75,29.0,180,'pg','33_a3',{}),
('a8','A8, lini repacking','Gudang',-88.6,1.75,28.0,180,'p','14_repacking',{}),
('a11','A11, kemasan dan label','Gudang',-157.6,1.75,27.0,180,'pg','34_a11',{}),
('b1','B1, dispatch dan staging','Gudang',92.6,1.75,-12.0,0,'p','13_dispatch',{}),
('b3','B3, barang jadi','Gudang',46.4,1.75,-13.0,0,'pg','35_b3',{}),
('lobi','Lobi kantor','Kantor',123.6,1.7,-30.4,12,'p','05_lobi',{}),
('terbuka','Ruang kerja terbuka, lantai 2','Kantor',119.4,5.5,-40.5,320,'p','07_terbuka',{}),
('rapat','Ruang rapat besar, lantai 2','Kantor',110.5,5.45,-28.0,330,'p','08_rapat',{}),
('direktur','Ruang direktur, lantai 3','Kantor',110.8,9.1,-28.6,330,'p','09_direktur',{}),
('direksi','Ruang rapat direksi, lantai 3','Kantor',124.6,9.1,-50.6,50,'p','10_direksi',{}),
('pantri','Pantri','Kantor',124.2,1.7,-49.8,50,'p','06_pantri',{}),
('kantin','Kantin','Fasilitas',109.2,1.65,80.9,294,'p','11_kantin',{}),
('musholla','Musholla','Fasilitas',127.6,1.6,79.4,45,'p','12_musholla',{}),
('malam','Halaman depan kantor, malam','Luar',137.5,1.75,-14.5,55,'p','15_malam',{'EV':'1.55'})]
def daftar(w,h,spp,out,mau=None):
    L=[]
    for k,nm,kl,x,y,z,ar,dr,sm,gt in T:
        if mau and k not in mau: continue
        e=env(sm); e.update({'PUSTAKA':'pustaka.blend','HDRI':e.get('HDRI','pagi.hdr'),'KABUR':'0','FSTOP':'0','PANO':f'{x},{y},{z},{ar}'}); e.update(gt); L.append({'jenis':'gambar','dir':dr,'n':sm,'out':f'{out}/{k}.png','w':w,'h':h,'spp':spp,'env':e})
    return L
if __name__=='__main__':
    AWAL={'udara':(97,-24),'musholla':(75,-3),'jeda_a':(180,-4),'jeda_b':(0,-4)} # arah pandang awal (yaw, dongak) bila beda dari arah render
    json.dump([{'k':k,'n':nm,'g':kl,'p':[x,y,z],'r':ar,'a':AWAL.get(k,(ar,-2))[0],'b':AWAL.get(k,(ar,-2))[1]} for k,nm,kl,x,y,z,ar,*_ in T],open('pano_titik.json','w'),indent=1,ensure_ascii=False)
