# blender -b --python cyc.py -- dump_dir pose out.png [w h spp] [--gpu] [--waktu]  : bangun adegan dari dump web lalu render Cycles
import bpy,sys,json,os,time,math,numpy as np
if os.environ.get('LAMA'): # lanjutkan bidikan yang sudah setengah jalan dengan penyaji versi awalnya supaya bingkainya sama
    exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cyc_lama.py'),encoding='utf-8').read(),'cyc_lama.py','exec'),globals()); sys.exit(0)
from mathutils import Matrix,Vector
a=sys.argv[sys.argv.index('--')+1:]; gpu='--gpu' in a; simpan=next((x.split('=')[1] for x in a if x.startswith('--blend=')),None); opt={x.split('=')[0]:x.split('=')[1] for x in a if x.startswith('--') and '=' in x}; a=[x for x in a if not x.startswith('--')]
D,n,out=a[:3]; W,H,SPP=(int(x) for x in (a[3:6]+['1280','720','64'][len(a[3:6]):])); APP=os.environ.get('APP','/home/claude/eng/app'); PRJ=os.environ.get('PROJ','/home/claude/eng/projects/mojowiryo')
t0=time.time(); J=json.load(open(f'{D}/{n}.json',encoding='utf-8')); B=np.memmap(f'{D}/geo.bin',dtype=np.uint8,mode='r') if J.get('gabung') else np.memmap(f'{D}/{n}.bin',dtype=np.uint8,offset=4,mode='r')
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
NYATA=os.environ.get('NYATA','0')!='0'; KOTOR=float(os.environ.get('KOTOR','1')); BEV=float(os.environ.get('BEVEL','.0035')); BASAH=float(os.environ.get('BASAH','0')); JALANAN=('asphalt','paving','road','floor','concrete')
def tepi(N,L,P,nrm=None): # tepi benda dibulatkan sedikit supaya menangkap cahaya
    if BEV<=0: 
        if nrm is not None: L.new(nrm,P.inputs['Normal'])
        return
    b=N.new('ShaderNodeBevel'); b.samples=4; b.inputs[0].default_value=BEV; L.new(b.outputs[0],P.inputs['Normal'])
    if nrm is not None: L.new(nrm,b.inputs[1])
IM=json.load(open(f'{D}/im.json')) if os.path.exists(f'{D}/im.json') else {}
def halus_nyata(M,name): # ketidaksempurnaan bahan: serat kain, bekas usap, kaca bergelombang, debu
    if not NYATA: return M
    N=M.node_tree.nodes; L=M.node_tree.links; P=next((n for n in N if n.type=='BSDF_PRINCIPLED'),None)
    if name.startswith(('kain','seat','karpet','keset','tirai','jaring')) or 'pillow' in name or 'chair_01' in name and P:
        if P: P.inputs['Sheen Weight'].default_value=.45; P.inputs['Sheen Roughness'].default_value=.38
    if P and not P.inputs['Roughness'].links and P.inputs['Roughness'].default_value<.5: # bekas usap dan debu tipis: kilap tidak rata
        ro=P.inputs['Roughness'].default_value; g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=4.5; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=.68; L.new(g.outputs['Position'],n.inputs[0]); q=N.new('ShaderNodeMapRange'); q.inputs[1].default_value=.36; q.inputs[2].default_value=.66; q.inputs[3].default_value=ro*.8; q.inputs[4].default_value=min(.7,ro*1.45+.07); L.new(n.outputs[0],q.inputs[0]); L.new(q.outputs[0],P.inputs['Roughness'])
    KSM={'plaster':1.,'concrete':1.,'beton':.8,'zinc':.75,'zincW':.75,'zincK':.75,'galv':.6,'acpW':.55,'acpK':.4,'biruI':.35,'houseCtx':1.,'gateP':.7,'frame':.2,'steelW':.6,'container':1.,'tarp':.6,'pvc':.5}.get(name.split('-')[0],0)
    TNH=name in ('asphalt','paving','road','concrete','floor'); DLM=name in ('plasterW','gipsum','catP','catA','catB','catH','kayu','kayu_l','kayu_d','kayuL','kayuT','karpet','karpetB','karpetS','teraso','keramik','marmer','ubinP','plafon')
    if P and (KSM or TNH or DLM):
        g=N.new('ShaderNodeNewGeometry'); po=g.outputs['Position']; bl=P.inputs['Base Color'].links; asal=bl[0].from_socket if bl else None
        def mt(op,a,b=None):
            q=N.new('ShaderNodeMath'); q.operation=op
            for i,v in enumerate((a,b)):
                if v is None: continue
                if hasattr(v,'node'): L.new(v,q.inputs[i])
                else: q.inputs[i].default_value=v
            return q.outputs[0]
        def mr(v,a,b,c,d): q=N.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; [q.inputs[i].__setattr__('default_value',w) for i,w in ((1,a),(2,b),(3,c),(4,d))]; L.new(v,q.inputs[0]); return q.outputs[0]
        def ns(sk,sc,dt=5,ro=.6): m=N.new('ShaderNodeMapping'); m.inputs['Scale'].default_value=sk; L.new(po,m.inputs[0]); q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=dt; q.inputs['Roughness'].default_value=ro; L.new(m.outputs[0],q.inputs[0]); return q.outputs[0]
        ao=N.new('ShaderNodeAmbientOcclusion'); ao.samples=3; ao.inputs['Distance'].default_value=.22 if KSM or TNH else .14; sudut=mr(ao.outputs['AO'],.25,.95,1.,0.) # debu mengumpul di sudut dan sambungan
        kotor=mt('MULTIPLY',sudut,.55 if KSM or TNH else .30); warna=(.36,.32,.27,1)
        if KSM: # alur air dari atas, percikan tanah di kaki dinding, bercak lama
            nz=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],nz.inputs[0]); tegak=mr(mt('ABSOLUTE',nz.outputs[2]),.35,.75,1.,0.); pz=N.new('ShaderNodeSeparateXYZ'); L.new(po,pz.inputs[0]); alur=mt('MULTIPLY',mr(ns((1,1,.035),5.5,4,.7),.53,.72,0.,1.),mr(ns((1,1,.4),.45,3),.40,.62,0.,1.)); kaki=mt('MULTIPLY',mr(pz.outputs[2],.05,.9,1.,0.),mr(ns((1,1,1),3.2,6),.32,.66,.25,1.)); bercak=mr(ns((1,1,1),.8,7,.66),.50,.74,0.,.5)
            kotor=mt('ADD',kotor,mt('MULTIPLY',mt('ADD',mt('ADD',mt('MULTIPLY',alur,.62),mt('MULTIPLY',kaki,.60)),mt('MULTIPLY',bercak,.38)),mt('MULTIPLY',tegak,KSM)))
        if TNH: # noda oli, jejak ban, retak rambut
            oli=mr(ns((1,1,1),.55,6,.62),.56,.74,0.,.62); hal=mr(ns((1,1,1),7,8,.7),.45,.75,0.,.28); vo=N.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=.22; nn=N.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value=1.7; nn.inputs['Detail'].default_value=6; L.new(po,nn.inputs[0]); va=N.new('ShaderNodeVectorMath'); va.operation='MULTIPLY_ADD'; L.new(nn.outputs[1],va.inputs[0]); va.inputs[1].default_value=(1.3,1.3,0); L.new(po,va.inputs[2]); L.new(va.outputs[0],vo.inputs[0]); rt=mt('MULTIPLY',mr(vo.outputs[0],.0,.0045,1.,0.),mr(ns((1,1,1),.11,2),.50,.60,0.,.9)) if name in ('asphalt','concrete','road') else 0.
            kotor=mt('ADD',mt('ADD',mt('ADD',kotor,oli),hal),rt); warna=(.30,.28,.26,1)
        x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; L.new(mt('MINIMUM',kotor,.92),x.inputs[0]); x.inputs[7].default_value=warna
        if KOTOR!=1: x.inputs[7].default_value=(*[1-(1-w_)*KOTOR for w_ in warna[:3]],1)
        if asal: L.new(asal,x.inputs[6])
        else: x.inputs[6].default_value=P.inputs['Base Color'].default_value
        L.new(x.outputs[2],P.inputs['Base Color'])
    if name in ('glass','kacaK','kaca_g'): # pantulan kaca muka gedung sedikit bergelombang per panel
        G=next((n for n in N if n.type=='BSDF_GLOSSY'),None)
        if G: g=N.new('ShaderNodeNewGeometry'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.55; n.inputs['Detail'].default_value=1.5; L.new(g.outputs['Position'],n.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=.010; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],G.inputs['Normal'])
    return M
def bahan(u,m): return halus_nyata(bahan_(u,m),m['name'] or 'tanpa')
def bahan_(u,m):
    name=m['name'] or 'tanpa'; M=bpy.data.materials.new(name); M.use_nodes=True; N=M.node_tree.nodes; L=M.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); P=N.new('ShaderNodeBsdfPrincipled'); L.new(P.outputs[0],o.inputs[0]); P.inputs['Roughness'].default_value=m['rough']; P.inputs['Metallic'].default_value=m['metal']; c=m['color']; P.inputs['Base Color'].default_value=(*c,1)
    mul=lambda s,b: (lambda x:(x.__setattr__('data_type','RGBA'),x.__setattr__('blend_type','MULTIPLY'),x.inputs[0].__setattr__('default_value',1),L.new(s,x.inputs[6]),(L.new(b,x.inputs[7]) if hasattr(b,'node') else x.inputs[7].__setattr__('default_value',b)),x.outputs[2])[-1])(N.new('ShaderNodeMix'))
    if name in KACA or (m['transparent'] and not m['map'] and m['rough']<.2):
        r,g,b,ro=KACA.get(name,(.9,.95,.95,.02)); N.remove(P); T=N.new('ShaderNodeBsdfTransparent'); T.inputs[0].default_value=(r,g,b,1); G=N.new('ShaderNodeBsdfGlossy'); G.inputs['Roughness'].default_value=ro if name!='buram' else .3; F=N.new('ShaderNodeFresnel'); gb=N.new('ShaderNodeNewGeometry'); mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value=1.52; mr.inputs[4].default_value=1/1.52; L.new(gb.outputs['Backfacing'],mr.inputs[0]); L.new(mr.outputs[0],F.inputs[0]); X=N.new('ShaderNodeMixShader'); L.new(F.outputs[0],X.inputs[0])
        if name=='buram': Q=N.new('ShaderNodeBsdfTranslucent'); Q.inputs[0].default_value=(.85,.9,.9,1); Y=N.new('ShaderNodeMixShader'); Y.inputs[0].default_value=.65; L.new(T.outputs[0],Y.inputs[1]); L.new(Q.outputs[0],Y.inputs[2]); L.new(Y.outputs[0],X.inputs[1])
        else: L.new(T.outputs[0],X.inputs[1])
        L.new(G.outputs[0],X.inputs[2]); L.new(X.outputs[0],o.inputs[0]); return M
    if name in ('led','ledH','lampuK','lamp_em') or name.startswith('lamp_em'):
        E=N.new('ShaderNodeEmission'); wl=[float(v) for v in os.environ.get('WARNAL','1,1,1').split(',')]; E.inputs[0].default_value=(wl[0],.95*wl[1],.86*wl[2],1) if name!='ledH' else (wl[0],.84*wl[1],.62*wl[2],1); E.inputs[1].default_value=(5 if name!='lampuK' else 2.5)*float((os.environ.get('NYALA') if name.startswith('lamp_em') else None) or os.environ.get('LAMPU','1')); L.new(E.outputs[0],o.inputs[0]); return M
    if name=='keramik' and os.environ.get('UBIN') and m['tint']: # lantai keramik bersih (tekstur ubin putih, warna abu hangat) pengganti tekstur bernoda
        m={**m,'sf':[m['sf'][0],.95,.16,.10],'avg':[.7961,.7954,.7943],'tint':[float(v) for v in os.environ['UBIN'].split(',')],'rough':.18}
    if m['tint'] and (m.get('sf')):
        s=IM.get(name if not (name=='keramik' and os.environ.get('UBIN')) else 'ubinP',m['slot']); 
        cp=slot(s,'c') if s else None
        if cp:
            uv=N.new('ShaderNodeUVMap'); mp=N.new('ShaderNodeMapping'); k=m['sf'][0]; mp.inputs['Scale'].default_value=(k,k,k); L.new(uv.outputs[0],mp.inputs[0]); t=N.new('ShaderNodeTexImage'); t.image=img(cp,True); L.new(mp.outputs[0],t.inputs[0]); av=m['avg']; ct=m['sf'][1]; ti=m['tint']
            r=N.new('ShaderNodeMix'); r.data_type='RGBA'; r.inputs[0].default_value=ct; r.inputs[6].default_value=(1,1,1,1); g=mul(t.outputs[0],(1/max(av[0],.02),1/max(av[1],.02),1/max(av[2],.02),1)); L.new(g,r.inputs[7]); q=mul(r.outputs[2],(*ti,1))
            nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.35; geo=N.new('ShaderNodeNewGeometry'); L.new(geo.outputs['Position'],nz.inputs[0]); rg=N.new('ShaderNodeMapRange'); rg.inputs[3].default_value=.86; rg.inputs[4].default_value=1.12; L.new(nz.outputs[0],rg.inputs[0]); hs=N.new('ShaderNodeHueSaturation'); L.new(rg.outputs[0],hs.inputs['Value']); L.new(q,hs.inputs['Color']); L.new(hs.outputs[0],P.inputs['Base Color'])
            if name=='grass': # petak sawah di luar pagar, rumput biasa di dalam
                def nd(t,**k): # simpul singkat
                    q=N.new('ShaderNode'+t)
                    for a_,v_ in k.items():
                        if a_[0]=='i' and a_[1:].isdigit(): (L.new(v_,q.inputs[int(a_[1:])]) if hasattr(v_,'node') else q.inputs[int(a_[1:])].__setattr__('default_value',v_))
                        else: setattr(q,a_,v_)
                    return q
                mix=lambda f_,a_,b_: (lambda q:(q.__setattr__('data_type','RGBA'),L.new(f_,q.inputs[0]),[L.new(v_,q.inputs[n_]) if hasattr(v_,'node') else q.inputs[n_].__setattr__('default_value',(*v_,1)) for n_,v_ in ((6,a_),(7,b_))],q.outputs[2])[-1])(N.new('ShaderNodeMix')); rng_=lambda v_,a_,b_,c_,d_: nd('MapRange',i0=v_,i1=a_,i2=b_,i3=c_,i4=d_).outputs[0]; po=geo.outputs['Position']
                lk=nd('TexNoise'); lk.inputs['Scale'].default_value=.006; lk.inputs['Detail'].default_value=2; L.new(po,lk.inputs[0]); lv=nd('VectorMath',operation='SUBTRACT',i0=lk.outputs[1],i1=(.5,.5,.5)); lw=nd('VectorMath',operation='SCALE',i0=lv.outputs[0]); lw.inputs['Scale'].default_value=38; la=nd('VectorMath',operation='ADD',i0=po,i1=lw.outputs[0]) # pematang sedikit melengkung
                sc3=N.new('ShaderNodeMapping'); sc3.inputs['Rotation'].default_value=(0,0,.16); L.new(la.outputs[0],sc3.inputs[0]); br=N.new('ShaderNodeTexBrick'); L.new(sc3.outputs[0],br.inputs['Vector']); br.offset=.37; br.squash=.62; br.squash_frequency=3
                for a_,v_ in (('Color1',(0,0,0,1)),('Color2',(1,1,1,1)),('Mortar',(0,0,0,1)),('Scale',1.0),('Mortar Size',.42),('Mortar Smooth',.35),('Bias',0.),('Brick Width',52.),('Row Height',21.)): br.inputs[a_].default_value=v_
                ac=nd('SeparateColor',i0=br.outputs[0]).outputs[0]; cr=N.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation='CONSTANT'; L.new(ac,cr.inputs[0]); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(.045,.050,.030,1); e[1].position=.17; e[1].color=(.060,.125,.022,1)
                for p_,c_ in ((.36,(.088,.165,.028)),(.52,(.125,.200,.036)),(.66,(.205,.235,.052)),(.77,(.290,.255,.085)),(.87,(.165,.118,.068)),(.94,(.075,.135,.030))): q_=e.new(p_); q_.color=(*c_,1)
                air=nd('Math',operation='LESS_THAN',i0=ac,i1=.17).outputs[0] # petak tergenang, baru ditanami
                n4=N.new('ShaderNodeTexNoise'); n4.inputs['Scale'].default_value=.10; n4.inputs['Detail'].default_value=11; n4.inputs['Roughness'].default_value=.62; L.new(po,n4.inputs[0]); wv=N.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value=.17; wv.inputs['Distortion'].default_value=1.2; wv.inputs['Detail'].default_value=2; wv.inputs['Detail Scale'].default_value=.6; L.new(sc3.outputs[0],wv.inputs[0]); r4=nd('Math',operation='MULTIPLY',i0=rng_(n4.outputs[0],.3,.7,.55,1.42),i1=rng_(wv.outputs[1],0.,1.,.86,1.10)).outputs[0]; h4=N.new('ShaderNodeHueSaturation'); L.new(cr.outputs[0],h4.inputs['Color']); L.new(r4,h4.inputs['Value'])
                n5=N.new('ShaderNodeTexNoise'); n5.inputs['Scale'].default_value=.35; n5.inputs['Detail'].default_value=6; L.new(po,n5.inputs[0]); pm=mix(rng_(n5.outputs[0],.42,.6,0.,1.),(.17,.135,.085),(.085,.13,.035)); x4_=mix(br.outputs[1],h4.outputs[0],pm); x4=type('S',(),{'outputs':[None,None,x4_]})()
                kr=nd('Math',operation='MULTIPLY',i0=air,i1=nd('Math',operation='SUBTRACT',i0=1.,i1=br.outputs[1]).outputs[0]).outputs[0]; AIRP=nd('Math',operation='MULTIPLY',i0=kr,i1=rng_(n4.outputs[0],.36,.56,1.,.55)).outputs[0]
                sx=N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'],sx.inputs[0]); dl=lambda so,lo,hi: (lambda a_,b_,m_: (a_.__setattr__('operation','GREATER_THAN'),b_.__setattr__('operation','LESS_THAN'),m_.__setattr__('operation','MULTIPLY'),L.new(so,a_.inputs[0]),a_.inputs[1].__setattr__('default_value',lo),L.new(so,b_.inputs[0]),b_.inputs[1].__setattr__('default_value',hi),L.new(a_.outputs[0],m_.inputs[0]),L.new(b_.outputs[0],m_.inputs[1]),m_.outputs[0])[-1])(N.new('ShaderNodeMath'),N.new('ShaderNodeMath'),N.new('ShaderNodeMath'))
                mm4=N.new('ShaderNodeMath'); mm4.operation='MULTIPLY'; L.new(dl(sx.outputs[0],-202,176),mm4.inputs[0]); L.new(dl(sx.outputs[1],-87,60),mm4.inputs[1]); y4=N.new('ShaderNodeMix'); y4.data_type='RGBA'; L.new(mm4.outputs[0],y4.inputs[0]); L.new(x4.outputs[2],y4.inputs[6]); L.new(hs.outputs[0],y4.inputs[7]); L.new(y4.outputs[2],P.inputs['Base Color']); SAWAH=(AIRP,mm4.outputs[0]); RB=None
                if os.environ.get('RUMPUT'): # rumput dekat kamera: helai kasar, petak kering, tidak rata
                    n6=nd('TexNoise'); n6.inputs['Scale'].default_value=6.5; n6.inputs['Detail'].default_value=9; n6.inputs['Roughness'].default_value=.78; L.new(po,n6.inputs[0]); n7=nd('TexNoise'); n7.inputs['Scale'].default_value=.75; n7.inputs['Detail'].default_value=6; n7.inputs['Roughness'].default_value=.62; L.new(po,n7.inputs[0])
                    kg=mix(rng_(n7.outputs[0],.50,.68,0.,.62),y4.outputs[2],(.175,.150,.070)); v6=nd('Math',operation='MULTIPLY',i0=rng_(n6.outputs[0],.34,.66,.34,1.62),i1=rng_(n7.outputs[0],.32,.68,1.22,.74)).outputs[0]; h6=N.new('ShaderNodeHueSaturation'); h6.inputs['Saturation'].default_value=.86; L.new(kg,h6.inputs['Color']); L.new(v6,h6.inputs['Value']); L.new(h6.outputs[0],P.inputs['Base Color']); RB=N.new('ShaderNodeBump'); RB.inputs['Strength'].default_value=.85; RB.inputs['Distance'].default_value=.07; L.new(n6.outputs[0],RB.inputs['Height'])
            if name in ('zincW','zinc','roofCtx'): # seng: garis debu searah kemiringan
                ms=N.new('ShaderNodeMapping'); ms.inputs['Scale'].default_value=(.9,.05,.3); L.new(geo.outputs['Position'],ms.inputs[0]); L.new(ms.outputs[0],nz.inputs[0]); nz.inputs['Scale'].default_value=1; nz.inputs['Detail'].default_value=7; rg.inputs[1].default_value=.3; rg.inputs[2].default_value=.7; rg.inputs[3].default_value=.70; rg.inputs[4].default_value=1.08
            op=slot(s,'orm')
            if op: ot=N.new('ShaderNodeTexImage'); ot.image=img(op); L.new(mp.outputs[0],ot.inputs[0]); se=N.new('ShaderNodeSeparateColor'); L.new(ot.outputs[0],se.inputs[0]); mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.use_clamp=True; mm.inputs[1].default_value=m['sf'][2]/max(m['sf'][3],.05); L.new(se.outputs[1],mm.inputs[0]); n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=2.3; n2.inputs['Detail'].default_value=5; L.new(geo.outputs['Position'],n2.inputs[0]); r2=N.new('ShaderNodeMapRange'); r2.inputs[1].default_value=.3; r2.inputs[2].default_value=.7; r2.inputs[3].default_value=.78; r2.inputs[4].default_value=1.22; L.new(n2.outputs[0],r2.inputs[0]); m2=N.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.use_clamp=True; L.new(mm.outputs[0],m2.inputs[0]); L.new(r2.outputs[0],m2.inputs[1]); kas=m2.outputs[0]; L.new(kas,P.inputs['Roughness'])
            if name=='grass': # petak tergenang memantulkan langit
                kr2=nd('Math',operation='MULTIPLY',i0=SAWAH[0],i1=nd('Math',operation='SUBTRACT',i0=1.,i1=SAWAH[1]).outputs[0]).outputs[0]; kx=N.new('ShaderNodeMix'); L.new(kr2,kx.inputs[0]); kx.inputs[2].default_value=.92; kx.inputs[3].default_value=.045; L.new(kx.outputs[0],P.inputs['Roughness'])
            gen=None
            if BASAH>0 and name in JALANAN: # genangan tipis sehabis hujan
                n3=N.new('ShaderNodeTexNoise'); n3.inputs['Scale'].default_value=.42; n3.inputs['Detail'].default_value=4; L.new(geo.outputs['Position'],n3.inputs[0]); g3=N.new('ShaderNodeMapRange'); g3.interpolation_type='SMOOTHSTEP'; g3.inputs[1].default_value=.44; g3.inputs[2].default_value=.60; g3.inputs[3].default_value=.45*BASAH; g3.inputs[4].default_value=BASAH; L.new(n3.outputs[0],g3.inputs[0]); gen=g3.outputs[0]
                if op: x3=N.new('ShaderNodeMix'); L.new(gen,x3.inputs[0]); L.new(kas,x3.inputs[2]); x3.inputs[3].default_value=.035; L.new(x3.outputs[0],P.inputs['Roughness'])
                dk=N.new('ShaderNodeMix'); dk.data_type='RGBA'; dk.blend_type='MULTIPLY'; L.new(gen,dk.inputs[0]); L.new(hs.outputs[0],dk.inputs[6]); dk.inputs[7].default_value=(.42,.43,.45,1); L.new(dk.outputs[2],P.inputs['Base Color'])
            if name in ('catP','catA','catB','catH','gipsum'):
                w1=N.new('ShaderNodeTexNoise'); w1.inputs['Scale'].default_value=95; w1.inputs['Detail'].default_value=3; L.new(geo.outputs['Position'],w1.inputs[0]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; bp.inputs['Distance'].default_value=.0016; L.new(w1.outputs[0],bp.inputs['Height']); tepi(N,L,P,bp.outputs[0]); rg.inputs[3].default_value=.90; rg.inputs[4].default_value=1.06; nz.inputs['Scale'].default_value=.7; nz.inputs['Detail'].default_value=6
            np_=slot(s,'n') if name not in ('catP','catA','catB','catH','gipsum') else None
            if np_: nt=N.new('ShaderNodeTexImage'); nt.image=img(np_); L.new(mp.outputs[0],nt.inputs[0]); nm=N.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=.8; L.new(nt.outputs[0],nm.inputs[1]); tepi(N,L,P,nm.outputs[0])
            if np_ and gen is not None: k3=N.new('ShaderNodeMapRange'); k3.inputs[3].default_value=.8; k3.inputs[4].default_value=.04; L.new(gen,k3.inputs[0]); L.new(k3.outputs[0],nm.inputs[0])
            if np_ and name=='grass': k3=N.new('ShaderNodeMapRange'); k3.inputs[3].default_value=.8; k3.inputs[4].default_value=.02; L.new(kr2,k3.inputs[0]); L.new(k3.outputs[0],nm.inputs[0])
            if name=='grass' and RB is not None: (np_ and L.new(nm.outputs[0],RB.inputs['Normal'])); k9=N.new('ShaderNodeMapRange'); k9.inputs[3].default_value=.85; k9.inputs[4].default_value=.02; L.new(kr2,k9.inputs[0]); L.new(k9.outputs[0],RB.inputs['Strength']); L.new(RB.outputs[0],P.inputs['Normal'])
            if not np_ and name not in ('catP','catA','catB','catH','gipsum'): tepi(N,L,P)
        else: P.inputs['Base Color'].default_value=(*m['tint'],1); tepi(N,L,P)
        return M
    if J['night']>.3 and name in ('biruI','oranyeI') and '-sudut' not in name: P.inputs['Emission Color'].default_value=(*c,1); P.inputs['Emission Strength'].default_value=float(os.environ.get('NYALAB','.7'))
    base=None
    if not m['map'] and not m['nmap'] and not m['leaf']: tepi(N,L,P)
    if m['map']:
        i=img(f"{D}/tx/{m['map']}.png",True)
        if i: t=N.new('ShaderNodeTexImage'); t.image=i; base=mul(t.outputs[0],(*c,1))
        if i and (m['leaf'] or m['alphaTest']>0 or m['transparent']):
            tr=N.new('ShaderNodeBsdfTransparent'); X=N.new('ShaderNodeMixShader'); al=t.outputs[1]
            if m['alphaTest']>0: th=N.new('ShaderNodeMath'); th.operation='GREATER_THAN'; th.inputs[1].default_value=m['alphaTest']; L.new(al,th.inputs[0]); al=th.outputs[0]
            L.new(al,X.inputs[0]); L.new(tr.outputs[0],X.inputs[1]); sh=P.outputs[0]
            if m['leaf']: tl=N.new('ShaderNodeBsdfTranslucent'); Y=N.new('ShaderNodeMixShader'); Y.inputs[0].default_value=.5 if NYATA else .35; L.new(P.outputs[0],Y.inputs[1]); L.new(tl.outputs[0],Y.inputs[2]); sh=Y.outputs[0]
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
    if name.startswith('scr') and base is not None: P.inputs['Emission Strength'].default_value=1.6*float(os.environ.get('LAYAR','.6')); L.new(base,P.inputs['Emission Color']); P.inputs['Roughness'].default_value=.25
    if 'paint' in name: P.inputs['Coat Weight'].default_value=.6; P.inputs['Coat Roughness'].default_value=.05
    return M
KAB=float(os.environ.get('KABUT','0')); KW=[float(v) for v in os.environ.get('KABUTW','.60,.69,.80').split(',')]
def kabut(M): # udara jauh memudar ke warna langit, hanya untuk sinar kamera
    N=M.node_tree.nodes; L=M.node_tree.links; o=next((n for n in N if n.type=='OUTPUT_MATERIAL'),None)
    if not o or not o.inputs[0].links: return
    if not any(n.type=='EMISSION' or (n.type=='BSDF_PRINCIPLED' and (n.inputs['Emission Strength'].default_value>0 or n.inputs['Emission Strength'].links)) for n in N): M.cycles.emission_sampling='NONE' # kabut bukan sumber cahaya: jangan dihitung sebagai lampu
    a=o.inputs[0].links[0].from_socket; tuju=o.inputs[0]
    if a.node.type=='MIX_SHADER' and a.node.inputs[1].links and a.node.inputs[1].links[0].from_node.type=='BSDF_TRANSPARENT' and a.node.inputs[2].links: tuju=a.node.inputs[2]; a=tuju.links[0].from_socket # daun dan kaca: kabut hanya di bagian yang padat, supaya kartu daun bertumpuk tidak memutih
    cd=N.new('ShaderNodeCameraData'); m1=N.new('ShaderNodeMath'); m1.operation='DIVIDE'; m1.inputs[1].default_value=-KAB; L.new(cd.outputs['View Distance'],m1.inputs[0]); m2=N.new('ShaderNodeMath'); m2.operation='EXPONENT'; L.new(m1.outputs[0],m2.inputs[0]); m3=N.new('ShaderNodeMath'); m3.operation='SUBTRACT'; m3.inputs[0].default_value=1; L.new(m2.outputs[0],m3.inputs[1]); lp=N.new('ShaderNodeLightPath'); m4=N.new('ShaderNodeMath'); m4.operation='MULTIPLY'; L.new(m3.outputs[0],m4.inputs[0]); L.new(lp.outputs['Is Camera Ray'],m4.inputs[1]); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*KW,1); x=N.new('ShaderNodeMixShader'); L.new(m4.outputs[0],x.inputs[0]); L.new(a,x.inputs[1]); L.new(e.outputs[0],x.inputs[2]); L.new(x.outputs[0],tuju)
MA={u:bahan(u,m) for u,m in J['mat'].items()}
if KAB>0: [kabut(M_) for M_ in MA.values()]
ME={}; NRM=[]
def mesh(g,mu):
    k=(g,mu)
    if k in ME: return ME[k]
    q=J['geo'][g]; nv,ni=q['n'],q['ni']; me=bpy.data.meshes.new(f'g{g}'); p=arr(q['p'],nv*3,np.float32); ix=arr(q['ix'],ni,np.uint32).astype(np.int32)
    if ix.size==0: ME[k]=None; return None
    if q['nr']>=0 and not J['mat'][mu]['leaf']: # samakan arah lilitan segitiga dengan normal (kalau terbalik, Cycles menghitamkan muka)
        V=p.reshape(-1,3); T=ix.reshape(-1,3); gn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); sn=arr(q['nr'],nv*3,np.int16).reshape(-1,3).astype(np.float32)[T].sum(1); fl=(gn*sn).sum(1)<0; T=T.copy(); T[fl]=T[fl][:,::-1]; ix=T.ravel()
        if J['mat'][mu]['name'] in ('plaster','plasterW','concrete','zincW','zinc'): p=(V+arr(q['nr'],nv*3,np.int16).reshape(-1,3).astype(np.float32)/32767*.0006).astype(np.float32).ravel() # muka kembar berlawanan arah di bidang sama: pisahkan 0,6 mm
    me.vertices.add(nv); me.vertices.foreach_set('co',p); me.loops.add(ni); me.loops.foreach_set('vertex_index',ix); nt=ni//3; me.polygons.add(nt); me.polygons.foreach_set('loop_start',np.arange(0,ni,3,dtype=np.int32)); me.polygons.foreach_set('loop_total',np.full(nt,3,np.int32))
    if q['uv']>=0: uv=arr(q['uv'],nv*2,np.float32).reshape(-1,2).copy(); (J['mat'][mu]['tint'] is None and not J['mat'][mu].get('fy')) and uv.__setitem__((slice(None),1),1-uv[:,1]); l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',uv[ix].ravel())
    if q['c']>=0: c=arr(q['c'],nv*4,np.uint8).reshape(-1,4).astype(np.float32)/255; c[:,:3]=c[:,:3]**2; at=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); at.data.foreach_set('color',c.ravel())
    me.materials.append(MA[mu]); me.update(calc_edges=True)
    if q['nr']>=0: nr=arr(q['nr'],nv*3,np.int16).reshape(-1,3).astype(np.float32)/32767; (me.attributes.new('custom_normal','FLOAT_VECTOR','POINT').data.foreach_set('vector',nr.ravel()) if bpy.app.version>=(4,5,0) else NRM.append((me,nr)))
    ME[k]=me; return me
ko=[float(v_) for v_ in os.environ['PANO'].split(',')[:3]] if os.environ.get('PANO') else J['cam']['m'][12:15]; UNIT=next((u for u in J.get('unit') or [] if u[0]<ko[0]<u[1] and u[2]<ko[2]<u[3]),None) # kamera di dalam gudang: buang tajuk pohon yang menembus dinding
PUS=os.environ.get('PUSTAKA',''); LIB={}; MOB=set(); CATM=[(.62,.63,.64),(.80,.80,.79),(.03,.03,.034),(.16,.17,.18),(.80,.80,.79),(.25,.025,.03),(.03,.07,.2),(.33,.34,.35)]
if PUS and os.path.exists(PUS):
    with bpy.data.libraries.load(PUS,link=False) as (a_,b_): b_.objects=[x for x in a_.objects if x.startswith(('mobil_','pohon_'))]
    LIB={x.name:x.data for x in b_.objects if x}; KAB>0 and [kabut(m_) for m_ in {m__ for d_ in LIB.values() for m__ in d_.materials if m__ and m__.use_nodes}]; print('pustaka',sorted(LIB),flush=True)
for nm_,me_ in LIB.items(): # bagian hasil cermin (mis. roda kanan) normalnya terbalik: balikkan supaya tidak hitam
    if not nm_.startswith('mobil_'): continue
    nl_=len(me_.loops); cn=np.empty(nl_*3,np.float32); me_.corner_normals.foreach_get('vector',cn); cn=cn.reshape(-1,3); np_=len(me_.polygons); pn=np.empty(np_*3,np.float32); me_.polygons.foreach_get('normal',pn); lt=np.empty(np_,np.int32); me_.polygons.foreach_get('loop_total',lt); pi=np.repeat(np.arange(np_),lt); d_=(cn*pn.reshape(-1,3)[pi]).sum(1); bd=np.bincount(pi,weights=d_,minlength=np_)<0
    if bd.any(): cn[bd[pi]]*=-1; me_.normals_split_custom_set(cn.tolist()); print('normal dibalik',nm_,int(bd.sum()),flush=True)
kunci=lambda q: tuple(np.round(q[12:15],2))
if LIB:
    import random
    for o in J['obj']:
        if J['mat'][o['m']]['name']!='paint_car': continue
        for r in arr(o['o'],o['k']*19,np.float32).reshape(-1,19):
            MOB.add(kunci(r)); rn=random.Random(int(abs(r[12]*31+r[14]*17)*10)); nm=rn.choice([x for x in LIB if x.startswith('mobil_')]); ob=bpy.data.objects.new(nm,LIB[nm]); WM=C@Matrix(r[:16].reshape(4,4).T.tolist())@C.inverted(); ob.matrix_world=WM@Matrix.Translation((rn.uniform(-.08,.08),rn.uniform(-.18,.18),0)); ob.color=(*rn.choice(CATM),1); col.objects.link(ob)
GES={}; BRP=os.environ.get('BARANG') or (os.path.join(os.path.dirname(PUS),'barang.blend') if PUS else '')
if os.path.exists(f'{D}/{n}_barang.json') and os.path.exists(BRP): # barang bekas dipakai: kertas, botol, jaket, helm (posisi dari barang.py)
    BJ=json.load(open(f'{D}/{n}_barang.json')); GES={tuple(np.round(g_[:3],2)):Matrix(np.array(g_[3:]).reshape(4,4).T.tolist()) for g_ in BJ['geser']}; BJ=BJ['barang']; pr={b['n'] for b in BJ}
    with bpy.data.libraries.load(BRP,link=False) as (a_,b_): b_.objects=[x for x in a_.objects if x in pr]
    BL={x.name:x.data for x in b_.objects if x}
    for b in BJ:
        if b['n'] not in BL: continue
        x_,y_,z_=b['p']; ob=bpy.data.objects.new(b['n'],BL[b['n']]); ob.matrix_world=Matrix.Translation((x_,-z_,y_))@Matrix.Rotation(math.radians(b['yaw']),4,'Z')@Matrix.Diagonal((*b.get('s',(1,1,1)),1)); col.objects.link(ob)
    print('barang',len(BJ),flush=True)
HI={J['mat'][o['m']]['name']:o['g'] for o in J['obj'] if '_hi_' in J['mat'][o['m']]['name']}; HM={J['mat'][o['m']]['name']:o['m'] for o in J['obj'] if '_hi_' in J['mat'][o['m']]['name']}
BUANG=set(filter(None,os.environ.get('BUANG','').split(',')))
no=0
for o in J['obj']:
    nam=J['mat'][o['m']]['name']
    if J['mat'][o['m']]['name'] in BUANG: continue
    if nam.replace('_lo_','_hi_') in HI and '_lo_' in nam: o=dict(o,g=HI[nam.replace('_lo_','_hi_')],m=HM[nam.replace('_lo_','_hi_')])
    if 'pohon_a' in LIB and nam.startswith(('tree_a_','tree_b_','canopy_far')):
        if nam.endswith('_bark'): continue
        import random; K0=arr(o['o'],o['k']*19,np.float32).reshape(-1,19); jd=np.hypot(K0[:,12]-ko[0],K0[:,14]-ko[2]); PJ=float(os.environ.get('POHON','170')); dek=jd<PJ
        for r in K0[dek]:
            if UNIT and UNIT[0]-9<r[12]<UNIT[1]+9 and UNIT[2]-9<r[14]<UNIT[3]+9: continue
            rn=random.Random(int(abs(r[12]*13+r[14]*7)*10)); s=float(np.linalg.norm(r[4:7])); t=(12.6 if nam.startswith('tree_a') else 9.7 if nam.startswith('tree_b') else 11.6)*s/19.47; w=t*(.62 if nam.startswith('tree_b') else 1.0); ob=bpy.data.objects.new('pohon',LIB['pohon_a']); ob.matrix_world=Matrix.Translation(C@Vector(r[12:15].tolist()))@Matrix.Rotation(rn.uniform(0,6.283),4,'Z')@Matrix.Diagonal((w,w,t,1)); col.objects.link(ob)
        if not (~dek).any(): continue
        SISA=~dek
    else: SISA=None
    if o['grass']=='grass' and False: continue
    if J['mat'][o['m']]['name'].startswith(('npc_','worker_')): continue # pejalan kaki digerakkan shader web, di Cycles kakinya terbenam
    me=mesh(o['g'],o['m']); 
    if me is None: continue
    f=arr(o['o'],o['k']*19,np.float32).reshape(-1,19)
    if SISA is not None: f=f[SISA]
    if MOB: f=[r for r in f if kunci(r) not in MOB]
    veg=J['mat'][o['m']]['leaf'] or J['mat'][o['m']]['name'].endswith(('_bark','_leaf'))
    for r in f:
        if veg and UNIT and UNIT[0]-5<r[12]<UNIT[1]+5 and UNIT[2]-5<r[14]<UNIT[3]+5: continue
        ob=bpy.data.objects.new('o',me); ob.matrix_world=C@(GES.get(kunci(r)) or Matrix(r[:16].reshape(4,4).T.tolist())); ob.color=(*[float(x) for x in r[16:19]],1); col.objects.link(ob); no+=1
for me,nr in NRM: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.normals_split_custom_set_from_vertices(nr/np.maximum(np.linalg.norm(nr,axis=1,keepdims=True),1e-6))
print('objek',no,'mesh',len(ME),'bangun %.1fs'%(time.time()-t0),flush=True)
# matahari + langit
sd=Vector(J['sun']); sb=C.to_3x3()@sd
if os.environ.get('SURYA'): az_,el_=(math.radians(float(v)) for v in os.environ['SURYA'].split(',')); sb=Vector((math.cos(az_)*math.cos(el_),math.sin(az_)*math.cos(el_),math.sin(el_)))
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; N=wd.node_tree.nodes; L=wd.node_tree.links; bg=N['Background'] if 'Background' in N else N.new('ShaderNodeBackground'); sk=N.new('ShaderNodeTexSky'); el=math.asin(max(-1,min(1,sb.z)))
for ty in ('MULTIPLE_SCATTERING','NISHITA','SINGLE_SCATTERING','HOSEK_WILKIE'):
    try: sk.sky_type=ty; break
    except Exception: pass
sk.sun_disc=False; sk.sun_elevation=max(el,.02); sk.sun_rotation=math.atan2(sb.x,sb.y); bw=N.new('ShaderNodeRGBToBW'); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[0].default_value=float(os.environ.get('NETRAL','.35')); L.new(sk.outputs[0],bw.inputs[0]); L.new(sk.outputs[0],mx.inputs[6]); L.new(bw.outputs[0],mx.inputs[7]); AW=float(os.environ.get('AWAN','.75')); tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sx.inputs[0]); mt=lambda op,a,b: (lambda q:(q.__setattr__('operation',op),[L.new(v,q.inputs[i]) if hasattr(v,'node') else q.inputs[i].__setattr__('default_value',v) for i,v in enumerate((a,b))],q.outputs[0])[-1])(N.new('ShaderNodeMath'))
zz=mt('ADD',mt('MAXIMUM',sx.outputs[2],0.),.12); cv=N.new('ShaderNodeCombineXYZ'); L.new(mt('DIVIDE',sx.outputs[0],zz),cv.inputs[0]); L.new(mt('DIVIDE',sx.outputs[1],zz),cv.inputs[1]); ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=.95; ns.inputs['Detail'].default_value=9; ns.inputs['Roughness'].default_value=.58; ns.inputs['Distortion'].default_value=.25; L.new(cv.outputs[0],ns.inputs[0]); cr=N.new('ShaderNodeMapRange'); cr.interpolation_type='SMOOTHSTEP'; cr.inputs[1].default_value=.50; cr.inputs[2].default_value=.72; cr.inputs[4].default_value=AW; L.new(ns.outputs[0],cr.inputs[0]); fd=N.new('ShaderNodeMapRange'); fd.inputs[1].default_value=.02; fd.inputs[2].default_value=.16; L.new(sx.outputs[2],fd.inputs[0])
wc=N.new('ShaderNodeMix'); wc.data_type='RGBA'; L.new(mt('MULTIPLY',cr.outputs[0],fd.outputs[0]),wc.inputs[0]); L.new(mx.outputs[2],wc.inputs[6]); zw=5.2*min(1,max(.25,math.sin(max(el,.02))*1.6)); wc.inputs[7].default_value=(zw,zw*.97,zw*.93,1); L.new(wc.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=float(os.environ.get('LANGIT','.16'))
if os.environ.get('SENJA'): # langit senja: gradasi tetap, tidak tergantung model matahari
    tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sx.inputs[0]); cr=N.new('ShaderNodeValToRGB'); L.new(sx.outputs[2],cr.inputs[0]); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(.42,.24,.17,1); e[1].position=.55; e[1].color=(.02,.045,.12,1); q=e.new(.10); q.color=(.20,.19,.27,1); q=e.new(.26); q.color=(.06,.10,.22,1); L.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=float(os.environ['SENJA'])
if os.environ.get('HDRI') and os.path.exists(os.environ['HDRI']): # langit foto (Poly Haven, CC0): matahari di foto dipotong, diganti lampu matahari yang arahnya sama
    hz=float(os.environ.get('HDRIAZ','-34.2')); te=N.new('ShaderNodeTexEnvironment'); te.image=bpy.data.images.load(os.environ['HDRI']); tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(hz)-math.atan2(sb.y,sb.x)+math.radians(float(os.environ.get('PUTAR','0')))); L.new(tc.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],te.inputs[0]); mn=N.new('ShaderNodeVectorMath'); mn.operation='MINIMUM'; q_=float(os.environ.get('POTONG','7')); mn.inputs[1].default_value=(q_,q_,q_); L.new(te.outputs[0],mn.inputs[0]); tn=N.new('ShaderNodeVectorMath'); tn.operation='MULTIPLY'; tn.inputs[1].default_value=[float(v) for v in os.environ.get('RONA','1,1,1').split(',')]; L.new(mn.outputs[0],tn.inputs[0]); L.new(tn.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=float(os.environ.get('HDRIK','1'))
    lk_=[float(v) for v in os.environ.get('LANGITK','1,1,1').split(',')]
    if lk_!=[1,1,1]: # warna langit khusus untuk kamera: AgX menarik biru ke ungu, jadi hijau dinaikkan sedikit; cahaya ke bangunan tidak berubah
        lq=N.new('ShaderNodeLightPath'); mc=N.new('ShaderNodeMix'); mc.data_type='RGBA'; mc.blend_type='MULTIPLY'; mc.clamp_result=False; L.new(lq.outputs['Is Camera Ray'],mc.inputs[0]); L.new(tn.outputs[0],mc.inputs[6]); mc.inputs[7].default_value=(*lk_,1); L.new(mc.outputs[2],bg.inputs[0]); tn=type('S',(),{'outputs':[mc.outputs[2]]})()
    if KAB>0: # kaki langit melebur dengan kabut jauh (hanya untuk kamera)
        hk=float(os.environ.get('HDRIK','1')); sz=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sz.inputs[0]); fz=N.new('ShaderNodeMapRange'); fz.interpolation_type='SMOOTHERSTEP'; fz.inputs[1].default_value=0; fz.inputs[2].default_value=float(os.environ.get('KAKI','.20')); fz.inputs[3].default_value=1; fz.inputs[4].default_value=0; L.new(sz.outputs[2],fz.inputs[0]); lp=N.new('ShaderNodeLightPath'); mf=N.new('ShaderNodeMath'); mf.operation='MULTIPLY'; L.new(fz.outputs[0],mf.inputs[0]); L.new(lp.outputs['Is Camera Ray'],mf.inputs[1]); mk=N.new('ShaderNodeMix'); mk.data_type='RGBA'; L.new(mf.outputs[0],mk.inputs[0]); L.new(tn.outputs[0],mk.inputs[6]); mk.inputs[7].default_value=(*[v/hk for v in KW],1); L.new(mk.outputs[2],bg.inputs[0])
if J['night']<.95: su=bpy.data.lights.new('sun','SUN'); su.energy=float(os.environ.get('MATAHARI','4.2')); su.angle=math.radians(.6); e=max(math.asin(max(-1,min(1,sb.z))),.03); su.color=(1,.93-.22*max(0,.62-e),.84-.62*max(0,.62-e)); su.color=[float(v) for v in os.environ['WARNAM'].split(',')] if os.environ.get('WARNAM') else su.color; su.angle=math.radians(float(os.environ.get('LEBARM','.6'))); so=bpy.data.objects.new('sun',su); so.rotation_euler=sb.to_track_quat('Z','Y').to_euler(); col.objects.link(so)
# lampu interior: area light sesuai daftar bake
LK=float(os.environ.get('LAMPU','1'))
for l in J['lamps']:
    s=l['s']; I=(sum(l['c'])/3); c=[x/max(max(l['c']),1e-6) for x in l['c']]
    if l['k']==2: q=bpy.data.lights.new('l','POINT'); q.energy=I*4*math.pi*3.2*LK; q.shadow_soft_size=s[0]
    else: q=bpy.data.lights.new('l','AREA'); q.shape='RECTANGLE'; q.size=max(s[0],.05); q.size_y=max(s[1],.05); q.energy=I*math.pi*3.2*LK; q.spread=math.radians(180 if l['k']==0 else 110)
    wl_=[float(v) for v in os.environ.get('WARNAL','1,1,1').split(',')]; q.color=[c[i_]*wl_[i_] for i_ in range(3)]; ob=bpy.data.objects.new('l',q); ob.location=C@Vector(l['p']); nn=C.to_3x3()@Vector(l['n']); ob.rotation_euler=(-nn).to_track_quat('Z','Y').to_euler(); ob.visible_camera=False; col.objects.link(ob)
if os.environ.get('GOBO') and 'pohon_a' in LIB: # pohon di luar bingkai: bayangan daunnya jatuh ke dinding
    for i_,t_ in enumerate(os.environ['GOBO'].split(';')):
        x_,y_,k_=(float(v) for v in t_.split(',')); ob=bpy.data.objects.new('gobo',LIB['pohon_a']); ob.matrix_world=Matrix.Translation((x_,y_,0))@Matrix.Rotation(i_*2.1,4,'Z')@Matrix.Scale(k_,4); col.objects.link(ob)
if os.environ.get('DAUN'): # daun gugur: x0,x1,y0,y1,jumlah (koordinat Blender) di jalan dan parkiran
    v=[(0,-.5,0),(.24,-.18,.05),(.27,.12,.09),(0,.5,.02),(-.27,.12,.09),(-.24,-.18,.05),(0,0,0)]; f=[(0,1,6),(1,2,6),(2,3,6),(3,4,6),(4,5,6),(5,0,6)]; WD=[(.20,.10,.03),(.30,.17,.04),(.12,.07,.03),(.16,.17,.04)]; DM=[]
    for i_,w_ in enumerate(WD): me=bpy.data.meshes.new(f'daun{i_}'); me.from_pydata(v,[],f); M_=bpy.data.materials.new(f'daun{i_}'); M_.use_nodes=True; P_=M_.node_tree.nodes['Principled BSDF']; P_.inputs['Base Color'].default_value=(*w_,1); P_.inputs['Roughness'].default_value=.6; me.materials.append(M_); DM.append(me)
    rn=random.Random(4)
    for t_ in os.environ['DAUN'].split(';'):
        x0,x1,y0,y1,j_=(float(v_) for v_ in t_.split(',')); pus=[(rn.uniform(x0,x1),rn.uniform(y0,y1)) for _ in range(max(3,int(j_/22)))]
        for _ in range(int(j_)):
            c_=rn.choice(pus); X_,Y_=(c_[0]+rn.gauss(0,.9),c_[1]+rn.gauss(0,.9)) if rn.random()<.65 else (rn.uniform(x0,x1),rn.uniform(y0,y1)); ob=bpy.data.objects.new('daun',rn.choice(DM)); ob.matrix_world=Matrix.Translation((X_,Y_,float(os.environ.get('DAUNZ','.02'))))@Matrix.Rotation(rn.uniform(0,6.28),4,'Z')@Matrix.Rotation(rn.gauss(0,.18),4,'X')@Matrix.Scale(rn.uniform(.045,.10),4); col.objects.link(ob)
# lampu gudang (highbay), lampu sorot, dan tiang jalan: dari posisi mesh lampu, hanya yang dekat kamera
PANO=[float(v_) for v_ in os.environ['PANO'].split(',')] if os.environ.get('PANO') else None # x,y,z (koordinat web), arah derajat: gambar keliling 360
kp=Vector(PANO[:3] if PANO else J['cam']['m'][12:15]); LG=float(os.environ.get('GUDANG','1')); nl=0
for o in J['obj']:
    if J['mat'][o['m']]['name']!='lamp_em': continue
    q=J['geo'][o['g']]; pc=arr(q['p'],q['n']*3,np.float32).reshape(-1,3); pc=(pc.min(0)+pc.max(0))/2
    for r in arr(o['o'],o['k']*19,np.float32).reshape(-1,19):
        w=Matrix(r[:16].reshape(4,4).T.tolist())@Vector(pc.tolist())
        if (w-kp).length>float(os.environ.get('LAMPUR','110')) or (os.environ.get('LAMPUZ') and abs(w.z-8)>float(os.environ['LAMPUZ'])): continue # LAMPUR: jangkauan lampu, LAMPUZ: hanya lampu dekat jalan tengah
        dalam=any(u[0]+.6<w.x<u[1]-.6 and u[2]+.6<w.z<u[3]-.6 for u in J.get('unit') or [])
        if not dalam and J['night']<.3: continue
        ld=bpy.data.lights.new('hb','SPOT'); ld.spot_size=math.radians(float(os.environ.get('SUDUTG','150')) if dalam else 150); ld.spot_blend=.8; ld.shadow_soft_size=.22; ld.energy=(900 if dalam else 260)*LG; ld.color=(1,.975,.93) if dalam else (1,.86,.66); ob=bpy.data.objects.new('hb',ld); ob.location=C@(w-Vector((0,.12,0))); ob.visible_camera=False; col.objects.link(ob); nl+=1
for x,y,z in (J.get('pju') or []):
    if J['night']<.3 or (Vector((x,y,z))-kp).length>130: continue
    ld=bpy.data.lights.new('pju','SPOT'); ld.spot_size=math.radians(140); ld.spot_blend=.7; ld.shadow_soft_size=.15; ld.energy=700; ld.color=(1,.93,.82); ob=bpy.data.objects.new('pju',ld); ob.location=C@Vector((x,y-.1,z)); ob.visible_camera=False; col.objects.link(ob); nl+=1
for t_ in filter(None,os.environ.get('BERKAS','').split(';')): # x,y,z,arah(derajat, 0=+x),turun(derajat),lebar,tinggi,watt : cahaya rendah yang masuk lewat bukaan (koordinat Blender)
    x_,y_,z_,ar_,tu_,lb_,tg_,wt_=(float(v_) for v_ in t_.split(',')); ld=bpy.data.lights.new('berkas','AREA'); ld.shape='RECTANGLE'; ld.size=lb_; ld.size_y=tg_; ld.spread=math.radians(float(os.environ.get('BERKASS','5'))); ld.energy=wt_; ld.color=[float(v_) for v_ in os.environ.get('WARNAM','1,.7,.44').split(',')]
    ar_,tu_=math.radians(ar_),math.radians(tu_); dv=Vector((math.cos(ar_)*math.cos(tu_),math.sin(ar_)*math.cos(tu_),-math.sin(tu_))); ob=bpy.data.objects.new('berkas',ld); ob.location=(x_,y_,z_); ob.rotation_euler=(-dv).to_track_quat('Z','Y').to_euler(); ob.visible_camera=False; ob.visible_glossy=False; col.objects.link(ob)
print('lampu gudang',nl,flush=True)
cm=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cm); co.matrix_world=C@Matrix(np.array(J['cam']['m'],dtype=float).reshape(4,4).T.tolist()); cm.sensor_fit='VERTICAL'; cm.angle=math.radians(J['cam']['fov']); cm.clip_start=.05; cm.clip_end=6000; col.objects.link(co); sc.camera=co
if PANO: cm.type='PANO'; pc_=cm.cycles if hasattr(cm,'cycles') else cm; pc_.panorama_type='EQUIRECTANGULAR'; pc_.latitude_min=-math.pi/2; pc_.latitude_max=math.pi/2; pc_.longitude_min=-math.pi; pc_.longitude_max=math.pi; co.matrix_world=Matrix.Translation(C@Vector(PANO[:3]))@Matrix.Rotation(math.radians(PANO[3] if len(PANO)>3 else 0),4,'Z')@Matrix.Rotation(math.pi/2,4,'X')
FS=float(os.environ.get('FSTOP','0')); FK=J['cam'].get('fokus')
if FS and FK: cm.dof.use_dof=True; cm.dof.aperture_fstop=FS; cm.dof.focus_distance=FK
r=sc.render; r.engine='CYCLES'; r.resolution_x=W; r.resolution_y=H; r.film_transparent=False; cy=sc.cycles; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.02; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=8; cy.diffuse_bounces=5; cy.glossy_bounces=4; cy.transmission_bounces=8; cy.transparent_max_bounces=24; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=6; cy.use_light_tree=True
if gpu:
    pr=bpy.context.preferences.addons['cycles'].preferences
    for d in ('OPTIX','CUDA'):
        try: pr.compute_device_type=d; pr.get_devices(); break
        except Exception: continue
    for d in pr.devices: d.use=d.type!='CPU'
    G=[d.name for d in pr.devices if d.use]; print('GPU',pr.compute_device_type,', '.join(G) or 'TIDAK ADA',flush=True)
    if not G: sys.stdout.flush(); os._exit(3)
    cy.device='GPU'; cy.denoising_use_gpu=True
vs=sc.view_settings; vs.view_transform='AgX'; 
try: vs.look=os.environ.get('LOOK','None')
except Exception: pass
vs.exposure=float(os.environ.get('EV','.75')); r.image_settings.file_format='PNG'; r.filepath=out; r.use_persistent_data=True
if simpan: bpy.ops.wm.save_as_mainfile(filepath=simpan)
def aman(p): # paksa ke disk: listrik putus tidak merusak bingkai
    try: h_=os.open(p,os.O_RDWR|getattr(os,'O_BINARY',0)); os.fsync(h_); os.close(h_)
    except OSError: pass
if os.environ.get('ZSAJA'): # hanya peta jarak (untuk sisip3.py): satu sampel, tanpa cahaya
    vl=sc.view_layers[0]; vl.use_pass_z=True; vl.pass_alpha_threshold=.5; cy.samples=1; cy.use_denoising=False; cy.use_adaptive_sampling=False; cy.max_bounces=0; cy.diffuse_bounces=0; cy.glossy_bounces=0; cy.transmission_bounces=0; cy.filter_width=.01; cm.dof.use_dof=False; FS=0; os.environ['KABUR']='0'
    for o_ in list(bpy.data.objects):
        if o_.type=='LIGHT': bpy.data.objects.remove(o_)
    for M_ in bpy.data.materials: # bahan padat jadi polos supaya cepat; kaca dan daun (tembus) tetap
        if not M_.use_nodes: continue
        N_=M_.node_tree.nodes; ot=next((n_ for n_ in N_ if n_.type=='OUTPUT_MATERIAL'),None)
        if ot is None: continue
        tb_=any(n_.type=='BSDF_TRANSPARENT' for n_ in N_); kc_=tb_ and any(n_.type=='BSDF_GLOSSY' for n_ in N_) # kaca: tembus penuh, jarak yang dicatat adalah benda di baliknya
        if tb_ and not kc_: continue
        e_=N_.new('ShaderNodeBsdfTransparent' if kc_ else 'ShaderNodeBsdfDiffuse'); M_.node_tree.links.new(e_.outputs[0],ot.inputs[0])
        for l_ in list(ot.inputs[1].links)+list(ot.inputs[2].links): M_.node_tree.links.remove(l_)
    sc.use_nodes=True; T_=sc.node_tree; T_.nodes.clear(); rl=T_.nodes.new('CompositorNodeRLayers'); fo=T_.nodes.new('CompositorNodeOutputFile'); fo.base_path=out; fo.format.file_format='OPEN_EXR'; fo.format.color_mode='RGB'; fo.format.color_depth='32'; fo.format.exr_codec='ZIP'; fo.file_slots[0].path='z_'; T_.links.new(rl.outputs['Depth'],fo.inputs[0]); cp_=T_.nodes.new('CompositorNodeComposite'); T_.links.new(rl.outputs[0],cp_.inputs[0])
if '--jalur' in opt:
    JL=json.load(open(opt['--jalur'])); f0,f1=(int(x) for x in opt.get('--bingkai',f'0-{len(JL)-1}').split('-')); os.makedirs(out,exist_ok=True)
    MB=float(os.environ.get('KABUR','0')); EV0=vs.exposure
    if MB>0: # gerak kabur kamera: kunci posisi tiap bingkai
        r.use_motion_blur=True; r.motion_blur_shutter=MB; co.rotation_mode='QUATERNION'; ql=None
        for f in range(max(0,f0-1),min(len(JL),f1+2)):
            co.matrix_world=C@Matrix(np.array(JL[f]['m'],dtype=float).reshape(4,4).T.tolist()); q=co.rotation_quaternion.copy()
            if ql is not None and q.dot(ql)<0: q.negate(); co.rotation_quaternion=q
            ql=q; co.keyframe_insert('location',frame=f); co.keyframe_insert('rotation_quaternion',frame=f)
        for fc in co.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation='LINEAR'
    LGK=int(os.environ.get('LANGKAH','1')) # >1: hanya tiap n bingkai, sisanya dihitung sisip.py
    for f in range(f0,f1+1):
        if (f-f0)%LGK and f!=f1: continue
        p=f'{out}/{f:05d}.png'
        ZS=os.environ.get('ZSAJA'); p=f'{out}/z_{f:04d}.exr' if ZS else p
        if os.path.exists(p) and os.path.getsize(p)>2000: continue
        if opt.get('--henti') and os.path.exists(opt['--henti']): print('DIHENTIKAN',flush=True); break
        while os.environ.get('JEDA') and os.path.exists(os.environ['JEDA']): time.sleep(2)
        t=time.time(); q=JL[f]; cm.angle=math.radians(q['fov']); cy.seed=f
        if MB>0: sc.frame_set(f)
        else: co.matrix_world=C@Matrix(np.array(q['m'],dtype=float).reshape(4,4).T.tolist())
        if ZS: sc.frame_set(f); co.matrix_world=C@Matrix(np.array(q['m'],dtype=float).reshape(4,4).T.tolist()); bpy.ops.render.render(); print('BINGKAI %d %.1fs'%(f,time.time()-t),flush=True); continue
        if FS and q.get('fokus'): cm.dof.use_dof=True; cm.dof.aperture_fstop=FS; cm.dof.focus_distance=q['fokus']
        if q.get('ev') is not None: vs.exposure=EV0+q['ev']
        r.filepath=p+'.tmp.png'; bpy.ops.render.render(write_still=True); aman(p+'.tmp.png'); os.replace(p+'.tmp.png',p); print('BINGKAI %d %.1fs'%(f,time.time()-t),flush=True)
else:
    t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER %.1fs %dx%d %dspp'%(time.time()-t,W,H,SPP),flush=True)
