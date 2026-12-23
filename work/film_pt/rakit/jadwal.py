# jadwal film: panjang tiap klip dalam ketukan lagu (90,54 bpm), potongan selalu jatuh di ketukan
P=0.66267796; P0=.0735; FPS=24
URUT=[('01_udara',12),('02_gerbang',8),('00_pov',76),('08_rapat',8),('10_direksi',8),('09_direktur',8),('06_pantri',8),('11_kantin',7),('12_musholla',9),('04_jalan',8),('13_dispatch',8),('14_repacking',8),('15_malam',15),('16_udara_malam',13)]
def susun():
    b=0; O={}
    for n,k in URUT: f0,f1=round(b*P*FPS),round((b+k)*P*FPS); O[n]=(f0,f1); b+=k
    return O,b*P
if __name__=='__main__':
    O,D=susun(); 
    for n,(a,b) in O.items(): print(n,a,b,b-a,'%.2f'%(a/24))
    print('durasi',round(D,2))
