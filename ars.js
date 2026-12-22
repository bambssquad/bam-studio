/* Arsitektur Naka House dari SketchUp, versi WebGPU (NodeMaterial + TSL). Lentur, bukaan, potongan dan cahaya dihitung di GPU; CPU cuma mengganti uniform.
   const A=await Arsitektur(V); A.set({buka:0..1}); A.layer(nama,bool); A.potong(z|null); A.tembok(bool); A.langit('siang'|'senja'|'malam'|null); A.tanah(0..1); A.tapak */
async function Arsitektur(V,o={}){
const T=THREE,{Fn,uniform,attribute,vec2,vec3,vec4,float,mix,smoothstep,clamp,abs,max,min,floor,fract,dot,sin,exp,length,normalize,reflect,pow,step,fwidth,positionLocal,positionGeometry,positionWorld,cameraPosition,normalWorld,screenCoordinate,output}=TSL,base=o.base||'';
const[meta,buf]=await Promise.all([fetch(base+'ars.json').then(r=>r.json()),fetch(base+'ars-data.json').then(r=>r.json()).then(j=>Uint8Array.from(atob(j.b),c=>c.charCodeAt(0)).buffer)]);
/* urutan bukaan: [mulai, selesai, naik (m)] */
const UR={atap:[0,.2,3.4],utilitas:[0,.18,3.4],plafon2:[.06,.26,2.4],dinding2:[.18,.4,1.3],pintu2:[.22,.44,1.1],fasad:[.26,.45,.9],pot:[.3,.45,.8],tangga2:[.5,.62,.8],kanopi:[.5,.64,1],plafon1:[.52,.68,.5],lantai2:[.54,.72,.7],pintu1:[.56,.76,.6],dinding1:[.62,.84,.5],tangga1:[.68,.86,.4],lantai1:[.74,.9,.25],keliling:[0,.16,0],pagar:[.86,1,.3]};
/* a puncak, m tengah, b cakrawala, h pendar dekat matahari, s matahari, l/g cahaya langit/tanah, w lampu dalam, aw awan [jumlah, terang] */
const TEMA={siang:{a:0x5b8fc4,m:0x9dbcd6,b:0xe9e4da,h:0xfff1d8,s:[1,.93,.82],si:1.75,l:[.74,.79,.88],li:.92,g:[.62,.56,.48],t:0x8f9180,d:[.5,-.62,.68],w:0,aw:[.75,.96],hj:.75},
 senja:{a:0x4d556f,m:0x86859a,b:0xcdb9ad,h:0xffc9a0,s:[1,.72,.5],si:1.75,l:[.62,.63,.78],li:.74,g:[.52,.44,.4],t:0x85807a,d:[.8,-.5,.3],w:.75,aw:[.8,.8],hj:.5},
 malam:{a:0x10131b,m:0x1d222e,b:0x3a4050,h:0x4a5164,s:[.74,.81,1],si:.5,l:[.44,.49,.62],li:.34,g:[.2,.21,.28],t:0x4a4e55,d:[.5,-.62,.68],w:1.25,aw:[.5,.25],hj:.35}};
const STIF={pagar:1,keliling:1},LV=[-450,2950,5950];
const lin=h=>{const c=new T.Color(h);return new T.Vector3(c.r,c.g,c.b)};/* Color sudah linear di three baru */
const u3=()=>uniform(new T.Vector3());
/* uniform bersama */
const U={uZ:uniform(1e4),uL:uniform(new T.Vector3(.5,-.6,.7)),uSun:u3(),uA0:u3(),uM:u3(),uHor:u3(),uH:u3(),uTn:u3(),uW:uniform(0),uAw:uniform(new T.Vector2()),uHj:uniform(.5),uTb:uniform(1)};
/* ---- ikatan ke titik struktur: 4 titik terdekat, bobot Shepard termodifikasi (menerus saat titik berganti) ---- */
const NP=new Int16Array(buf,meta.np,meta.nb*3),L=[[],[],[]];for(let i=0;i<meta.nb;i++){const k=LV.indexOf(NP[i*3+2]);if(k>=0)L[k].push(i)}
const sel=[{},{},{}],memo=[new Map,new Map,new Map];
function ikat(k,x,y){const key=(x+4e4)*1e5+y+4e4,m=memo[k].get(key);if(m)return m;const cx=Math.floor(x/500),cy=Math.floor(y/500),ck=cx+','+cy;let C=sel[k][ck];
 if(!C){const X=cx*500+250,Y=cy*500+250;C=sel[k][ck]=L[k].map(i=>[(NP[i*3]-X)**2+(NP[i*3+1]-Y)**2,i]).sort((a,b)=>a[0]-b[0]).slice(0,36).map(a=>a[1])}
 const D=C.map(i=>[Math.hypot(NP[i*3]-x,NP[i*3+1]-y),i]).sort((a,b)=>a[0]-b[0]),R=D[4][0]+1,w=[];let s=0;for(let j=0;j<4;j++){const d=D[j][0]+1,q=Math.max(0,(R-d)/(R*d))**2;w.push(q);s+=q}
 const r={i:D.slice(0,4).map(a=>a[1]),w:s>0?w.map(a=>a/s):[1,0,0,0],d:D[0][0]};memo[k].set(key,r);return r}
const sst=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const LN=Float32Array.from({length:256},(_,i)=>(i/255)**2.2);
/* semua atribut jadi satu buffer float bersilang: WebGPU cuma memberi 8 buffer titik */
function geo(g){const n=g.v,q=new Int16Array(buf,g.p,n*3),C=new Uint8Array(buf,g.c,n*4),G=new T.BufferGeometry(),site=!UR[g.n],kl=g.n=='keliling',N=site?7:kl?27:25,B=new Float32Array(n*N),st=STIF[g.n];
 for(let i=0;i<n;i++){const o=i*N,x=q[i*3],y=q[i*3+1],z=q[i*3+2];B[o]=x/1000;B[o+1]=y/1000;B[o+2]=z/1000;for(let j=0;j<3;j++)B[o+3+j]=LN[C[i*4+j]];B[o+6]=C[i*4+3]/255;if(site)continue;
  const k=z<2950?0:1,a=ikat(k,x,y),b=ikat(k+1,x,y);for(let j=0;j<4;j++){B[o+7+j]=a.i[j];B[o+11+j]=b.i[j];B[o+15+j]=a.w[j];B[o+19+j]=b.w[j]}
  B[o+23]=Math.min(1,Math.max(0,(z-LV[k])/(LV[k+1]-LV[k])));B[o+24]=st?0:(1-sst(1200,4500,Math.min(b.d,k?1e9:b.d)))*sst(-1000,-450,z);
  if(kl){const X=x/1000,Y=y/1000,d=[X,10.6+5.4*Y/25.5-X,25.6-Y,Y+.2],e=d.indexOf(Math.min(...d));B.set([[-1,0],[1,-.2],[0,1],[0,-1]][e],o+25)}}
 const I=new T.InterleavedBuffer(B,N),at=(k,s,o)=>G.setAttribute(k,new T.InterleavedBufferAttribute(I,s,o));at('position',3,0);at('aC',4,3);
 if(!site){at('aI',4,7);at('aJ',4,11);at('aV',4,15);at('aW',4,19);at('aF',2,23);if(kl)at('aS',2,25)}
 G.setIndex(new T.BufferAttribute(g.w?new Uint32Array(buf,g.i,g.t*3):new Uint16Array(buf,g.i,g.t*3),1));return G}
const NT=(()=>{const a=new Uint8Array(65536);let h=1234567;for(let i=0;i<65536;i++){h=Math.imul(h^h>>>15,2246822519)+i|0;h^=h>>>13;a[i]=(h>>>9)&255}const t=new T.DataTexture(a,256,256,T.RedFormat,T.UnsignedByteType);t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t})();
/* ---- bahan (TSL). Koordinat struktur: x, y, z ke atas; dunia three = (x, z, -y) ---- */
const S3=w=>vec3(w.x,w.z.negate(),w.y),
 h2=Fn(([p])=>fract(sin(dot(p,vec2(127.1,311.7))).mul(43758.5453))),
 vn=Fn(([p])=>{const i=floor(p).toVar(),f=p.sub(i).toVar();return TSL.texture(NT).sample(i.add(f.mul(f).mul(f.mul(-2).add(3))).add(.5).div(256)).level(0).r}),
 fbm=p=>vn(p).mul(.5).add(vn(p.mul(2.03).add(7.1)).mul(.26)).add(vn(p.mul(4.11).add(3.7)).mul(.14)).add(vn(p.mul(8.3).add(1.9)).mul(.08)),
 sdKotak=(p,b,r)=>{const q=abs(p).sub(b).add(r);return min(max(q.x,q.y),0).add(length(max(q,0))).sub(r)};
/* warna langit untuk satu arah; dipakai bola langit, pantulan kaca, dan cakrawala tanah */
const cerah=Fn(([d])=>{const h=max(d.z,0).toVar(),m=max(dot(d,U.uL),0).toVar(),dek=max(dot(normalize(vec3(d.xy,.0001)),normalize(vec3(U.uL.xy,.0001))),0);
 const c=mix(U.uHor,U.uM,smoothstep(0,.2,h)).toVar();c.assign(mix(c,U.uA0,smoothstep(.13,.8,h)));
 c.assign(mix(c,U.uH,exp(h.mul(-6.5)).mul(dek.mul(dek)).mul(U.uHj)));
 return c.add(U.uSun.mul(pow(m,14).mul(.05).add(pow(m,90).mul(.10))))});
const sm01=k=>k.mul(k).mul(k.mul(-2).add(3)),aC=attribute('aC','vec4'),vP=positionGeometry,arah=normalize(S3(positionWorld.sub(cameraPosition)));
const HG=vec3(1,.58,.27),DLM={plafon1:1,plafon2:1,lantai1:.75,lantai2:.75,pintu1:.5,pintu2:.5,dinding1:.7,dinding2:.7,tangga1:.7,tangga2:.6};
function mat(n,k,tn){const L=UR[n],m=new T[k?'MeshStandardNodeMaterial':'MeshLambertNodeMaterial']({flatShading:true,side:T.DoubleSide,...(k?{roughness:.12,metalness:0}:{}),transparent:!!k||!L,depthWrite:!k,polygonOffset:true,polygonOffsetFactor:L?-1:tn?3:1,polygonOffsetUnits:L?-2:2});
 const uK=uniform(0),uA=uniform(1);m.userData={uK,uA};
 let p=positionLocal;
 if(L){const aF=attribute('aF','vec2'),G=(i,w)=>{const a=attribute(i,'vec4'),b=attribute(w,'vec4');return V.titik(a.x).mul(b.x).add(V.titik(a.y).mul(b.y)).add(V.titik(a.z).mul(b.z)).add(V.titik(a.w).mul(b.w))};
  p=p.add(mix(G('aI','aV'),G('aJ','aW'),aF.x).mul(aF.y)).add(vec3(0,0,sm01(uK).mul(L[2])));m.positionNode=p}
 /* piksel yang dibuang: potongan mendatar, dither bukaan, tembok yang menghalangi pandangan */
 const utuh=vP.z.lessThanEqual(U.uZ);m.maskShadowNode=utuh;
 if(L){let kk=uK;if(n=='keliling'){const c=S3(cameraPosition).xy.sub(vec2(7,12));kk=max(uK,step(.25,vP.z).mul(U.uTb).mul(smoothstep(-.05,.22,dot(attribute('aS','vec2'),normalize(c)))))}
  const d=fract(fract(dot(floor(screenCoordinate.xy),vec2(.06711056,.00583715))).mul(52.9829189));m.maskNode=utuh.and(d.greaterThanEqual(smoothstep(.12,1,kk)))}else m.maskNode=utuh;
 const N=S3(normalWorld),gel=V.gel(positionLocal);
 if(k){/* kaca: gelap tembus, pantulan langit naik di sudut landai, pendar lampu dari dalam */
  const e=arah.negate(),fr=pow(clamp(float(1).sub(abs(dot(N,e))),0,1),3),r=reflect(arah,N),pan=cerah(normalize(vec3(r.xy,abs(r.z)))),kilau=pow(max(dot(r,U.uL),0),160);
  const petak=vn(vP.xy.mul(.55).add(vP.z.mul(.4))).mul(.7).add(.45),lampu=HG.mul(U.uW).mul(petak).mul(smoothstep(.0,2.6,vP.z.mod(3)).mul(.55).add(.45)).mul(.62);
  m.colorNode=vec3(.018,.026,.032);m.opacityNode=mix(float(.36),.9,fr).mul(uA);
  m.emissiveNode=pan.mul(fr.mul(.75).add(.2)).add(lampu.mul(float(1).sub(fr))).add(U.uSun.mul(kilau).mul(1.4)).add(gel);m.forceSinglePass=true;return m}
 let c=tn?U.uTn:aC.rgb,ao=tn?float(1):aC.a.mul(smoothstep(-.6,1.1,vP.z).mul(.2).add(.8));const jauh=length(positionWorld.sub(cameraPosition));
 if(tn){/* tanah: rumput dan tanah kering dari noise, oklusi lembut dari SDF kotak jejak rumah */
  const q=vP.xy,b1=fbm(q.mul(.16)),b2=fbm(q.mul(1.3).add(9)),b3=vn(q.mul(vec2(17,13))).mul(float(1).sub(smoothstep(18,60,jauh)));
  c=mix(c.mul(vec3(.80,.90,.68)),c.mul(vec3(1.08,1.03,.97)),smoothstep(.3,.68,b1.mul(.65).add(b2.mul(.35)))).mul(b2.mul(.34).add(.8)).mul(b3.mul(.36).add(.82));
  const sd=sdKotak(q.sub(vec2(8,12.7)),vec2(8.4,13),1.2);ao=mix(float(.62),1,smoothstep(-1,1.6,sd)).mul(mix(float(.72),1,smoothstep(0,9,sd)))}
 else{const w=abs(N),q=vec2(mix(vP.x,vP.y,step(w.y,w.x).mul(step(w.z,.6))),mix(vP.z,vP.y,step(.6,w.z)));
  c=c.mul(vn(q.mul(1.7)).mul(.1).add(vn(q.mul(9)).mul(.06)).add(.92));
  const J={lantai1:.6,lantai2:.6,jalan:.5}[n];if(J){const f=abs(fract(vP.xy.div(J)).sub(.5)),fw=fwidth(vP.xy.div(J)).mul(1.2).add(.004),l=max(smoothstep(fw.x.oneMinus().sub(.5),.5,f.x),smoothstep(fw.y.oneMinus().sub(.5),.5,f.y));c=c.mul(l.mul(step(.8,N.z)).mul(float(1).sub(smoothstep(20,70,jauh))).mul(-.28).add(1))}}
 m.colorNode=c.mul(ao.mul(.4).add(.6));m.aoNode=ao.mul(ao);
 let em=gel;if(DLM[n]){/* lampu dalam: terang di tengah volume rumah, habis di kulit luarnya */
  const sd=sdKotak(vP.xy.sub(vec2(7.6,12.6)),vec2(6.6,11.6),1),dl=clamp(sd.negate().div(2.2),0,1),tg=vP.z.sub(3).div(3).fract();em=em.add(c.mul(HG).mul(U.uW).mul(dl).mul(ao).mul(tg.mul(.7).add(.35)).mul(DLM[n]))}
 m.emissiveNode=em;m.opacityNode=uA;
 if(tn){const r=length(vP.xy.sub(vec2(9,11)));m.outputNode=Fn(()=>{const w=output.rgb.toVar();TSL.If(r.greaterThan(24),()=>{w.assign(mix(w,cerah(normalize(vec3(arah.xy,max(arah.z,0)))),smoothstep(24,86,r)))});return vec4(w,output.a)})()}
 return m}
/* ---- mesh ---- */
const rumah=new T.Group(),tapak=new T.Group(),K={},on={};V.root.add(rumah,tapak);let nt=0;
for(const g of meta.grup){const G=geo(g),m=new T.Mesh(G,mat(g.n,g.k));m.frustumCulled=false;m.castShadow=!g.k;m.receiveShadow=!g.k;if(g.k)m.renderOrder=4;m.name=g.n;(UR[g.n]?rumah:tapak).add(m);(K[g.n]=K[g.n]||[]).push({m,k:g.k});on[g.n]=true;nt+=g.t}
memo.forEach(m=>m.clear());
/* tanah luas yang larut ke cakrawala */
const tg=new T.CircleGeometry(90,72);tg.translate(9,11,o.zTanah==null?-.66:o.zTanah);
const tanah=new T.Mesh(tg,mat('',0,1));tanah.name='tanah';tanah.frustumCulled=false;tanah.receiveShadow=true;tapak.add(tanah);
/* langit */
const lm=new T.MeshBasicNodeMaterial({side:T.BackSide,depthWrite:false,depthTest:true,fog:false}),kub=new T.Mesh(new T.SphereGeometry(190,48,28),lm);
lm.positionNode=positionLocal.add(cameraPosition);
lm.colorNode=Fn(()=>{const d=normalize(S3(vP)).toVar(),h=max(d.z,0),c=cerah(d).toVar(),m=max(dot(d,U.uL),0).toVar();
 /* awan tipis tertarik angin; bagian yang dekat matahari ikut menyala */
 const a=float(0).toVar();TSL.If(d.z.greaterThan(.02),()=>{const q=d.xy.div(h.add(.16)).mul(vec2(.75,1.7)).toVar(),w=fbm(q.mul(.55).add(4));a.assign(smoothstep(.42,.8,fbm(q.add(w.mul(1.6)))).mul(smoothstep(.02,.2,h)).mul(U.uAw.x))});
 c.assign(mix(c,mix(U.uM,U.uH,m.mul(m).mul(.55).add(.35)).mul(U.uAw.y).mul(1.12),a.mul(.62)));
 c.addAssign(U.uSun.mul(smoothstep(.99955,.9998,m).mul(1.5).add(pow(m,900).mul(.35))).mul(a.mul(-.5).add(1)));
 return c.add(h2(screenCoordinate.xy.mul(.37)).sub(.5).div(300))})();
kub.name='langit';kub.renderOrder=1;kub.frustumCulled=false;V.scene.add(kub);
/* ---- matahari dan bayangannya: dihitung ulang hanya bila kelompok pembuat bayangan berganti ---- */
const SN=V.sun,HM=V.hemi,PS=new T.Vector3(8.5,2.5,-12.5);SN.castShadow=true;SN.target.position.copy(PS);if(!SN.target.parent)V.scene.add(SN.target);
{const h=SN.shadow,c=h.camera;c.left=c.bottom=-18;c.right=c.top=18;c.near=1;c.far=80;c.updateProjectionMatrix();h.mapSize.set(V.HP?1024:2048,V.HP?1024:2048);h.bias=-.0006;h.normalBias=.03;h.radius=2.2}
let sig='';
function bayang(){let s=U.uZ.value.toFixed(2)+U.uL.value.toArray().join();for(const n in K)for(const x of K[n])if(!x.k){x.m.castShadow=!UR[n]||x.m.userData.k<.35;s+=x.m.visible&&x.m.castShadow?1:0}if(s==sig)return;sig=s;V.bayang&&V.bayang()}
let buka=0;
function terap(){for(const n in UR){const u=UR[n],k=Math.min(1,Math.max(0,(buka-u[0])/(u[1]-u[0])));for(const x of K[n]||[]){x.m.material.userData.uK.value=k;x.m.userData.k=k;x.m.visible=on[n]&&k<1}}rumah.visible=buka<1;for(const n of['taman','jalan'])for(const x of K[n]||[])x.m.visible=on[n];bayang();V.dirty()}
const A={rumah,tapak,langitMesh:kub,segitiga:nt,nama:Object.keys(K),matahari:U.uL.value,
 set(s){if(s.buka!=null)buka=Math.min(1,Math.max(0,+s.buka));if(s.tanah!=null)A.tanah(s.tanah);terap()},get buka(){return buka},
 layer(n,b){on[n]=!!b;terap()},
 potong(z){U.uZ.value=z==null?1e4:z;terap()},
 /* true (bawaan) = tembok keliling yang menutupi pandangan dipotong rendah, false = tembok utuh */
 tembok(b){U.uTb.value=b?1:0;V.dirty()},
 /* 1 = tanah padat, 0 = tanah hilang (pondasi kelihatan) */
 tanah(a){tapak.visible=a>.01;tapak.children.forEach(m=>{m.renderOrder=2;m.material.userData.uA.value=a});V.dirty()},
 langit(t){const k=TEMA[t||'siang'],v=(u,h)=>u.value.copy(lin(h));kub.visible=!!t;U.uL.value.fromArray(k.d).normalize();U.uSun.value.fromArray(k.s).multiplyScalar(k.si);v(U.uA0,k.a);v(U.uM,k.m);v(U.uHor,k.b);v(U.uH,k.h);v(U.uTn,k.t);U.uW.value=k.w;U.uAw.value.fromArray(k.aw);U.uHj.value=k.hj;
  const d=U.uL.value;SN.position.set(d.x,d.z,-d.y).multiplyScalar(40).add(PS);SN.target.updateMatrixWorld();SN.color.setRGB(...k.s);SN.intensity=k.si*Math.PI*.9;HM.color.setRGB(...k.l);HM.groundColor.setRGB(...k.g);HM.intensity=k.li*Math.PI*.9;terap()}};
A.langit(o.langit===undefined?'senja':o.langit);
return A}
