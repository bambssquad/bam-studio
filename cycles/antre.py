# antre.py <blender> : antrean render di laptop. Uji -> 12 gambar 4K -> film 60 detik. Bisa ditutup kapan saja, jalan lagi = lanjut dari bingkai terakhir.
import sys,os,json,subprocess,time,ctypes
BL=sys.argv[1]; P=os.path.dirname(os.path.abspath(__file__)); H=os.path.join(os.path.dirname(P),'hasil'); os.makedirs(H,exist_ok=True); CPU=os.environ.get('UJI_CPU'); K=json.load(open(os.path.join(P,'adegan','kerja.json'),encoding='utf-8'))
if CPU: [k.__setitem__('bingkai',2) for k in K]
HENTI=os.path.join(H,'BERHENTI'); LOG=open(os.path.join(H,'log.txt'),'a',encoding='utf-8'); ada=lambda p: os.path.exists(p) and os.path.getsize(p)>2000
if os.path.exists(HENTI): os.remove(HENTI)
def bangun(a):
    try: ctypes.windll.kernel32.SetThreadExecutionState(0x80000003 if a else 0x80000000) # cegah laptop tidur selama render
    except Exception: pass
def ukuran(k,b): return b if not CPU else tuple(max(1,int(x*k)) for x in b)
GB=ukuran(.05,(3840,2160)); FL=ukuran(.1,(1920,816)); SG,SF=(256,128) if not CPU else (4,4)
def status(**k):
    k['waktu']=time.strftime('%Y-%m-%d %H:%M:%S'); t=os.path.join(H,'status.json'); json.dump(k,open(t+'.tmp','w'),indent=1); os.replace(t+'.tmp',t)
def tulis(s): print(s,flush=True); LOG.write(time.strftime('%H:%M:%S ')+s+'\n'); LOG.flush()
def jam(s): return '%d jam %02d menit'%(s//3600,s%3600//60)
def jalan(k,out,w,h,spp,extra,cb):
    e={**os.environ,**k['env'],'APP':os.path.join(P,'app'),'PROJ':os.path.join(P,'prj'),'PYTHONIOENCODING':'utf-8'}
    c=[BL,'-b','--factory-startup','--python',os.path.join(P,'cyc.py'),'--',os.path.join(P,'adegan'),k['n'],out,str(w),str(h),str(spp)]+([] if CPU else ['--gpu'])+['--henti='+HENTI]+extra; r=subprocess.Popen(c,env=e,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace'); ekor=[]
    for l in r.stdout:
        l=l.rstrip(); 
        if l.startswith('BINGKAI') or l.startswith('RENDER'): cb(l)
        elif l.startswith('GPU'): tulis(l)
        if l and not l.startswith('Fra:'): ekor=(ekor+[l])[-25:]
    r.wait(); 
    if r.returncode: LOG.write('\n'.join(ekor)+'\n'); LOG.flush()
    return r.returncode,ekor
bangun(1); rata=None; total=sum(k['bingkai'] for k in K); beres=lambda: sum(ada(os.path.join(H,'film',k['n'],'%05d.png'%i)) for k in K for i in range(k['bingkai']))
try:
    U=os.path.join(H,'uji'); T=[]
    tulis('TAHAP 1/3: uji kecepatan'); status(tahap='uji',gagal=None)
    for k in (K[0],K[4]):
        rc,ek=jalan(k,os.path.join(U,k['n']),*FL,SF,['--jalur='+os.path.join(P,'adegan',k['n']+'_jalur.json'),'--bingkai=0-2'],lambda l: (T.append(float(l.split()[2][:-1])),tulis('  '+l)))
        if rc: 
            m='GPU NVIDIA tidak terbaca oleh Blender' if rc==3 else 'Blender berhenti, kode %s'%rc
            tulis('GAGAL: '+m); status(tahap='uji',gagal=m,ekor=ek[-8:]); sys.exit(1)
    if T: rata=min(T); tulis('Kecepatan: %.1f detik per bingkai. Perkiraan film: %s'%(rata,jam((total-beres())*rata)))
    tulis('TAHAP 2/3: 12 gambar 4K')
    for i,k in enumerate(K):
        p=os.path.join(H,'gambar_4k',k['n']+'.png'); os.makedirs(os.path.dirname(p),exist_ok=True)
        if os.path.exists(HENTI): break
        if ada(p): continue
        rc,ek=jalan(k,p+'.tmp.png',*GB,SG,[],lambda l: tulis('  %d/12 %s %s'%(i+1,k['judul'],l)))
        if rc==0 and ada(p+'.tmp.png'): os.replace(p+'.tmp.png',p)
        else: tulis('  dilewati, gagal: '+k['n'])
        status(tahap='gambar 4K',selesai=i+1,dari=12,detik_per_bingkai=rata,gagal=None)
    if not CPU: K[:]=json.load(open(os.path.join(P,'adegan','kerja.json'),encoding='utf-8')); total=sum(k['bingkai'] for k in K) # daftar film dibaca ulang: boleh diperbarui selama tahap gambar
    tulis('TAHAP 3/3: film %d detik, %d bingkai'%(total//24,total)); t0=time.time(); n0=beres()
    for k in K:
        if os.path.exists(HENTI): break
        def cb(l,k=k):
            n=beres(); d=(time.time()-t0)/max(1,n-n0); s=(total-n)*d; status(tahap='film',adegan=k['n'],selesai=n,dari=total,detik_per_bingkai=round(d,1),sisa=jam(s),gagal=None)
            if n%10==0 or n==total: tulis('  %d/%d bingkai, %.1f detik/bingkai, sisa %s'%(n,total,d,jam(s)))
        for ulang in range(2):
            rc,ek=jalan(k,os.path.join(H,'film',k['n']),*FL,SF,['--jalur='+os.path.join(P,'adegan',k['n']+'_jalur.json')]+(['--bingkai=0-1'] if CPU else []),cb)
            if rc==0: break
            tulis('  Blender berhenti di %s, dicoba lagi'%k['n'])
    n=beres(); tulis('SELESAI' if n==total else 'BERHENTI di %d/%d bingkai. Klik dua kali lagi untuk lanjut.'%(n,total)); status(tahap='selesai' if n==total else 'jeda',selesai=n,dari=total,detik_per_bingkai=rata,gagal=None)
finally: bangun(0)
