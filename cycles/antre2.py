# antre2.py <blender> : pekerja render di laptop. Membaca paket/antre.json berulang-ulang; tiap tugas = satu panggilan cyc.py (gambar diam atau potongan film).
# Hanya menjalankan Blender dengan cyc.py di folder ini. Bingkai yang sudah ada dilewati, jadi jendela boleh ditutup lalu dibuka lagi.
import sys,os,json,subprocess,time,ctypes
BL=sys.argv[1]; P=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(P); H=os.path.join(R,'hasil'); os.makedirs(H,exist_ok=True); CPU=os.environ.get('UJI_CPU')
HENTI=os.path.join(H,'BERHENTI'); LOG=open(os.path.join(H,'log2.txt'),'a',encoding='utf-8'); ada=lambda p: os.path.exists(p) and os.path.getsize(p)>2000; gagal={}
if os.path.exists(HENTI): os.remove(HENTI)
def bangun(a):
    try: ctypes.windll.kernel32.SetThreadExecutionState(0x80000003 if a else 0x80000000)
    except Exception: pass
def tulis(s): print(s,flush=True); LOG.write(time.strftime('%H:%M:%S ')+s+'\n'); LOG.flush()
def status(**k): 
    k['waktu']=time.strftime('%Y-%m-%d %H:%M:%S'); t=os.path.join(H,'status2.json'); json.dump(k,open(t+'.tmp','w'),indent=1); os.replace(t+'.tmp',t)
jam=lambda s:'%d jam %02d menit'%(s//3600,s%3600//60)
def tugas():
    try: return json.load(open(os.path.join(P,'antre.json'),encoding='utf-8'))
    except Exception: return []
def kurang(t):
    o=os.path.join(H,t['out'])
    if t['jenis']=='gambar': return 0 if ada(o) else 1
    a,b=t['bingkai']; return sum(not ada(os.path.join(o,'%05d.png'%i)) for i in range(a,b+1))
def jalan(t,semua):
    o=os.path.join(H,t['out']); os.makedirs(o if t['jenis']=='film' else os.path.dirname(o),exist_ok=True); D=os.path.join(P,t.get('dir','adegan')); e={**os.environ,**{k:str(v) for k,v in t.get('env',{}).items()},'APP':os.path.join(P,'app'),'PROJ':os.path.join(P,'prj'),'PYTHONIOENCODING':'utf-8'}
    for k in ('PUSTAKA','HDRI'):
        if e.get(k): e[k]=os.path.join(P,'aset',os.path.basename(e[k]))
    out=o if t['jenis']=='film' else o+'.tmp.png'; c=[BL,'-b','--factory-startup','--python',os.path.join(P,'cyc.py'),'--',D,t['n'],out,str(t['w']),str(t['h']),str(t['spp'])]+([] if CPU else ['--gpu'])+['--henti='+HENTI]
    if t['jenis']=='film': c+=['--jalur='+os.path.join(D,t.get('jalur',t['n']+'_jalur.json')),'--bingkai=%d-%d'%tuple(t['bingkai'])]
    r=subprocess.Popen(c,env=e,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace'); ekor=[]; t0=time.time(); n=0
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
bangun(1); tulis('Pekerja render siap. Tutup jendela untuk jeda.'); diam=time.time()
try:
    while not os.path.exists(HENTI):
        T=tugas(); S=[t for t in T if kurang(t) and gagal.get(t['out'],0)<2]
        if not S:
            status(tahap='menunggu tugas'); 
            if time.time()-diam>4*3600: tulis('Tidak ada tugas selama 4 jam, selesai.'); break
            time.sleep(4); continue
        t=S[0]; tulis('%s: %s'%(t['jenis'],t['out'])); jalan(t,T); diam=time.time()
finally: bangun(0)
