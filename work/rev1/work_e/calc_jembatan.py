"""Cek pendahuluan gelagar jembatan (SNI 1725:2016 beban truk T, SNI 1729 baja, SNI 2847 beton).
Bukan pengganti perhitungan struktur oleh engineer: angka untuk menetapkan detail LOD 400."""
import math, json
# --- data (CAD JEMBATAN1/2 + asumsi tertulis) ---
L   = 4.50      # bentang tumpuan c/c (bersih 4,00 + 2 x 0,25 dudukan)
s   = 2.00      # jarak gelagar
ts  = 400.0     # tebal pelat beton (mm)
fc  = 25.0      # MPa (K-300) pelat
fy  = 240.0     # BJ37
Es  = 200000.0
# WF 400x200x8x13
d,bf,tw,tf,r = 400.0,200.0,8.0,13.0,16.0
As  = 8412.0; Ix = 2.37e8; Zx = 1.286e6; wsw = 0.66   # mm2, mm4, mm3 (plastis), kN/m
gc  = 24.0
P_ax = 225.0; FBD = 0.30; DF = s/1.8                  # sumbu truk T 225 kN -> roda 112,5 kN; faktor distribusi roda per gelagar
gMS_c, gMS_s, gTT = 1.3, 1.1, 1.8
out={}
qDL = ts/1000*gc*s                                   # kN/m pelat per gelagar
P_w = P_ax/2*DF*(1+FBD)                              # roda rencana per gelagar (kN)
Mu  = gMS_c*qDL*L**2/8 + gMS_s*wsw*L**2/8 + gTT*P_w*L/4
Vu  = gMS_c*qDL*L/2 + gMS_s*wsw*L/2 + gTT*P_w
phiMn_nc = 0.9*fy*Zx/1e6
beff = min(L*1000/4, s*1000)
a   = As*fy/(0.85*fc*beff)
Mn_c = As*fy*(d/2 + ts - a/2)/1e6
phiMn_c = 0.9*Mn_c
phiVn = 1.0*0.6*fy*d*tw/1e3
Ec  = 4700*math.sqrt(fc); n = Es/Ec
At  = beff/n*ts; yb = (At*ts/2 + As*(ts+d/2))/(At+As)
Itr = beff/n*ts**3/12 + At*(yb-ts/2)**2 + Ix + As*(ts+d/2-yb)**2
dLL = (P_w*1e3)*(L*1e3)**3/(48*Es*Itr)
Asc = math.pi*19**2/4; Qn = min(0.5*Asc*math.sqrt(fc*Ec), Asc*400)/1e3
Nst = math.ceil(As*fy/1e3/Qn)
k   = tf+r; Rn_wly = (5*k+150)*fy*tw/1e3              # leleh lokal badan, panjang tumpuan 150 mm
# beban tiang (estimasi kasar, layan)
ng  = 10; W_deck = ts/1000*gc*18.66*L/2; W_gir = ng*wsw*5.0/2
W_abut = (0.5+1.1)/2*1.70*18.66*22 + 0.5*0.4*18.66*24 + 1.5*0.4*18.66*24
P_LL = 2*P_ax*(1+FBD)
Npile = (W_deck+W_gir+W_abut+P_LL)/10
out=dict(L=L,s=s,qDL=round(qDL,1),P_w=round(P_w,1),Mu=round(Mu,0),Vu=round(Vu,0),
         phiMn_nc=round(phiMn_nc,0),phiMn_c=round(phiMn_c,0),phiVn=round(phiVn,0),
         r_nc=round(Mu/phiMn_nc,2),r_c=round(Mu/phiMn_c,2),r_v=round(Vu/phiVn,2),
         dLL=round(dLL,2),dlim=round(L*1000/800,1),Qn=round(Qn,1),Nst=Nst,Rn_wly=round(Rn_wly,0),
         Npile=round(Npile,0),beff=beff,a=round(a,1))
if __name__=='__main__':
    for k_,v_ in out.items(): print(f'{k_:10s} {v_}')
    json.dump(out,open('/home/claude/work_e/calc_jembatan.json','w'),indent=1)
