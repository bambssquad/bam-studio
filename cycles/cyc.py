# blender -b --python cyc.py -- dump_dir pose out.png [w h spp] [--gpu] [--waktu]  : bangun adegan dari dump web lalu render Cycles
import bpy,sys,json,os,time,math,numpy as np
from mathutils import Matrix,Vector
a=sys.argv[sys.argv.index('--')+1:]; gpu='--gpu' in a; simpan=next((x.split('=')[1] for x in a if x.startswith('--blend=')),None); opt={x.split('=')[0]:x.split('=')[1] for x in a if x.startswith('--') and '=' in x}; a=[x for x in a if not x.startswith('--')]
D,n,out=a[:3]; W,H,SPP=(int(x) for x in (a[3:6]+['1280','720','64'][len(a[3:6]):])); APP=os.environ.get('APP','/home/claude/eng/app'); PRJ=os.environ.get('PROJ','/home/claude/eng/projects/mojowiryo')
t0=time.time(); J=json.load(open(f'{D}/{n}.json')); B=np.memmap(f'{D}/{n}.bin',dtype=np.uint8,offset=4,mode='r')
arr=lambda o,c,t: np.frombuffer(B[o:o+c*np.dtype(t).itemsize].tobytes(),dtype=t)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1))) # y-atas -> z-atas
TD=[f'{PRJ}/assets/texi/1k',f'{APP}/assets/tex/2k',f'{APP}/assets/tex/1k']; imgs={}
def img(p,srgb=False):
    if p in imgs: return imgs[p]
    if not p or not os.path.exists(p): imgs[p]=None; return None
    i=bpy.data.images.load(p); i.colorspace_settings.name='sRGB' if srgb else 'Non-Color'; imgs[p]=i; return i
def slot(s,k): return next((f'{d}/{s}_{k}.webp' for d in TD if os.path.exists(f'{d}/{s}_{k}.webp')),None)
KACA={'kacaK':(.62,.74,.78,.05),'glass':(.35,.42,.44,.05),'kacaI':(.93,.98,.97,.02),'buram':(.9,.95,.95,.45),'pintu_kaca':(.93,.98,.97,.02)}
IM=json.load(open(f'{D}/im.json')) if os.path.exists(f'{D}/im.json') else {}
def bahan(u,m):
    name=m['name'] or 'tanpa'; M=bpy.data.materials.new(name); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); P=N.new('ShaderNodeBsdfPrincipled'); L.new(P.outputs[0],o.inputs[0]); P.inputs['Roughness'].default_value=m['rough']; P.inputs['Metallic'].default_value=m['metal']; c=m['color']; P.inputs['Base Color'].default_value=(*c,1)
    mul=lambda s,b: (lambda x:(x.__setattr__('data_type','RGBA'),x.__setattr__('blend_type','MULTIPLY'),x.inputs[0].__setattr__('default_value',1),L.new(s,x.inputs[6]),(L.new(b,x.inputs[7]) if hasattr(b,'node') else x.inputs[7].__setattr__('default_value',b)),x.outputs[2])[-1])(N.new('ShaderNodeMix'))
    if name in KACA or (m['transparent'] and not m['map'] and m['rough']<.2):
        r,g,b,ro=KACA.get(name,(.9,.95,.95,.02)); N.remove(P); T=N.new('ShaderNodeBsdfTransparent'); T.inputs[0].default_value=(r,g,b,1); G=N.new('ShaderNodeBsdfGlossy'); G.inputs['Roughness'].default_value=ro if name!='buram' else .3; F=N.new('ShaderNodeFresnel'); F.inputs[0].default_value=1.52; X=N.new('ShaderNodeMixShader'); L.new(F.outputs[0],X.inputs[0])
        if name=='buram': Q=N.new('ShaderNodeBsdfTranslucent'); Q.inputs[0].default_value=(.85,.9,.9,1); Y=N.new('ShaderNodeMixShader'); Y.inputs[0].default_value=.65; L.new(T.outputs[0],Y.inputs[1]); L.new(Q.outputs[0],Y.inputs[2]); L.new(Y.outputs[0],X.inputs[1])
        else: L.new(T.outputs[0],X.inputs[1])
        L.new(G.outputs[0],X.inputs[2]); L.new(X.outputs[0],o.inputs[0]); return M
    if name in ('led','ledH','lampuK','lamp_em') or name.startswith('lamp_em'):
        E=N.new('ShaderNodeEmission'); E.inputs[0].default_value=(1,.95,.86,1) if name!='ledH' else (1,.84,.62,1); E.inputs[1].default_value=5 if name!='lampuK' else 2.5; L.new(E.outputs[0],o.inputs[0]); return M
    if m['tint'] and (m.get('sf')):
        s=IM.get(name,m['slot']); 
        cp=slot(s,'c') if s else None
        if cp:
            uv=N.new('ShaderNodeUVMap'); mp=N.new('ShaderNodeMapping'); k=m['sf'][0]; mp.inputs['Scale'].default_value=(k,k,k); L.new(uv.outputs[0],mp.inputs[0]); t=N.new('ShaderNodeTexImage'); t.image=img(cp,True); L.new(mp.outputs[0],t.inputs[0]); av=m['avg']; ct=m['sf'][1]; ti=m['tint']
            r=N.new('ShaderNodeMix'); r.data_type='RGBA'; r.inputs[0].default_value=ct; r.inputs[6].default_value=(1,1,1,1); g=mul(t.outputs[0],(1/max(av[0],.02),1/max(av[1],.02),1/max(av[2],.02),1)); L.new(g,r.inputs[7]); q=mul(r.outputs[2],(*ti,1))
            nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.35; geo=N.new('ShaderNodeNewGeometry'); L.new(geo.outputs['Position'],nz.inputs[0]); rg=N.new('ShaderNodeMapRange'); rg.inputs[3].default_value=.86; rg.inputs[4].default_value=1.12; L.new(nz.outputs[0],rg.inputs[0]); hs=N.new('ShaderNodeHueSaturation'); L.new(rg.outputs[0],hs.inputs['Value']); L.new(q,hs.inputs['Color']); L.new(hs.outputs[0],P.inputs['Base Color'])
            op=slot(s,'orm')
            if op: ot=N.new('ShaderNodeTexImage'); ot.image=img(op); L.new(mp.outputs[0],ot.inputs[0]); se=N.new('ShaderNodeSeparateColor'); L.new(ot.outputs[0],se.inputs[0]); mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.use_clamp=True; mm.inputs[1].default_value=m['sf'][2]/max(m['sf'][3],.05); L.new(se.outputs[1],mm.inputs[0]); L.new(mm.outputs[0],P.inputs['Roughness'])
            np_=slot(s,'n')
            if np_: nt=N.new('ShaderNodeTexImage'); nt.image=img(np_); L.new(mp.outputs[0],nt.inputs[0]); nm=N.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=.8; L.new(nt.outputs[0],nm.inputs[1]); L.new(nm.outputs[0],P.inputs['Normal'])
        else: P.inputs['Base Color'].default_value=(*m['tint'],1)
        return M
    base=None
    if m['map']:
        i=img(f"{D}/tx/{m['map']}.png",True)
        if i: t=N.new('ShaderNodeTexImage'); t.image=i; base=mul(t.outputs[0],(*c,1))
        if i and (m['leaf'] or m['alphaTest']>0 or m['transparent']):
            tr=N.new('ShaderNodeBsdfTransparent'); X=N.new('ShaderNodeMixShader'); al=t.outputs[1]
            if m['alphaTest']>0: th=N.new('ShaderNodeMath'); th.operation='GREATER_THAN'; th.inputs[1].default_value=m['alphaTest']; L.new(al,th.inputs[0]); al=th.outputs[0]
            L.new(al,X.inputs[0]); L.new(tr.outputs[0],X.inputs[1]); sh=P.outputs[0]
            if m['leaf']: tl=N.new('ShaderNodeBsdfTranslucent'); Y=N.new('ShaderNodeMixShader'); Y.inputs[0].default_value=.35; L.new(P.outputs[0],Y.inputs[1]); L.new(tl.outputs[0],Y.inputs[2]); sh=Y.outputs[0]
            L.new(sh,X.inputs[2]); L.new(X.outputs[0],o.inputs[0])
            if m['leaf']:
                lt=m['lt'] or [1,1,1]; oi=N.new('ShaderNodeObjectInfo'); hs=N.new('ShaderNodeHueSaturation'); rg=N.new('ShaderNodeMapRange'); rg.inputs[3].default_value=.7; rg.inputs[4].default_value=1.15; L.new(oi.outputs['Random'],rg.inputs[0]); L.new(rg.outputs[0],hs.inputs['Value']); hs.inputs['Saturation'].default_value=.9; L.new(mul(base,(lt[0]*1.1,lt[1]*1.1,lt[2]*1.0,1)),hs.inputs['Color']); base=hs.outputs[0]; L.new(base,tl.inputs[0]); P.inputs['Roughness'].default_value=.55
    if m['nmap']:
        i=img(f"{D}/tx/{m['nmap']}.png")
        if i: nt=N.new('ShaderNodeTexImage'); nt.image=i; nm=N.new('ShaderNodeNormalMap'); L.new(nt.outputs[0],nm.inputs[1]); L.new(nm.outputs[0],P.inputs['Normal'])
    if m['rmap']:
        i=img(f"{D}/tx/{m['rmap']}.png")
        if i: ot=N.new('ShaderNodeTexImage'); ot.image=i; se=N.new('ShaderNodeSeparateColor'); L.new(ot.outputs[0],se.inputs[0]); L.new(se.outputs[1],P.inputs['Roughness']); L.new(se.outputs[2],P.inputs['Metallic'])
    if m['vc'] and not m['leaf']: vc=N.new('ShaderNodeVertexColor'); vc.layer_name='Col'; base=mul(base if base is not None else vc.outputs[0],vc.outputs[0] if base is not None else (*c,1))
    if m.get('ic'): ic=N.new('ShaderNodeObjectInfo'); base=mul(ic.outputs['Color'],base if base is not None else (*c,1))
    if base is not None: L.new(base,P.inputs['Base Color'])
    if name.startswith('scr') and base is not None: P.inputs['Emission Strength'].default_value=1.6; L.new(base,P.inputs['Emission Color']); P.inputs['Roughness'].default_value=.25
    if 'paint' in name: P.inputs['Coat Weight'].default_value=.6; P.inputs['Coat Roughness'].default_value=.05
    return M
MA={u:bahan(u,m) for u,m in J['mat'].items()}; ME={}; NRM=[]
def mesh(g,mu):
    k=(g,mu)
    if k in ME: return ME[k]
    q=J['geo'][g]; nv,ni=q['n'],q['ni']; me=bpy.data.meshes.new(f'g{g}'); p=arr(q['p'],nv*3,np.float32); ix=arr(q['ix'],ni,np.uint32).astype(np.int32)
    if ix.size==0: ME[k]=None; return None
    me.vertices.add(nv); me.vertices.foreach_set('co',p); me.loops.add(ni); me.loops.foreach_set('vertex_index',ix); nt=ni//3; me.polygons.add(nt); me.polygons.foreach_set('loop_start',np.arange(0,ni,3,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(nt,3,np.int32))
    if q['uv']>=0: uv=arr(q['uv'],nv*2,np.float32).reshape(-1,2).copy(); (J['mat'][mu]['tint'] is None) and uv.__setitem__((slice(None),1),1-uv[:,1]); l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',uv[ix].ravel())
    if q['c']>=0: c=arr(q['c'],nv*4,np.uint8).reshape(-1,4).astype(np.float32)/255; c[:,:3]=c[:,:3]**2; at=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); at.data.foreach_set('color',c.ravel())
    me.materials.append(MA[mu]); me.update(calc_edges=True)
    if q['nr']>=0: nr=arr(q['nr'],nv*3,np.int16).reshape(-1,3).astype(np.float32)/32767; (me.attributes.new('custom_normal','FLOAT_VECTOR','POINT').data.foreach_set('vector',nr.ravel()) if bpy.app.version>=(4,5,0) else NRM.append((me,nr)))
    ME[k]=me; return me
no=0
for o in J['obj']:
    if o['grass']=='grass' and False: continue
    me=mesh(o['g'],o['m']); 
    if me is None: continue
    f=arr(o['o'],o['k']*19,np.float32).reshape(-1,19)
    for r in f:
        ob=bpy.data.objects.new('o',me); ob.matrix_world=C@Matrix(r[:16].reshape(4,4).T.tolist()); ob.color=(*[float(x) for x in r[16:19]],1); col.objects.link(ob); no+=1
for me,nr in NRM: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.normals_split_custom_set_from_vertices(nr/np.maximum(np.linalg.norm(nr,axis=1,keepdims=True),1e-6))
print('objek',no,'mesh',len(ME),'bangun %.1fs'%(time.time()-t0),flush=True)
# matahari + langit
sd=Vector(J['sun']); sb=C.to_3x3()@sd; wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; N=wd.node_tree.nodes; L=wd.node_tree.links; bg=N['Background'] if 'Background' in N else N.new('ShaderNodeBackground'); sk=N.new('ShaderNodeTexSky'); el=math.asin(max(-1,min(1,sb.z)))
for ty in ('MULTIPLE_SCATTERING','NISHITA','SINGLE_SCATTERING','HOSEK_WILKIE'):
    try: sk.sky_type=ty; break
    except Exception: pass
sk.sun_disc=False; sk.sun_elevation=max(el,.02); sk.sun_rotation=math.atan2(sb.x,sb.y); L.new(sk.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=float(os.environ.get('LANGIT','.16'))
if J['night']<.95: su=bpy.data.lights.new('sun','SUN'); su.energy=float(os.environ.get('MATAHARI','4.2')); su.angle=math.radians(.6); e=max(el,.03); su.color=(1,.92-.12*max(0,.5-e),.82-.45*max(0,.5-e)); so=bpy.data.objects.new('sun',su); so.rotation_euler=sb.to_track_quat('Z','Y').to_euler(); col.objects.link(so)
# lampu interior: area light sesuai daftar bake
LK=float(os.environ.get('LAMPU','1'))
for l in J['lamps']:
    s=l['s']; I=(sum(l['c'])/3); c=[x/max(max(l['c']),1e-6) for x in l['c']]
    if l['k']==2: q=bpy.data.lights.new('l','POINT'); q.energy=I*4*math.pi*3.2*LK; q.shadow_soft_size=s[0]
    else: q=bpy.data.lights.new('l','AREA'); q.shape='RECTANGLE'; q.size=max(s[0],.05); q.size_y=max(s[1],.05); q.energy=I*math.pi*3.2*LK; q.spread=math.radians(180 if l['k']==0 else 110)
    q.color=c; ob=bpy.data.objects.new('l',q); ob.location=C@Vector(l['p']); nn=C.to_3x3()@Vector(l['n']); ob.rotation_euler=(-nn).to_track_quat('Z','Y').to_euler(); ob.visible_camera=False; col.objects.link(ob)
cm=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cm); co.matrix_world=C@Matrix(np.array(J['cam']['m'],dtype=float).reshape(4,4).T.tolist()); cm.sensor_fit='VERTICAL'; cm.angle=math.radians(J['cam']['fov']); cm.clip_start=.05; cm.clip_end=6000; col.objects.link(co); sc.camera=co
r=sc.render; r.engine='CYCLES'; r.resolution_x=W; r.resolution_y=H; r.film_transparent=False; cy=sc.cycles; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.02; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=8; cy.diffuse_bounces=5; cy.glossy_bounces=4; cy.transmission_bounces=8; cy.transparent_max_bounces=24; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=6; cy.use_light_tree=True
if gpu:
    pr=bpy.context.preferences.addons['cycles'].preferences
    for d in ('OPTIX','CUDA'):
        try: pr.compute_device_type=d; pr.get_devices(); break
        except Exception: continue
    for d in pr.devices: d.use=d.type!='CPU'
    cy.device='GPU'; cy.denoising_use_gpu=True
vs=sc.view_settings; vs.view_transform='AgX'; 
try: vs.look='AgX - Medium High Contrast'
except Exception: pass
vs.exposure=float(os.environ.get('EV','.75')); r.image_settings.file_format='PNG'; r.filepath=out; r.use_persistent_data=True
if simpan: bpy.ops.wm.save_as_mainfile(filepath=simpan)
if '--jalur' in opt:
    JL=json.load(open(opt['--jalur'])); f0,f1=(int(x) for x in opt.get('--bingkai',f'0-{len(JL)-1}').split('-')); os.makedirs(out,exist_ok=True)
    for f in range(f0,f1+1):
        p=f'{out}/{f:05d}.png'
        if os.path.exists(p) and os.path.getsize(p)>2000: continue
        t=time.time(); co.matrix_world=C@Matrix(np.array(JL[f]['m'],dtype=float).reshape(4,4).T.tolist()); cm.angle=math.radians(JL[f]['fov']); cy.seed=f; r.filepath=p; bpy.ops.render.render(write_still=True); print('BINGKAI %d %.1fs'%(f,time.time()-t),flush=True)
else:
    t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER %.1fs %dx%d %dspp'%(time.time()-t,W,H,SPP),flush=True)
