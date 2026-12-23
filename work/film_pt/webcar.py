# webcar.py : mobil film -> versi ringan untuk web (bahan digabung per jenis, segitiga dipangkas)
import bpy,re,sys
PETA=[('paint_car',r'^CAT_MOBIL$|^Body_1$|mirror_|^DoorFr'),('glass',r'glass$|window_glass|szyba'),('lamp_tail',r'red|brakes|szczki|Czerw|Gray$|BackL'),('lamp_amber',r'blink|kierunek'),('lamp_head',r'lamp|Lights?$|klosze|white|Gray_1|biay'),('tyre',r'rubber|guma|^Wheel$|boot|Rubber'),('alu',r'^metal$|chrom|Zchrome_matte1|lacz|Wheels|metal_dark|_default_|motor_3'),('plate',r'rejestr')]
AB={'mobil_2':(5200,1600,1500,3600,5200),'mobil_3':(6200,1340,1600,3600,4200),'mobil_4':(4262,170,1400,3600,4800)}
W={'paint_car':(.025,.061,.117,0,.3),'glass':(.0033,.0056,.0075,0,.05),'alu':(.48,.5,.527,.9,.38),'plastic_black':(.011,.0116,.0123,0,.55),'lamp_head':(.888,.871,.791,0,.1),'lamp_amber':(.871,.323,.01,0,.2),'lamp_tail':(.434,.007,.009,0,.2),'plate':(.855,.855,.823,0,.5),'tyre':(.0103,.0103,.0103,0,.92)}
for nama,(np_,ng,nl,nt,na) in AB.items():
    bpy.ops.wm.open_mainfile(filepath='/home/claude/obj/pustaka.blend'); o=bpy.data.objects[nama]
    for q in list(bpy.data.objects):
        if q is not o: bpy.data.objects.remove(q)
    if not o.users_collection: bpy.context.scene.collection.objects.link(o)
    if o.name not in bpy.context.scene.objects: bpy.context.scene.collection.objects.link(o)
    M={}
    for k,(r,g,b,mt,ro) in W.items(): m=bpy.data.materials.new('w_'+k); m.use_nodes=True; P=m.node_tree.nodes['Principled BSDF']; P.inputs['Base Color'].default_value=(r,g,b,1); P.inputs['Metallic'].default_value=mt; P.inputs['Roughness'].default_value=ro; M[k]=m
    J=[next((k for k,p in PETA if m and re.search(p,m.name,re.I if k!='paint_car' else 0)),'plastic_black') for m in o.data.materials]; hs=[]
    import numpy as np
    n=len(o.data.polygons); mi=np.empty(n,np.int32); o.data.polygons.foreach_get('material_index',mi); JJ=np.array([list(W).index(j) for j in J]); jn=JJ[mi]
    for ki,k in enumerate(W):
        idx=np.nonzero(jn==ki)[0]; 
        if not len(idx): continue
        d=o.data.copy(); q=bpy.data.objects.new(k,d); bpy.context.scene.collection.objects.link(q)
        import bmesh; bm=bmesh.new(); bm.from_mesh(d); bm.faces.ensure_lookup_table(); s=set(idx.tolist()); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.index not in s],context='FACES'); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0008); bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.to_mesh(d); bm.free()
        d.materials.clear(); d.materials.append(M[k]); mi2=np.zeros(len(d.polygons),np.int32); d.polygons.foreach_set('material_index',mi2); b={'paint_car':np_,'glass':ng,'tyre':nt,'alu':na}.get(k,nl)
        if len(d.polygons)>b: md=q.modifiers.new('d','DECIMATE'); md.ratio=b/len(d.polygons); md.use_collapse_triangulate=True
        for u in list(d.uv_layers): d.uv_layers.remove(u)
        for u in list(d.color_attributes): d.color_attributes.remove(u)
        bpy.context.view_layer.objects.active=q
        for z in bpy.context.selected_objects: z.select_set(False)
        q.select_set(True)
        for md in list(q.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
        if q.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
        bpy.ops.object.shade_smooth_by_angle(angle=.61); hs.append(q)
    bpy.data.objects.remove(o)
    for q in hs: q.select_set(True); q.data.materials[0].name=q.name
    for k,m in M.items(): m.name=k
    f='/home/claude/obj/webcar/'+{'mobil_2':'car_a','mobil_3':'car_b','mobil_4':'car_c'}[nama]+'.glb'; bpy.ops.export_scene.gltf(filepath=f,export_format='GLB',use_selection=True,export_apply=True,export_texcoords=False,export_animations=False,export_tangents=False); import os; print('KELUAR',f,os.path.getsize(f)//1024,'KB',{q.name:len(q.data.polygons) for q in hs},sum(len(q.data.polygons) for q in hs))
