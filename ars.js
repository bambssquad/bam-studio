/* Arsitektur Naka House dari SketchUp. Semua lentur, bukaan, potongan dan cahaya dihitung di shader; CPU cuma mengganti uniform.
   const A=await Arsitektur(V); A.set({buka:0..1}); A.layer(nama,bool); A.potong(z|null); A.tembok(bool); A.langit('siang'|'senja'|'malam'|null); A.tanah(0..1); A.tapak */
async function Arsitektur(V,o={}){
const T=THREE,base=o.base||'';
const[meta,buf]=await Promise.all([fetch(base+'ars.json').then(r=>r.json()),fetch(base+'ars-data.json').then(r=>r.json()).then(j=>Uint8Array.from(atob(j.b),c=>c.charCodeAt(0)).buffer)]);
/* urutan bukaan: [mulai, selesai, naik (m)] */
const UR={atap:[0,.2,3.4],utilitas:[0,.18,3.4],plafon2:[.06,.26,2.4],dinding2:[.18,.4,1.3],pintu2:[.22,.44,1.1],fasad:[.26,.45,.9],pot:[.3,.45,.8],tangga2:[.5,.62,.8],kanopi:[.5,.64,1],plafon1:[.52,.68,.5],lantai2:[.54,.72,.7],pintu1:[.56,.76,.6],dinding1:[.62,.84,.5],tangga1:[.68,.86,.4],lantai1:[.74,.9,.25],keliling:[0,.16,0],pagar:[.86,1,.3]};
const TEMA={siang:{a:0x5f9fd6,b:0xf3e6d0,s:[1,.91,.77],si:2.05,l:[.72,.76,.84],li:1.12,g:[.9,.78,.62],t:0x9d9c86,d:[.5,-.62,.68]},
 senja:{a:0x39507f,b:0xf6b98a,s:[1,.66,.4],si:2.3,l:[.5,.52,.8],li:.72,g:[.7,.45,.35],t:0xa58f74,d:[.78,-.5,.36]},
 malam:{a:0x060a14,b:0x1b2740,s:[.62,.74,1],si:.8,l:[.3,.4,.66],li:.5,g:[.2,.2,.28],t:0x272d35,d:[.5,-.62,.68]}};
const STIF={pagar:1,keliling:1},LV=[-450,2950,5950];
const lin=h=>{const c=new T.Color(h);return new T.Vector3(c.r**2.2,c.g**2.2,c.b**2.2)};
/* uniform bersama */
const U={dT:V.un.dT,dS:V.un.dS,uZ:{value:1e4},uL:{value:new T.Vector3(.5,-.6,.7)},uSun:{value:new T.Vector3()},uSky:{value:new T.Vector3()},uGnd:{value:new T.Vector3()},uHor:{value:new T.Vector3()},uSM:{value:new T.Matrix4()},tS:{value:null},uSh:{value:1},uTb:{value:1}};
/* ---- ikatan ke titik struktur: 4 titik terdekat, bobot Shepard termodifikasi (menerus saat titik berganti) ---- */
const NP=new Int16Array(buf,meta.np,meta.nb*3),L=[[],[],[]];for(let i=0;i<meta.nb;i++){const k=LV.indexOf(NP[i*3+2]);if(k>=0)L[k].push(i)}
const sel=[{},{},{}],memo=[new Map,new Map,new Map];
function ikat(k,x,y){const key=(x+4e4)*1e5+y+4e4,m=memo[k].get(key);if(m)return m;const cx=Math.floor(x/500),cy=Math.floor(y/500),ck=cx+','+cy;let C=sel[k][ck];
 if(!C){const X=cx*500+250,Y=cy*500+250;C=sel[k][ck]=L[k].map(i=>[(NP[i*3]-X)**2+(NP[i*3+1]-Y)**2,i]).sort((a,b)=>a[0]-b[0]).slice(0,36).map(a=>a[1])}
 const D=C.map(i=>[Math.hypot(NP[i*3]-x,NP[i*3+1]-y),i]).sort((a,b)=>a[0]-b[0]),R=D[4][0]+1,w=[];let s=0;for(let j=0;j<4;j++){const d=D[j][0]+1,q=Math.max(0,(R-d)/(R*d))**2;w.push(q);s+=q}
 const r={i:D.slice(0,4).map(a=>a[1]),w:s>0?w.map(a=>a/s):[1,0,0,0],d:D[0][0]};memo[k].set(key,r);return r}
const sst=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
function geo(g){const n=g.v,q=new Int16Array(buf,g.p,n*3),p=new Float32Array(n*3),G=new T.BufferGeometry(),site=!UR[g.n];for(let i=0;i<n*3;i++)p[i]=q[i]/1000;
 G.setAttribute('position',new T.BufferAttribute(p,3));G.setAttribute('aC',new T.BufferAttribute(new Uint8Array(buf,g.c,n*4),4,true));G.setIndex(new T.BufferAttribute(g.w?new Uint32Array(buf,g.i,g.t*3):new Uint16Array(buf,g.i,g.t*3),1));
 if(!site){const I0=new Uint16Array(n*4),I1=new Uint16Array(n*4),W0=new Float32Array(n*4),W1=new Float32Array(n*4),F=new Float32Array(n*2),st=STIF[g.n];
  for(let i=0;i<n;i++){const x=q[i*3],y=q[i*3+1],z=q[i*3+2],k=z<2950?0:1,a=ikat(k,x,y),b=ikat(k+1,x,y);for(let j=0;j<4;j++){I0[i*4+j]=a.i[j];I1[i*4+j]=b.i[j];W0[i*4+j]=a.w[j];W1[i*4+j]=b.w[j]}
   F[i*2]=Math.min(1,Math.max(0,(z-LV[k])/(LV[k+1]-LV[k])));F[i*2+1]=st?0:(1-sst(1200,4500,Math.min(b.d,k?1e9:b.d)))*sst(-1000,-450,z)}
  G.setAttribute('aI',new T.BufferAttribute(I0,4));G.setAttribute('aJ',new T.BufferAttribute(I1,4));G.setAttribute('aV',new T.BufferAttribute(W0,4));G.setAttribute('aW',new T.BufferAttribute(W1,4));G.setAttribute('aF',new T.BufferAttribute(F,2))}
 if(g.n=='keliling'){const S=new Float32Array(n*2);for(let i=0;i<n;i++){const x=p[i*3],y=p[i*3+1],d=[x,10.6+5.4*y/25.5-x,25.6-y,y+.2],k=d.indexOf(Math.min(...d));S.set([[-1,0],[1,-.2],[0,1],[0,-1]][k],i*2)}G.setAttribute('aS',new T.BufferAttribute(S,2))}
 return G}
/* ---- shader ---- */
const VS=`
#ifdef LENTUR
attribute vec4 aI,aJ,aV,aW;attribute vec2 aF;uniform sampler2D dT;uniform vec2 dS;
vec3 dD(float i){return texture2D(dT,vec2(mod(i,dS.x)+.5,floor(i/dS.x+.001)+.5)/dS).xyz;}
vec3 dG(vec4 i,vec4 w){return dD(i.x)*w.x+dD(i.y)*w.y+dD(i.z)*w.z+dD(i.w)*w.w;}
#endif
#ifdef TEMBOK
attribute vec2 aS;varying vec2 vS;
#endif
attribute vec4 aC;uniform float uK,uUp;varying vec4 vC;varying vec3 vP,vW;
void main(){vec3 p=position;vP=p;vC=aC;
#ifdef TEMBOK
vS=aS;
#endif
#ifdef LENTUR
p+=mix(dG(aI,aV),dG(aJ,aW),aF.x)*aF.y;
#endif
p.z+=uUp*uK*uK*(3.-2.*uK);vec4 w=modelMatrix*vec4(p,1.);vW=vec3(w.x,-w.z,w.y);gl_Position=projectionMatrix*viewMatrix*w;}`;
const FS=`#include <packing>
uniform float uK,uZ,uSh,uJ,uA;uniform vec3 uL,uSun,uSky,uGnd,uHor;uniform mat4 uSM;uniform sampler2D tS;varying vec4 vC;varying vec3 vP,vW;
#ifdef TEMBOK
varying vec2 vS;uniform float uTb;
#endif
float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+1.),f.x),f.y);}
float sh(vec3 p,vec3 n){vec4 q=uSM*vec4(p+n*.045+uL*.02,1.);vec3 c=q.xyz;if(c.x<0.||c.y<0.||c.x>1.||c.y>1.||c.z>1.)return 1.;float s=0.,t=1.25/2048.;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)s+=step(c.z-.0009,unpackRGBAToDepth(texture2D(tS,c.xy+vec2(float(i),float(j))*t)));return s/9.;}
void main(){if(vP.z>uZ)discard;
vec3 cam=vec3(cameraPosition.x,-cameraPosition.z,cameraPosition.y);float kk=uK;
#ifdef TEMBOK
/* tembok yang menghalangi pandangan ke rumah dipotong rendah */
if(vP.z>.25)kk=max(kk,uTb*smoothstep(-.05,.22,dot(vS,normalize(cam.xy-vec2(7.,12.)))));
#endif
if(kk>0.){float d=fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))));if(d<smoothstep(.12,1.,kk))discard;}
vec3 e=normalize(cam-vW),n=normalize(cross(dFdx(vW),dFdy(vW)));if(dot(n,e)<0.)n=-n;
vec3 c=pow(vC.rgb,vec3(2.2));vec2 q=abs(n.z)>.6?vP.xy:abs(n.x)>abs(n.y)?vP.yz:vP.xz;
c*=.93+.1*vn(q*1.7)+.05*vn(q*9.);float jauh=length(cam-vW);
if(uJ>0.&&n.z>.8){vec2 f=abs(fract(q/uJ)-.5),w=fwidth(q/uJ)*1.2+.004;float l=max(smoothstep(.5-w.x,.5,f.x),smoothstep(.5-w.y,.5,f.y));c*=1.-.28*l*(1.-smoothstep(20.,70.,jauh));}
float ao=vC.a*(.8+.2*smoothstep(-.6,1.1,vP.z)),nl=max(dot(n,uL),0.),s=nl>0.?mix(1.,sh(vP,n),uSh):0.;
vec3 am=mix(uGnd*.6,uSky,n.z*.5+.5)*ao*ao;
#ifdef KACA
float fr=pow(1.-max(dot(n,e),0.),3.);vec3 r=reflect(-e,n);vec3 lg=mix(uHor,uSky*1.1,clamp(r.z*1.4+.25,0.,1.));
vec3 L=mix(vec3(.10,.19,.24)*(am+uSun*nl*s*.35),lg,.28+.6*fr)+uSun*.6*pow(max(dot(r,uL),0.),90.)*s;gl_FragColor=vec4(pow(L/(L*.55+.62),vec3(.4545)),.42+.45*fr);
#else
vec3 L=c*(am+uSun*nl*s*(.6+.4*ao)*.78);
#ifdef TANAH
float r=length(vP.xy-vec2(9.,11.));L=mix(L,uHor,smoothstep(26.,88.,r));
#endif
gl_FragColor=vec4(pow(L*(1.+L*.12)/(L*.55+.62),vec3(.4545)),uA);
#endif
}`;
const mat=(n,k,x={})=>new T.ShaderMaterial({uniforms:Object.assign({uK:{value:0},uUp:{value:UR[n]?UR[n][2]:0},uJ:{value:{lantai1:.6,lantai2:.6,jalan:.5}[n]||0},uA:{value:1}},U),defines:Object.assign(UR[n]?{LENTUR:1}:{},n=='keliling'?{TEMBOK:1}:{},k?{KACA:1}:{},x),vertexShader:VS,fragmentShader:FS,side:2,transparent:!!k,depthWrite:!k,extensions:{derivatives:true},polygonOffset:true,polygonOffsetFactor:UR[n]?-1:1,polygonOffsetUnits:UR[n]?-2:2});
/* ---- mesh ---- */
const rumah=new T.Group(),tapak=new T.Group(),K={},on={},sc=new T.Scene();V.root.add(rumah,tapak);let nt=0;
for(const g of meta.grup){const G=geo(g),m=new T.Mesh(G,mat(g.n,g.k));m.frustumCulled=false;if(g.k)m.renderOrder=4;m.name=g.n;(UR[g.n]?rumah:tapak).add(m);const c=g.k?null:new T.Mesh(G);if(c){c.frustumCulled=false;sc.add(c)}(K[g.n]=K[g.n]||[]).push({m,c});on[g.n]=true;nt+=g.t}
memo.forEach(m=>m.clear());
/* tanah luas yang larut ke cakrawala */
const tg=new T.CircleGeometry(90,72),tc=new Uint8Array(tg.attributes.position.count*4);tg.translate(9,11,o.zTanah==null?-.66:o.zTanah);tg.setAttribute('aC',new T.BufferAttribute(tc,4,true));
const tanah=new T.Mesh(tg,mat('',0,{TANAH:1}));tanah.name='tanah';tanah.frustumCulled=false;tanah.material.polygonOffsetFactor=3;tapak.add(tanah);
/* langit */
const kub=new T.Mesh(new T.SphereGeometry(190,32,20),new T.ShaderMaterial({side:1,depthWrite:false,depthTest:false,uniforms:{a:{value:new T.Vector3()},b:{value:new T.Vector3()},uL:U.uL,s:{value:new T.Vector3()}},vertexShader:'varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);}',
 fragmentShader:'uniform vec3 a,b,uL,s;varying vec3 v;void main(){vec3 d=normalize(v);float h=max(d.y,0.);vec3 c=mix(b,a,1.-exp(-h*5.5));float m=max(dot(vec3(d.x,-d.z,d.y),uL),0.);c+=s*(.10*pow(m,6.)+.5*pow(m,400.));float n=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5);gl_FragColor=vec4(pow(c*(1.+c*.12)/(c*.55+.62),vec3(.4545))+(n-.5)/200.,1.);}'}));
kub.renderOrder=-50;kub.frustumCulled=false;V.scene.add(kub);
/* ---- bayangan matahari: dirender sekali, diulang hanya bila kelompok pembuat bayangan berganti ---- */
const rt=new T.WebGLRenderTarget(2048,2048,{minFilter:T.NearestFilter,magFilter:T.NearestFilter}),oc=new T.OrthographicCamera(-17,17,17,-17,1,80);U.tS.value=rt.texture;
sc.overrideMaterial=new T.ShaderMaterial({side:2,uniforms:{uZ:U.uZ},vertexShader:'varying float z;void main(){z=position.z;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'#include <packing>\nuniform float uZ;varying float z;void main(){if(z>uZ)discard;gl_FragColor=packDepthToRGBA(gl_FragCoord.z);}'});
let sig='';
function bayang(){let s=U.uZ.value.toFixed(2)+U.uL.value.toArray().join();for(const n in K)for(const x of K[n])if(x.c){x.c.visible=x.m.visible&&(!UR[n]||x.m.material.uniforms.uK.value<.35);s+=x.c.visible?1:0}if(s==sig)return;sig=s;
 const c=new T.Vector3(8.5,12.5,2.5);oc.up.set(0,0,1);oc.position.copy(c).addScaledVector(U.uL.value,40);oc.lookAt(c);oc.updateMatrixWorld();oc.updateProjectionMatrix();oc.matrixWorldInverse.copy(oc.matrixWorld).invert();
 U.uSM.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(oc.projectionMatrix).multiply(oc.matrixWorldInverse);
 const R=V.ren,pt=R.getRenderTarget(),cc=new T.Color(),ca=R.getClearAlpha();R.getClearColor(cc);R.setRenderTarget(rt);R.setClearColor(0xffffff,1);R.clear();R.render(sc,oc);R.setRenderTarget(pt);R.setClearColor(cc,ca)}
let buka=0;
function terap(){for(const n in UR){const u=UR[n],k=Math.min(1,Math.max(0,(buka-u[0])/(u[1]-u[0])));for(const x of K[n]||[]){x.m.material.uniforms.uK.value=k;x.m.visible=on[n]&&k<1}}rumah.visible=buka<1;for(const n of['taman','jalan'])for(const x of K[n]||[])x.m.visible=on[n];bayang();V.dirty()}
const A={rumah,tapak,langitMesh:kub,segitiga:nt,nama:Object.keys(K),matahari:U.uL.value,
 set(s){if(s.buka!=null)buka=Math.min(1,Math.max(0,+s.buka));if(s.tanah!=null)A.tanah(s.tanah);terap()},get buka(){return buka},
 layer(n,b){on[n]=!!b;terap()},
 potong(z){U.uZ.value=z==null?1e4:z;terap()},
 /* true (bawaan) = tembok keliling yang menutupi pandangan dipotong rendah, false = tembok utuh */
 tembok(b){U.uTb.value=b?1:0;V.dirty()},
 /* 1 = tanah padat, 0 = tanah hilang (pondasi kelihatan) */
 tanah(a){tapak.visible=a>.01;tapak.children.forEach(m=>{const t=a<.99;if(m.material.transparent!=t){m.material.transparent=t;m.material.depthWrite=!t;m.material.needsUpdate=true}m.renderOrder=t?2:0;m.material.uniforms.uA.value=a});V.dirty()},
 langit(t){const k=TEMA[t||'siang'];kub.visible=!!t;U.uL.value.fromArray(k.d).normalize();U.uSun.value.fromArray(k.s).multiplyScalar(k.si);U.uSky.value.fromArray(k.l).multiplyScalar(k.li);U.uGnd.value.fromArray(k.g).multiplyScalar(k.li);U.uHor.value.copy(lin(k.b));kub.material.uniforms.a.value.copy(lin(k.a));kub.material.uniforms.b.value.copy(lin(k.b));kub.material.uniforms.s.value.fromArray(k.s).multiplyScalar(k.si*.4);
  const c=new T.Color(k.t);for(let i=0;i<tc.length;i+=4){tc[i]=c.r*255;tc[i+1]=c.g*255;tc[i+2]=c.b*255;tc[i+3]=255}tg.attributes.aC.needsUpdate=true;terap()}};
A.langit(o.langit===undefined?'siang':o.langit);
return A}
