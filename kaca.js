/* kaca.js: adegan -> RT (MSAA) -> blur kecil 1/4 dan 1/8 layar -> panel kaca SDF, sapuan cahaya, judul SDF.
   Panel digambar sebagai kotak masing-masing (bukan satu putaran per piksel layar), dan blurnya cukup satu ketukan tekstur. */
async function Kaca(V){
const T=THREE,{Fn,float,vec2,vec3,vec4,uniform,uniformArray,texture,screenUV,screenCoordinate,Loop,If,int,mix,smoothstep,clamp,max,min,abs,length,exp,dot,sin,fract,floor,select,sign,sqrt,pow,interleavedGradientNoise,sRGBTransferEOTF,instanceIndex,positionGeometry,neutralToneMapping,agxToneMapping,sRGBTransferOETF}=TSL;
const ren=V.ren,N=10,S=N+1,kv=ren.domElement; // slot N = judul
const diam=matchMedia('(prefers-reduced-motion: reduce)');
const bRT=(o={})=>{const t=new T.RenderTarget(4,4,{samples:4,type:T.HalfFloatType,generateMipmaps:false,minFilter:T.LinearFilter,magFilter:T.LinearFilter,...o});return t},rtP=bRT(),rtG=bRT(),kecil={samples:0,type:T.UnsignedByteType,depthBuffer:false},b1=bRT(kecil),b2=bRT(kecil),b3=bRT(kecil);
let rt=rtP;
/* ---------- uniform ---------- */
const v4=n=>Array.from({length:n},()=>new T.Vector4());
const aA=v4(S),aB=v4(S),aC=v4(S),aD=v4(S),aP=v4(S*6);
const A=uniformArray(aA,'vec4'),B=uniformArray(aB,'vec4'),C=uniformArray(aC,'vec4'),D=uniformArray(aD,'vec4'),P=uniformArray(aP,'vec4');
const uN=uniform(0,'int'),uU=uniform(new T.Vector2(1,1)),uMip=uniform(0),uEks=uniform(1),uAgx=uniform(0),uJ=uniform(0),uLel=uniform(0),uTB=uniform(new T.Vector4(0,0,1,1));
/* warna: luar kiri, luar kanan, dalam kiri, dalam kanan | tepi: kiri, kanan, bawah (w dipakai sebagai kadar putih inti) */
const h=s=>{const n=parseInt(s,16);return[(n>>16)/255,(n>>8&255)/255,(n&255)/255]};
const WARNA={
 pelangi:['ff6fae','ff9a4d','a58cff','3fa9e0','ffc62e','b936ff'],
 ok:['4fe0b0','b8f27a','1fae9a','25b7c9','7df0a0','18c7b4'],
 mid:['ff9d4a','ffd45e','d9772b','ffb13d','ffd23d','ff8a2a'],
 bad:['ff5a5a','ff9466','b32450','e0355a','ff7a3d','ff2d55'],
 max:['ff5fd0','ff8ab0','9b3dff','e23fd8','ff6fb8','b02bff']};
const TEPIB={pelangi:'35c8e8',ok:'2fd6ff',mid:'ff5e3a',bad:'c01f7a',max:'5f6bff'};
/* ---------- adegan ---------- */
const tx=texture(rtP.texture),t1=texture(b1.texture),t2=texture(b2.texture),t3=texture(b3.texture),t1b=texture(b1.texture);
const jepit=p=>clamp(p.div(uU),vec2(.001),vec2(.999)),ambil=p=>tx.sample(jepit(p)).rgb,halus1=p=>t1.sample(jepit(p)).rgb,halus3=p=>t3.sample(jepit(p)).rgb;
const nada=c=>select(uAgx.greaterThan(.5),agxToneMapping(c,uEks),neutralToneMapping(c,uEks));
/* rantai blur: b1 = adegan bernada 1/4 layar, b3 = gauss mendatar + tegak di 1/8 layar */
const uP1=uniform(new T.Vector2(1,1)),uP2=uniform(new T.Vector2(1,1)),bhn=f=>{const m=new T.NodeMaterial();m.fragmentNode=f;m.depthTest=m.depthWrite=false;m.toneMapped=false;return new T.QuadMesh(m)};
const q1=bhn(Fn(()=>{let c=vec3(0);for(const[x,y]of[[-.25,-.25],[.25,-.25],[-.25,.25],[.25,.25]])c=c.add(tx.sample(screenUV.add(vec2(x,y).mul(uP1))).rgb);return vec4(sRGBTransferOETF(nada(c.mul(.25))),1)})());
const gs=(t,ar)=>Fn(()=>{let c=t.sample(screenUV).rgb.mul(.1964);for(const[o,w]of[[1.4117,.2969],[3.2941,.0945],[5.1765,.0104]])for(const z of[-1,1])c=c.add(t.sample(screenUV.add(ar.mul(uP2).mul(o*z*1.18))).rgb.mul(w));return vec4(c,1)})();
const q2=bhn(gs(t1b,vec2(1,0))),q3=bhn(gs(t2,vec2(0,1)));
const kotak=Fn(([p,b,r])=>{const q=abs(p).sub(b).add(r);return length(max(q,0)).add(min(max(q.x,q.y),0)).sub(r)});
const lon=(x,c,w)=>exp(x.sub(c).div(w).pow(2).negate());
const acak=p=>fract(sin(dot(p,vec2(12.9898,78.233))).mul(43758.5453));
/* ---------- sapuan: rgb cahaya (sRGB), w = kekuatan pita (untuk blur) ---------- */
const sapuan=Fn(([p,i,dalam])=>{
 const a=A.element(i),b=B.element(i),d=D.element(i),t=b.y,kanan=b.w,j=i.mul(6);
 const c1=P.element(j).rgb,c2=P.element(j.add(1)).rgb,c3=P.element(j.add(2)).rgb,c4=P.element(j.add(3)).rgb,c5=P.element(j.add(4)).rgb,c6=P.element(j.add(5)).rgb,c7=vec3(P.element(j).w,P.element(j.add(1)).w,P.element(j.add(2)).w);
 const l=p.sub(a.xy).div(a.zw),u=l.x.mul(2).sub(1),v=float(1).sub(l.y),sd=d.w;
 const gy=sin(l.x.mul(5).add(t.mul(3)).add(sd)).mul(.02).add(sin(l.x.mul(9).sub(t.mul(4))).mul(.008));
 // naik: kubah yang membesar dari bawah
 const f=clamp(t.sub(.34).div(.5),0,1.4),H=mix(float(.12),float(1.12),f.mul(float(2.1).sub(f)).div(1.1)),ra=mix(float(.95),float(1.28),f),rb=float(.72);
 const vy=v.add(gy).sub(H.sub(rb)),e=vec2(pow(abs(u.div(ra)),1.25),vy.add(sqrt(vy.mul(vy).add(.03))).mul(.5).div(rb)),sN=length(e).sub(1.014).mul(rb);
 // kanan: pita tegak
 const X=mix(float(-.12),float(1.2),clamp(t.div(.95),0,1.3)),lb=clamp(a.z.mul(.085),13,64),sK=l.x.sub(X).mul(a.z).div(lb).mul(.055).add(sin(l.y.mul(3).add(t.mul(3))).mul(.008));
 const s=select(kanan.greaterThan(.5),sK,sN).toVar();
 const amp=select(kanan.greaterThan(.5),smoothstep(0,.12,t).mul(smoothstep(1.12,.9,t)).mul(.62),smoothstep(.3,.5,t).mul(smoothstep(1.12,.84,t))).mul(d.z.oneMinus()).toVar();
 const ki=smoothstep(-.75,.65,u);
 const luar=mix(c1,c2,ki).mul(lon(s,.092,.062)).mul(.6).add(c2.mul(lon(s,.16,.055)).mul(.22));
 const inti=vec3(1,.95,.97).mul(lon(s,.028,.05)).mul(.6);
 const dlm=mix(c3,c4,ki).mul(lon(s,-.075,.08)).mul(.55);
 const ekor=mix(c3.mul(vec3(.44,.24,.42)),c4.mul(vec3(.3,.36,.55)),ki).mul(smoothstep(.02,-.12,s)).mul(exp(min(s,0).mul(3.6))).mul(.8);
 const cah=luar.add(inti).add(dlm).add(ekor).mul(amp).toVar();
 // pijar awal di bawah sebelum lengkung naik
 cah.addAssign(mix(c1,c7,sin(l.x.mul(7).add(sd)).mul(.5).add(.5)).mul(exp(v.mul(-5))).mul(.2).mul(smoothstep(0,.25,t)).mul(smoothstep(.62,.4,t)).mul(kanan.oneMinus()).mul(d.z.oneMinus()));
 // tepi menyala setelah dilewati
 const lewat=mix(smoothstep(.04,-.12,s).mul(max(kanan,smoothstep(.36,.56,t))),float(1),d.z),padam=select(d.z.greaterThan(.5),smoothstep(0,.08,t).mul(smoothstep(.55,.12,t)),smoothstep(1.92,1.15,t)),dl=max(dalam,0);
 const nz=sin(l.y.mul(6.2).add(l.x.mul(3.1)).add(t.mul(1.5)).add(sd)).mul(.5).add(sin(l.x.mul(8.3).sub(l.y.mul(4.7)).sub(t.mul(1.1)).add(sd.mul(2.3))).mul(.5)).mul(.5).add(.5).toVar();
 nz.assign(max(nz,max(smoothstep(.5,1,u.negate()).mul(lon(l.y,.45,.3)),smoothstep(.5,1,u).mul(lon(l.y,.3,.22))).mul(.85)));
 const W=clamp(min(a.z,a.w).mul(.11),7,34).mul(nz.mul(nz).mul(1.25).add(.28));
 const wl=smoothstep(.15,1,u.negate()),wr=smoothstep(.15,1,u),wb=smoothstep(.45,0,v),wt=smoothstep(.6,1,v);
 const wn=c5.mul(wl.mul(smoothstep(.2,.65,v)).add(wb.mul(wr).mul(.5))).add(c6.mul(wr.mul(smoothstep(.05,.5,v)).add(wt.mul(wr).mul(.6)))).add(c7.mul(wb.mul(.9).add(wl.mul(smoothstep(.6,.3,v)).mul(.8)).add(wt.mul(wr.oneMinus()).mul(wl.oneMinus()).mul(.55)))).add(c4.mul(.16)).toVar();
 wn.divAssign(max(max(wn.x,max(wn.y,wn.z)),.75));
 const pijar=smoothstep(W,W.mul(.1),dl).mul(.62).mul(nz.mul(.6).add(.5)).add(exp(dl.div(-1.5)).mul(.75));
 cah.addAssign(wn.mul(pijar).mul(lewat).mul(padam));
 // percikan
 const sel=floor(p.div(8)),hh=acak(sel.add(sd)),tt=vec2(acak(sel.add(3.1)),acak(sel.add(7.7))).mul(6).add(1),ds=length(p.sub(sel.mul(8)).sub(tt));
 cah.addAssign(vec3(.85,.9,1).mul(smoothstep(1,.35,ds)).mul(smoothstep(.972,.99,hh)).mul(sin(t.mul(14).add(hh.mul(900))).mul(.5).add(.5)).mul(smoothstep(.42,.05,s)).mul(smoothstep(-.3,-.05,s)).mul(smoothstep(0,.1,t)).mul(smoothstep(1.2,.8,t)).mul(d.z.oneMinus()).mul(.75));
 return vec4(cah,clamp(lon(s,.0,.13).add(smoothstep(.0,-.2,s).mul(exp(min(s,0).mul(4))).mul(.7)),0,1).mul(amp));
});
/* ---------- judul ---------- */
const kosong=new T.DataTexture(new Uint16Array(4).fill(T.DataUtils.toHalfFloat(999)),2,2,T.RedFormat,T.HalfFloatType);kosong.needsUpdate=true;
const tj=texture(kosong);
const jarakJ=p=>{const q=p.sub(uTB.xy),c=clamp(q,vec2(.5),uTB.zw.sub(.5));return tj.sample(c.div(uTB.zw)).level(0).r.add(length(q.sub(c)))};
/* ---------- komposit: dasar layar, lalu satu kotak per panel, lalu judul ---------- */
const penuh=vec4(positionGeometry.xy.mul(2),0,1),layar=new T.Scene(),kam=new T.OrthographicCamera(-1,1,1,-1,0,1),bidang=new T.PlaneGeometry(1,1);
const lap=(frag,ver,ur,camp)=>{const m=new T.NodeMaterial();m.vertexNode=ver;m.fragmentNode=frag;m.depthTest=m.depthWrite=false;m.toneMapped=false;if(camp){m.transparent=true;m.blending=T.CustomBlending;m.blendSrc=m.blendSrcAlpha=T.OneFactor;m.blendDst=m.blendDstAlpha=T.OneMinusSrcAlphaFactor}const q=new T.Mesh(bidang,m);q.frustumCulled=false;q.renderOrder=ur;layar.add(q);return q};
lap(Fn(()=>{const col=sRGBTransferOETF(nada(tx.sample(screenUV).rgb)),vg=screenUV.sub(.5);return vec4(clamp(col.mul(float(1).sub(dot(vg,vg).mul(.3))).add(interleavedGradientNoise(screenCoordinate.xy).sub(.5).div(200)),0,1),1)})(),penuh,0);
const TEPI=58,qP=lap(Fn(()=>{
 const p=screenUV.mul(uU).toVar(),i=int(instanceIndex).toVar(),a=A.element(i),b=B.element(i),c=C.element(i),d=D.element(i);
 const hb=a.zw.mul(.5),q=p.sub(a.xy.add(hb)),r=b.x,sd=kotak(q,hb,r).toVar(),op=d.y,kl=select(p.x.greaterThan(c.x).and(p.x.lessThan(c.z)).and(p.y.greaterThan(c.y)).and(p.y.lessThan(c.w)),float(1),float(0)).mul(op).toVar(),o=vec4(0).toVar();
 If(sd.greaterThan(-1),()=>{const sb=max(kotak(q.sub(vec2(0,12)),hb,r),0);o.a.assign(exp(sb.div(-20)).mul(smoothstep(44,20,sb)).mul(.26).mul(max(b.z,0)).mul(kl).mul(smoothstep(-1,1,sd)))});
 If(sd.lessThan(1),()=>{
    const dl=max(sd.negate(),0).toVar(),k=q.abs().sub(hb).add(r),n=select(k.x.greaterThan(0).and(k.y.greaterThan(0)),k.div(max(length(k),.001)),select(k.x.greaterThan(k.y),vec2(1,0),vec2(0,1))).mul(sign(q)).toVar();
    const sw=vec4(0).toVar();
    const src=select(b.z.lessThan(-.5),int(b.z.negate().sub(.5)),i).toVar(),bs=B.element(src);
    If(bs.y.greaterThanEqual(0),()=>{const as=A.element(src),hs=as.zw.mul(.5);sw.assign(sapuan(p,src,kotak(p.sub(as.xy.add(hs)),hs,bs.x).negate()))});
  const te=pow(clamp(float(1).sub(dl.div(17)),0,1),2).toVar(),lat=halus3(p.add(vec2(0,sw.w.mul(22)))).toVar();
  // tepi: bias tajam dan pecah warna, hanya di 17 px terluar atau saat disapu
  If(te.greaterThan(.004).or(sw.w.greaterThan(.02)),()=>{
   const pr=p.sub(n.mul(te.mul(34))).add(vec2(0,sw.w.mul(22))),g=n.mul(te.mul(7)).add(vec2(5,16).mul(sw.w)),s1=halus1(pr.add(g)),s2=halus1(pr.sub(g));
   lat.assign(max(mix(lat,s1.add(s2).mul(.5),te.mul(sw.w.oneMinus())).add(vec3(s1.r.sub(s2.r),0,s2.b.sub(s1.b)).mul(.42)),0));
  });
    const lin=sRGBTransferEOTF(lat).toVar(),lu=dot(lin,vec3(.2126,.7152,.0722));
    lin.assign(mix(lin,vec3(lu),.35).div(lu.mul(5.6).add(1)));
    const ti=vec3(.089,.079,.073).mul(mix(float(1.12),float(.34),d.x));
    lin.assign(mix(lin,ti,mix(float(.46),float(.8),d.x)));
    const kc=sRGBTransferOETF(lin).toVar();
    // tepi: garis 1px + sorot tipis, terang di kiri atas
    const ha=dot(n,vec2(-.6,-.8)),tr=max(ha,0).mul(.5).add(max(ha.negate(),0).mul(.2)).add(.2);
    kc.addAssign(tr.mul(smoothstep(1.25,.35,abs(dl.sub(.7)))).mul(.85));
    kc.addAssign(exp(dl.div(-5)).mul(tr).mul(.16));
    kc.addAssign(float(1).sub(p.y.sub(a.y).div(a.w)).mul(.018));
    // cahaya sapuan: latar meredup lalu disaring terang
    kc.mulAssign(float(1).sub(sw.w.mul(.62)));
    kc.assign(float(1).sub(float(1).sub(clamp(kc,0,1)).mul(float(1).sub(clamp(sw.rgb,0,1)))));
  const cv=smoothstep(.6,-.6,sd).mul(kl);o.assign(vec4(kc.mul(cv),mix(o.a,float(1),cv)));
 });
 return o})(),Fn(()=>{const a=A.element(int(instanceIndex)),u=positionGeometry.xy.mul(vec2(1,-1)).add(.5),px=a.xy.sub(TEPI).add(u.mul(a.zw.add(TEPI*2)));return vec4(px.x.div(uU.x).mul(2).sub(1),float(1).sub(px.y.div(uU.y).mul(2)),0,1)})(),1,1);
const qJ=lap(Fn(()=>{const p=screenUV.mul(uU).toVar(),dm=float(9999).toVar(),o=vec4(0).toVar();
  If(uLel.greaterThan(.001),()=>{Loop({start:int(0),end:uN,type:'int',condition:'<'},({i})=>{const a=A.element(i),h2=a.zw.mul(.5);dm.assign(min(dm,kotak(p.sub(a.xy.add(h2)),h2,B.element(i).x)))})});
  const d0=jarakJ(p).toVar(),k=uLel,sm=k.mul(4).mul(k.oneMinus()).mul(44).add(.001);
  // meleleh: huruf menggembung, saling lengket, lalu susut sementara panel tumbuh dari dalam
  const dt=d0.sub(sin(clamp(k.mul(1.5),0,1).mul(3.14159)).mul(5)).add(smoothstep(.3,.75,k).mul(40)),dp=dm.add(smoothstep(.12,.92,k).oneMinus().mul(64)),hh=clamp(dp.sub(dt).div(sm).mul(.5).add(.5),0,1);
  const dj=select(k.greaterThan(.001),mix(dp,dt,hh).sub(sm.mul(hh).mul(hh.oneMinus())),d0).toVar();
  const hs=select(k.greaterThan(.001),hh,float(1)),al=uJ.mul(smoothstep(1,.55,k)).mul(mix(k.mul(k).mul(.24),float(1),hs)).toVar();
  If(dj.lessThan(40),()=>{
   const g=vec2(jarakJ(p.add(vec2(1,0))).sub(jarakJ(p.sub(vec2(1,0)))),jarakJ(p.add(vec2(0,1))).sub(jarakJ(p.sub(vec2(0,1))))).toVar();
   g.divAssign(max(length(g),.35));
   const dl=max(dj.negate(),0),te=exp(dl.div(-2.6)).toVar(),i=int(N),sw=vec4(0).toVar();
   If(B.element(i).y.greaterThanEqual(0),()=>{sw.assign(sapuan(p,i,float(60)))});
   const bg=halus1(p.sub(g.mul(te.mul(16))));
   const ht=dot(g,vec2(-.6,-.8)),hf=mix(bg,vec3(1),mix(float(.8),float(.56),te)).add(smoothstep(1.3,.2,abs(dl.sub(.7))).mul(max(ht,0).mul(.4).add(.12))).toVar();
   hf.assign(mix(hf,hf.mul(.25).add(sw.rgb.mul(1.05)),clamp(max(sw.r,max(sw.g,sw.b)).mul(1.1),0,.92)));
   o.a.assign(exp(max(dj,0).div(-11)).mul(.16).mul(al));o.rgb.assign(sw.rgb.mul(exp(max(dj,0).div(-9))).mul(.4).mul(al));
   const cv=smoothstep(.55,-.55,dj).mul(al);o.assign(vec4(mix(o.rgb,clamp(hf,0,1),cv),mix(o.a,float(1),cv)));
  });
 return o})(),penuh,2,1);qJ.visible=false;
/* ---------- daftar panel ---------- */
let daf=[],jd=null,sidik='';const lagi=()=>V.tampil?V.tampil():V.dirty?.();
const K={jam:()=>performance.now()/1000,rtP,rtG};
const lama=s=>s.diam?.6:1.95;
const tua=s=>K.jam()-s.t0;
const buram=el=>{let o=1;for(let e=el;e&&e!==document.documentElement;e=e.parentElement){const c=getComputedStyle(e);if(c.visibility==='hidden'&&e===el)return 0;o*=+c.opacity;if(o<.003)return 0}return o};
const urut=()=>daf.sort((a,b)=>a.el.compareDocumentPosition(b.el)&4?-1:1);
K.panel=(el,o={})=>{let d=daf.find(x=>x.el===el);if(d){Object.assign(d,o);return el}if(daf.length>=N){console.warn('kaca: panel penuh');return el}daf.push({el,gelap:0,sw:null,bibit:Math.random()*6.28,...o});urut();ro.observe(el);kotor();V.dirty?.();return el};
K.lepas=el=>{if(jd&&jd.el===el){jd=null;uJ.value=0}daf=daf.filter(x=>x.el!==el);ro.unobserve(el);kotor();lagi()};
K.sapu=(el,{jenis='pelangi',arah='naik'}={})=>{const d=jd&&jd.el===el?jd:daf.find(x=>x.el===el);if(!d)return false;d.sw={t0:K.jam(),jenis:WARNA[jenis]?jenis:'pelangi',arah,diam:diam.matches};kotor();lagi();return true};
const isi=(k,d,R)=>{
 aA[k].set(R[0],R[1],R[2],R[3]);let t=-1;
 if(d.sw){t=tua(d.sw);if(t>lama(d.sw)||t<0){if(t>0)d.sw=null;t=-1}}
 aB[k].set(R[4],t,d.dlm?(t<0?-1-d.ind:0):1,d.sw&&d.sw.arah==='kanan'?1:0);
 aD[k].set(d.gelap||0,R[5],d.sw&&d.sw.diam?1:0,d.bibit||0);
 if(t>=0){const w=WARNA[d.sw.jenis].map(h),b=h(TEPIB[d.sw.jenis]);for(let i=0;i<6;i++)aP[k*6+i].set(...w[i],b[i]??0)}};
const ukur=()=>{const c=kv.getBoundingClientRect(),o=[];for(const d of daf){
  if(!d.el.isConnected)continue;const r=d.el.getBoundingClientRect();if(r.width<1||r.height<1)continue;
  const cs=getComputedStyle(d.el),sk=r.width/(d.el.offsetWidth||r.width);let rd=parseFloat(cs.borderTopLeftRadius)||0;if(/%/.test(cs.borderTopLeftRadius))rd=rd/100*Math.min(r.width,r.height);
  const k=d.klip&&d.klip.getBoundingClientRect();
  o.push([d,[r.left-c.left,r.top-c.top,r.width,r.height,Math.min(rd*sk,r.width/2,r.height/2),buram(d.el)],k?[k.left-c.left,k.top-c.top,k.right-c.left,k.bottom-c.top]:[-1e4,-1e4,1e4,1e4]])}
 const j=jd&&jd.el.isConnected?jd.el.getBoundingClientRect():null;
 return{c,o,j:j&&[j.left-c.left,j.top-c.top,j.width,j.height,0,buram(jd.el)]}};
const cap=u=>u.o.map(x=>x[1].map(n=>n.toFixed(2))+'|'+x[2].map(n=>n.toFixed(1))+x[0].gelap).join(';')+(u.j||'')+uLel.value;
/* kotak panel dibaca hanya setelah ada pemicu: ukuran, atribut, transisi, gulir */
let sampai=0,uc=null;const kotor=(ms=140)=>{sampai=Math.max(sampai,performance.now()+ms);uc=null},ro=new ResizeObserver(()=>kotor());
new MutationObserver(l=>{for(const m of l)if(!m.target.classList||!m.target.classList.contains('tg')){kotor();return}}).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class','style','hidden']});
for(const e of['transitionrun','animationstart'])document.addEventListener(e,()=>kotor(900),true);document.addEventListener('scroll',()=>kotor(),{capture:true,passive:true});addEventListener('resize',()=>kotor(400));
const sapuHidup=()=>!!((jd&&jd.sw)||daf.some(d=>d.sw));
/* true bila panel perlu digambar lagi */
K.perlu=()=>{if(sapuHidup())return true;if(performance.now()>sampai)return false;uc=ukur();return cap(uc)!==sidik};
Object.defineProperty(K,'aktif',{get(){return K.perlu()}});
/* ---------- judul: teks -> medan jarak (Felzenszwalb) ---------- */
const TAK=1e12;
function edt1(g,o,st,n,f,v,z){v[0]=0;z[0]=-TAK;z[1]=TAK;f[0]=g[o];for(let q=1,k=0,s=0;q<n;q++){f[q]=g[o+q*st];const q2=q*q;do{const r=v[k];s=(f[q]-f[r]+q2-r*r)/(q-r)/2}while(s<=z[k]&&--k>-1);k++;v[k]=q;z[k]=s;z[k+1]=TAK}for(let q=0,k=0;q<n;q++){while(z[k+1]<q)k++;const r=v[k],e=q-r;g[o+q*st]=f[r]+e*e}}
function edt(g,w,hh){const n=Math.max(w,hh),f=new Float64Array(n),v=new Uint32Array(n),z=new Float64Array(n+1);for(let x=0;x<w;x++)edt1(g,x,w,hh,f,v,z);for(let y=0;y<hh;y++)edt1(g,y*w,1,w,f,v,z)}
K.judul=async(el,teks)=>{
 const cs=getComputedStyle(el),fs=parseFloat(cs.fontSize)||64,bb=cs.fontWeight||'400',fam="Switzer,'Inter Tight',system-ui,sans-serif";
 el.setAttribute('aria-label',teks.replace(/\n/g,' '));
 const lamaJ=jd&&jd.el===el?jd:null;
 try{await Promise.race([document.fonts.load(`${bb} ${fs}px Switzer`,teks),new Promise(r=>setTimeout(r,1500))])}catch(e){}
 const r=el.getBoundingClientRect(),W=Math.max(8,el.offsetWidth||r.width),H=Math.max(8,el.offsetHeight||r.height),pad=24,sk=Math.min(Math.max(1,ren.getPixelRatio()),1400/(W+pad*2)),w=Math.ceil((W+pad*2)*sk),hh=Math.ceil((H+pad*2)*sk);
 const c=document.createElement('canvas');c.width=w;c.height=hh;const x=c.getContext('2d',{willReadFrequently:true});x.scale(sk,sk);
 const ls=cs.letterSpacing==='normal'?-.035*fs:parseFloat(cs.letterSpacing),lh=cs.lineHeight==='normal'?fs*.98:parseFloat(cs.lineHeight),br=teks.split('\n');
 x.font=`${bb} ${fs}px ${fam}`;if('letterSpacing'in x)x.letterSpacing=ls+'px';x.textBaseline='alphabetic';x.fillStyle='#fff';
 const al=cs.textAlign,m=x.measureText('Hg'),as=m.fontBoundingBoxAscent||fs*.95,ds=m.fontBoundingBoxDescent||fs*.25;
 let y=pad+(H-lh*br.length)/2+(lh-as-ds)/2+as;for(const b of br){const lw=x.measureText(b).width;x.fillText(b,pad+(al==='center'?(W-lw)/2:al==='right'||al==='end'?W-lw:0),y);y+=lh}
 const px=x.getImageData(0,0,w,hh).data,n=w*hh,lu=new Float64Array(n),da=new Float64Array(n);
 for(let i=0;i<n;i++){const a=px[i*4+3]/255;if(a<=0){lu[i]=TAK;da[i]=0}else if(a>=1){lu[i]=0;da[i]=TAK}else{const d=.5-a;lu[i]=d>0?d*d:0;da[i]=d<0?d*d:0}}
 edt(lu,w,hh);edt(da,w,hh);const o=new Uint16Array(n),hf=T.DataUtils.toHalfFloat;for(let i=0;i<n;i++)o[i]=hf(Math.max(-999,Math.min(999,(Math.sqrt(lu[i])-Math.sqrt(da[i]))/sk)));
 const t=new T.DataTexture(o,w,hh,T.RedFormat,T.HalfFloatType);t.minFilter=t.magFilter=T.LinearFilter;t.unpackAlignment=1;t.needsUpdate=true;
 const old=tj.value;tj.value=t;if(old!==kosong)setTimeout(()=>old.dispose(),500);
 jd={el,teks,pad,sw:lamaJ?lamaJ.sw:null,bibit:1.7};V.dirty?.();return el};
K.leleh=k=>{uLel.value=Math.max(0,Math.min(1,k));kotor();lagi()};
/* ---------- gambar ---------- */
const uk=new T.Vector2(),pas=(t,w,h)=>{w=Math.max(4,Math.ceil(w));h=Math.max(4,Math.ceil(h));if(t.width!==w||t.height!==h)t.setSize(w,h)};
/* cara: 'penuh' = adegan resolusi penuh, 'gerak' = adegan kali skala, 'panel' = adegan lama, panel saja */
K.render=(cara='penuh',skala=1)=>{
 const u=uc&&performance.now()<sampai?uc:(!uc||performance.now()<sampai)?ukur():uc;uc=u;
 const lebar=Math.max(1,u.c.width),tinggi=Math.max(1,u.c.height);uU.value.set(lebar,tinggi);uEks.value=ren.toneMappingExposure??1;uAgx.value=ren.toneMapping===T.AgXToneMapping?1:0;
 u.o.forEach(([d,R,k],i)=>{d.ind=-1;for(let z=0;z<i;z++)if(u.o[z][0].el.contains(d.el))d.ind=z;d.dlm=d.ind>=0;isi(i,d,R);aC[i].set(...k)});uN.value=u.o.length;
 const tj2=isiJudul(u);qP.count=Math.max(1,u.o.length);qP.visible=u.o.length>0;qJ.visible=tj2;sidik=cap(u);
 const lm=ren.getRenderTarget();
 if(cara!=='panel'){ren.getDrawingBufferSize(uk);const g=cara==='gerak'&&skala<.99;rt=g?rtG:rtP;pas(rt,uk.x*(g?skala:1),uk.y*(g?skala:1));tx.value=rt.texture;
  ren.setRenderTarget(rt);ren.render(V.scene,V.cam);
  const w4=Math.min(480,lebar/4),h4=w4*tinggi/lebar;pas(b1,w4,h4);pas(b2,w4/2,h4/2);pas(b3,w4/2,h4/2);uP1.value.set(1/b1.width,1/b1.height);uP2.value.set(8/lebar,8/tinggi);
  ren.setRenderTarget(b1);q1.render(ren);ren.setRenderTarget(b2);q2.render(ren);ren.setRenderTarget(b3);q3.render(ren)}
 const tm=ren.toneMapping,cs=ren.outputColorSpace;ren.setRenderTarget(null);ren.toneMapping=T.NoToneMapping;ren.outputColorSpace=T.ColorManagement.workingColorSpace;ren.render(layar,kam);ren.toneMapping=tm;ren.outputColorSpace=cs;ren.setRenderTarget(lm)};
const isiJudul=u=>{if(u.j&&u.j[5]>.002&&uLel.value<1){isi(N,jd,u.j);uJ.value=u.j[5];uTB.value.set(u.j[0]-jd.pad,u.j[1]-jd.pad,u.j[2]+jd.pad*2,u.j[3]+jd.pad*2);return true}uJ.value=0;return false};
K.buang=()=>{for(const t of[rtP,rtG,b1,b2,b3])t.dispose();ro.disconnect();tj.value.dispose()};
return K}
