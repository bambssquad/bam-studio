def sheet_prog(pdf):
    import style as S
    PEN=S.PEN
    fig=plt.figure(figsize=A3)
    ax=kop(fig,'PROGRAM RUANG, ZONASI\n& ALUR REPACKING INScom®','ARS-05','—','05 / 05')
    def h(x,y,t): ax.text(x,y,t,fontsize=7.2,weight='bold',va='top')
    ZS={'IN':('#ececec','',  'Receiving & inspeksi masuk'),'QC':('#d4d4d4','xxx','QC lab & uji fungsi'),
        'RM':('#f6f6f6','...','Gudang bahan impor'),'RP':('#bdbdbd','///','Lini repacking & rebranding'),
        'PK':('#e2e2e2','---','Kemasan, label, laser marking'),'BAT':('#9a9a9a','\\\\\\\\','Produk berbaterai LiFePO4'),
        'FG':('#ffffff','oo','Gudang barang jadi'),'OUT':('#b0b0b0','++','Dispatch & e-commerce'),
        'RMA':('#c8c8c8','||','Retur / RMA & servis garansi'),'EXP':('#ffffff','','Cadangan ekspansi')}
    # ---------- 1. alur proses ----------
    h(18,281,'1. ALUR PROSES REPACKING & REBRANDING')
    B=[('KONTAINER\nIMPOR CHINA',20,262),('RECEIVING\nA1',58,262),('INSPEKSI QC\nA2 (AQL, uji)',96,262),('GUDANG BAHAN\nA3–A6',134,262),
       ('REPACKING\nA8–A9',134,236),('BARANG JADI\nB3–B9',96,236),('DISPATCH B1\nE-COM B2',58,236),('TRUK / KURIR\nNASIONAL',20,236)]
    for t,x,y in B:
        ax.add_patch(Rectangle((x,y-7),32,14,fc='white',ec=INK,lw=PEN['m'])); ax.text(x+16,y,t,fontsize=5.0,ha='center',va='center',linespacing=1.25)
    def arr(a,b,ls='solid'): ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='-|>',mutation_scale=6,lw=PEN['s'],color=INK,ls=ls))
    for (t1,x1,y1),(t2,x2,y2) in zip(B[:4],B[1:4]): arr((x1+32,y1),(x2,y2))
    arr((150,255),(150,243));
    for (t1,x1,y1),(t2,x2,y2) in zip(B[4:7],B[5:8]): arr((x1,y1),(x2+32,y2))
    # input kemasan, baterai, retur
    for t,x,y in [('KEMASAN, LABEL,\nLASER MARKING A10–A11',134,212),('PRODUK BERBATERAI\nA12 (kompartemen)',96,212),('RETUR / RMA\nB10',58,212)]:
        ax.add_patch(Rectangle((x,y-6),32,12,fc='white',ec=INK,lw=PEN['h'],ls=(0,(3,1.5)))); ax.text(x+16,y,t,fontsize=4.4,ha='center',va='center',linespacing=1.25)
    arr((150,218),(150,229),'dashed'); arr((112,218),(112,229),'dashed'); arr((74,229),(74,218),'dashed')
    ax.text(18,201,'Di lini repacking: buka kemasan asal → uji fungsi / burn-in (lampu 2–8 jam, PJU surya di area uji outdoor)\n'
                   '→ rebranding (laser marking / label logo INScom®, label SNI & Bahasa Indonesia, kartu garansi) → kemas ulang\n'
                   '→ QC akhir (sampling AQL) → barang jadi. Retur garansi masuk B10, suku cadang kembali ke lini.',fontsize=4.3,va='top',linespacing=1.5)
    # ---------- 2. key plan zonasi ----------
    h(18,183,'2. ZONASI FUNGSI (KEY PLAN)')
    kax=fig.add_axes([18/420,96/297,170/420,80/297]); kax.set_aspect('equal'); kax.axis('off')
    sc=lambda g:[(-a_,b_) for a_,b_ in g.exterior.coords]
    kax.add_patch(MPoly(sc(SITE),fc='white',ec=INK,lw=0.7))
    kax.add_patch(MPoly(sc(jalan_pabrik.buffer(0)),fc='#efefef',ec='none'))
    for x in units:
        lab=f"{x['blok']}{x['no']}"; g=R(x['u0'],x['u1'],x['v0'],x['v1'])
        if x.get('arsir'):
            kax.add_patch(MPoly(sc(g),fc='white',ec=INK,lw=0.3,hatch='....')); continue
        z=ZONE.get(lab,'EXP'); fc,ht,_=ZS[z]
        kax.add_patch(MPoly(sc(g),fc=fc,ec=INK,lw=0.4,hatch=ht))
        c_=g.centroid; kax.text(-c_.x,c_.y,lab,fontsize=3.4,ha='center',va='center',weight='bold',bbox=dict(fc='white',ec='none',pad=0.2))
    for g,lab in [(kantor,'K'),(mess,'M'),(musholla,''),(toilet,''),(pos,''),(genset,''),(tpsb3,''),(util_gwt,''),(util_ipal,'')]:
        kax.add_patch(MPoly(sc(g),fc='#444',ec=INK,lw=0.3))
    kax.add_patch(MPoly(sc(R(300,340,96,176).intersection(INNER.buffer(-1.5))),fc='white',ec=INK,lw=0.4,ls=(0,(3,1.5))))
    kax.set_xlim(-352,30); kax.set_ylim(-6,195)
    for i,(k_,(fc,ht,t)) in enumerate(ZS.items()):
        col=i//5; row=i%5; x0=20+col*86; y0=90-row*5.2
        ax.add_patch(Rectangle((x0,y0-1.8),7,3.6,fc=fc,ec=INK,lw=0.4,hatch=ht)); ax.text(x0+9,y0,t,fontsize=4.3,va='center')
    # ---------- 3. tabel program ----------
    x2=212
    h(x2,281,'3. PROGRAM RUANG')
    rows=[('Zona','Unit','Luas (m²)','Keterangan')]
    for z,(fc,ht,t) in ZS.items():
        us=[x for x in units if not x.get('arsir') and ZONE.get(f"{x['blok']}{x['no']}")==z]
        if not us: continue
        rows.append((t,', '.join(f"{x['blok']}{x['no']}" for x in us),sum(x['luas'] for x in us),
                     {'IN':'dock leveller + ramp kontainer, timbangan','QC':'bench uji, burn-in rack, uji IP & isolasi, ESD',
                      'RM':'rak selektif 4 tingkat, forklift reach','RP':'meja kerja ESD, conveyor, sealer, label printer',
                      'PK':'stok karton/label, mesin laser fiber, printer','BAT':'firewall 2 jam, deteksi panas, sprinkler, SOC ≤50%',
                      'FG':'rak selektif / drive-in, blok proyek','OUT':'staging, pick-pack, marketplace',
                      'RMA':'uji ulang, servis, stok suku cadang','EXP':'cadangan / disewakan'}[z]))
    others=[('Kantor 3 lt','—',540.0,'L1 lobby + showroom, L2 kantor, L3 training dealer'),
            ('Mess 2 lt','—',384.0,'L1 kantin + loker/ganti, L2 kamar'),
            ('Musholla + toilet + pos','—',112.0,'klaster L di gerbang karyawan'),
            ('Genset + TPS B3 + pompa','—',100.0,'B3: baterai, lampu & e-waste rusak'),
            ('Area uji PJU surya','RTH',None,'tiang uji outdoor, sekaligus demo')]
    y=273; cols=[x2,x2+48,x2+86,x2+108]
    for i,r in enumerate(rows+others):
        fw='bold' if i==0 else 'normal'
        for j,v in enumerate(r):
            s_=v if isinstance(v,str) else ('—' if v is None else f"{v:,.0f}".replace(',','.'))
            ax.text(cols[j]+(18 if j==2 else 0),y,s_,fontsize=4.3 if j!=3 else 3.9,va='top',weight=fw,ha='right' if j==2 else 'left')
        ax.plot([x2,405],[y-3.4,y-3.4],c=INK if i in (0,len(rows)-1) else '#bbb',lw=0.5 if i in (0,len(rows)-1) else 0.3)
        y-=4.3
    # ---------- 4. kebutuhan khusus ----------
    y-=3
    h(x2,y,'4. KEBUTUHAN KHUSUS REPACKING ELEKTRONIK'); y-=7
    ax.text(x2,y,('• Lantai epoxy + area ESD (anti-statik) di QC & lini repacking; meja kerja grounded.\n'
                  '• Penerangan 300–500 lux di lini (LED highbay INScom), ventilasi/exhaust untuk laser marking.\n'
                  '• Produk berbaterai LiFePO4 (PJU surya): kompartemen terpisah firewall, deteksi panas/asap,\n'
                  '  sprinkler, jarak rak ke dinding, SOC simpan ±30–50%, karantina unit rusak.\n'
                  '• Dock leveller + ramp kontainer 40\' di A1 (masuk) & B1 (keluar); forklift charging room.\n'
                  '• Listrik: trafo/gardu + genset + ATS untuk lini & server; PV atap gudang (brand surya INScom).\n'
                  '• CCTV & akses kontrol (barang bernilai, retur), ruang server/WMS, Wi-Fi gudang.\n'
                  '• Kantin, loker, toilet sesuai jumlah karyawan; P3K & klinik kecil; jalur evakuasi.'),
            fontsize=4.2,va='top',linespacing=1.5)
    y-=44
    h(x2,y,'5. IZIN & STANDAR PRODUK (CEK)'); y-=7
    ax.text(x2,y,('• KBLI sesuai kegiatan (perdagangan besar alat listrik + jasa pengepakan) di OSS + API-U.\n'
                  '• Produk SNI wajib (lampu, saklar, kotak kontak, MCB): SPPT-SNI atas nama pemilik merek/importir,\n'
                  '  label SNI & Bahasa Indonesia, Nomor Pendaftaran Barang (NPB) bila disyaratkan.\n'
                  '• Proyek PJU pemerintah umumnya mensyaratkan TKDN — repacking saja nilai TKDN-nya rendah.\n'
                  '• Limbah B3 (baterai, lampu rusak): TPS B3 berizin + manifest pengangkut (PP 22/2021).\n'
                  '• Persetujuan lingkungan & K3 (penyimpanan baterai lithium, forklift, listrik).'),
            fontsize=4.2,va='top',linespacing=1.5)
    ax.text(18,56,'Catatan: program disusun dari profil produk INScom® (penerangan, komponen industri, aksesoris, tools); kapasitas & jumlah karyawan dikonfirmasi pemilik.',
            fontsize=4.4,style='italic',color='#444',va='top')
    pdf.savefig(fig); fig.savefig(f'{OUT}/ARS-05_preview.png',dpi=110); plt.close(fig)

