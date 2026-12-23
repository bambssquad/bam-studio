# cek_laptop.py <folder> : hanya membaca catatan Windows (log sistem, baterai, daya, GPU) untuk mencari penyebab laptop mati mendadak. Tidak mengubah apa pun.
import sys,os,subprocess
O=sys.argv[1]; os.makedirs(O,exist_ok=True); NW=0x08000000 if os.name=='nt' else 0
def j(n,*c,t=90):
    try: r=subprocess.run(list(c),capture_output=True,timeout=t,creationflags=NW); b=r.stdout+(b'\n[stderr] '+r.stderr if r.stderr else b'')
    except Exception as e: b=repr(e).encode()
    open(os.path.join(O,n),'wb').write(b)
W="TimeCreated[timediff(@SystemTime) <= 604800000]"; ID=' or '.join('EventID=%d'%i for i in (41,6008,1074,1076,42,107,109,506,507,1001,12,13,86,105,125,172,187,524,566,4101,153,14,13,6005,6006,6013,37,55,88,89))
j('mati_xml.txt','wevtutil','qe','System','/q:*[System[(EventID=41 or EventID=6008 or EventID=1074 or EventID=1001) and %s]]'%W,'/f:xml','/c:60','/rd:true')
j('daya.txt','wevtutil','qe','System','/q:*[System[(%s) and %s]]'%(ID,W),'/f:text','/c:160','/rd:true')
j('kritis.txt','wevtutil','qe','System','/q:*[System[(Level=1 or Level=2) and %s]]'%W,'/f:text','/c:80','/rd:true')
j('whea.txt','wevtutil','qe','System',"/q:*[System[Provider[@Name='Microsoft-Windows-WHEA-Logger'] and %s]]"%W,'/f:text','/c:40','/rd:true')
j('nvidia_log.txt','wevtutil','qe','System',"/q:*[System[Provider[@Name='nvlddmkm'] and %s]]"%W,'/f:text','/c:40','/rd:true')
j('nvidia.txt','nvidia-smi','-q','-d','TEMPERATURE,POWER,PERFORMANCE,CLOCK'); j('rencana.txt','powercfg','/getactivescheme'); j('setelan.txt','powercfg','/q'); j('tidur.txt','powercfg','/a')
j('baterai.txt','powercfg','/batteryreport','/output',os.path.join(O,'baterai.html'),'/duration','7')
j('model.txt','reg','query',r'HKLM\HARDWARE\DESCRIPTION\System\BIOS'); j('cpu.txt','reg','query',r'HKLM\HARDWARE\DESCRIPTION\System\CentralProcessor\0','/v','ProcessorNameString'); j('dump.txt','cmd','/c','dir',r'C:\Windows\Minidump',r'C:\Windows\MEMORY.DMP',r'C:\Windows\LiveKernelReports'); j('proses.txt','tasklist','/fo','csv')
open(os.path.join(O,'selesai.txt'),'w').write('ok')
