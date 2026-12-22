"""Layout PABRIK INSCOM — versi semua perkerasan paving: A3 (2 lembar) + A1 (1 lembar gabungan)."""
import os, sys
os.environ['MAT']=os.environ.get('MAT','paving')
REV=os.environ.get('REV','Rev-22')
src=open('/home/claude/work_e/make.py').read(); src=src[:src.index("with PdfPages(f'{OUT}/Gamtek")]
exec(src)
import style as S
PEN=S.PEN
LEMBAR_OVR.update({'ARS-01':'01 / 02','ARS-04':'02 / 02'})
tag=('Paving' if MAT=='paving' else 'Rigid')+f" Jeda {P['JEDA']:.0f}m"+(' B13 penuh' if os.environ.get('FULLB')=='1' else '')

# ======================= A3: 2 lembar =======================
fa3=f'{OUT}/Layout Pabrik INScom A3 {tag} {REV}.pdf'
with PdfPages(fa3) as pdf:
    sheet_site(pdf); sheet_gate(pdf)

# ======================= A1: 1 lembar gabungan =======================
W,H=841.0,594.0
fig=plt.figure(figsize=(W/25.4,H/25.4))
pax=fig.add_axes([0,0,1,1]); pax.set_xlim(0,W); pax.set_ylim(0,H); pax.axis('off')
X0,Y0,X1,Y1=20,10,831,584
pax.add_patch(Rectangle((X0,Y0),X1-X0,Y1-Y0,fill=False,lw=1.6,ec=INK,zorder=20))
KH=40
kop_strip(pax,X0,Y0,X1-X0,KH,'SITUASI, DETAIL GERBANG\n& PERKERASAN','ARS-01','SEPERTI\nTERTERA',os.environ.get('LEMBAR_A1','01 / 01'),'A1 (841×594)',f=1.45)
def ptitle(x,y,code,txt,sc,fs=9):
    pax.add_patch(Circle((x+5,y),5,fill=False,ec=INK,lw=PEN['s'],zorder=21)); pax.text(x+5,y,code,fontsize=fs,ha='center',va='center',weight='bold',zorder=21)
    pax.text(x+13,y+1.6,txt,fontsize=fs,weight='bold',va='center',zorder=21); pax.plot([x+13,x+13+len(txt)*fs*0.235],[y-1.4,y-1.4],c=INK,lw=PEN['s'],zorder=21)
    pax.text(x+13,y-4.6,f'SKALA {sc}',fontsize=fs*0.68,va='center',zorder=21)
# --- 1. siteplan 1:500 ---
XL=(-366.0,12.0); YL=(-12.0,195.0); SC1=2.0          # 1 m = 2 mm
sw=(XL[1]-XL[0])*SC1; sh=(YL[1]-YL[0])*SC1
sx0=X0+3; sy0=Y1-2-sh
sheet_site(None,fig=fig,rect=[sx0/W,sy0/H,sw/W,sh/H],xlim=XL,ylim=YL,fsk=1.7,legend=False)
BAND_TOP=sy0-1; BAND_BOT=Y0+KH+2
pax.plot([X0,X1],[BAND_TOP,BAND_TOP],c=INK,lw=0.6,zorder=20)
TX=X0+704
ptitle(TX,BAND_TOP-9,'1','SITUASI / SITEPLAN','1 : 500')
for i in range(5):     # skala batang 1:500 (10 mm = 5 m)
    pax.add_patch(Rectangle((TX+13+i*10,BAND_TOP-25),10,1.6,fc=INK if i%2==0 else 'white',ec=INK,lw=PEN['h'],zorder=21))
    pax.text(TX+13+i*10,BAND_TOP-21.5,f'{i*5}',fontsize=4.4,ha='center',zorder=21)
pax.text(TX+13+50,BAND_TOP-21.5,'25 m',fontsize=4.4,ha='center',zorder=21)
# --- 2..5: detail gerbang, tampak, pos, potongan (fungsi ARS-04) ---
GL=dict(W=W,H=H,A=(X0+6,BAND_BOT+12),win=(-12.0,30.0,63.0+P['DV'],89.0+P['DV']),At=(X0+4,BAND_BOT+5.5),nxy=(9,85),
        B=(X0+557,BAND_TOP-40),Bt=(X0+556,BAND_TOP-68),C=(X0+262,BAND_BOT+58.3),Ct=(X0+297,BAND_BOT+5.5),Csc=100.0,Csch=(X0+318,BAND_TOP-4),Cwrap=58,Cnfs=1.9,
        E=(X0+560,BAND_TOP-6),D=(X0+378,BAND_TOP-28),Dt=(X0+376,BAND_TOP-12),Dn=(X0+378,BAND_BOT+34),Snwrap=105,Sn=(X0+378,BAND_BOT+28),fs=1.3,E_on=False,Si=(X0+517,BAND_BOT+33.0),Sit=(X0+489,BAND_BOT+5.5),Sisc=200.0)
sheet_gate(None,fig=fig,GL=GL)
for xv in (X0+205,X0+370,X0+552,X0+700):
    pax.plot([xv,xv],[BAND_BOT,BAND_TOP],c=INK,lw=0.35,zorder=20)
# --- legenda (mm) ---
lx,ly=X0+556,BAND_TOP-84
pax.text(lx,ly+6,'LEGENDA',fontsize=7,weight='bold',va='center'); pax.plot([lx,lx+140],[ly+3.6,ly+3.6],c=INK,lw=PEN['s'])
LEG=[('roof','Atap metal gelombang (gudang)'),('small','Atap beton (kantor / utilitas)'),('grass','Rumput / taman (RTH)'),
     ('gb','Grass block (damkar jeda + parkir mobil)'),('pvh','Paving K-450 t=10 (truk, apron)'),('pvk','Paving K-350 t=8 (jalur karyawan)'),
     ('ped','Paving K-300 t=6 (pedestrian)'),('pmo','Paving t=6 diagonal (parkir motor)'),
     ('line','Batas lahan'),('pagar','Pagar batas tembok (keliling)'),('sungai','Sungai / saluran (kali)'),('sumur','Sumur bor eksisting'),('gsb','Garis sempadan bangunan'),('door','Pintu loading + kanopi'),('fw','Firewall bata + parapet 1 m'),
     ('trk','Sirkulasi truk / mobil'),('kry','Sirkulasi motor / karyawan'),('swept',"Swept path trailer 40' / damkar"),('hyd','Hidran halaman')]
for i,(k_,t_) in enumerate(LEG):
    cx_=lx+(i//7)*47; cy_=ly-(i%7)*5.0; sq=[(cx_,cy_-2.2),(cx_+10,cy_-2.2),(cx_+10,cy_+2.2),(cx_,cy_+2.2)]
    if k_ in ('roof','small','grass','gb','pvh','pvk','ped','pmo'):
        if k_=='roof': S.lines(pax,sq,0,0.7,c=S.LIGHT,z=21)
        if k_=='small': S.lines(pax,sq,45,0.8,c=S.LIGHT,z=21)
        if k_=='grass': S.grass(pax,sq,sp=2.4,z=21,c='#888')
        if k_=='gb': S.grassblock(pax,sq,sp=1.2,z=21)
        if k_=='pvh': S.paving(pax,sq,w=3.0,h=1.5,z=21,c='#888')
        if k_=='pvk': S.paving(pax,sq,w=1.6,h=0.8,z=21,c='#888'); S.lines(pax,sq,45,2.4,lw=PEN['hh']*0.7,c='#aaa',z=21)
        if k_=='ped': S.paving(pax,sq,w=1.2,h=0.6,z=21,c='#888')
        if k_=='pmo': S.lines(pax,sq,45,0.8,c=S.LIGHT,z=21)
        pax.add_patch(MPoly(sq,closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=21.5))
    if k_=='line': pax.plot([cx_,cx_+10],[cy_,cy_],c=INK,lw=PEN['xx'],ls=(0,(16,2.5,2.5,2.5)),zorder=21)
    if k_=='pagar': pax.plot([cx_,cx_+10],[cy_,cy_],c=INK,lw=PEN['xx']*1.8,solid_capstyle='butt',zorder=21)
    if k_=='sumur': pax.add_patch(Circle((cx_+5,cy_),1.7,fc='white',ec='#1f5fa8',lw=PEN['s'],zorder=21)); pax.add_patch(Circle((cx_+5,cy_),0.6,fc='#1f5fa8',ec='#1f5fa8',zorder=21.5))
    if k_=='sungai': S.water(pax,sq,sp=1.0,z=21); pax.add_patch(MPoly(sq,closed=True,fill=False,ec=INK,lw=PEN['h'],zorder=21.5))
    if k_=='gsb': pax.plot([cx_,cx_+10],[cy_,cy_],c=INK,lw=PEN['f'],ls=(0,(8,2,1.5,2,1.5,2)),zorder=21)
    if k_=='door': pax.plot([cx_+1,cx_+9],[cy_,cy_],c=INK,lw=PEN['xx']*2.2,solid_capstyle='butt',zorder=21)
    if k_=='fw': pax.plot([cx_,cx_+10],[cy_,cy_],c=INK,lw=PEN['xx']*1.6,solid_capstyle='butt',zorder=21)
    if k_=='trk': pax.annotate('',xy=(cx_+10,cy_),xytext=(cx_,cy_),arrowprops=dict(arrowstyle='-|>',lw=PEN['s'],color=INK),zorder=21)
    if k_=='kry': pax.annotate('',xy=(cx_+10,cy_),xytext=(cx_,cy_),arrowprops=dict(arrowstyle='-|>',lw=PEN['h'],color=INK,ls=(0,(3,1.5))),zorder=21)
    if k_=='swept': pax.plot([cx_,cx_+10],[cy_,cy_],c='#5a5a5a',lw=PEN['hh'],ls=(0,(4,2)),zorder=21)
    if k_=='hyd': pax.add_patch(Circle((cx_+5,cy_),1.6,fc='white',ec=INK,lw=PEN['s'],zorder=21)); pax.text(cx_+5,cy_,'H',fontsize=4,ha='center',va='center',weight='bold',zorder=21.5)
    pax.text(cx_+12,cy_,t_,fontsize=3.9,va='center',zorder=21)
# --- tabel intensitas & KDH ---
tx_,ty_=X0+704,BAND_TOP-36
pax.text(tx_,ty_,'INTENSITAS & KDH',fontsize=7,weight='bold',va='center'); pax.plot([tx_,tx_+106],[ty_-2.4,ty_-2.4],c=INK,lw=PEN['s'])
idn=lambda v,d=0: format(v,f',.{d}f').replace(',','#').replace('.',',').replace('#','.')
rows=[('Luas lahan',f'{idn(A_SITE)} m²'),('Lantai dasar (KDB)',f'{idn(A_BLD)} m²  =  {idn(KDB*100,1)} %'),('KLB (kantor 3 lt)',idn(KLB,2)),
      ('Rumput / taman  × 1,00',f'{idn(A_GRN)} m²'),('Grass block  × 0,60',f'{idn(A_GB)} m²'),('KDH efektif',f'{idn(KDH*A_SITE)} m²  =  {idn(KDH*100,1)} %'),
      ('KDB maks 60 % = '+idn(0.6*A_SITE)+' m²','sesuai' if KDB<=0.6 else 'TIDAK SESUAI (+'+idn(A_BLD-0.6*A_SITE)+' m²)'),
      ('KDH min 20 % = '+idn(0.2*A_SITE)+' m²','sesuai' if KDH>=0.20 else 'TIDAK SESUAI (−'+idn(0.2*A_SITE-KDH*A_SITE)+' m²)')]
for i,(a_,b_) in enumerate(rows):
    yy=ty_-8-i*6.4
    pax.text(tx_,yy,a_,fontsize=5.0,va='center'); pax.text(tx_+106,yy,b_,fontsize=5.0,va='center',ha='right',weight='bold')
    pax.plot([tx_,tx_+106],[yy-3.0,yy-3.0],c=S.LIGHT,lw=PEN['hh'])
pax.text(tx_,ty_-8-len(rows)*6.4-1,'Bobot KDH: Permen ATR/BPN 14/2022 (rumput 1,00; grass block 0,60).\nAngka final mengikuti KKPR/KRK & dinas PUPR Kab. Mojokerto.',fontsize=4.2,va='top',linespacing=1.4,color='#333')
fa1=f'{OUT}/Layout Pabrik INScom A1 {tag} {REV}.pdf'
if os.environ.get('TXTCHK','1')=='1':
    import textcheck as TC
    _ov=TC.overlaps(fig)
    print(f'TEXT-OVERLAP A1: {len(_ov)} pasang')
    for ar,a_,b_ in _ov[:80]: print(f'  {ar:6.2f} mm2 @({a_[0]:.0f},{a_[1]:.0f})  [{a_[4]}]  x  [{b_[4]}]')
if os.environ.get('DXF_OUT'):
    import dxfexport; dxfexport.export(fig,os.environ['DXF_OUT'])
fig.savefig(fa1); fig.savefig(f'{OUT}/A1_preview.png',dpi=60); plt.close(fig)
print('KDH',round(KDH*100,2),'KDB',round(KDB*100,2),'grass',round(A_GRN),'GB',round(A_GB)); print(fa3); print(fa1)
