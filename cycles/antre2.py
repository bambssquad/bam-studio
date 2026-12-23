# antre2.py <blender> : pekerja render di laptop. Membaca paket/antre.json berulang-ulang; tiap tugas = satu panggilan cyc.py (gambar diam atau potongan film).
# Hanya menjalankan Blender dengan cyc.py di folder ini. Bingkai yang sudah ada dilewati, jadi jendela boleh ditutup lalu dibuka lagi.
import sys,os,json,subprocess,time,ctypes,threading
BL=sys.argv[1]; P=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(P); H=os.path.join(R,'hasil'); os.makedirs(H,exist_ok=True); CPU=os.environ.get('UJI_CPU')
HENTI=os.path.join(H,'BERHENTI'); LOG=open(os.path.join(H,'log2.txt'),'a',encoding='utf-8'); ada=lambda p: os.path.exists(p) and os.path.getsize(p)>2000; gagal={}
if os.path.exists(HENTI): os.remove(HENTI)
def bangun(a):
    try: ctypes.windll.kernel32.SetThreadExecutionState(0x80000003 if a else 0x80000000)
    except Exception: pass
def tulis(s): print(s,flush=True); LOG.write(time.strftime('%H:%M:%S ')+s+'\n'); LOG.flush(); os.fsync(LOG.fileno())
def status(**k): 
    k['waktu']=time.strftime('%Y-%m-%d %H:%M:%S'); t=os.path.join(H,'status2.json'); f=open(t+'.tmp','w'); json.dump(k,f,indent=1); f.flush(); os.fsync(f.fileno()); f.close(); os.replace(t+'.tmp',t)
jam=lambda s:'%d jam %02d menit'%(s//3600,s%3600//60)
def tugas():
    try: return json.load(open(os.path.join(P,'antre.json'),encoding='utf-8'))
    except Exception: return []
nama=lambda t,i: ('z_%04d.exr' if t.get('z') else '%05d.png')%i # z: peta jarak untuk bingkai antara
def kurang(t):
    o=os.path.join(H,t['out'])
    if t['jenis']=='gambar': return 0 if ada(o) else 1
    a,b=t['bingkai']; return sum(not ada(os.path.join(o,nama(t,i))) for i in range(a,b+1) if (i-a)%t.get('langkah',1)==0 or i==b)
def jalan(t,semua):
    o=os.path.join(H,t['out']); os.makedirs(o if t['jenis']=='film' else os.path.dirname(o),exist_ok=True); D=os.path.join(P,t.get('dir','adegan')); e={**os.environ,**{k:str(v) for k,v in t.get('env',{}).items()},'APP':os.path.join(P,'app'),'PROJ':os.path.join(P,'prj'),'PYTHONIOENCODING':'utf-8','LANGKAH':str(t.get('langkah',1)),'JEDA':JEDA}
    for k in ('PUSTAKA','HDRI'):
        if e.get(k): e[k]=os.path.join(P,'aset',os.path.basename(e[k]))
    out=o if t['jenis']=='film' else o+'.tmp.png'; c=[BL,'-b','-t','8','--factory-startup','--python',os.path.join(P,'cyc.py'),'--',D,t['n'],out,str(t['w']),str(t['h']),str(t['spp'])]+([] if CPU else ['--gpu'])+['--henti='+HENTI]
    if t['jenis']=='film': c+=['--jalur='+os.path.join(D,t.get('jalur',t['n']+'_jalur.json')),'--bingkai=%d-%d'%tuple(t['bingkai'])]
    r=subprocess.Popen(c,env=e,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace'); hemat(r); ekor=[]; t0=time.time(); n=0
    for l in r.stdout:
        l=l.rstrip()
        if l.startswith('RENDER'): tulis('  %s %s'%(t['out'],l))
        elif l.startswith('BINGKAI'):
            n+=1; d=(time.time()-t0)/n; sisa=sum(kurang(x) for x in semua if x['jenis']=='film'); status(tahap='film',adegan=t['n'],sisa_bingkai=sisa,detik_per_bingkai=round(d,1),sisa=jam(sisa*d))
            if n%12==0: tulis('  %s %s, sisa %d bingkai, %s'%(t['out'],l,sisa,jam(sisa*d)))
        if l and not l.startswith('Fra:'): ekor=(ekor+[l])[-25:]
    r.wait()
    if r.returncode or kurang(t): LOG.write('\n'.join(ekor)+'\n'); LOG.flush()
    if t['jenis']=='gambar' and ada(out): os.replace(out,o)
    if kurang(t) and not os.path.exists(HENTI): gagal[t['out']]=gagal.get(t['out'],0)+1; tulis('  GAGAL %s (kode %s)'%(t['out'],r.returncode))
def hemat(r): # Blender dipindah ke inti hemat (E-core) dan mode efisien: prosesor jauh lebih dingin, kerja berat tetap di GPU
    try:
        k=ctypes.windll.kernel32; h=ctypes.c_void_p(int(r._handle)); k.SetProcessAffinityMask.argtypes=[ctypes.c_void_p,ctypes.c_size_t]; n=os.cpu_count() or 0; a=k.SetProcessAffinityMask(h,0xFFFF0000) if n==32 else 0
        class PT(ctypes.Structure): _fields_=[('v',ctypes.c_ulong),('c',ctypes.c_ulong),('s',ctypes.c_ulong)]
        
        try: eko=int(json.load(open(os.path.join(P,'mode.json'))).get('eko',0))
        except Exception: eko=0
        q=PT(1,1,1) if eko else PT(1,1,0); k.SetProcessInformation.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_ulong]; b=k.SetProcessInformation(h,4,ctypes.byref(q),ctypes.sizeof(q)); tulis('  inti hemat: %s, mode efisien: %s'%(bool(a),bool(b and eko)))
    except Exception as e: tulis('  inti hemat gagal: '+repr(e)[:100])
# ---- pemantau suhu, daya, charger: dicatat tiap 5 detik ke hasil/suhu.csv (langsung ditulis ke disk), dan menjeda render kalau berbahaya
JEDA=os.path.join(H,'JEDA'); NW=0x08000000 if os.name=='nt' else 0
class BAT(ctypes.Structure): _fields_=[('ac',ctypes.c_ubyte),('flag',ctypes.c_ubyte),('persen',ctypes.c_ubyte),('r',ctypes.c_ubyte),('sisa',ctypes.c_ulong),('penuh',ctypes.c_ulong)]
def pantau():
    q='temperature.gpu,power.draw,clocks.gr,utilization.gpu,clocks_throttle_reasons.active,memory.used'; F=open(os.path.join(H,'suhu.csv'),'a',encoding='utf-8'); F.write('waktu,charger,baterai,suhu_gpu,watt_gpu,mhz,pakai_gpu,batas,memori,zona_panas\n'); zona=''; i=0; jd=False
    while True:
        try:
            b=BAT(); ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(b)); g=subprocess.run(['nvidia-smi','--query-gpu='+q,'--format=csv,noheader,nounits'],capture_output=True,text=True,timeout=20,creationflags=NW).stdout.strip().replace(' ','')
            if i%3==0:
                try: z=subprocess.run(['typeperf',r'\Thermal Zone Information(*)\Temperature','-sc','1'],capture_output=True,text=True,timeout=25,creationflags=NW).stdout.splitlines(); zona='/'.join('%.0f'%(float(v.strip('"'))-273) for v in z[2].split(',')[1:]) if len(z)>2 else ''
                except Exception: zona='?'
            F.write('%s,%d,%d,%s,%s\n'%(time.strftime('%H:%M:%S'),b.ac,b.persen,g,zona)); F.flush(); os.fsync(F.fileno()); suhu=float(g.split(',')[0]) if g else 0
            zp=max([float(v) for v in zona.split('/') if v.replace('.','').isdigit()] or [0])
            bahaya='charger lepas' if b.ac==0 else 'baterai %d persen'%b.persen if b.persen<25 else 'GPU %d C'%suhu if suhu>=87.5 else 'zona panas %d C'%zp if zp>=98 else ''
            if bahaya and not jd: open(JEDA,'w').write(bahaya); jd=True; tulis('JEDA: '+bahaya)
            elif jd and b.ac==1 and b.persen>=35 and suhu<72 and zp<90: os.remove(JEDA); jd=False; tulis('Lanjut lagi')
        except Exception as e:
            try: F.write('# '+repr(e)[:160]+'\n'); F.flush()
            except Exception: pass
        i+=1; time.sleep(5)
def periksa():
    try: subprocess.run([sys.executable,'-I',os.path.join(P,'cek_laptop.py'),os.path.join(H,'diagnosa')],creationflags=NW,timeout=400); tulis('Catatan laptop tersimpan')
    except Exception as e: tulis('cek laptop: '+repr(e)[:120])
def saring(): # bingkai yang rusak karena listrik putus diganti nama supaya dirender ulang
    n=0
    for t in tugas():
        o=os.path.join(H,t['out']); L_=[o] if t['jenis']=='gambar' else [os.path.join(o,x) for x in (os.listdir(o) if os.path.isdir(o) else []) if x.endswith('.png')]
        for p in L_:
            if not os.path.exists(p): continue
            try: f=open(p,'rb'); a=f.read(8); f.seek(-12,2); z=f.read(12); f.close(); ok=a==b'\x89PNG\r\n\x1a\n' and z[4:8]==b'IEND'
            except Exception: ok=False
            if not ok: os.replace(p,p+'.rusak'); n+=1
    if n: tulis('%d bingkai rusak akan dirender ulang'%n)
if os.path.exists(JEDA): os.remove(JEDA)
saring(); [threading.Thread(target=f_,daemon=True).start() for f_ in (pantau,periksa)]
bangun(1); tulis('Pekerja render siap. Tutup jendela untuk jeda.'); diam=time.time()
try:
    while not os.path.exists(HENTI):
        T=tugas(); S=[t for t in T if kurang(t) and gagal.get(t['out'],0)<6]
        if not S:
            status(tahap='menunggu tugas'); 
            if time.time()-diam>4*3600: tulis('Tidak ada tugas selama 4 jam, selesai.'); break
            time.sleep(4); continue
        t=S[0]; tulis('%s: %s'%(t['jenis'],t['out'])); jalan(t,T); diam=time.time()
finally: bangun(0)
