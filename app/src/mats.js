// Material: PBR bertekstur + tiga mode visual (nyata / maket / kolase), animasi pembangunan, potongan, GI volume, basah, malam
import * as THREE from 'three'; import { ShaderChunk } from 'three';
import * as PK from './pack.js'; import { AIR } from './P.js';
const v3 = (x = 0, y = 0, z = 0) => ({ value: new THREE.Vector3(x, y, z) }), v4 = (x = 0, y = 0, z = 0, w = 0) => ({ value: new THREE.Vector4(x, y, z, w) }), f1 = (v = 0) => ({ value: v }), col = (h) => new THREE.Color(h);
export const NL = 12;
export const U = {
  uTime: f1(), uStage: f1(2), uClipA: v4(0, 0, 0, 1e6), uClipB: v4(0, 0, 0, 1e6), uSec: f1(), uCapK: f1(1), uIdT: f1(null), uWet: f1(), uRain: f1(), uDry: f1(1), uNight: f1(), uSunDir: v3(0, 1, 0), uSunCol: { value: col(0xffffff) },
  uFogCol: { value: new THREE.Color(.6, .7, .8) }, uFogSun: { value: new THREE.Color(1, .9, .7) }, uFogD: f1(.0006), uCloud: f1(), uNoise: f1(null), uWind: f1(.5), uHiK: f1(1), uLampOn: f1(), uMaket: f1(), uKol: f1(), uGnd: { value: new THREE.Color(.1, .1, .08) }, uMkF: { value: new THREE.Color(1, 1, 1) }, uFogO: f1(1), uPoche: f1(),
  uLP: { value: Array.from({ length: NL }, () => new THREE.Vector4(0, -99, 0, 0)) }, uExpl: f1(), uRes: { value: new THREE.Vector2(1, 1) },
};
{ // derau 256 yang bisa diulang, 4 kanal
  const n = 256, d = new Uint8Array(n * n * 4); let s = 7; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
  for (let c = 0; c < 4; c++) { const a = new Float32Array(n * n); let am = 1, tot = 0; for (let o = 4; o <= 64; o *= 2) { const g = Array.from({ length: o * o }, r); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const fx = x / n * o, fy = y / n * o, x0 = fx | 0, y0 = fy | 0, tx = fx - x0, ty = fy - y0, sx = tx * tx * (3 - 2 * tx), sy = ty * ty * (3 - 2 * ty), A = g[y0 * o + x0], B = g[y0 * o + (x0 + 1) % o], C = g[(y0 + 1) % o * o + x0], D = g[(y0 + 1) % o * o + (x0 + 1) % o]; a[y * n + x] += am * ((A + (B - A) * sx) * (1 - sy) + (C + (D - C) * sx) * sy); } tot += am; am *= .55; } for (let i = 0; i < n * n; i++) d[i * 4 + c] = Math.max(0, Math.min(255, ((a[i] / tot - .5) * 1.9 + .5) * 255)); }
  const t = new THREE.DataTexture(d, n, n); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; U.uNoise.value = t; }
const GI = { glsl: '', uniforms: {}, on: false }; export const setGI = (g) => Object.assign(GI, g, { on: true });
const VPARS = /* glsl */`
uniform float uTime,uStage,uWind; varying vec3 vWP;
#ifdef K_ID
 uniform sampler2D uIdT; attribute float aId; attribute vec3 aAnim; attribute vec4 aFn; flat varying vec4 vSt; varying vec3 vFn; varying float vTw;
#endif
#ifdef K_UV
 varying vec2 vUvM;
#endif
#ifdef K_LEAF
 attribute vec4 aVC; varying vec4 vLeaf;
#endif
#ifdef K_TINT
 attribute vec3 aTint; varying vec3 vTint;
#endif
`;
const VMAIN = /* glsl */`
#ifdef K_ID
 { int iid=int(aId+.5); vSt=texelFetch(uIdT,ivec2(iid&255,iid>>8),0); vFn=mat3(modelMatrix)*aFn.xyz; vTw=-9.;
   float kr=floor(aAnim.y+.001),kD=max((aAnim.y-kr)/.49,.004),p=clamp((uStage-aAnim.x)/kD,0.,1.),e=1.-pow(1.-p,3.);
   if(vSt.a>.998) transformed=vec3(0.,-90.,0.);
   else if(uStage<1.5){ if(kr>2.5&&kr<3.5) vTw=aAnim.x; else if(p<=0.) transformed=vec3(0.,-90.,0.); else if(p<1.){ if(kr<.5||kr>7.5) transformed.y=mix(aAnim.z,transformed.y,e); else if(kr<1.5) transformed.y+=(1.-e)*9.; else if(kr<2.5) transformed.y+=(1.-e)*2.6; } } }
#endif
#ifdef K_UV
 vUvM=uv;
#endif
#ifdef K_TINT
 vTint=aTint;
#endif
 vec4 kW=vec4(transformed,1.);
#ifdef USE_SKINNING
 kW=(bindMatrixInverse*(boneMatX*skinWeight.x+boneMatY*skinWeight.y+boneMatZ*skinWeight.z+boneMatW*skinWeight.w)*bindMatrix)*vec4(position,1.);
#endif
#ifdef USE_INSTANCING
 kW=instanceMatrix*kW;
#endif
 kW=modelMatrix*kW;
#ifdef K_LEAF
 vLeaf=aVC;
 #ifdef USE_INSTANCING
 vLeaf.a=fract(sin(dot(floor(instanceMatrix[3].xz*8.),vec2(12.9898,78.233)))*43758.5453);
 #endif
 { float ph=dot(kW.xz,vec2(.11,.07)),g=.6+.4*sin(uTime*.6+ph),w=aVC.r*aVC.r*uWind*g; vec3 d=vec3(sin(uTime*1.3+ph*3.)+.4*sin(uTime*3.1+aVC.g*9.),.25*sin(uTime*2.2+aVC.g*12.),cos(uTime*1.1+ph*2.)+.4*cos(uTime*2.7+aVC.g*8.))*.16*w; d+=vec3(sin(uTime*7.+aVC.g*40.),cos(uTime*8.+aVC.g*31.),sin(uTime*6.+aVC.g*23.))*.012*uWind*aVC.r; kW.xyz+=d;
  #ifdef USE_INSTANCING
   transformed+=inverse(mat3(modelMatrix)*mat3(instanceMatrix))*d;
  #else
   transformed+=inverse(mat3(modelMatrix))*d;
  #endif
 }
#endif
 vWP=kW.xyz;
`;
const CLIP = /* glsl */`
#ifdef K_ID
 if(vTw>uStage) discard;
#endif
#ifdef K_CTX
 if(uSec>.5&&dot(uClipA.xyz,vWP)>uClipA.w-.02) discard;
#endif
 if(dot(uClipA.xyz,vWP)>uClipA.w||dot(uClipB.xyz,vWP)>uClipB.w) discard;`;
const FPARS = /* glsl */`
uniform float uTime,uStage,uSec,uCapK,uWet,uRain,uDry,uFogD,uCloud,uHiK,uNight,uMaket,uKol,uFogO,uPoche; uniform vec4 uClipA,uClipB; uniform vec3 uSunDir,uSunCol,uFogCol,uFogSun,uGnd,uMkF; uniform sampler2D uNoise; varying vec3 vWP;
#ifdef K_ID
 flat varying vec4 vSt; varying vec3 vFn; varying float vTw;
#endif
#ifdef K_UV
 varying vec2 vUvM;
#endif
#ifdef K_LEAF
 varying vec4 vLeaf; uniform vec3 uLeafTint; uniform float uLeafTr,uLeafSat;
#endif
#ifdef K_TINT
 varying vec3 vTint;
#endif
#ifdef K_SURF
 uniform sampler2D tC,tN,tO; uniform vec3 uAvg,uTint; uniform vec4 uSf,uSg,uPn; // uSf: 1/m, kontras, kasar, rata2 kasar; uSg: normal, kotor, makro, pori; uPn: panel w,h,celah,ragam
#endif
#ifdef K_GROUND
 uniform vec4 uLP[${NL}];
#endif
uniform vec4 uCap; uniform vec3 uMkC,uKlC; uniform float uKlN;
float kAO=1.,kMask=1.,kPud=0.,kFace=1.,kSurfR=.5,kWinE=0.,kExp=1.,kSeam=0.; vec4 kGT,kGS;
vec3 kNormal(vec3 N,vec3 m,vec2 uvv){ vec3 p0=dFdx(vWP),p1=dFdy(vWP); vec2 t0=dFdx(uvv),t1=dFdy(uvv); vec3 wn=normalize((vec4(N,0.)*viewMatrix).xyz),a=cross(p1,wn),b=cross(wn,p0),T=a*t0.x+b*t1.x,Bt=a*t0.y+b*t1.y; float d=max(dot(T,T),dot(Bt,Bt)),s=d==0.?0.:inversesqrt(d); vec3 r=normalize(T*s*m.x+Bt*s*m.y+wn*m.z); return normalize((viewMatrix*vec4(r,0.)).xyz); }
float kHash(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
void kRipple(vec2 p,out vec2 g){ g=vec2(0.); for(int i=0;i<2;i++){ vec2 q=p*(i==0?2.3:3.7)+float(i)*7.3,c=floor(q),f=fract(q)-.5; float h=kHash(c); vec2 o=(vec2(h,fract(h*57.))-.5)*.5; float t=fract(uTime*(.8+h*.5)+h*9.); vec2 d=f-o; float r=length(d),w=sin((r-t*.45)*55.)*smoothstep(.09,0.,abs(r-t*.45))*(1.-t); g+=d/max(r,.01)*w; } }
vec3 kFog(vec3 c){ vec3 v=vWP-cameraPosition; float d=length(v); v/=d; float h=exp(-max(0.,.5*(vWP.y+cameraPosition.y))*.0035),f=1.-exp(-pow(d*uFogD*h,1.3)); f=max(f,smoothstep(700.,1900.,d)*.985)*uFogO; vec3 fc=mix(uFogCol*vec3(.86,.97,1.14),uFogSun,pow(max(dot(v,uSunDir),0.),5.)*.6); c=mix(c,fc,f*(1.-uMaket)*(1.-uKol)); return mix(c,uMkF,uMaket*smoothstep(95.,210.,length(vWP.xz-vec2(8.,0.)))); }
float kCl(){ return 1.-uCloud*smoothstep(.38,.7,texture2D(uNoise,vWP.xz*.0021+uTime*vec2(.0011,.0006)).r); }
//GI
float kSkyE(vec3 n){ return giSkyEval(kGS,kGT.w,n); }
`;
const giKosong = `uniform vec3 uSunColor; uniform float uLampOn; vec4 giCoord(vec3 p,vec3 n){return vec4(0.);} vec4 giCoordL(vec3 p,vec3 n){return vec4(0.);} vec4 giSkyRaw(vec4 t){return vec4(0.);} float giSkyEval(vec4 s,float w,vec3 n){return 1.;} vec3 giSunT(vec4 t,vec3 n){return vec3(.02)*(1.-n.y);} vec3 giLampT(vec4 t,vec3 n){return vec3(0.);}`;
const SURF = /* glsl */`
#ifdef K_SURF
 { vec2 uvm=vUvM; vec2 gx=dFdx(vUvM)*uSf.x,gy=dFdy(vUvM)*uSf.x; float fw=length(fwidth(vUvM)),ph=.5;
  #ifdef K_PANEL
   { vec2 pq=vUvM/uPn.xy; vec2 pc=floor(pq); 
    #ifdef K_BATA
     pq.x+=.5*mod(pc.y,2.); pc=floor(pq);
    #endif
    ph=kHash(pc+3.7); vec2 pd=uPn.xy*(.5-abs(fract(pq)-.5)); float g=uPn.z*.5,j=min(pd.x,pd.y); kSeam=(1.-smoothstep(g,g+max(fw*.75,.0015),j))*min(1.,uPn.z*1.4/max(fw,.001)); uvm+=vec2(ph*7.3,fract(ph*13.7)*5.1); }
  #endif
  #ifdef K_ACP
   { vec2 pc=floor(vUvM); ph=kHash(pc+1.3); vec2 f2=max(fwidth(vUvM),vec2(1e-4)),pd=(.5-abs(fract(vUvM)-.5))/f2; float j=min(pd.x,pd.y); kSeam=(1.-smoothstep(.35,1.25,j))*smoothstep(.5,.06,max(f2.x,f2.y)); }
  #endif
  vec2 uvv=uvm*uSf.x; vec3 c=textureGrad(tC,uvv,gx,gy).rgb,o=textureGrad(tO,uvv,gx,gy).rgb;
  #ifdef K_GROUND
   vec2 uv2=mat2(.8,.6,-.6,.8)*uvv*.31+.37; float bl=smoothstep(.35,.65,texture2D(uNoise,vWP.xz*.021).r);
   #if !defined(K_PANEL)&&!defined(K_ASLI)
    c=mix(c,texture2D(tC,uv2*2.1).rgb,bl); o=mix(o,texture2D(tO,uv2*2.1).rgb,bl);
   #endif
  #endif
  vec3 wn0=normalize((vec4(normalize(vNormal),0.)*viewMatrix).xyz); vec2 mp=abs(wn0.y)>.6?vWP.xz:vec2(vWP.x+vWP.z,vWP.y*.6); vec4 nz=texture2D(uNoise,mp*.037),nf=texture2D(uNoise,mp*.23+.3);
  vec3 al=uTint*mix(vec3(1.),c/max(uAvg,vec3(.02)),uSf.y); al*=1.+(nz.r-.5)*.5*uSg.z+(nf.g-.5)*.22*uSg.z;
  #if defined(K_PANEL)||defined(K_ACP)
   al*=1.+(ph-.5)*uPn.w;
  #endif
  #ifdef K_TINT
   #ifndef K_ROAD
    al*=vTint;
   #endif
  #endif
  float ro=clamp(o.g/max(uSf.w,.05)*uSf.z+(nz.b-.5)*.16*uSg.z,.04,1.); kAO=mix(1.,o.r,.8);
  #ifdef K_KAYU
   { float ft=smoothstep(.45,.95,texture2D(uNoise,vec2((vWP.x+vWP.z)*.21,vWP.y*.03)).g*.7+nz.b*.4); al*=mix(vec3(1.),vec3(.80,.74,.68),ft*uSg.y); float gr=exp(-max(vWP.y,0.)*2.6)*(.5+.8*nf.b); al*=1.-gr*.38*uSg.y; }
  #endif
  #ifdef K_WALL
   { float spl=exp(-max(vWP.y,0.)*2.2)*(.55+.9*nf.b),stk=smoothstep(.5,.95,texture2D(uNoise,vec2((vWP.x+vWP.z)*.55,vWP.y*.02+.4)).a)*smoothstep(1.5,6.,vWP.y),dirt=clamp(spl*.75+stk*.5,0.,1.)*uSg.y; al=mix(al,al*vec3(.52,.46,.38),dirt); ro=mix(ro,.92,dirt*.6); }
  #endif
  #ifdef K_TANGGUL
   { float w=vWP.y-(${AIR.toFixed(2)}); float lumut=smoothstep(.75,.0,w+(nf.g-.5)*.5); al=mix(al,vec3(.055,.066,.030)*(.7+.6*nf.b),lumut*.85); al*=mix(1.,.45,smoothstep(.16,.02,w)); ro=mix(ro,.35,smoothstep(.3,.05,w)); float al2=smoothstep(.55,.8,texture2D(uNoise,vec2((vWP.x+vWP.z)*.33,vWP.y*.05)).r); al*=1.-.30*al2; }
  #endif
  #ifdef K_BAMBU
   { float s=vUvM.y+kHash(floor(vWP.xz*1.7))*.3,k=fract(s/.38),nd=smoothstep(.035,.0,min(k,1.-k)); al*=mix(vec3(1.),vec3(.46,.38,.26),nd); al*=.86+.28*texture2D(uNoise,vec2(vUvM.x*2.,vUvM.y*.35)).r; al=mix(al,al*vec3(.90,1.02,.80),.30*nz.g); }
  #endif
  #ifdef K_RUMBIA
   { float lap=fract(vUvM.y/.42); al*=mix(.62,1.1,smoothstep(0.,.55,lap)); al*=.82+.4*nf.r; ro=.95; }
  #endif
  #ifdef K_WIN
   if(abs(wn0.y)<.4){ vec2 w=vec2(dot(vWP.xz,vec2(wn0.z,-wn0.x)),vWP.y); vec2 wc=floor(w/vec2(2.6,3.2)); float sel=kHash(wc+floor(wn0.x*2.5+.5)*3.1); vec2 f=vec2(fract(w.x/2.6)*2.6-1.3,mod(w.y,3.2)-1.7); float win=step(abs(f.x),.55)*step(abs(f.y),.62)*step(.42,sel)*step(.3,w.y),fr=win*(1.-step(abs(f.x),.49)*step(abs(f.y),.56)); al=mix(al,vec3(.03,.04,.045),win*(1.-fr)); al=mix(al,vec3(.5),fr); ro=mix(ro,.12,win*(1.-fr)); kWinE=win*(1.-fr)*step(.66,sel); }
  #endif
  #ifdef K_ROAD
   { float ax=abs(vUvM.x),hw=vTint.r,lane=smoothstep(.09,.05,ax)*step(.5,fract(vUvM.y/8.))*step(3.4,hw)*vTint.g,ed=smoothstep(.09,.05,abs(ax-hw+.35))*step(3.6,hw)*vTint.g,wr=texture2D(uNoise,vUvM*vec2(.3,.05)).g; al=uTint*mix(vec3(1.),c/max(uAvg,vec3(.02)),uSf.y)*(1.+(nz.r-.5)*.5); al*=1.-exp(-pow((ax-hw*.5)/.8,2.))*.16; al=mix(al,vec3(.5),max(lane,ed)*smoothstep(.25,.5,wr)*.8); float pv=smoothstep(.12,.0,ax-hw+1.35); al=mix(vec3(.24,.225,.20)*(.8+.4*nf.r),al,step(hw,2.6)>.5?1.:pv); ro=mix(.9,ro,pv); }
  #endif
  #ifdef K_KOTA
   { // luar jangkauan data: karpet atap kampung prosedural
     vec2 cq=vWP.xz+(texture2D(uNoise,vWP.xz*.0013).rg-.5)*46.; vec2 cs=vec2(9.,13.); float rw=floor(cq.y/cs.y); cq.x+=kHash(vec2(rw,3.))*9.; vec2 cc=floor(cq/cs),cf=(fract(cq/cs)-.5)*cs; float hh=kHash(cc),far=smoothstep(600.,720.,length(vWP.xz-vec2(8.,0.))); float rumah=step(abs(cf.x),3.6+.6*hh)*step(abs(cf.y),5.3)*step(.12,hh)*step(.09,fract(rw/7.)); vec3 at=hh<.62?mix(vec3(.27,.10,.055),vec3(.36,.17,.10),fract(hh*17.)):mix(vec3(.20,.20,.20),vec3(.34,.33,.31),fract(hh*31.)); at*=cf.x>0.?1.12:.78; vec3 tn=mix(vec3(.115,.105,.085),vec3(.055,.085,.025),step(.70,kHash(cc+9.))); al=mix(al,mix(tn,at,rumah),far); ro=mix(ro,.9,far); }
  #endif
  #ifdef K_GRASS
   { al=mix(al,al*vec3(1.32,1.03,.58)*1.04,uDry*.42*smoothstep(.25,.8,nz.a+.1)); al*=.86+.3*nf.r; }
  #endif
  
  #ifdef K_ACP
   al*=1.-.20*kSeam; ro=mix(ro,.7,kSeam); kSeam*=.35;
  #else
   al*=1.-.78*kSeam; ro=mix(ro,.92,kSeam);
  #endif
  diffuseColor.rgb=al; kSurfR=ro; }
#elif defined(K_TINT)
 diffuseColor.rgb*=vTint;
#endif
#ifdef K_LEAF
 { float r=vLeaf.g; vec3 l=diffuseColor.rgb*uLeafTint; l*=.72+.5*r; l=mix(l,l*vec3(1.28,1.05,.6),uDry*.30*r); kAO=mix(.35,1.,vLeaf.b); float h=vLeaf.a,h2=fract(h*7.31),lm=dot(l,vec3(.3,.6,.1)); l=mix(vec3(lm),l,uLeafSat); l*=mix(vec3(.80,.86,.74),vec3(1.16,1.,.78),h)*(.78+.40*h2); l*=mix(.55,1.08,smoothstep(-.7,.75,(vec4(normalize(vNormal),0.)*viewMatrix).y)); diffuseColor.rgb=l; }
#endif
 if(uMaket>.001){ float gr=texture2D(uNoise,vWP.xz*3.1+vWP.y*2.3).r; diffuseColor.rgb=mix(diffuseColor.rgb,uMkC*(.955+.09*gr)*(1.-.45*kSeam),uMaket); kSurfR=mix(kSurfR,.82,uMaket); }
`;
const ROUGH = /* glsl */`
#ifdef K_SURF
 roughnessFactor=kSurfR; metalnessFactor*=1.-uMaket;
#endif
 vec3 kWN=normalize((vec4(normalize(vNormal)*(gl_FrontFacing?1.:-1.),0.)*viewMatrix).xyz); kFace=gl_FrontFacing?1.:-1.;
 #ifdef K_LEAF
  kFace=1.; kWN=normalize((vec4(normalize(vNormal),0.)*viewMatrix).xyz);
 #endif
 
 #ifdef K_JAUH
  kGT=giCoord(vWP+kWN*1.05,kWN);
 #else
  kGT=giCoord(vWP,kWN);
 #endif
  kGS=giSkyRaw(kGT);
 #ifdef K_GIB
  for(int i=0;i<6;i++){ float a=float(i)*1.0472+.3; kGS+=giSkyRaw(giCoordL(vWP+vec3(cos(a),0.,sin(a))*.8,kWN)); } kGS=(kGS+giSkyRaw(giCoordL(vWP,kWN))-giSkyRaw(kGT))/7.;
 #endif
  { float sv=kSkyE(vec3(0.,1.,0.)); kExp=smoothstep(.42,.75,sv); float w=uWet*kExp*(1.-uMaket)*(1.-uKol);
  #ifdef K_LEAF
   roughnessFactor=mix(roughnessFactor,.3,w); diffuseColor.rgb*=mix(1.,.78,w);
  #else
   if(w>.001){ float up=smoothstep(.75,.98,kWN.y),por=
    #ifdef K_SURF
     uSg.w;
    #else
     .35;
    #endif
    diffuseColor.rgb*=mix(1.,mix(1.,.36,por),w); roughnessFactor=mix(roughnessFactor,max(.12,roughnessFactor*.42),w*(.55+.45*up));
    #if defined(K_GROUND)&&!defined(K_GRASS)
     float pn=texture2D(uNoise,vWP.xz*.055).r*.62+texture2D(uNoise,vWP.xz*.31).g*.38; kPud=smoothstep(.52,.62,pn)*up*w; roughnessFactor=mix(roughnessFactor,.035,kPud); diffuseColor.rgb*=mix(1.,.62,kPud);
    #endif
   }
  #endif
 }
`;
const NORM = /* glsl */`
#ifdef K_SURF
 { vec2 uvm=vUvM;
  #ifdef K_PANEL
   { vec2 pq=vUvM/uPn.xy; vec2 pc=floor(pq);
    #ifdef K_BATA
     pq.x+=.5*mod(pc.y,2.); pc=floor(pq);
    #endif
    float ph=kHash(pc+3.7); uvm+=vec2(ph*7.3,fract(ph*13.7)*5.1); }
  #endif
  vec3 m=textureGrad(tN,uvm*uSf.x,dFdx(vUvM)*uSf.x,dFdy(vUvM)*uSf.x).xyz*2.-1.; m.xy*=uSg.x*(1.-kPud)*(1.-uMaket)*(1.-uKol); normal=kNormal(normal,m,vUvM); }
#endif
#ifndef K_LEAF
 if(uRain>.01&&kWN.y>.7&&kExp>.3){ vec2 g; kRipple(vWP.xz,g); normal=normalize(normal+(viewMatrix*vec4(g.x,0.,g.y,0.)).xyz*.22*uRain*kExp*(.3+.7*kPud)); }
#endif
`;
const LITE = /* glsl */`
 { vec3 wN=normalize((vec4(geometryNormal,0.)*viewMatrix).xyz),wV=normalize(cameraPosition-vWP); float a2=kAO,sk=kSkyE(wN); vec3 gE=uSunColor*giSunT(kGT,wN);
   #ifdef K_GIB
    for(int i=0;i<4;i++){ float a=float(i)*1.5708+.6; gE+=uSunColor*giSunT(giCoordL(vWP+vec3(cos(a),0.,sin(a))*.8,kWN),wN); } gE=(gE-uSunColor*giSunT(kGT,wN))*.25;
   #endif
   if(uLampOn>0.) gE+=uLampOn*(giLampT(kGT,wN)*.86+giLampT(kGT,vec3(0.,1.,0.))*.10);
   #ifdef K_LEAF
    gE+=uSunColor*.02;
   #endif
   if(uMaket>.001){ gE=mix(gE,vec3(dot(gE,vec3(.3333)))*.3,uMaket); 
   #ifdef K_CTX
    sk=mix(sk,1.,uMaket);
   #else
    sk=mix(sk,1.,uMaket*.4);
   #endif
   iblIrradiance=mix(iblIrradiance,vec3(dot(iblIrradiance,vec3(.3333)))*1.12,uMaket*.75); }
   iblIrradiance*=sk*a2; irradiance*=sk*a2; irradiance+=gE*a2; vec3 rf=normalize(mix(reflect(-wV,wN),wN,roughnessFactor*roughnessFactor)); float so=kSkyE(rf); so*=mix(smoothstep(0.,.6,so),1.,roughnessFactor);
   #ifdef K_GLASS
    so=max(so,.62);
   #endif
   float nv=clamp(dot(geometryNormal,geometryViewDir),0.,1.),sa=clamp(pow(nv+a2,exp2(-16.*roughnessFactor-1.))-1.+a2,0.,1.); radiance=(radiance*so+gE*RECIPROCAL_PI*.6)*sa;
  #ifdef K_GROUND
   if(uNight>.01){ float al=max(roughnessFactor*roughnessFactor,.004),a4=al*al; vec3 acc=vec3(0.); for(int i=0;i<${NL};i++){ vec4 l=uLP[i]; if(l.w<.5) continue; vec3 L=l.xyz-vWP; float d2=dot(L,L); L*=inversesqrt(d2); vec3 H=normalize(L+wV); float nh=max(dot(wN,H),0.),dn=nh*nh*(a4-1.)+1.,D=min(a4/(3.14159*dn*dn),900.); acc+=vec3(9.,7.6,5.4)*(D*max(L.y,0.)/d2); irradiance+=vec3(9.,7.6,5.4)*L.y*L.y*L.y*uNight*uLampOn*a2/d2*(1.-kGT.w); } radiance+=acc*.25/max(nv,.12)*uLampOn*uNight; }
  #endif
 }
`;
const OUT = /* glsl */`
 {
 if(uMaket>.001){ vec3 dk=max(diffuseColor.rgb,vec3(.02)),li=outgoingLight/dk; outgoingLight=mix(outgoingLight,dk*mix(li,vec3(dot(li,vec3(.2126,.7152,.0722))),.72),uMaket); }
 #ifdef K_ID
  if(vSt.a>.004&&vSt.a<.998){ float fr=pow(1.-abs(dot(normalize(vNormal),normalize(vViewPosition))),2.),pu=.8+.2*sin(uTime*3.2); outgoingLight=mix(outgoingLight,vSt.rgb*vSt.rgb*uCapK*2.4*(.5+fr*1.1)*pu,vSt.a*uHiK*(.58+.3*fr)); }
  if(vTw>-1.&&uStage<1.5){ float g=smoothstep(.010,0.,uStage-vTw); outgoingLight+=vec3(1.,.52,.16)*g*uCapK*2.2; }
 #endif
 outgoingLight+=vec3(1.,.72,.4)*kWinE*uNight*(.25+.5*fract(vWP.y*.33+floor(vWP.x*.13)*.37))*(1.-uMaket)*(1.-uKol);
 if(uKol>.001){ float lit=clamp(dot(reflectedLight.directDiffuse,vec3(.333))/max(dot(diffuseColor.rgb*uSunCol,vec3(.333))*.3183,1e-4),0.,1.); vec2 q=vWP.xz*.8+vWP.y*vec2(.9,.6); float pp=texture2D(uNoise,q*.9).r*.5+texture2D(uNoise,q*.21+.4).g*.5; vec3 kc=uKlC*mix(1.,.62+.76*pp,uKlN)*(1.-.35*kSeam); outgoingLight=mix(outgoingLight,kc*(.80+.24*lit)*uCapK,uKol); }
 outgoingLight=kFog(outgoingLight);
 #ifndef K_CTX
 if(uSec>.5&&!gl_FrontFacing&&uCap.a>=0.){ vec4 pl=dot(uClipA.xyz,uClipA.xyz)>.5?uClipA:uClipB; vec3 rd=normalize(vWP-cameraPosition); float tt=(pl.w-dot(pl.xyz,cameraPosition))/dot(pl.xyz,rd); vec3 q=cameraPosition+rd*tt; vec2 h=abs(pl.y)>.5?q.xz:vec2(q.x+q.z,q.y); float l=0.,aa=fwidth(h.x)+fwidth(h.y); if(uCap.a>.5&&uCap.a<1.5) l=smoothstep(aa,0.,abs(fract((h.x+h.y)*6.)-.5)/6.-.012)*.5; else if(uCap.a>1.5){ vec2 s=fract(h*vec2(8.)+floor(h.y*8.)*.37)-.5; l=smoothstep(.16,.1,length(s+vec2(sin(floor(h.x*8.)*4.),cos(floor(h.y*8.)*5.))*.2))*.4; } outgoingLight=mix(mix(uCap.rgb,vec3(.02),l),vec3(.012),uPoche)*uCapK*.8;
  #ifdef K_ID
   if(vSt.a>.004&&vSt.a<.998) outgoingLight=mix(outgoingLight,vSt.rgb*vSt.rgb*uCapK,.8*vSt.a);
  #endif
  kMask=0.; }
 #endif
 }
`;
// peta bayangan: 2 kaskade dipilih menurut cakupan (dekat mengikuti fokus kamera, jauh tetap menutup tapak); lihat sky.js
ShaderChunk.shadowmap_pars_fragment = ShaderChunk.shadowmap_pars_fragment.replace('#if NUM_SUN_LIGHT_SHADOWS > 0', '#if NUM_SUN_LIGHT_SHADOWS > 0\n vec4 kShC( mat4 m, vec3 p, vec3 n, float nb, float sz ){ float tx = 1. / ( 2. * length( vec3( m[0][0], m[1][0], m[2][0] ) ) * sz ); return m * vec4( p + n * tx * nb, 1. ); }');
{ const C = ShaderChunk.shadowmap_pars_fragment, a = C.indexOf('vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz'), b = C.indexOf('return shadow;', a); if (a > 0 && b > 0) ShaderChunk.shadowmap_pars_fragment = C.slice(0, a) + `vec3 kP = vSunShadowWorldPosition.xyz, kN = vSunShadowWorldNormal; int kO = shadowIndex * SUN_LIGHT_CASCADES; float sz = sunLightShadow.shadowMapSize.x, shadow = 1.;
 vec4 kA = kShC( sunShadowMatrix[ kO ], kP, kN, sunLightShadow.shadowNormalBias, sz ); vec2 kq = abs( vec2( kA.x * 4. - 1., kA.y * 2. - 1. ) ); float ke = max( kq.x, kq.y );
 if ( ke > .84 ) { vec4 kB = kShC( sunShadowMatrix[ kO + 1 ], kP, kN, sunLightShadow.shadowNormalBias * .72, sz ); vec2 kr = abs( vec2( kB.x * 4. - 3., kB.y * 2. - 1. ) ); float kf = max( kr.x, kr.y ); if ( kf < .99 ) shadow = mix( getShadow( shadowMap, sunLightShadow.shadowMapSize, sunLightShadow.shadowIntensity, sunLightShadow.shadowBias, sunLightShadow.shadowRadius, kB ), 1., smoothstep( .9, .985, kf ) ); }
 if ( ke < .985 ) shadow = mix( getShadow( shadowMap, sunLightShadow.shadowMapSize, sunLightShadow.shadowIntensity, sunLightShadow.shadowBias, sunLightShadow.shadowRadius, kA ), shadow, smoothstep( .84, .975, ke ) );
 ` + C.slice(b); else console.warn('potongan bayangan three berubah'); }
const LFB = ShaderChunk.lights_fragment_begin; const HITAM = new THREE.Vector4(.12, .12, .13, 0);
export function patch(mat, o = {}) {
  const defs = mat.defines = Object.assign(mat.defines || {}, {}); if (o.id) defs.K_ID = ''; if (o.uv || o.surf) defs.K_UV = ''; if (o.surf) defs.K_SURF = ''; if (o.leaf) defs.K_LEAF = ''; if (o.tint) defs.K_TINT = ''; for (const f of o.flags || []) defs['K_' + f] = '';
  const own = Object.assign({ uCap: { value: o.cap || HITAM }, uMkC: { value: col(o.mk || '#f1eee8') }, uKlC: { value: col(o.kl || '#cfcac2') }, uKlN: { value: o.kn ?? .3 } }, o.uniforms || {}); mat.userData.k = own; mat.userData.o = o;
  mat.onBeforeCompile = (s) => { Object.assign(s.uniforms, U, own, GI.uniforms, { uSunColor: U.uSunCol, uLampOn: U.uLampOn });
    let v = s.vertexShader.replace('#include <common>', '#include <common>\n' + VPARS); v = v.includes('#include <displacementmap_vertex>') ? v.replace('#include <displacementmap_vertex>', '#include <displacementmap_vertex>\n' + VMAIN) : v; s.vertexShader = v.replace('#include <shadowmap_vertex>', '#include <shadowmap_vertex>\n#if defined(K_ID)&&defined(USE_SHADOWMAP)&&NUM_SUN_LIGHT_SHADOWS>0\n vSunShadowWorldNormal=normalize(vFn);\n#endif\n');
    let f = s.fragmentShader.replace('#include <common>', '#include <common>\n' + FPARS.replace('//GI', GI.on ? GI.glsl : giKosong)); f = f.replace('#include <clipping_planes_fragment>', CLIP).replace('#include <color_fragment>', '#include <color_fragment>\n' + SURF).replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n' + ROUGH).replace('#include <clearcoat_normal_fragment_begin>', NORM + '\n#include <clearcoat_normal_fragment_begin>');
    let L = LFB.replace(/getSunLightInfo\( sunLight, directLight \);/, 'getSunLightInfo( sunLight, directLight ); directLight.color*=kCl()*smoothstep(-.01,.13,dot(normalize(vNormal)*kFace,directLight.direction));\n#ifdef K_ID\n directLight.color*=smoothstep(-.06,.05,dot(normalize(vFn)*kFace,transformDirectionByInverseViewMatrix(directLight.direction,viewMatrix)));\n#endif\n'); if (o.leaf) L = L.replace(/(getSunShadow[\s\S]*?#endif\s*)(RE_Direct\( directLight, geometryPosition, geometryNormal)/, '$1 reflectedLight.directDiffuse+=directLight.color*material.diffuseColor*RECIPROCAL_PI*uLeafTr*(max(0.,-dot(geometryNormal,directLight.direction))*.8+.35*pow(max(0.,dot(-geometryViewDir,directLight.direction)),4.)+.05)*vec3(1.08,1.04,.5);\n $2');
    f = f.replace('#include <lights_fragment_begin>', L).replace('#include <lights_fragment_maps>', '#include <lights_fragment_maps>\n' + LITE).replace('#include <opaque_fragment>', (o.sebelum || '') + OUT + (o.sesudah || '') + '\n#include <opaque_fragment>\n' + (o.transparent ? '' : 'gl_FragColor.a=kMask;')).replace('#include <fog_fragment>', ''); if (o.frag) f = o.frag(f); s.fragmentShader = f; };
  const key = JSON.stringify([Object.keys(defs), o.key || '', GI.on, !!o.transparent, !!o.leaf, !!o.sebelum, !!o.sesudah]); mat.customProgramCacheKey = () => key; return mat;
}
export function depthMat(o = {}) { const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.BasicDepthPacking, side: o.side ?? THREE.DoubleSide }); if (o.map) { m.map = o.map; m.alphaTest = o.alphaTest || .4; } const d = m.defines = {}; if (o.id) d.K_ID = ''; if (o.leaf) d.K_LEAF = '';
  m.onBeforeCompile = (s) => { Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + VPARS).replace('#include <displacementmap_vertex>', '#include <displacementmap_vertex>\n' + VMAIN); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP; uniform vec4 uClipA,uClipB; uniform float uStage,uSec;\n#ifdef K_ID\nvarying float vTw;\n#endif\n').replace('#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>\n' + CLIP); }; const key = 'dep' + JSON.stringify(Object.keys(d)) + !!o.map; m.customProgramCacheKey = () => key; return m; }
// ---------- daftar material ----------
const cp = (h, a = 1) => { const c = col(h); return new THREE.Vector4(c.r, c.g, c.b, a); };
const KY = '#d6ab70', PT = '#f7f6f4', AB = '#efeeec', GEL = '#8b7a63'; // warna maket: kayu balsa, karton putih, abu, gelap
// nama: [tekstur, warna, kasar, logam, {n normal, k kontras, d kotor, m makro, por pori, flags, pn panel, mk maket, kl kolase, kn ragam kolase}]
export const TABLE = {
  kayuAtap: ['ply', '#b98a55', .62, 0, { n: .5, k: .75, d: .35, m: .5, por: .5, flags: ['JAUH', 'PANEL', 'KAYU'], pn: [1.931, 2.44, .012, .16], mk: KY, kl: '#b08546', kn: .8, cap: cp('#8a6236') }],
  kayuPlafon: ['ply', '#c39a68', .58, 0, { n: .4, k: .7, d: .1, m: .35, por: .5, flags: ['JAUH', 'PANEL', 'KAYU'], pn: [1.931, 2.44, .008, .12], mk: KY, kl: '#dcb478', kn: .4, cap: cp('#8a6236') }],
  kayuTepi: ['glu', '#cda06a', .55, 0, { n: .4, k: .5, d: .2, m: .3, por: .5, flags: ['KAYU'], mk: KY, kl: '#e6c085', kn: .2, cap: cp('#8a6236') }],
  kayuFasad: ['pinus', '#a97845', .6, 0, { n: .6, k: .6, d: .45, m: .5, por: .5, flags: ['PANEL', 'KAYU'], pn: [2.4, .165, .008, .22], mk: KY, kl: '#c49a58', kn: .7, cap: cp('#7c5630') }],
  kayuGlulam: ['glu', '#d0a067', .5, 0, { n: .45, k: .75, d: .12, m: .3, por: .5, flags: ['KAYU'], mk: KY, kl: '#e2b061', kn: .35, cap: cp('#8a6236') }],
  panelDok: ['pinus', '#c0925b', .55, 0, { n: .45, k: .62, d: .4, m: .45, por: .5, flags: ['JAUH', 'PANEL', 'KAYU'], pn: [1.22, 2.44, .010, .15], mk: KY, kl: '#dcae6d', kn: .45, cap: cp('#8a6236') }],
  osb: ['osb', '#c9a06a', .8, 0, { n: .6, k: .9, d: .1, m: .2, por: .5, flags: ['GIB', 'KAYU'], mk: KY, kl: '#dab579', kn: .7, cap: cp('#8a6236') }],
  bambu: ['plaster', '#b89c6c', .55, 0, { n: .15, k: .2, d: 0, m: .3, por: .3, flags: ['BAMBU'], mk: KY, kl: '#c79a4e', kn: .3, cap: cp('#8a6a2e') }],
  rumbia: ['rumbia', '#a98d62', .95, 0, { n: 1, k: .8, d: 0, m: .6, por: .8, flags: ['JAUH', 'RUMBIA'], mk: KY, kl: '#c39a5c', kn: .8, cap: cp('#6f5836') }], rumbiaDalam: ['rumbia', '#a4875c', .95, 0, { n: 1, k: .8, d: 0, m: .5, por: .8, flags: ['JAUH'], mk: KY, kl: '#e0bf8a', kn: .4, cap: cp('#6f5836') }], rumbiaTepi: ['rumbia', '#7d6440', .95, 0, { n: 1, k: .9, d: 0, m: .5, por: .8, mk: KY, kl: '#a47a41', kn: .6, cap: cp('#6f5836') }],
  bajaPutih: ['metal_paint', '#cdd0d1', .38, .25, { n: .25, k: .4, d: 0, m: .2, por: .05, mk: KY, kl: '#d6d6d6', kn: .15, cap: cp('#2b3036', 0) }], rangka: ['metal_paint', '#8f9497', .4, .35, { n: .2, k: .35, d: 0, m: .2, por: .05, mk: AB, kl: '#8d8d8d', kn: 0, cap: cp('#2b3036', 0) }], rangkaHitam: ['metal_paint', '#26292c', .42, .3, { n: .2, k: .3, d: 0, m: .2, por: .05, mk: GEL, kl: '#3b3c3e', kn: 0, cap: cp('#2b3036', 0) }], kabel: ['metal_galv', '#a9adb0', .35, .75, { n: .2, k: .4, d: 0, m: .1, por: .02, mk: GEL, kl: '#6f7072', kn: 0, cap: cp('#2b3036', 0) }], merahTua: ['metal_paint', '#5d1d1b', .5, .2, { n: .2, k: .3, d: 0, m: .3, por: .05, mk: AB, kl: '#6d1c1c', kn: 0, cap: cp('#5d1d1b', 0) }], hitamD: ['metal_paint', '#1b1d1f', .6, 0, { n: .1, k: .2, d: 0, m: .1, por: .05, mk: GEL, kl: '#4c4d50', kn: .1 }],
  acp: ['metal_paint', '#eceae5', .52, 0, { n: .06, k: .12, d: 0, m: .10, por: .03, flags: ['JAUH', 'ACP'], pn: [1, 1, 0, .035], mk: PT, kl: '#fdfcfa', kn: .05, cap: cp('#74777a', 2) }], acpDalam: ['plaster', '#e2e0da', .7, 0, { n: .2, k: .25, d: 0, m: .12, por: .2, flags: ['JAUH'], mk: PT, kl: '#f6f4f0', kn: .06, cap: cp('#74777a', 2) }], gcr: ['plaster', '#e9e7e1', .55, 0, { n: .25, k: .3, d: 0, m: .15, por: .2, flags: ['JAUH'], mk: PT, kl: '#e3dfd8', kn: .15, cap: cp('#8d8f91') }],
  beton: ['concrete', '#a5a29a', .85, 0, { n: .9, k: .8, d: .3, m: .5, por: .85, mk: AB, kl: '#b3b1ad', kn: .5, cap: cp('#8f8a80', 2) }], cetak: ['cetak', '#8e8c83', .85, 0, { n: 1, k: .9, d: 0, m: .6, por: .8, flags: ['TANGGUL'], mk: AB, kl: '#9a9a98', kn: .7, cap: cp('#8f8a80', 2) }],
  lantaiA: ['concrete_floor', '#b9b6ae', .42, 0, { n: .45, k: .6, d: 0, m: .4, por: .4, flags: ['GIB', 'GROUND', 'PANEL', 'ASLI'], pn: [3.862, 4.685, .006, .04], mk: PT, kl: '#efedea', kn: .15, cap: cp('#8f8a80', 2) }], lantaiB: ['concrete_floor', '#a3a19b', .34, 0, { n: .4, k: .6, d: 0, m: .4, por: .4, flags: ['GIB', 'GROUND', 'ASLI'], mk: PT, kl: '#d3d2d0', kn: .3, cap: cp('#8f8a80', 2) }], lantaiJ: ['concrete_floor', '#9a978f', .6, 0, { n: .6, k: .8, d: 0, m: .5, por: .6, flags: ['GROUND', 'ASLI'], mk: PT, kl: '#c8c6c3', kn: .3, cap: cp('#8f8a80', 2) }], lantaiD: ['concrete_floor', '#8f8d88', .5, 0, { n: .6, k: .85, d: 0, m: .7, por: .55, flags: ['GIB', 'GROUND', 'ASLI'], mk: PT, kl: '#b4b3b1', kn: .5, cap: cp('#8f8a80', 2) }],
  slab: ['slab', '#b3aea3', .8, 0, { n: .9, k: .8, d: 0, m: .45, por: .75, flags: ['GROUND', 'ASLI'], mk: PT, kl: '#f3f1ee', kn: .15, cap: cp('#8f8a80', 2) }], kerikil: ['kerikil', '#8a7d6c', .85, 0, { n: 1, k: .85, d: 0, m: .4, por: .8, flags: ['GROUND'], mk: '#f2f0ed', kl: '#d3cbbf', kn: .6 }], aspal: ['asphalt', '#4b4c4f', .9, 0, { n: 1, k: .9, d: 0, m: .7, por: .7, flags: ['GROUND'], mk: '#eceae7', kl: '#5b5d60', kn: .35 }], rumput: ['grass', '#5d7432', .95, 0, { n: .8, k: 1, d: 0, m: .8, por: .5, flags: ['GROUND', 'GRASS'], mk: '#f1f1ee', kl: '#9dc04a', kn: .5 }], tanah: ['soil', '#6d5640', .95, 0, { n: 1, k: 1, d: 0, m: .8, por: .9, flags: ['GROUND'], mk: '#d8d1c4', kl: '#a58c6d', kn: .6 }],
  kotaTanah: ['soil', '#7d715f', .95, 0, { n: .8, k: .7, d: 0, m: .9, por: .8, noid: 1, flags: ['GROUND', 'KOTA', 'CTX'], mk: PT, kl: '#e7e2da', kn: .12 }], kotaHijau: ['grass', '#55692f', .95, 0, { n: .8, k: 1, d: 0, m: 1, por: .5, noid: 1, flags: ['GROUND', 'GRASS', 'CTX'], mk: PT, kl: '#c9d3a5', kn: .4 }], jalan: ['asphalt', '#515255', .88, 0, { n: 1, k: .8, d: 0, m: .7, por: .7, noid: 1, flags: ['GROUND', 'ROAD', 'CTX'], tint: 1, mk: '#dbd8d1', kl: '#d5d0c8', kn: .15 }], rumahD: ['plaster', '#cfc9bb', .9, 0, { n: .6, k: .8, d: .8, m: .6, por: .6, noid: 1, flags: ['WALL', 'WIN', 'CTX'], tint: 1, mk: '#efece6', kl: '#dfd9cf', kn: .2 }], genteng: ['rooftile', '#8c5f4b', .85, 0, { n: 1, k: 1, d: 0, m: .7, por: .6, noid: 1, flags: ['CTX'], tint: 1, mk: '#e8e4dc', kl: '#cdb9a7', kn: .3 }], atapDak: ['concrete', '#8d8a83', .9, 0, { n: .8, k: .9, d: .5, m: .9, por: .8, noid: 1, flags: ['CTX'], tint: 1, mk: '#ebe8e1', kl: '#d8d3ca', kn: .25 }], tanggulK: ['concrete', '#7c786e', .92, 0, { n: 1, k: .9, d: .2, m: .8, por: .8, noid: 1, flags: ['TANGGUL', 'CTX'], mk: PT, kl: '#a9a6a1', kn: .5 }],
  kayuPerahu: ['pinus', '#6d4526', .55, 0, { n: .7, k: .9, d: .2, m: .4, por: .4, flags: ['PANEL', 'KAYU'], pn: [3.0, .14, .008, .3], mk: KY, kl: '#a98d78', kn: .5, cap: cp('#5a3518') }],
};
export async function loadMats(tier, onp = () => { }) {
  const idx = PK.json('tex/index.json'), tl = new THREE.TextureLoader(), cache = {}, M = {}, wait = [];
  const tex = (slot, k, srgb) => { const key = slot + k; if (cache[key]) return cache[key]; let ok; wait.push(new Promise(r => ok = r)); const t = tl.load(PK.url(`tex/${tier === 'low' ? '512' : '1k'}/${slot}_${k}.webp`), () => { onp(); ok(t); }, undefined, () => ok(null)); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = tier === 'high' ? 12 : 4; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return cache[key] = t; };
  for (const [name, [slot, c, ro, me, f]] of Object.entries(TABLE)) { const ix = idx[slot], m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: ro, metalness: me }); m.name = name; const u = { tC: { value: tex(slot, 'c', true) }, tN: { value: tex(slot, 'n') }, tO: { value: tex(slot, 'orm') }, uAvg: { value: new THREE.Vector3(...ix.avg) }, uTint: { value: col(c) }, uSf: { value: new THREE.Vector4(1 / ix.meters, f.k, ro, ix.rough || .6) }, uSg: { value: new THREE.Vector4(f.n, f.d, f.m, f.por) }, uPn: { value: new THREE.Vector4(...(f.pn || [1, 1, 0, 0])) } }; patch(m, { id: !f.noid, surf: 1, tint: f.tint, flags: f.flags, uniforms: u, cap: f.cap, mk: f.mk, kl: f.kl, kn: f.kn }); M[name] = m; }
  const polos = (name, p, o = {}) => { const m = new THREE.MeshStandardMaterial(p); m.name = name; return M[name] = patch(m, { id: 1, transparent: p.transparent, key: name, ...o }); };
  polos('kaca', { color: 0x10171a, roughness: .035, metalness: 0, transparent: true, opacity: .3, envMapIntensity: 1.1, side: THREE.DoubleSide, depthWrite: false }, { flags: ['GLASS'], mk: '#dfe6e8', kl: '#a2a3a4', kn: .12, cap: new THREE.Vector4(0, 0, 0, -1), sebelum: '{ float nv=abs(dot(normal,normalize(vViewPosition))),fr=.06+.94*pow(1.-nv,5.); diffuseColor.a=mix(mix(.20,1.,fr),.34,uMaket); outgoingLight=mix(totalDiffuse+totalSpecular*mix(4.2,1.05,smoothstep(.06,.75,fr))/diffuseColor.a,outgoingLight,uMaket); diffuseColor.a=mix(diffuseColor.a,.62,uKol); }' });
  polos('kacaLantai', { color: 0x0a0f11, roughness: .04, metalness: 0, transparent: true, opacity: .3, side: THREE.DoubleSide, depthWrite: false }, { mk: '#cfd9dc', kl: '#7f8486', kn: .1, cap: new THREE.Vector4(0, 0, 0, -1), sebelum: '{ float nv=abs(dot(normal,normalize(vViewPosition))),fr=.04+.70*pow(1.-nv,5.); diffuseColor.a=mix(.10,.9,fr); outgoingLight=totalDiffuse+totalSpecular*.55/diffuseColor.a; diffuseColor.a=mix(diffuseColor.a,.35,uKol); }' });
  polos('upvc', { color: 0xdfe6e6, roughness: .22, metalness: 0, transparent: true, opacity: .5, side: THREE.DoubleSide, depthWrite: false }, { mk: '#e9eeee', kl: '#b9bcbd', kn: .1, cap: new THREE.Vector4(0, 0, 0, -1), sebelum: '{ float nv=abs(dot(normal,normalize(vViewPosition))); diffuseColor.a=mix(.42,.9,pow(1.-nv,4.)); outgoingLight+=uSunColor*vec3(.030,.031,.030)*(.4+.6*kCl()); diffuseColor.a=mix(diffuseColor.a,.55,uKol); }' });
  polos('marka', { color: 0xd8d8d2, roughness: .8, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4 }, { mk: PT, kl: '#ffffff', kn: 0 });
  polos('lampuT', { color: 0xf5efe0, roughness: .4 }, { mk: PT, kl: '#ffffff', kn: 0, sesudah: 'outgoingLight+=vec3(1.,.84,.6)*uNight*26.*(1.-uKol);' });
  const gh = new THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: .1, depthWrite: false, side: THREE.DoubleSide, roughness: 1 }); M.hantu = patch(gh, { id: 1, transparent: true, key: 'hantu', cap: new THREE.Vector4(0, 0, 0, -1), sesudah: '{ float fr=pow(1.-abs(dot(normalize(vNormal),normalize(vViewPosition))),2.); outgoingLight=vec3(.95,.92,.86)*uCapK*(.30+fr*.7); diffuseColor.a=.035+fr*.17; }' });
  M._tunggu = Promise.all(wait); return M;
}
// status per elemen: rgb = warna sorot (akar), a = kuat sorot; 255 = sembunyi
export class IdState { constructor(n) { this.h = Math.ceil((n + 1) / 256); this.d = new Uint8Array(256 * this.h * 4); this.t = new THREE.DataTexture(this.d, 256, this.h); this.t.needsUpdate = true; U.uIdT.value = this.t; this.hid = new Set(); this.hi = new Map(); }
  hide(ids, v) { for (const i of ids) v ? this.hid.add(i) : this.hid.delete(i); this.flush(); } light(m) { this.hi = m; this.flush(); }
  flush() { this.d.fill(0); for (const [i, [c, a]] of this.hi) { const q = col(c); this.d.set([q.r, q.g, q.b].map(v => Math.sqrt(v) * 255).concat(Math.max(2, Math.min(250, a * 250))), i * 4); } for (const i of this.hid) this.d[i * 4 + 3] = 255; this.t.needsUpdate = true; } }
