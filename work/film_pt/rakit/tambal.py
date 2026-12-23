# tambal.py : potongan 00_pov yang punya frame asli tambahan dibuat ulang, lalu klip disatukan lagi
import sys,os,subprocess; sys.argv=['klip.py','/home/claude/film_r']; exec(open('klip.py').read().split("if __name__=='__main__':")[0])
n='00_pov'
for a,b in ((1024,1040),(1072,1088)):
    ks=sorted(set(range(a,b+1,2))|{i for i in range(a,b+1) if os.path.exists(jalur(n,i))}); o=f'{O}/{n}_{a:05d}.mp4'; assert os.path.exists(o); os.replace(o,o+'.lama'); potong((n,ks,False,o)); print(a,ks)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{O}/{n}.txt','-c','copy',f'{O}/{n}.mp4'],check=True)
