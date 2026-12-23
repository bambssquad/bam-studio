# jadwal film v6 (4 menit): gudang dulu, lalu kantor dan fasilitas. Panjang dalam ketukan lagu (90,54 bpm); potongan selalu jatuh di ketukan.
# (nama potongan, ketukan, klip sumber, bingkai awal di klip sumber)
import json,os
P=0.66267796; P0=.0735; FPS=24
D_=os.path.dirname(os.path.abspath(__file__)); K=json.load(open(os.path.join(D_,'kerja_g.json')))
AW={b[0]:(n,b[1]) for n,k in K.items() for b in k['bid']}
URUT=[('01_udara',12),('02_gerbang',8),('20_susur',36)]+[(f'g{b}{i}',2) for i in range(1,13) for b in 'AB']+[('23_jalan',24)]+[(f'jeda{i}',4) for i in range(1,5)]+[(f'tepi{i}',4) for i in range(1,4)]+[('31_a1',8),('32_a2',8),('33_a3',8),('14_repacking',8),('34_a11',8),('35_b3',8),('13_dispatch',8),('00_pov',76),('08_rapat',8),('10_direksi',8),('09_direktur',8),('06_pantri',8),('11_kantin',7),('12_musholla',9),('15_malam',15),('16_udara_malam',13)]
def sumber(n): return AW.get(n,(n,0))
def susun():
    b=0; O={}
    for n,k in URUT: f0,f1=round(b*P*FPS),round((b+k)*P*FPS); O[n]=(f0,f1); b+=k
    return O,b*P
if __name__=='__main__':
    O,D=susun(); b=0
    for (n,k) in URUT: a,c=O[n]; print(n,'bar %.2f'%(b/4),a,c,c-a,'%.2f'%(a/24)); b+=k
    print('durasi',round(D,2),b,'ketukan')
