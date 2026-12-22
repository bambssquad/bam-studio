# pustaka.py : rakit pustaka mobil + pohon (Objaverse CC-BY, Poly Haven CC0) jadi satu .blend untuk render Cycles
import bpy,math,os
from mathutils import Vector,Matrix
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; H='/home/claude/obj/'
def cat():
    M=bpy.data.materials.new('CAT_MOBIL'); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; P=N['Principled BSDF']; o=N.new('ShaderNodeObjectInfo'); L.new(o.outputs['Color'],P.inputs['Base Color']); P.inputs['Metallic'].default_value=.35; P.inputs['Roughness'].default_value=.32; P.inputs['Coat Weight'].default_value=1; P.inputs['Coat Roughness'].default_value=.03; return M
CAT=cat(); OUT=[]
def satu(f,nama,panjang,sumbu,cats,buang=(),kaca=()):
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=H+f); bpy.context.view_layer.update(); new=[o for o in bpy.data.objects if o not in a]; ms=[o for o in new if o.type=='MESH']
    for o in ms:
        mw=o.matrix_world.copy(); o.parent=None; o.data=o.data.copy(); o.data.transform(mw); o.matrix_world=Matrix(); 
        if mw.determinant()<0: o.data.flip_normals()
        if o.data.uv_layers: o.data.uv_layers[0].name='UVMap'
    for o in list(ms):
        if o.data.materials and all(m and m.name.split('.')[0] in buang for m in o.data.materials): ms.remove(o); bpy.data.objects.remove(o)
    for o in new:
        try:
            if o.type!='MESH': bpy.data.objects.remove(o)
        except ReferenceError: pass
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in ms]; bpy.context.view_layer.objects.active=ms[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=nama; o.data.name=nama
    for i,m in enumerate(o.data.materials):
        if not m: continue
        n=m.name.split('.')[0]
        if n in cats: o.data.materials[i]=CAT
        elif n in kaca and m.use_nodes:
            b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
            if b: [m.node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links)+list(b.inputs['Alpha'].links)]; b.inputs['Base Color'].default_value=(.012,.015,.017,1); b.inputs['Alpha'].default_value=1; b.inputs['Roughness'].default_value=.04; b.inputs['Metallic'].default_value=0; b.inputs['Transmission Weight'].default_value=0
    if panjang:
        o.data.transform(Matrix.Rotation(sumbu,4,'Z')); P=[Vector(c) for c in o.bound_box]; o.data.update(); xs=[v.co for v in o.data.vertices]; lo=Vector(min(v[i] for v in xs) for i in range(3)); hi=Vector(max(v[i] for v in xs) for i in range(3)); k=panjang/(hi.y-lo.y); o.data.transform(Matrix.Scale(k,4)@Matrix.Translation(-Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))))
    d=o.dimensions; bpy.context.view_layer.update(); print('PUSTAKA',nama,[round(x,2) for x in o.dimensions],len(o.data.polygons),len(o.data.materials)); OUT.append(o); return o
satu('glb/0a11d748.glb','mobil_0',4.49,0,{'Car_Paint'},kaca={'Glass'})
satu('glb/0ca0354c.glb','mobil_1',4.55,0,{'Main'},kaca={'Glass'})
satu('glb/7674a3bd.glb','mobil_2',4.48,0,{'varnish'},kaca={'glass'})
satu('glb/f15205a4.glb','mobil_3',4.44,0,{'ethihad_gold'},kaca={'window_glass'})
satu('glb/c551bd5d.glb','mobil_4',4.68,0,{'karoseria'},kaca={'szyba'})
0 and satu('glb/5c0007c0.glb','mobil_5',3.40,math.pi/2,{'S_Boya'},buang={'Zemin'},kaca={'Material_326'})
t=satu('ph/jacaranda_tree/jacaranda_tree.gltf','pohon_a',None,0,set())
for m in bpy.data.materials: # gambar tekstur dikecilkan ke 1k maks
    for n in (m.node_tree.nodes if m.use_nodes else []):
        if n.type=='TEX_IMAGE' and n.image and max(n.image.size)>1024: k=1024/max(n.image.size); n.image.scale(max(1,int(n.image.size[0]*k)),max(1,int(n.image.size[1]*k)))
for m in bpy.data.materials: # daun tembus cahaya, sedikit lebih hijau
    if 'leaves' in m.name and m.use_nodes:
        N=m.node_tree.nodes; L=m.node_tree.links; P=next(n for n in N if n.type=='BSDF_PRINCIPLED'); O=next(n for n in N if n.type=='OUTPUT_MATERIAL'); src=P.inputs['Base Color'].links[0].from_socket; al=P.inputs['Alpha'].links[0].from_socket if P.inputs['Alpha'].links else None
        h=N.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value=.535; h.inputs['Saturation'].default_value=1.05; h.inputs['Value'].default_value=2.3; L.new(src,h.inputs['Color']); L.new(h.outputs[0],P.inputs['Base Color']); T=N.new('ShaderNodeBsdfTranslucent'); L.new(h.outputs[0],T.inputs[0]); X=N.new('ShaderNodeMixShader'); X.inputs[0].default_value=.42; L.new(P.outputs[0],X.inputs[1]); L.new(T.outputs[0],X.inputs[2]); P.inputs['Roughness'].default_value=.5; [L.remove(l) for l in list(P.inputs['Roughness'].links)+list(P.inputs['Metallic'].links)]; P.inputs['Metallic'].default_value=0; out=X.outputs[0]
        if al: [L.remove(l) for l in list(P.inputs['Alpha'].links)]; P.inputs['Alpha'].default_value=1; tr=N.new('ShaderNodeBsdfTransparent'); Y=N.new('ShaderNodeMixShader'); L.new(al,Y.inputs[0]); L.new(tr.outputs[0],Y.inputs[1]); L.new(out,Y.inputs[2]); out=Y.outputs[0]
        L.new(out,O.inputs[0]); print('PUSTAKA daun',m.name,bool(al))
for i,o in enumerate(OUT): sc.collection.objects.link(o) if o.name not in sc.collection.objects else None
bpy.ops.outliner.orphans_purge(do_recursive=True); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=H+'pustaka.blend',compress=True); print('PUSTAKA simpan',os.path.getsize(H+'pustaka.blend')/1e6)
