# gabung 13 PDF + webp viewer + galeri d1–d8 + sheets.json
import os,json,subprocess,shutil,glob
from PIL import Image, ImageOps
O='/home/claude/gam/out'; PD='/home/claude/eng/projects/mojowiryo'; A=PD+'/assets'
L=[('ARS-00','Sampul & daftar gambar'),('ARS-01','Situasi'),('ARS-02','Denah gudang tipikal'),('ARS-03','Tampak gudang'),('ARS-04','Potongan gudang'),('ARS-05','Detail arsitektur'),('ARS-06','Aksonometri terurai'),('ARS-07','Detail gerbang & perkerasan'),
('STR-01','Rencana pondasi & sloof'),('STR-02','Detail pondasi & beton'),('STR-03','Rencana kolom & atap'),('STR-04','Detail sambungan baja'),('STR-05','Detail jembatan')]
for n,_ in L: assert os.path.exists(f'{O}/{n}.pdf'),n
SET='/home/claude/gam/Gamtek Pabrik INScom Mojowiryo Rev1 13 lembar A1.pdf'
subprocess.run(['pdfunite',*[f'{O}/{n}.pdf' for n,_ in L],SET],check=True)
for f in glob.glob(PD+'/in/*.pdf'): os.remove(f)
shutil.copy(SET,PD+'/in/Gamtek_Rev1_Mojowiryo.pdf'); shutil.copy(SET,A+'/dwg/set.pdf')
for f in glob.glob(A+'/dwg/*.webp'): os.remove(f)
def trim(im):
    g=ImageOps.invert(im.convert('L')); bb=g.point(lambda v:255 if v>24 else 0).getbbox(); return im.crop(bb) if bb else im
sh=[]; ims={}
for k,(n,t) in enumerate(L,1):
    pre=f'/tmp/l{k}'; subprocess.run(['pdftocairo','-png','-r','100','-singlefile',f'{O}/{n}.pdf',pre],check=True)
    im=trim(Image.open(pre+'.png').convert('RGB')); s=3200/max(im.size); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS) if s<1 else im
    im.save(f'{A}/dwg/{k}.webp',quality=74,method=5); os.remove(pre+'.png'); ims[n]=(k,im); sh.append(dict(k=k,pdf='Gamtek_Rev1_Mojowiryo.pdf',page=k,title=f'{n} {t}',w=im.width,h=im.height))
G=[('ARS-01','Kompleks dari udara'),('STR-01','Pondasi dan sloof'),('STR-03','Rangka baja 24 gudang'),('STR-04','Kuda-kuda dari lantai gudang'),('ARS-04','Potongan melintang'),('ARS-02','Isi gudang dari atas, atap dibuka'),('ARS-03','Muka gudang A1'),('STR-02','Pondasi sepanjang as')]
T=dict(L); gal=[]
for i,(n,r) in enumerate(G,1):
    k,im=ims[n]; s=1200/im.height; im.resize((round(im.width*s),1200),Image.LANCZOS).save(f'{A}/gal/d{i}.webp',quality=80); gal.append(dict(d=f'{n} {T[n]}',r=r,a=round(im.width/im.height,4),k=i,sheet=k))
lb=dict(aa=5,bb=5,dn=3); json.dump(dict(sheets=sh,gal=gal,lembar=lb),open(PD+'/sheets.json','w'),indent=1,ensure_ascii=False)
s=open(PD+'/project.json').read(); p=json.loads(s); p['lembar']=lb; json.dump(p,open(PD+'/project.json','w'),ensure_ascii=False,indent=1)
z='/home/claude/gam/Gamtek DXF Pabrik INScom Mojowiryo Rev1.zip'
if os.path.exists(z): os.remove(z)
d=sorted(glob.glob(O+'/*.dxf')); assert len(d)==13,len(d); subprocess.run(['zip','-q','-9','-j',z,*d],check=True)
for f in (SET,z): print(os.path.basename(f),round(os.path.getsize(f)/1e6,1),'MB')
print(sum(os.path.getsize(f) for f in glob.glob(A+'/dwg/*.webp'))/1e6)
