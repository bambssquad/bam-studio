# barang_lib.py : rakit barang bekas dipakai (jaket, ransel, helm, botol, kertas gambar, gulungan) jadi barang.blend untuk render Cycles
import bpy,math,os,random
import numpy as np
from mathutils import Vector,Matrix
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; H='/home/claude/obj/'; OUT=[]
def impor(f,nama,ukur,sumbu='z',rot=(0,0,0),pilih=None,maks=60000):
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=H+f); bpy.context.view_layer.update(); new=[o for o in bpy.data.objects if o not in a]; ms=[o for o in new if o.type=='MESH']
    if pilih: ms=[o for o in ms if pilih(o)]
    for o in ms:
        mw=o.matrix_world.copy(); o.parent=None; o.data=o.data.copy(); o.data.transform(mw); o.matrix_world=Matrix()
        if mw.determinant()<0: o.data.flip_normals()
        if o.data.uv_layers: o.data.uv_layers[0].name='UVMap'
    for o in new:
        if o not in ms:
            try: bpy.data.objects.remove(o)
            except ReferenceError: pass
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in ms]; bpy.context.view_layer.objects.active=ms[0]
    if len(ms)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; o.name='brg_'+nama; o.data.name='brg_'+nama
    n=len(o.data.polygons)
    if n>maks: m=o.modifiers.new('d','DECIMATE'); m.ratio=maks/n; bpy.ops.object.modifier_apply(modifier='d')
    for ax,r in zip('XYZ',rot): r and o.data.transform(Matrix.Rotation(math.radians(r),4,ax))
    V=np.array([v.co for v in o.data.vertices]); lo,hi=V.min(0),V.max(0); k=ukur/(hi-lo)['xyz'.index(sumbu)]; o.data.transform(Matrix.Scale(k,4)@Matrix.Translation(-Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2])))); o.data.update()
    print('BRG',nama,((hi-lo)*k).round(3).tolist(),len(o.data.polygons)); OUT.append(o); return o
def mat(nm,img=None,rgb=(.9,.9,.88),rough=.85,**k):
    M=bpy.data.materials.new(nm); M.use_nodes=True; N=M.node_tree.nodes; P=N['Principled BSDF']; P.inputs['Roughness'].default_value=rough; P.inputs['Base Color'].default_value=(*rgb,1)
    if img: t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); M.node_tree.links.new(t.outputs[0],P.inputs['Base Color'])
    for a,v in k.items(): P.inputs[a.replace('_',' ')].default_value=v
    return M
class Kum: # kumpul mesh sederhana
    def __init__(s): s.v=[];s.f=[];s.u=[];s.m=[];s.M=[]
    def tambah(s,v,f,uv,mt):
        if mt not in s.M: s.M.append(mt)
        b=len(s.v); s.v+=v; s.f+=[tuple(b+i for i in q) for q in f]; s.u+=[[uv[i] for i in q] for q in f]; s.m+=[s.M.index(mt)]*len(f)
    def jadi(s,nama,halus=True):
        me=bpy.data.meshes.new('brg_'+nama); me.from_pydata(s.v,[],s.f); l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.array([c for q in s.u for p in q for c in p],np.float32)); [me.materials.append(x) for x in s.M]; me.polygons.foreach_set('material_index',s.m); me.polygons.foreach_set('use_smooth',[halus]*len(s.f)); me.update(); o=bpy.data.objects.new('brg_'+nama,me); sc.collection.objects.link(o); OUT.append(o); V=np.array(s.v); print('BRG',nama,(V.max(0)-V.min(0)).round(3).tolist(),len(s.f)); return o
KP=[mat(f'kertas{i}',H+f'ktex/a4_{i}.jpg') for i in range(6)]; KG=[mat(f'gambar{i}',H+f'ktex/{f}') for i,f in enumerate(sorted(x for x in os.listdir(H+'ktex') if x.startswith('g')))]; PUTIH=mat('kertas_polos',rgb=(.86,.86,.84)); KARET=mat('karet',rgb=(.45,.12,.05),rough=.5)
def lembar(K,w,h,mt,x=0,y=0,z=0,r=0,lengkung=.0,sudut=.0,rng=None,nx=14,ny=18): # kertas dengan pojok terangkat
    v=[];uv=[];f=[]; c,s=math.cos(r),math.sin(r); q=[rng.random()*sudut if rng else sudut for _ in range(4)]
    for j in range(ny+1):
        for i in range(nx+1):
            a,b=i/nx,j/ny; X=(a-.5)*w; Y=(b-.5)*h; Z=z+lengkung*max(0,abs(a-.5)*2-.45)**2*3.3
            for n,(ca,cb) in enumerate(((0,0),(1,0),(0,1),(1,1))): d=math.hypot((a-ca)*w,(b-cb)*h)/min(w,h); Z+=q[n]*max(0,1-d/.42)**2
            v.append((x+X*c-Y*s,y+X*s+Y*c,Z)); uv.append((a,b))
    for j in range(ny):
        for i in range(nx): k=j*(nx+1)+i; f.append((k,k+1,k+nx+2,k+nx+1))
    K.tambah(v,f,uv,mt)
def balok(K,w,h,t,mt,x,y,z,r):
    c,s=math.cos(r),math.sin(r); v=[(x+a*w/2*c-b*h/2*s,y+a*w/2*s+b*h/2*c,z+e*t) for e in (0,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; K.tambah(v,[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],[(0,0)]*8,mt)
for n in range(4): # lembar lepas 2-4 A4
    R=random.Random(n+3); K=Kum(); z=.0006
    for i in range(R.choice((2,3,3,4))): lembar(K,.21,.297,KP[(n*2+i)%6] if i or R.random()<.8 else PUTIH,R.uniform(-.05,.05)*(i>0),R.uniform(-.04,.04)*(i>0),z,R.uniform(-.28,.28)*(i>0),0,.012,R); z+=.0011
    K.jadi(f'kertas_{n}')
for n in range(2): # tumpukan berkas
    R=random.Random(n+40); K=Kum(); z=0
    for i in range(9+3*n): t=R.uniform(.0018,.0042); balok(K,.21,.297,t*.93,PUTIH,R.uniform(-.004,.004),R.uniform(-.005,.005),z,R.uniform(-.022,.022)); z+=t
    lembar(K,.21,.297,KP[(n*3+1)%6],.004,.002,z+.0005,.03,0,.01,R); K.jadi(f'tumpuk_{n}',False)
for n in range(3): K=Kum(); R=random.Random(n+70); lembar(K,.42,.297,KG[(n*2+1)%len(KG)],0,0,.0006,0,0,.016,R,20,14); K.jadi(f'a3_{n}')
for n in range(2): K=Kum(); R=random.Random(n+90); lembar(K,.841,.594,KG[n*2],0,0,.0008,0,.035,.03,R,40,26); lembar(K,.841,.594,KG[n*2+1],-.02,.018,.0024,.03,.030,.035,R,40,26); K.jadi(f'a1_{n}')
def gulung(K,L,r0,mt,x,y,z,arah,put=2.6): # gulungan gambar: spiral
    m=90; v=[];uv=[];f=[]; c,s=math.cos(arah),math.sin(arah)
    for i in range(m+1):
        t=i/m; a=t*put*2*math.pi; r=r0*(.62+.38*t)
        for e in (0,1): X=(e-.5)*L; Y=math.cos(a)*r; v.append((x+X*c-Y*s,y+X*s+Y*c,z+math.sin(a)*r)); uv.append((e,t))
    for i in range(m): k=i*2; f.append((k,k+1,k+3,k+2))
    K.tambah(v,f,uv,mt)
    for q in (-.12,.16): # gelang karet
        v=[];f=[];
        for i in range(24):
            a=i/24*2*math.pi
            for e in (-.0015,.0015): X=q*L+e; Y=math.cos(a)*(r0*1.012); v.append((x+X*c-Y*s,y+X*s+Y*c,z+math.sin(a)*r0*1.012))
        for i in range(24): k=i*2; j=(i+1)%24*2; f.append((k,k+1,j+1,j))
        K.tambah(v,f,[(0,0)]*48,KARET)
for n in range(2): K=Kum(); R=random.Random(n+7); x=0; [gulung(K,.62,.026+.006*(i%2),PUTIH if i%2 else KG[i%len(KG)],0+R.uniform(-.04,.04),.068*i,.026+.006*(i%2),R.uniform(-.05,.05)) for i in range(2+n)]; K.jadi(f'gulung_{n}')
def putar(K,prof,mt,m=40): # benda bubut
    v=[(r*math.cos(i/m*2*math.pi),r*math.sin(i/m*2*math.pi),z) for r,z in prof for i in range(m)]; f=[(a*m+i,a*m+(i+1)%m,(a+1)*m+(i+1)%m,(a+1)*m+i) for a in range(len(prof)-1) for i in range(m)]; K.tambah(v,f,[(0,0)]*len(v),mt)
AIR=mat('air_botol',rgb=(.97,.99,1),rough=.02,Transmission_Weight=1,IOR=1.33); TUTUP=mat('tutup',rgb=(.02,.16,.55),rough=.35); LABEL=mat('label',rgb=(.10,.36,.72),rough=.4); LB2=mat('label2',rgb=(.86,.87,.88),rough=.4)
K=Kum(); pr=[(0,.0),(.024,.0),(.029,.004),(.0305,.012)]+[(.0305-.0016*(i%2),.018+i*.0055) for i in range(8)]+[(.0305,.066),(.0305,.118)]+[(.0305-.0014*(i%2),.124+i*.0055) for i in range(4)]+[(.0300,.150),(.026,.165),(.018,.180),(.0125,.190),(.0125,.2)]; putar(K,pr+[(0,.2)],AIR); putar(K,[(.0308,.068),(.0308,.084)],LABEL); putar(K,[(.0308,.084),(.0308,.112)],LB2); putar(K,[(.0308,.112),(.0308,.116)],LABEL); putar(K,[(0.0149,.192),(.0149,.206),(.0139,.2075),(0,.2075)],TUTUP); K.jadi('botol_air')
KER=mat('keramik',rgb=(.83,.83,.81),rough=.18); KOPI=mat('kopi',rgb=(.035,.016,.007),rough=.05)
K=Kum(); putar(K,[(0,0),(.027,0),(.029,.003),(.038,.03),(.0405,.078),(.0395,.079),(.0375,.077),(.0355,.032),(.03,.010),(0,.008)],KER); putar(K,[(.0372,.064),(0,.064)],KOPI)
m=16; v=[];f=[]; g=18 # pegangan
for i in range(g+1):
    a=-math.pi/2+math.pi*i/g; cx=.0385+.024*math.cos(a); cz=.042+.023*math.sin(a)
    for j in range(8): b=j/8*2*math.pi; rr=.0042*math.cos(b); v.append((cx+rr*math.cos(a),.0055*math.sin(b),cz+rr*math.sin(a)))
for i in range(g):
    for j in range(8): f.append((i*8+j,i*8+(j+1)%8,(i+1)*8+(j+1)%8,(i+1)*8+j))
K.tambah(v,f,[(0,0)]*len(v),KER); K.jadi('mug')
impor('glb2/4348be24.glb','jaket_0',.70); impor('glb2/94f5ad34.glb','ransel_0',.46); impor('glb2/43e1596b.glb','helm_a',.285); impor('glb2/a4d4ef2f.glb','helm_b',.265); impor('glb2/17725e7b.glb','helm_k',.29,'x'); impor('glb2/0732e0df.glb','tas',.36); impor('glb2/4fc14ea5.glb','koran',.30,'y')
impor('glb2/f3f4dc42.glb','tumbler',.25,pilih=lambda o:any('Thermos' in m.name for m in o.data.materials))
impor('ph/binder_notebook/binder_notebook.gltf','binder_a',.2,'y',pilih=lambda o:'closed' in o.name); impor('ph/binder_notebook/binder_notebook.gltf','binder_b',.2,'y',pilih=lambda o:'closed' not in o.name)
impor('ph/book_encyclopedia_set_01/book_encyclopedia_set_01.gltf','buku',.55,'x')
def warna(dari,nama,h,sa,va): # varian warna dari benda yang sama
    o=bpy.data.objects['brg_'+dari]; q=o.copy(); q.data=o.data.copy(); q.name=q.data.name='brg_'+nama; sc.collection.objects.link(q); OUT.append(q)
    for i,m in enumerate(q.data.materials):
        m=m.copy(); q.data.materials[i]=m; N=m.node_tree.nodes; L=m.node_tree.links; P=next(x for x in N if x.type=='BSDF_PRINCIPLED'); l=P.inputs['Base Color'].links
        if not l: continue
        s_=l[0].from_socket; k=N.new('ShaderNodeHueSaturation'); k.inputs['Hue'].default_value=h; k.inputs['Saturation'].default_value=sa; k.inputs['Value'].default_value=va; L.new(s_,k.inputs['Color']); L.new(k.outputs[0],P.inputs['Base Color'])
def cerah(nm,sa,va):
    for m in bpy.data.objects['brg_'+nm].data.materials:
        N=m.node_tree.nodes; L=m.node_tree.links; P=next(x for x in N if x.type=='BSDF_PRINCIPLED'); s_=P.inputs['Base Color'].links[0].from_socket; k=N.new('ShaderNodeHueSaturation'); k.inputs['Saturation'].default_value=sa; k.inputs['Value'].default_value=va; L.new(s_,k.inputs['Color']); L.new(k.outputs[0],P.inputs['Base Color'])
warna('jaket_0','jaket_1',.5,.12,.30); warna('jaket_0','jaket_2',.98,.75,.75); warna('ransel_0','ransel_1',.5,.05,.35); warna('ransel_0','ransel_2',.94,1.5,.7)
for m in bpy.data.materials:
    for n in (m.node_tree.nodes if m.use_nodes else []):
        if n.type=='TEX_IMAGE' and n.image and max(n.image.size)>1024 and not n.image.name.startswith('g'): k=1024/max(n.image.size); n.image.scale(max(1,int(n.image.size[0]*k)),max(1,int(n.image.size[1]*k)))
cerah('jaket_0',1.4,1.75)
bpy.ops.outliner.orphans_purge(do_recursive=True); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=H+'barang.blend',compress=True); print('SIMPAN',os.path.getsize(H+'barang.blend')/1e6)
# lembar contoh
x=0; y=0
for i,o in enumerate(OUT): o.location=((i%8)*.75,-(i//8)*.95,0)
for o in list(sc.objects):
    if o not in OUT: bpy.data.objects.remove(o)
bpy.ops.mesh.primitive_plane_add(size=40); pl=bpy.context.object; pl.data.materials.append(mat('alas',rgb=(.45,.36,.27),rough=.5))
cm=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cm); sc.collection.objects.link(co); sc.camera=co; R=(len(OUT)+7)//8; t=Vector((2.6,-(R-1)*.95/2+.1,.1)); d=Vector((.12,-1,1.15)).normalized(); co.location=t+d*7.2; co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); cm.lens=42
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.88,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7; s=bpy.data.lights.new('s','SUN'); s.energy=3.5; so=bpy.data.objects.new('s',s); so.rotation_euler=(.8,.3,.6); sc.collection.objects.link(so)
sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'; sc.render.resolution_x=1500; sc.render.resolution_y=1000; sc.render.filepath='/home/claude/obj/barang.png'; bpy.ops.render.render(write_still=True)
