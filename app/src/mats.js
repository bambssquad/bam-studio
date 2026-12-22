import * as THREE from 'three';
import * as PK from './pack.js';
import { LEGACY, F, P as PP, PJ } from './project.js';
const gf = (v) => (+v).toFixed(3);
// ---- proyek kompleks (24 unit): GI dalam unit analitik, petak sawah, cahaya PJU. Proyek lain tidak tersentuh ----
export const KO = PJ.kompleks || null; let LOW = false;
const KGR = KO ? KO.grup.map(g => { const u = KO.unit.filter(q => g.u.includes(q.k)); const q = KO.unit.filter(q => g.u.includes(q.k)).sort((a, b) => a.x0 - b.x0); return { ix: q.map(v => KO.unit.indexOf(v)), x0: g.x0, x1: g.x1, z0: u[0].z0, z1: u[0].z1, d: u[0].d, w: u[0].x1 - u[0].x0, r: ((g.e ?? 87) - 5 - 13) / 77 }; }) : [];
const RR = gf(PP.rTopRidge + .15), SLP = PP.slope.toFixed(5);
const GL = LEGACY ? { grass: 'vWP.x>19.02&&vWP.x<39.98&&vWP.z>16.6&&vWP.z<51.98', reg: 'if(p.x>19.&&p.x<40.){ if(p.z>22.&&p.z<52.) return uStage<1.5?3:0; if(p.z>=52.&&p.z<82.) return 2; } if(p.x>1.&&p.x<19.&&p.z>22.&&p.z<82.) return 1; return 3;', o: '19.,22.', ox: '19.', oz: '22.' } : { grass: `vWP.x>${gf(F.x0 + .02)}&&vWP.x<${gf(F.x1 - .02)}&&vWP.z>${gf(F.zf - .4)}&&vWP.z<${gf(F.z1 - .02)}`, reg: PJ.kompleks ? `if(p.x>uUnitR.x&&p.x<uUnitR.z&&p.z>uUnitR.y&&p.z<uUnitR.w&&p.y<${gf(PP.rTopRidge + .2)}) return uStage<1.5?3:0; return kUW>.5?9:3;` : `if(p.x>${gf(F.x0)}&&p.x<${gf(F.x1)}&&p.z>${gf(F.z0)}&&p.z<${gf(F.z1)}) return uStage<1.5?3:0; return 3;`, o: `${gf(F.x0)},${gf(F.z0)}`, ox: gf(F.x0), oz: gf(F.z0) };
export const U = { // uniform bersama
  uTime: { value: 0 }, uStage: { value: 2 }, uClipA: { value: new THREE.Vector4(0, 0, 0, 1e6) }, uClipB: { value: new THREE.Vector4(0, 0, 0, 1e6) }, uSec: { value: 0 }, uCapK: { value: 1 },
  uIdT: { value: null }, uWet: { value: 0 }, uRain: { value: 0 }, uDry: { value: 1 }, uNight: { value: 0 }, uSunDir: { value: new THREE.Vector3(0, 1, 0) }, uSunCol: { value: new THREE.Color(1, 1, 1) },
  uFogCol: { value: new THREE.Color(.6, .7, .8) }, uFogSun: { value: new THREE.Color(1, .9, .7) }, uFogD: { value: .0012 }, uCloud: { value: .0 }, uNoise: { value: null }, uWind: { value: .5 }, uHiK: { value: 1 }, uLampOn: { value: 0 }, uMaket: { value: 0 }, uRefl: { value: 0 }, tRefl: { value: null }, uReflM: { value: new THREE.Matrix4() }, uLampP: { value: Array.from({ length: 30 }, () => new THREE.Vector4(0, -99, 0, 9)) }, uLampC: { value: Array.from({ length: 30 }, () => new THREE.Color(0, 0, 0)) }, uFadeR: { value: 1e5 },
  uUnitR: { value: new THREE.Vector4(F.x0, F.z0, F.x1, F.z1) }, uGiK: { value: 0 }, uUnitK: { value: 1 }, uRoofS: { value: KGR.map(g => g.r) }, uDoorO: { value: (KO ? KO.unit : [0]).map(() => 1) }, uGnd: { value: new THREE.Color(.1, .1, .08) }, tCtx: { value: null },
  tPr: { value: null }, uPrK: { value: 0 }, uPrC: { value: new THREE.Vector3() }, uPrA: { value: new THREE.Vector3() }, uPrB: { value: new THREE.Vector3() }, uLmK: { value: 0 }, uDlm: { value: 0 }, uDlA: { value: new THREE.Vector3(0, -99, 0) }, uDlB: { value: new THREE.Vector3(0, -99, 0) }, uReflY: { value: 0 },
};
// isi 30 lampu spekular: [x,y,z,region,r,g,b]; region 0 = dalam unit kamera (uUnitR), 3 = sorot luar, 4 = PJU (ikut menerangi muka tanah + fasad malam)
export function setLamps(list) { for (let i = 0; i < 30; i++) { const l = list[i], p = U.uLampP.value[i], c = U.uLampC.value[i]; if (l) { p.set(l[0], l[1], l[2], l[3]); c.setRGB(l[4], l[5], l[6]); } else { p.set(0, -99, 0, 9); c.setRGB(0, 0, 0); } } }
// bukaan pintu unit (0 tutup..1 buka): dipakai cahaya siang analitik di dalam unit
export const setDoor = (k, e) => { const i = KO ? KO.unit.findIndex(u => u.k === k) : -1; if (i >= 0) U.uDoorO.value[i] = e; };
const KGLSL = !KO ? '' : `uniform vec4 uUnitR; uniform float uGiK,uUnitK,uRoofS[${KGR.length}],uDoorO[${KO.unit.length}],uStage; uniform vec3 uGnd;
vec4 kUB=vec4(0.); float kUD=1.,kDz=0.,kUW=0.,kDo=1.; vec3 kVN=vec3(0.);
bool kGrp(vec3 p,out float st){ st=0.; if(p.y>11.4) return false;
${KGR.map((g, i) => ` if(p.x>${gf(g.x0)}&&p.x<${gf(g.x1)}&&p.z>${gf(g.z0)}&&p.z<${gf(g.z1)}){ float i=floor((p.x-(${gf(g.x0)}))/${gf(g.w)}); kUB=vec4(${gf(g.x0)}+i*${gf(g.w)},${gf(g.z0)},${gf(g.x0)}+i*${gf(g.w)}+${gf(g.w)},${gf(g.z1)}); kUD=${gf(g.d)}; int j=int(i+.5); kDo=uDoorO[${g.ix.every((v, k) => v === g.ix[0] + k) ? g.ix[0] + '+j' : g.ix[0] + '-j'}]; st=smoothstep(uRoofS[${i}]-.02,uRoofS[${i}],uStage); return true; }`).join('\n')}
 return false; }
// kUW: 1 = titik ini di dalam gudang beratap (memakai GI analitik)
void kUnit(vec3 p,vec3 n){ vec3 q=p+n*.3; float st; if(uUnitK<.5||!kGrp(q,st)) return; kDz=kUD>0.?kUB.y:kUB.w; float cx=.5*(kUB.x+kUB.z); float s=(q.z-kDz)*kUD; float dm=step(abs(q.x-cx),2.7*kDo)*step(q.y,6.1); kUW=max(step(q.y,${RR}-${SLP}*abs(q.x-cx)),step(p.y,${gf(PP.rTopRidge + .128)}-${SLP}*abs(p.x-cx)))*st*mix(1.,smoothstep(-.2,4.,s),dm); if(abs(kUB.x-(${gf(F.x0)}))<1.&&abs(kUB.y-(${gf(F.z0)}))<1.) kUW*=1.-uGiK; }
// sinar r dari p keluar lewat bukaan pintu 5x6 m?
float kDoorHit(vec3 p,vec3 r,float so){ float t=(kDz-p.z)/(abs(r.z)<1e-4?1e-4:r.z); if(t<=0.) return 0.; vec3 h=p+r*t; vec2 a=smoothstep(vec2(-so),vec2(so),vec2(2.5*kDo-abs(h.x-.5*(kUB.x+kUB.z)),3.-abs(h.y-3.)))*step(.02,kDo); return a.x*a.y; }
// iradiansi dalam unit: langit & halaman lewat pintu + highbay 2 baris @6 m + pantulan
vec3 kInE(vec3 p,vec3 n,float lp){ float cx=.5*(kUB.x+kUB.z); vec3 D=vec3(cx,3.,kDz)-p; float d2=dot(D,D); vec3 L=D/sqrt(max(d2,.01)); float s=abs(D.z); float om=min(30.*abs(L.z)/(d2+5.),1.7); vec3 Lo=(uFogCol*.55+uGnd*.9)*kDo; vec3 e=Lo*(om*max(dot(n,L)*.9+.1,0.)+.24*exp(-s/20.)+.05)+(uFogCol*.55+uGnd*.9)*.04;
 float lx=abs(abs(p.x-cx)-5.75),lz=6.*abs(fract((p.z-kUB.y)/6.)-.5),hs=6.1-p.y; float we=min(min(p.x-kUB.x,kUB.z-p.x),min(p.z-kUB.y,kUB.w-p.z)); float ed=.62+.38*smoothstep(-.5,5.,we);
 float up=.72*ed*(.52+.95*exp(-(lx*lx+lz*lz)/9.))*smoothstep(-.2,1.,hs), sd=.36*smoothstep(-.7,2.6,hs)*(.66+.75*exp(-lz*lz/4.)*smoothstep(0.,3.,hs)), dn=.12; float a=abs(n.y); float l=mix(sd,n.y>0.?up:dn,a*a)+.05;
 return e+vec3(1.,.955,.88)*l*lp*1.05; }
`;
const KSAWAH = !KO ? '' : `
#ifdef K_GRASS
uniform sampler2D tCtx; vec2 kGN=vec2(0.);
float kH(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
// petak sawah prosedural: blok berarah beda, petak bata, pematang, larikan, isi per petak
vec3 kSawah(vec2 p,float fw,inout float ro){ vec2 w=p+(texture2D(uNoise,p*.0011).rg-.5)*24.; vec2 B=floor(w/238.); float h=kH(B); float an=.069+(floor(h*3.)-1.)*.4+(h-.5)*.2; float ca=cos(an),sa=sin(an); vec2 q=vec2(ca*w.x+sa*w.y,ca*w.y-sa*w.x);
 float L=44.+h*22.,W=16.+fract(h*7.3)*10.; float row=floor(q.y/L); q.x+=kH(vec2(row,B.x+B.y*7.))*W; vec2 c=vec2(floor(q.x/W),row),f=vec2(fract(q.x/W)*W,fract(q.y/L)*L); float t2=kH(c*1.7+B*3.1+9.); if(t2>.55){ L*=.5; c.y+=.37*floor(f.y/L); f.y=mod(f.y,L); }
 float t=kH(c+B*13.7),t3=fract(t*17.3); float ex=min(f.x,W-f.x),ey=min(f.y,L-f.y),e=min(ex,ey); float nd=texture2D(uNoise,p*.017+t).g,nf=texture2D(uNoise,p*.21).b;
 float g1=smoothstep(.0,.02,t)*(1.-smoothstep(.40,.41,t)); vec3 a; float veg=1.;
 if(t<.40) a=mix(vec3(.070,.118,.022),vec3(.112,.165,.034),t3); else if(t<.56) a=mix(vec3(.150,.165,.045),vec3(.265,.215,.066),t3); else if(t<.80){ a=mix(vec3(.205,.158,.082),vec3(.265,.215,.125),t3); veg=.45; } else if(t<.855){ a=vec3(.085,.066,.042); veg=.2; ro=mix(.22,.6,smoothstep(.4,.6,nd)); a=mix(a,vec3(.07,.10,.028),smoothstep(.45,.6,nf)*.6); } else a=mix(vec3(.058,.092,.022),vec3(.088,.118,.03),t3);
 a*=.72+.42*nd+.24*nf; float fr=1.-smoothstep(.05,.18,fw); a*=1.-.38*veg*fr*(.5+.5*cos(f.x*22.4+nf*2.)); a*=1.-.10*veg*(1.-smoothstep(.4,2.2,fw))*(.5+.5*cos(f.x*3.1)); 
 float aa=max(fw,.10),cov=min(1.,1.1/max(aa,.01)); float sh=(1.-smoothstep(.45,1.0+aa,e))*cov; a*=1.-.42*veg*sh; float bu=(1.-smoothstep(.36,.36+aa,e))*min(1.,.8/aa); vec3 bc=mix(vec3(.118,.130,.040),vec3(.20,.155,.09),smoothstep(.45,.7,nf)); a=mix(a,bc,bu*.92); ro=mix(ro,.95,bu);
 { float fl=smoothstep(.75,.40,e)*smoothstep(.02,.3,e)*(1.-smoothstep(.3,1.2,fw)); vec2 gx=ex<ey?vec2(f.x<W*.5?1.:-1.,0.):vec2(0.,f.y<L*.5?1.:-1.); kGN=vec2(ca*gx.x-sa*gx.y,sa*gx.x+ca*gx.y)*fl*.7; }
 vec2 g=fract(w/238.)*238.; float eb=min(min(g.x,238.-g.x),min(g.y,238.-g.y)); float ln=(1.-smoothstep(1.3,1.3+max(fw,.5),eb+nf*.6))*min(1.,3./max(fw,.01)); a=mix(a,mix(vec3(.19,.145,.09),vec3(.11,.125,.045),smoothstep(.5,1.4,eb)),ln);
 return mix(a,vec3(.135,.138,.052)*(.8+.4*nd),smoothstep(6.,26.,fw)); }
#endif
`;
const GI = { glsl: '', uniforms: {}, on: false }; export const setGI = (g) => Object.assign(GI, g, { on: true });
{ // noise tileable 256
  const n = 256, d = new Uint8Array(n * n * 4); const rnd = (s) => { let x = s; return () => (x = (x * 16807) % 2147483647) / 2147483647; }; const r = rnd(7);
  for (let c = 0; c < 4; c++) { const acc = new Float32Array(n * n); let amp = 1, tot = 0; for (let o = 4; o <= 64; o *= 2) { const g = Array.from({ length: o * o }, r); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const fx = x / n * o, fy = y / n * o, x0 = fx | 0, y0 = fy | 0, tx = fx - x0, ty = fy - y0, sx = tx * tx * (3 - 2 * tx), sy = ty * ty * (3 - 2 * ty); const a = g[y0 * o + x0], b = g[y0 * o + (x0 + 1) % o], e = g[((y0 + 1) % o) * o + x0], f = g[((y0 + 1) % o) * o + (x0 + 1) % o]; acc[y * n + x] += amp * ((a + (b - a) * sx) * (1 - sy) + (e + (f - e) * sx) * sy); } tot += amp; amp *= .55; } for (let i = 0; i < n * n; i++) d[i * 4 + c] = Math.max(0, Math.min(255, ((acc[i] / tot - .5) * 1.9 + .5) * 255)); }
  const t = new THREE.DataTexture(d, n, n); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; U.uNoise.value = t;
}
const VPARS = (KO ? '#define KOMV\n' : '') + /* glsl */`
uniform float uTime,uStage,uWind,uRain; uniform vec4 uClipA,uClipB; varying vec3 vWP;
#ifdef K_ID
 uniform sampler2D uIdT; attribute float aId; attribute vec3 aAnim; attribute vec4 aFn; flat varying vec4 vSt; varying vec3 vFn; flat varying float vBase;
 float kEase(float x){x=1.-x;return 1.-x*x*x;}
#endif
#ifdef K_UV
 varying vec2 vUvM;
#endif
#ifdef K_LEAF
 attribute vec4 aVC; varying vec4 vLeaf;
#endif
#ifdef K_LM
 attribute vec2 aLm; varying vec2 vLm;
#endif
#ifdef K_TINT
 attribute vec3 aTint; varying vec3 vTint;
#endif
`;
const VMAIN = /* glsl */`
#ifdef K_ID
 { vBase=aAnim.z; vFn=mat3(modelMatrix)*aFn.xyz; int iid=int(aId+.5); vSt=texelFetch(uIdT,ivec2(iid&255,iid>>8),0); float kr=floor(aAnim.y+.5),kq=abs(aAnim.y-kr),kD=kq>.0004?kq:.035; float p=aAnim.x<0.&&kr<2.5?1.:clamp((uStage-aAnim.x)/kD,0.,1.); float e=kEase(p);
   if(kr>5.5){ if(p<=0.||vSt.a>.998) transformed=vec3(0.,-60.,0.); else if(p<1.){ if(kr>8.5){ float kl=aAnim.z+p*14.; if(transformed.y>kl){ if(abs(aFn.y)>.5) transformed=vec3(0.,-60.,0.); else transformed.y=kl; } } else if(kr>7.5) transformed.z=max(transformed.z,-aAnim.z-p*${LEGACY ? '31.' : gf(F.l + 1)}); else if(kr>6.5) transformed.y=min(transformed.y,aAnim.z+floor(p*${LEGACY ? '25.' : gf(Math.round(PP.brick / .25))}+1.)*.25); } }
   else if(kr>2.5){ if(kr>4.5){ if(p<=0.||uStage>=aAnim.z||vSt.a>.998) transformed=vec3(0.,-60.,0.); else if(p<1.) transformed.y+=(1.-e)*2.2; } else { if(p>=1.||vSt.a>.998) transformed=vec3(0.,-60.,0.); else if(p>0.){ if(kr<3.5) transformed.y=mix(transformed.y,aAnim.z,e); else transformed.y+=e*e*14.; } } }
   else if(p<=0.||vSt.a>.998) transformed=vec3(0.,-60.,0.);
   else if(p<1.){ if(kr<.5) transformed.y=mix(aAnim.z,transformed.y,e); else if(kr<1.5) transformed.y+=(1.-e)*9.; else transformed.y+=(1.-e)*2.2; } }
#endif
#ifdef K_UV
 vUvM=uv;
#endif
#ifdef K_LM
 vLm=aLm;
#endif
#ifdef K_TINT
 vTint=aTint;
#endif
 vec4 kW=vec4(transformed,1.);
#ifdef USE_INSTANCING
 kW=instanceMatrix*kW;
#endif
 kW=modelMatrix*kW;
#ifdef K_LEAF
 vLeaf=aVC;
 #if defined(USE_INSTANCING)&&defined(KOMV)
 vLeaf.a=fract(sin(dot(floor(instanceMatrix[3].xz*8.),vec2(12.9898,78.233)))*43758.5453);
 #endif
 { float ph=dot(kW.xz,vec2(.11,.07)); float g=.6+.4*sin(uTime*.6+ph); float w=aVC.r*aVC.r*uWind*g; vec3 d=vec3(sin(uTime*1.3+ph*3.)+.4*sin(uTime*3.1+aVC.g*9.),.25*sin(uTime*2.2+aVC.g*12.),cos(uTime*1.1+ph*2.)+.4*cos(uTime*2.7+aVC.g*8.))*.16*w; d+=vec3(sin(uTime*7.+aVC.g*40.),cos(uTime*8.+aVC.g*31.),sin(uTime*6.+aVC.g*23.))*.012*uWind*aVC.r; kW.xyz+=d; 
  #ifdef USE_INSTANCING
   transformed+=(inverse(mat3(modelMatrix)*mat3(instanceMatrix))*d);
  #else
   transformed+=inverse(mat3(modelMatrix))*d;
  #endif
 }
#endif
 vWP=kW.xyz;
`;
const CLIP = /* glsl */`
#ifdef K_GRASS
 if(uStage<-.001&&vWP.x>26.45&&vWP.x<38.15&&vWP.z>21.15&&vWP.z<51.85) discard;
 if(uStage>-.0005&&uStage<1.5&&${GL.grass}) discard;
#endif
#if defined(K_TINT)&&!defined(K_ROAD)&&!defined(K_FLATC)
 if(uSec>.5&&dot(uClipA.xyz,vWP)>uClipA.w-30.) discard;
#endif
if(dot(uClipA.xyz,vWP)>uClipA.w||dot(uClipB.xyz,vWP)>uClipB.w) discard;`;
const FPARS = (KO ? '#define KOM\n' : '') + /* glsl */`
#if (defined(K_GRASS)||defined(K_GROUND))&&!defined(KOM)
 uniform float uStage;
#endif
uniform float uTime,uSec,uCapK,uDlm,uWet,uRain,uDry,uFogD,uCloud,uHiK,uNight,uMaket; uniform vec4 uClipA,uClipB; uniform vec3 uSunDir,uSunCol,uFogCol,uFogSun; uniform sampler2D uNoise; varying vec3 vWP;
${KGLSL}
#ifdef K_ID
 flat varying vec4 vSt; varying vec3 vFn; flat varying float vBase;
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
 uniform sampler2D tC,tN,tO; uniform vec3 uAvg,uTint; uniform vec4 uSf; uniform vec4 uSg; // uSf: 1/m, kontras, rough, mean rough ; uSg: normal, kotor, makro, porositas
#endif
#if defined(KPJU)&&!defined(K_GROUND)
 #define KL 30
 uniform vec4 uLampP[KL]; uniform vec3 uLampC[KL];
#endif
#ifdef K_GROUND
 #define KL 30
 uniform float uRefl; uniform sampler2D tRefl; uniform mat4 uReflM;
 uniform vec4 uLampP[KL]; uniform vec3 uLampC[KL]; int kRegion(vec3 p){ ${GL.reg} }
#endif
#ifdef K_LM
 varying vec2 vLm; uniform sampler2D tLE,tLA; uniform float uLmK;
#endif
#ifdef K_PR
 uniform samplerCube tPr; uniform float uPrK; uniform vec3 uPrC,uPrA,uPrB;
#endif
#ifdef K_LANTAI
 uniform float uRefl,uReflY; uniform sampler2D tRefl; uniform mat4 uReflM;
#endif
#if defined(KOM)&&defined(K_ID)
 uniform vec3 uDlA,uDlB;
#endif
uniform vec4 uCap; // rgb warna potongan, a jenis arsir
float kAO=1.; float kSkyV=1.; float kPud=0.; float kMask=1.;
vec3 kNormal(vec3 N,vec3 m,vec2 uvv){ vec3 p0=dFdx(vWP),p1=dFdy(vWP); vec2 t0=dFdx(uvv),t1=dFdy(uvv); vec3 wn=normalize((vec4(N,0.)*viewMatrix).xyz); vec3 a=cross(p1,wn),b=cross(wn,p0); vec3 T=a*t0.x+b*t1.x,Bt=a*t0.y+b*t1.y; float d=max(dot(T,T),dot(Bt,Bt)); float s=d==0.?0.:inversesqrt(d); vec3 r=normalize(T*s*m.x+Bt*s*m.y+wn*m.z); return normalize((viewMatrix*vec4(r,0.)).xyz); }
float kRipple(vec2 p,out vec2 g){ g=vec2(0.); for(int i=0;i<2;i++){ vec2 q=p*(i==0?2.3:3.7)+float(i)*7.3; vec2 c=floor(q),f=fract(q)-.5; float h=fract(sin(dot(c,vec2(12.98,78.23)))*43758.5); vec2 o=(vec2(h,fract(h*57.))-.5)*.5; float t=fract(uTime*(.8+h*.5)+h*9.); vec2 d=f-o; float r=length(d); float w=sin((r-t*.45)*55.)*smoothstep(.09,0.,abs(r-t*.45))*(1.-t); g+=d/max(r,.01)*w; } return 0.; }
${KO ? `vec3 kFog(vec3 c){ vec3 v=vWP-cameraPosition; float d=length(v); v/=d; float h=exp(-max(0.,.5*(vWP.y+cameraPosition.y))*.0035); float f=1.-exp(-pow(d*uFogD*h,1.3)); f=max(f,smoothstep(900.,2330.,d)*.985); vec3 fc=mix(uFogCol*vec3(.86,.97,1.14),uFogSun,pow(max(dot(v,uSunDir),0.),5.)*.6); return mix(c,fc,f*(1.-uMaket)); }` + KSAWAH : `vec3 kFog(vec3 c){ vec3 v=vWP-cameraPosition; float d=length(v); v/=d; float h=exp(-max(0.,min(vWP.y,cameraPosition.y))*.012); float f=1.-exp(-pow(d*uFogD*h,1.25)); vec3 fc=mix(uFogCol,uFogSun,pow(max(dot(v,uSunDir),0.),6.)*.75); return mix(c,fc,f*(1.-uMaket)); }`}
${'//GI'}
`;
const giFallback = `uniform vec3 uSunColor; uniform float uLampOn; vec4 giCoord(vec3 p,vec3 n){return vec4(0.);} vec4 giSkyRaw(vec4 t){return vec4(0.);} float giSkyEval(vec4 s,float w,vec3 n){return 1.;} vec3 giSunT(vec4 t,vec3 n){return vec3(.02)*(1.-n.y);} vec3 giLampT(vec4 t,vec3 n){return vec3(0.);}`;
const SURF = /* glsl */`
#ifdef K_SURF
 { vec2 uvv=vUvM*uSf.x; vec3 c=texture2D(tC,uvv).rgb; vec3 o=texture2D(tO,uvv).rgb;
  #ifdef K_GROUND
   vec2 uv2=mat2(.8,.6,-.6,.8)*vUvM*uSf.x*.31+.37; float bl=smoothstep(.35,.65,texture2D(uNoise,vWP.xz*.021).r); vec3 c2=texture2D(tC,uv2*2.1).rgb; c=mix(c,c2,bl); o=mix(o,texture2D(tO,uv2*2.1).rgb,bl);
  #endif
  vec3 wn0=normalize((vec4(normalize(vNormal),0.)*viewMatrix).xyz); vec2 mp=abs(wn0.y)>.6?vWP.xz:vec2(vWP.x+vWP.z,vWP.y*.6);
  vec4 nz=texture2D(uNoise,mp*.037), nf=texture2D(uNoise,mp*.23+.3);
  vec3 al=uTint*mix(vec3(1.),c/max(uAvg,vec3(.02)),uSf.y); al*=1.+(nz.r-.5)*.5*uSg.z+(nf.g-.5)*.22*uSg.z;
  #ifdef K_TINT
   #ifndef K_ROAD
   al*=vTint;
   #endif
  #endif
  float ro=clamp(o.g/max(uSf.w,.05)*uSf.z+(nz.b-.5)*.16*uSg.z,.04,1.); kAO=mix(1.,o.r,.8);
  #ifdef K_LM
   kAO=mix(1.,o.r,.5*uSf.y);
  #endif
  #ifdef K_WALL
   { float spl=exp(-max(vWP.y,0.)*2.2)*(.55+.9*nf.b); float stk=smoothstep(.52,.9,texture2D(uNoise,vec2((vWP.x+vWP.z)*.42,vWP.y*.018)).g)*smoothstep(6.2,3.,vWP.y)*.0+smoothstep(.5,.95,texture2D(uNoise,vec2((vWP.x+vWP.z)*.55,vWP.y*.02+.4)).a)*smoothstep(1.5,6.,vWP.y); float dirt=clamp(spl*.75+stk*.5,0.,1.)*uSg.y; al=mix(al,al*vec3(.52,.46,.38),dirt); ro=mix(ro,.92,dirt*.6); }
  #endif
  #ifdef K_METAL
   { vec2 sq=abs(wn0.y)>.5?vec2(vUvM.x*.37,vUvM.y*.021):vec2((vWP.x+vWP.z)*.5,vWP.y*.03); float st=smoothstep(.45,.95,texture2D(uNoise,sq).g*.7+nz.b*.4); al=mix(al,al*vec3(.62,.58,.54),st*uSg.y); ro=clamp(ro+st*uSg.y*.25,.05,1.); }
  #endif
  #if defined(KOM)&&defined(K_SHEET)
   { float kf=smoothstep(.02,.16,length(fwidth(vWP))); float pn=fract(sin(floor(vUvM.x/.98)*12.9898+floor(vUvM.y/6.)*3.7)*43758.5453); al*=.93+.11*pn+.05*kf*(nz.g-.5); ro=clamp(ro+.10*kf+(pn-.5)*.07,.05,1.); }
  #endif
  #ifdef K_RUST
   { float ht=vWP.y; float u=vUvM.x; float n1=texture2D(uNoise,vec2(u*1.15,ht*.028)).g, n2=texture2D(uNoise,vec2(u*4.3,ht*.11)+.21).b, n3=texture2D(uNoise,vec2(u*.6,ht*.6)+.53).r;
     float sk=smoothstep(.56,.9,n1*.68+n2*.32); float c=fract((ht-.55)/1.571); float st=sk*exp(-(1.-c)*1.6)*(.55+.45*n3);
     float pat=smoothstep(.6,.76,texture2D(uNoise,vec2(u*.17,ht*.11)+.7).r*.62+n2*.2+n3*.18)*smoothstep(3.5,8.5,ht); float bs=smoothstep(1.7,.6,ht)*(.45+.55*n2);
     float r=clamp(st*1.15+pat*.95+bs*.7,0.,1.)*uSg.y; vec3 rc=mix(vec3(.42,.16,.05),vec3(.2,.08,.03),n3)*(.8+.4*nf.b); al=mix(al,rc,r); ro=mix(ro,.88,r); }
  #endif
  #ifdef K_PEEL
   { vec2 q=vec2(vWP.x+vWP.z,vWP.y); float pn=texture2D(uNoise,q*.21).g*.65+texture2D(uNoise,q*.9+.37).b*.35; float b=smoothstep(.5,.535,pn); al=mix(al,vec3(.24,.42,.62)*(.85+.3*nz.r),b*uSg.y); ro=mix(ro,.62,b*uSg.y); }
  #endif
  #ifdef K_FLOOR
   { vec2 j=abs(fract((vWP.xz-vec2(${GL.o}))/vec2(5.25,6.))-.5)*vec2(5.25,6.); float jt=smoothstep(.012,.004,min(j.x<.1?abs(j.x):1.,j.y<.1?abs(j.y):1.)); jt=max(smoothstep(.006,.002,abs(fract((vWP.x-${GL.ox})/5.25+.5)-.5)*5.25),smoothstep(.006,.002,abs(fract((vWP.z-${GL.oz})/6.+.5)-.5)*6.)); al*=1.-jt*.6; float tr=smoothstep(.55,.8,texture2D(uNoise,vec2(vWP.x*.19,vWP.z*.013)).r)*.22; al*=1.-tr; ro=clamp(ro+tr*.4+jt*.4,.05,1.); }
  #endif
  #ifdef K_WIN
   if(abs(wn0.y)<.4){ vec2 w=vec2(dot(vWP.xz,vec2(wn0.z,-wn0.x)),vWP.y); vec2 wc=floor(w/vec2(2.6,3.)); float sel=fract(sin(dot(wc,vec2(12.9898,78.233))+floor(wn0.x*2.5+.5)*3.1)*43758.5453); vec2 f=vec2(fract(w.x/2.6)*2.6-1.3,mod(w.y,3.)-1.55); float win=step(abs(f.x),.5)*step(abs(f.y),.55)*step(.55,sel); float fr=win*(1.-step(abs(f.x),.49)*step(abs(f.y),.54)); al=mix(al,vec3(.03,.04,.045),win*(1.-fr)); al=mix(al,vec3(.6),fr); ro=mix(ro,.12,win*(1.-fr)); kWinE=win*(1.-fr)*step(.74,sel); }
  #endif
  #ifdef K_ROAD
   { float ax=abs(vUvM.x); float hw=vTint.r; float lane=smoothstep(.07,.05,ax)*step(.5,fract(vUvM.y/6.))*step(3.4,hw)*vTint.g; float ed=smoothstep(.07,.05,abs(ax-hw+.35))*step(3.6,hw)*vTint.g; float wr=texture2D(uNoise,vUvM*vec2(.3,.05)).g; float mkk=max(lane,ed)*smoothstep(.25,.5,wr); al=uTint*mix(vec3(1.),c/max(uAvg,vec3(.02)),uSf.y)*(1.+(nz.r-.5)*.5); float tr=exp(-pow((ax-hw*.5)/.8,2.))*.16; al*=1.-tr; al=mix(al,vec3(.55),mkk*.8); float de=smoothstep(hw-.9,hw,ax+ (nf.r-.5)*1.2); al=mix(al,vec3(.16,.125,.085),de*.8); ro=mix(ro,.95,de); }
  #endif
  #ifdef K_GRASS
   #ifdef KOM
   { vec4 cm=texture2D(tCtx,(vWP.xz-vec2(-26.,0.))/2048.+.5); float fw=length(fwidth(vWP.xz)); float dt=1.-smoothstep(25.,140.,length(vWP-cameraPosition)); vec3 tx=mix(vec3(1.),c/max(uAvg,vec3(.02)),.75*dt+.12); float rs=.95; vec3 sw=kSawah(vWP.xz,fw,rs)*tx; sw=mix(sw,sw*vec3(.86,1.06,.9),1.-uDry);
     float vm=smoothstep(.22,.62,cm.r+(nf.g-.5)*.34); vec3 yd=mix(vec3(.098,.118,.038),vec3(.225,.165,.098),smoothstep(.42,.66,nz.g*.6+nf.b*.4))*(.8+.4*nf.r)*tx; vec3 lw=vec3(.082,.108,.036)*(.72+.56*nz.r)*mix(vec3(1.),vec3(1.28,1.05,.72),uDry*.5*smoothstep(.35,.7,nz.a))*tx; al=mix(sw,yd,vm); rs=mix(rs,.95,vm); al=mix(al,lw,cm.b); ro=mix(rs,.95,cm.b); kGN*=(1.-vm)*(1.-cm.b); }
   #else
   al=mix(al,al*vec3(1.35,1.02,.55)*1.05,uDry*.62*smoothstep(.2,.75,nz.a+.12)); 
   #endif
  #endif
  diffuseColor.rgb=al; kSurfR=ro; }
#elif defined(K_TINT)
 diffuseColor.rgb*=vTint;
#endif
#ifdef K_LEAF
 #ifdef KOM
 { float st; if(uUnitK>.5&&uSec<.5&&kGrp(vWP,st)&&st>.5){ float cx=.5*(kUB.x+kUB.z); if(vWP.y<${RR}-${SLP}*abs(vWP.x-cx)) discard; } }
 #endif
 { float r=vLeaf.g; vec3 l=diffuseColor.rgb*uLeafTint; l*=.72+.5*r; l=mix(l,l*vec3(1.28,1.05,.6),uDry*.35*r); diffuseColor.rgb=l; kAO=mix(.35,1.,vLeaf.b); 
  #ifdef KOM
   float h=vLeaf.a,h2=fract(h*7.31); float lm=dot(l,vec3(.3,.6,.1)); l=mix(vec3(lm),l,uLeafSat); l*=mix(vec3(.80,.86,.74),vec3(1.16,1.0,.78),h)*(.78+.40*h2); l*=mix(.55,1.08,smoothstep(-.7,.75,(vec4(normalize(vNormal),0.)*viewMatrix).y)); diffuseColor.rgb=l;
  #endif
 }
#endif
`;
const ROUGH = /* glsl */`
#ifdef K_SURF
 roughnessFactor=kSurfR;
#endif
 vec3 kWN=normalize((vec4(normalize(vNormal)*(gl_FrontFacing?1.:-1.),0.)*viewMatrix).xyz);
 kFace=gl_FrontFacing?1.:-1.;
 #ifdef K_LEAF
 kFace=1.; kWN=normalize((vec4(normalize(vNormal),0.)*viewMatrix).xyz);
 #endif
 vec3 kGP=vWP;
${KO ? ` #if defined(K_ID)&&defined(K_SHEET)
 { vec3 b=kWN; if(abs(vFn.y)>.05||abs(vFn.x)>abs(vFn.z)) b.z=0.; else b.x=0.; if(dot(b,b)>.002) kWN=normalize(mix(kWN,normalize(b),smoothstep(.02,.07,length(fwidth(vWP))))); } // cahaya sekitar ikut bidang rata dari jauh
 #endif
` : ''} #ifdef K_ID
  if(vBase>8.9){
   #ifdef K_SHEET
    ${KO ? '{ vec3 b=vFn; if(abs(b.y)>.05||abs(b.x)>abs(b.z)) b.z*=.02; else b.x*=.02; kGP+=normalize(b)*.55; }' : 'kGP+=normalize(vFn)*.55;'}
   #else
    kGP.y-=.55;
   #endif
  }
 #endif
${KO ? '\n#ifdef K_ID\n kUnit(vWP,vFn*kFace);\n#else\n kUnit(vWP,kWN);\n#endif\n' : ''} kGT=giCoord(kGP,kWN); kGS=giSkyRaw(kGT); { float sv=kSkyE(vec3(0.,1.,0.)); kExp=smoothstep(.42,.75,sv); float w=uWet*kExp;
   #ifdef K_LEAF
    roughnessFactor=mix(roughnessFactor,.3,w); diffuseColor.rgb*=mix(1.,.78,w);
   #else
   if(w>.001){ float up=smoothstep(.75,.98,kWN.y); float por=
    #ifdef K_SURF
     uSg.w;
    #else
     .35;
    #endif
    diffuseColor.rgb*=mix(1.,mix(1.,.36,por),w); roughnessFactor=mix(roughnessFactor,max(.12,roughnessFactor*.42),w*(.55+.45*up));
    #ifdef K_GROUND
     float pn=texture2D(uNoise,vWP.xz*.055).r*.62+texture2D(uNoise,vWP.xz*.31).g*.38; kPud=smoothstep(.50,.60,pn)*up*w; roughnessFactor=mix(roughnessFactor,.035,kPud); diffuseColor.rgb*=mix(1.,.62,kPud);
    #endif
   }
   #endif
 }
`;
const NORM = /* glsl */`
#ifdef K_ID
 { float ft=length(fwidth(vWP)); normal=normalize(mix(normal,normalize((viewMatrix*vec4(vFn*kFace,0.)).xyz),smoothstep(${KO ? '.018,.075' : '.035,.11'},ft))); }
#endif${KO ? `
#if defined(K_ID)&&defined(K_SHEET)
 { // rusuk seng lebih kecil dari ±2 piksel: pakai normal rata bidangnya (atap/dinding) supaya tidak moiré
  float ft=length(fwidth(vWP)); vec3 a=vFn*kFace,b=a; if(abs(a.y)>.05) b.z=0.; else if(abs(a.x)>abs(a.z)) b.z=0.; else b.x=0.;
  if(dot(b,b)>.002){ float k=smoothstep(.02,.07,ft); vec3 q=normalize((viewMatrix*vec4(normalize(b),0.)).xyz); normal=normalize(mix(normal,q,k)); nonPerturbedNormal=normalize(mix(nonPerturbedNormal,q,k)); } }
#endif
 kVN=normalize(normal);` : ''}
#ifdef K_SURF
 { vec3 m=texture2D(tN,vUvM*uSf.x).xyz*2.-1.; m.xy*=uSg.x*(1.-kPud); 
  #ifdef K_CORR
   { float fd=1.-smoothstep(25.,90.,length(vWP-cameraPosition)); m.x+=cos(vUvM.x*25.133)*.5*fd; }
  #endif
  normal=kNormal(normal,m,vUvM); }
#endif
#if defined(KOM)&&defined(K_GRASS)
 normal=normalize(normal+(viewMatrix*vec4(kGN.x,0.,kGN.y,0.)).xyz);
#endif
#ifndef K_LEAF
 if(uRain>.01&&kWN.y>.7&&kExp>.3){ vec2 g; kRipple(vWP.xz,g); normal=normalize(normal+(viewMatrix*vec4(g.x,0.,g.y,0.)).xyz*.22*uRain*kExp*(.3+.7*kPud)); }
#endif
`;
const LITE = /* glsl */`
 { vec3 wN=normalize((vec4(geometryNormal,0.)*viewMatrix).xyz); vec3 wV=normalize(cameraPosition-vWP); float a2=kAO; float sk=kSkyE(wN); vec3 gE=uSunColor*giSunT(kGT,wN);
   #ifdef K_LM
    { float la=texture2D(tLA,vLm).r; vec3 le=texture2D(tLE,vLm).rgb; la=mix(1.,la,uLmK); a2*=la; gE+=uLampOn*mix(giLampT(kGT,wN),le*le*4./max(la,.12),uLmK); }
   #else
    #ifdef K_PR
    if(uLampOn>0.) gE+=uLampOn*(giLampT(kGT,wN)*.8+giLampT(kGT,vec3(0.,1.,0.))*.09+giLampT(kGT,-wN)*.06);
    #else
    if(uLampOn>0.) gE+=uLampOn*giLampT(kGT,wN);
    #endif
   #endif
   #ifdef KOM
    if(kUW>.001) gE=mix(gE,kInE(vWP,wN,uLampOn),kUW);
   #endif
   #ifdef KPJU
    if(uNight>.01&&kUW<.5) for(int i=0;i<KL;i++){ vec4 l=uLampP[i]; if(l.w<2.5||l.w>4.5) continue; vec3 L=l.xyz-vWP; float d2=dot(L,L); if(d2>2500.) continue; L*=inversesqrt(d2); gE+=uLampC[i]*(max(dot(wN,L),0.)*max(L.y,0.)*uNight*uLampOn*(l.w>3.5?1.:.5)/(d2+1.)); }
   #endif
   #if defined(KOM)&&defined(K_ID)
    { vec3 b0=step(uDlA,vWP)*step(vWP,uDlB); gE+=uLampOn*vec3(.40,.385,.36)*(.75+.25*wN.y)*b0.x*b0.y*b0.z*smoothstep(-.35,.15,dot(wV,wN)); } // sisi dalam fasad ikut lampu ruangan
   #endif
   iblIrradiance*=sk*a2; irradiance*=sk*a2; irradiance+=gE*a2; vec3 rf=normalize(mix(reflect(-wV,wN),wN,roughnessFactor*roughnessFactor)); float so=kSkyE(rf); so*=mix(smoothstep(0.,.6,so),1.,roughnessFactor);
   #ifdef KOM
    if(kUW>.001) so=mix(so,.03+.97*kDoorHit(vWP,rf,.12+roughnessFactor*2.4),kUW);
    #ifdef K_GLASS
     so=mix(max(so,.72),so,kUW);
    #endif
   #endif
   float nv=clamp(dot(geometryNormal,geometryViewDir),0.,1.); float sa=clamp(pow(nv+a2,exp2(-16.*roughnessFactor-1.))-1.+a2,0.,1.); radiance=(radiance*so+gE*RECIPROCAL_PI*.6)*sa;
  #ifdef K_PR
   if(uPrK>.001){ vec3 b0=smoothstep(vec3(-.25),vec3(-.02),vWP-uPrA)*smoothstep(vec3(-.25),vec3(-.02),uPrB-vWP); float w=uPrK*b0.x*b0.y*b0.z; if(w>.001){ vec3 iv=1./(rf+vec3(1e-5)); vec3 tm=max((uPrA-vWP)*iv,(uPrB-vWP)*iv); float t=max(min(tm.x,min(tm.y,tm.z)),0.); vec3 d=vWP+rf*t-uPrC; radiance=mix(radiance,min(textureLod(tPr,d,min(roughnessFactor*8.5,6.)).rgb,vec3(40.))*sa,w); } }
  #endif
  #ifdef K_LANTAI
   if(uRefl>.5&&wN.y>.7&&abs(vWP.y-uReflY)<.06){ vec4 rc=uReflM*vec4(vWP,1.); vec2 ru=rc.xy/rc.w+(wN.xz)*vec2(.05,.08); if(abs(ru.x-.5)<.5&&abs(ru.y-.5)<.5) radiance=mix(radiance,min(textureLod(tRefl,ru,clamp(roughnessFactor*13.,0.,5.)).rgb,vec3(30.))*sa,1.-smoothstep(.3,.55,roughnessFactor)); }
  #endif
  #ifdef K_GROUND
   if(uRefl>.5){ vec4 rc=uReflM*vec4(vWP,1.); vec2 ru=rc.xy/rc.w+wN.xz*vec2(.05,.09)*(1.-kPud*.6); float fk=uWet*kExp*max(kPud*.96,.42*smoothstep(.62,.2,roughnessFactor));
    #ifdef K_FLOOR
     fk=max(fk,.62*(1.-smoothstep(.25,.75,roughnessFactor)));
    #endif
    float ld=clamp(roughnessFactor*11.,0.,5.); vec3 rr=min(textureLod(tRefl,ru,ld).rgb,vec3(30.)); if(abs(ru.x-.5)<.5&&abs(ru.y-.5)<.5) radiance=mix(radiance,rr,clamp(fk,0.,1.)); }
   { int rg=kRegion(vWP); float al=max(roughnessFactor*roughnessFactor,.004); float a4=al*al; float fr=.04+.96*pow(1.-nv,5.); vec3 acc=vec3(0.); ${KO ? 'if(rg!=9&&(rg!=3||uNight>.01))' : ''} for(int i=0;i<KL;i++){ vec4 l=uLampP[i]; int lg=int(l.w+.5); if(lg!=rg&&!(lg==4&&rg==3)) continue; vec3 L=l.xyz-vWP; float d2=dot(L,L); L*=inversesqrt(d2); ${KO ? '\n#ifndef KPJU\n' : ''}if(lg==4) irradiance+=uLampC[i]*L.y*L.y*L.y*uNight*uLampOn*a2/d2;${KO ? '\n#endif\n' : ''} vec3 H=normalize(L+wV); float nh=max(dot(wN,H),0.); float dn=nh*nh*(a4-1.)+1.; float D=min(a4/(3.14159*dn*dn),900.); acc+=uLampC[i]*(D*max(L.y,0.)/d2); } radiance+=acc*fr*.25/max(nv,.12)*(uLampOn*(rg==3?uNight:1.))/max(.04+.96*pow(1.-nv,5.),.04); }
  #endif
 }
`;
const OUT = /* glsl */`
 { 
 #ifdef K_ID
  if(vSt.a>.004&&vSt.a<.998){ float fr=pow(1.-abs(dot(normalize(vNormal),normalize(vViewPosition))),2.); float pu=.75+.25*sin(uTime*3.2); outgoingLight=mix(outgoingLight,vSt.rgb*vSt.rgb*uCapK*2.6*(.5+fr*1.2)*pu,vSt.a*uHiK*(.62+.3*fr)); }
 #endif
 outgoingLight+=vec3(1.,.72,.4)*kWinE*uNight*(.25+.5*fract(vWP.y*.33+floor(vWP.x*.13)*.37)); outgoingLight=kFog(outgoingLight); kMask=1.;
 if(uSec>.5&&!gl_FrontFacing&&uCap.a>=0.){ vec4 pl=dot(uClipA.xyz,uClipA.xyz)>.5?uClipA:uClipB; vec3 rd=normalize(vWP-cameraPosition); float tt=(pl.w-dot(pl.xyz,cameraPosition))/dot(pl.xyz,rd); vec3 q=cameraPosition+rd*tt; vec2 h=abs(pl.y)>.5?q.xz:vec2(q.x+q.z,q.y); float l=0.; float aa=fwidth(h.x)+fwidth(h.y);
   if(uCap.a>.5&&uCap.a<1.5){ l=smoothstep(aa,0.,abs(fract((h.x+h.y)*7.)-.5)/7.-.012)*.5; } else if(uCap.a>1.5){ vec2 s=fract(h*vec2(9.,9.)+floor(h.y*9.)*.37)-.5; l=smoothstep(.16,.1,length(s+vec2(sin(floor(h.x*9.)*4.),cos(floor(h.y*9.)*5.))*.2))*.4; }
   outgoingLight=mix(uCap.rgb,vec3(.02),l)*uCapK; 
  #ifdef K_ID
   if(vSt.a>.004&&vSt.a<.998) outgoingLight=mix(outgoingLight,vSt.rgb*vSt.rgb*uCapK,.8*vSt.a);
  #endif
   kMask=0.; }
 }
`;
import { ShaderChunk } from 'three';
ShaderChunk.shadowmap_pars_fragment = ShaderChunk.shadowmap_pars_fragment.replace('sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition', 'kShC( sunShadowMatrix[ cascadeOffset + i ], vSunShadowWorldPosition.xyz, vSunShadowWorldNormal, sunLightShadow.shadowNormalBias, sunLightShadow.shadowMapSize.x )').replace('#if NUM_SUN_LIGHT_SHADOWS > 0', '#if NUM_SUN_LIGHT_SHADOWS > 0\n vec4 kShC( mat4 m, vec3 p, vec3 n, float nb, float sz ){ float tx = 1. / ( 2. * length( vec3( m[0][0], m[1][0], m[2][0] ) ) * sz ); return m * vec4( p + n * tx * nb, 1. ); }');
// kompleks: 2 peta bayangan dipilih menurut cakupan peta (dekat mengikuti fokus kamera, jauh tetap ±260 m), lihat sky.js
if (KO) { const C = ShaderChunk.shadowmap_pars_fragment, a = C.indexOf('vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz'), b = C.indexOf('return shadow;', a); if (a > 0 && b > 0) ShaderChunk.shadowmap_pars_fragment = C.slice(0, a) + `vec3 kP = vSunShadowWorldPosition.xyz, kN = vSunShadowWorldNormal; int kO = shadowIndex * SUN_LIGHT_CASCADES; float sz = sunLightShadow.shadowMapSize.x, shadow = 1.;
 vec4 kA = kShC( sunShadowMatrix[ kO ], kP, kN, sunLightShadow.shadowNormalBias, sz ); vec2 kq = abs( vec2( kA.x * 4. - 1., kA.y * 2. - 1. ) ); float ke = max( kq.x, kq.y );
 if ( ke > .84 ) { vec4 kB = kShC( sunShadowMatrix[ kO + 1 ], kP, kN, sunLightShadow.shadowNormalBias * .72, sz ); vec2 kr = abs( vec2( kB.x * 4. - 3., kB.y * 2. - 1. ) ); float kf = max( kr.x, kr.y ); if ( kf < .99 ) shadow = mix( getShadow( shadowMap, sunLightShadow.shadowMapSize, sunLightShadow.shadowIntensity, sunLightShadow.shadowBias, sunLightShadow.shadowRadius, kB ), 1., smoothstep( .9, .985, kf ) ); }
 if ( ke < .985 ) shadow = mix( getShadow( shadowMap, sunLightShadow.shadowMapSize, sunLightShadow.shadowIntensity, sunLightShadow.shadowBias, sunLightShadow.shadowRadius, kA ), shadow, smoothstep( .84, .975, ke ) );
 ` + C.slice(b); else console.warn('bayangan kompleks: chunk berubah'); }
const LFB = ShaderChunk.lights_fragment_begin;
let _cloudGLSL = `float kCl(){ return 1.-uCloud*smoothstep(.38,.7,texture2D(uNoise,vWP.xz*.0021+uTime*vec2(.0011,.0006)).r); }`;
export const sharedLampK = { value: 1 };
export function patch(mat, o = {}) {
  const defs = mat.defines = Object.assign(mat.defines || {}, {}); if (o.id) defs.K_ID = ''; if (o.uv || o.surf) defs.K_UV = ''; if (o.surf) defs.K_SURF = ''; if (o.leaf) defs.K_LEAF = ''; if (o.tint) defs.K_TINT = ''; if (KO && !LOW) defs.KPJU = ''; for (const f of o.flags || []) defs['K_' + f] = ''; if (o.lm) defs.K_LM = ''; if (o.pr) defs.K_PR = '';
  const own = Object.assign({ uCap: { value: o.cap || new THREE.Vector4(.12, .12, .13, 0) } }, o.uniforms || {}); mat.userData.k = own;
  mat.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, U, own, GI.uniforms, o.gi || {}, { uSunColor: U.uSunCol, uLampOn: U.uLampOn });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + VPARS).replace('#include <displacementmap_vertex>', '#include <displacementmap_vertex>\n' + VMAIN).replace('#include <shadowmap_vertex>', '#include <shadowmap_vertex>\n#if defined(K_ID)&&defined(USE_SHADOWMAP)&&NUM_SUN_LIGHT_SHADOWS>0\n vSunShadowWorldNormal=normalize(vFn); vSunShadowWorldPosition.xyz+=normalize(vFn)*.035;\n#endif\n');
    let f = s.fragmentShader.replace('#include <common>', '#include <common>\n' + FPARS.replace('//GI', 'vec4 kGT,kGS; float kFace=1.; float kSurfR=.5; float kWinE=0.; float kExp=1.;\n' + (GI.on ? GI.glsl : giFallback) + '\n' + (KO ? 'float kSkyE(vec3 n){ return mix(giSkyEval(kGS,kGT.w,n),.04,kUW); }' : 'float kSkyE(vec3 n){ return giSkyEval(kGS,kGT.w,n); }') + '\n' + _cloudGLSL));
    f = f.replace('#include <clipping_planes_fragment>', CLIP).replace('#include <color_fragment>', '#include <color_fragment>\n' + SURF).replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n' + ROUGH).replace('#include <clearcoat_normal_fragment_begin>', NORM + '\n#include <clearcoat_normal_fragment_begin>');
    let L = LFB.replace(/(directLight\.color \*= \( directLight\.visible && receiveShadow \) \? getSunShadow\([^;]*;)/, '$1').replace(/getSunLightInfo\( sunLight, directLight \);/, 'getSunLightInfo( sunLight, directLight ); directLight.color*=kCl()*smoothstep(-.01,.13,dot(' + (KO ? 'kVN' : 'normalize(vNormal)*kFace') + ',directLight.direction));\n' + (KO ? 'if(kUW>.001) directLight.color*=mix(1.,kDoorHit(vWP,transformDirectionByInverseViewMatrix(directLight.direction,viewMatrix),.05),kUW*(1.-uSec));\n' : '') + '#ifdef K_LM\n directLight.color*=smoothstep(.74,.88,mix(1.,texture2D(tLA,vLm).r,uLmK));\n#endif\n#ifdef K_ID\n directLight.color*=smoothstep(-.06,.05,dot(normalize(vFn),transformDirectionByInverseViewMatrix(directLight.direction,viewMatrix)));\n#endif\n');
    if (o.leaf) L = L.replace(/(getSunShadow[\s\S]*?#endif\s*)(RE_Direct\( directLight, geometryPosition, geometryNormal)/, '$1 reflectedLight.directDiffuse+=directLight.color*material.diffuseColor*RECIPROCAL_PI*uLeafTr*(max(0.,-dot(geometryNormal,directLight.direction))*.8+.35*pow(max(0.,dot(-geometryViewDir,directLight.direction)),4.)+' + (KO ? '.05)*vec3(1.08,1.04,.5)' : '.12)*vec3(1.05,1.12,.55)') + ';\n $2');
    f = f.replace('#include <lights_fragment_begin>', L).replace('#include <lights_fragment_maps>', '#include <lights_fragment_maps>\n' + LITE).replace('#include <opaque_fragment>', OUT + '\n#include <opaque_fragment>\n' + (o.transparent ? '' : 'gl_FragColor.a=kMask;')).replace('#include <fog_fragment>', '');
    if (o.frag) f = o.frag(f); s.fragmentShader = f;
  };
  const key = JSON.stringify([Object.keys(defs), o.key || '', GI.on, !!o.transparent, !!o.leaf]); mat.customProgramCacheKey = () => key; return mat;
}
// material kedalaman untuk bayangan (stage, potong, angin, alpha)
export function depthMat(o = {}) { const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.BasicDepthPacking, side: o.side ?? THREE.DoubleSide }); if (o.map) { m.map = o.map; m.alphaTest = o.alphaTest || .4; } const d = m.defines = {}; if (o.id) d.K_ID = ''; if (o.leaf) d.K_LEAF = '';
  m.onBeforeCompile = (s) => { Object.assign(s.uniforms, U); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + VPARS).replace('#include <displacementmap_vertex>', '#include <displacementmap_vertex>\n' + VMAIN); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP; uniform vec4 uClipA,uClipB; uniform float uClipSh;').replace('#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>\n' + CLIP); s.uniforms.uClipSh = { value: 1 }; }; const key = 'dep' + JSON.stringify(Object.keys(d)) + !!o.map; m.customProgramCacheKey = () => key; return m; }
// ---------- tabel material ----------
const KTINT = { tileCtx: '#94523c', soilCtx: '#7d6b54', roofCtx: '#aaa9a4', houseCtx: '#cfc9bb', zinc: '#c8c8c5', zincW: '#cbcccb' };
const sr = (h) => new THREE.Color(h); // srgb hex -> linear
const cap = (h, a) => { const c = sr(h); return new THREE.Vector4(c.r, c.g, c.b, a); };
export const TABLE = {
  concrete: ['concrete', '#a8a49a', .88, 0, { n: 1, k: .8, d: .3, m: .6, por: .9, cap: cap('#8f8a80', 2) }], floor: ['concrete_floor', '#9d9b94', .42, 0, { n: .5, k: .7, d: 0, m: .8, por: .6, flags: ['FLOOR', 'GROUND'], cap: cap('#8f8a80', 2) }], floorOld: ['concrete_floor', '#8b8880', .6, 0, { n: .8, k: 1, d: 0, m: 1, por: .7, flags: ['GROUND'], cap: cap('#8f8a80', 2) }],
  plaster: ['plaster', '#d8d0bd', .86, 0, { n: .6, k: .7, d: .55, m: .35, por: .6, flags: ['WALL'], cap: cap('#b5573a', 1) }], plasterOld: ['plaster', '#c9c4b2', .9, 0, { n: .8, k: 1, d: .9, m: .7, por: .7, flags: ['WALL'], cap: cap('#8c5a48', 1) }], plasterW: ['plaster', '#dcdad2', .86, 0, { n: .6, k: .7, d: .6, m: .35, por: .6, flags: ['WALL'], cap: cap('#8c5a48', 1) }],
  steel: ['metal_paint', '#7f8a9c', .42, .15, { n: .25, k: .5, d: .25, m: .3, por: .1, flags: ['METAL'], cap: cap('#1c2733', 0) }], steelOld: ['metal_paint', '#6d747c', .55, .2, { n: .4, k: .8, d: .7, m: .5, por: .1, flags: ['METAL'], cap: cap('#1c2733', 0) }], galv: ['metal_galv', '#b4b9bc', .42, .75, { n: .3, k: .7, d: .3, m: .4, por: .05, flags: ['METAL'], cap: cap('#39434d', 0) }], rebar: ['metal_old', '#6b4a38', .75, .4, { n: .3, k: .6, d: 0, m: .4, por: .2, cap: cap('#c2402a', 0) }],
  zinc: ['metal_galv', '#c3c8ca', .44, .5, { n: .2, k: .55, d: .25, m: .45, por: .05, flags: ['METAL', 'SHEET'], cap: cap('#2b5f8f', 0) }], zincW: ['metal_paint', '#c5ccd0', .4, .25, { n: .2, k: .5, d: .4, m: .3, por: .05, flags: ['METAL', 'SHEET'], cap: cap('#2b5f8f', 0) }], zincOld: ['metal_old', '#a6a69f', .58, .35, { n: .4, k: .55, d: .6, m: .6, por: .1, flags: ['METAL', 'SHEET'], cap: cap('#47586a', 0) }], doorP: ['metal_paint', '#78839a', .4, .15, { n: .25, k: .5, d: .5, m: .3, por: .05, flags: ['METAL'], cap: cap('#1c2733', 0) }], gateP: ['metal_paint', '#39434b', .45, .2, { n: .3, k: .5, d: .3, m: .3, por: .05, flags: ['METAL'], cap: cap('#1c2733', 0) }], frame: ['metal_paint', '#33383d', .38, .3, { n: .2, k: .3, d: 0, m: .2, por: .05, cap: cap('#1c2733', 0) }], doorW: ['metal_paint', '#7d8794', .5, .1, { n: .2, k: .4, d: 0, m: .2, por: .1, cap: cap('#1c2733', 0) }],
  pvc: ['metal_paint', '#d8d9d5', .35, 0, { n: .1, k: .3, d: .3, m: .2, por: .05, cap: cap('#888888', 0) }], paving: ['paving', '#8f8c86', .85, 0, { n: 1, k: 1, d: 0, m: .7, por: .85, flags: ['GROUND'], cap: cap('#8f8a80', 2) }], asphalt: ['asphalt', '#55565a', .9, 0, { n: 1, k: .9, d: 0, m: .8, por: .7, flags: ['GROUND'] }], soil: ['soil', '#7a6349', .95, 0, { n: 1, k: 1, d: 0, m: .8, por: .9, flags: ['GROUND'], cap: cap('#6b543c', 2) }], grass: ['grass', '#4f6330', .95, 0, { n: .7, k: 1, d: 0, m: 1, por: .5, flags: ['GROUND', 'GRASS'] }],
  tankR: ['metal_paint', '#dcded9', .5, .12, { n: .25, k: .45, d: .95, m: .45, por: .1, flags: ['METAL', 'RUST'], cap: cap('#3a3f44', 0) }], tankW: ['metal_paint', '#e0e2dd', .46, .12, { n: .22, k: .45, d: .42, m: .35, por: .1, flags: ['METAL', 'RUST'], cap: cap('#3a3f44', 0) }],
  rustS: ['metal_old', '#6a3e27', .78, .35, { n: .45, k: .8, d: .3, m: .6, por: .2, flags: ['METAL'], cap: cap('#5a2f1c', 0) }], rustP: ['metal_old', '#7a4429', .7, .35, { n: .4, k: .8, d: .3, m: .6, por: .2, flags: ['METAL'], cap: cap('#5a2f1c', 0) }],
  bundW: ['plaster', '#53575b', .9, 0, { n: .8, k: .9, d: .85, m: .8, por: .7, flags: ['WALL', 'PEEL'], cap: cap('#6c6f72', 1) }], steelB: ['metal_paint', '#6a93b6', .55, .15, { n: .3, k: .5, d: .55, m: .5, por: .1, flags: ['METAL', 'RUST'], cap: cap('#1c2733', 0) }], steelW: ['metal_paint', '#d4d7d3', .48, .12, { n: .25, k: .5, d: .3, m: .35, por: .1, flags: ['METAL'], cap: cap('#1c2733', 0) }],
  ladY: ['metal_paint', '#c9a84a', .5, .15, { n: .2, k: .4, d: .35, m: .3, por: .1, flags: ['METAL'], cap: cap('#5a4a1c', 0) }], wood: ['concrete', '#9c7650', .85, 0, { n: .6, k: .35, d: .3, m: .9, por: .8, cap: cap('#6b4f33', 1) }],
  ibc: ['plaster', '#e2e1da', .42, 0, { n: .1, k: .15, d: .2, m: .3, por: .1, cap: cap('#9a9890', 0) }], ibcY: ['plaster', '#d9b64a', .4, 0, { n: .1, k: .15, d: .2, m: .3, por: .1, cap: cap('#8a7020', 0) }],
  drumB: ['metal_paint', '#2f5e6c', .45, .3, { n: .2, k: .4, d: .4, m: .4, por: .1, flags: ['METAL'], cap: cap('#1c2733', 0) }], drumG: ['metal_paint', '#3c6b4f', .45, .3, { n: .2, k: .4, d: .4, m: .4, por: .1, flags: ['METAL'], cap: cap('#1c2733', 0) }], tarp: ['plaster', '#b54a2e', .8, 0, { n: .3, k: .3, d: .3, m: .6, por: .4, cap: cap('#7a2f1c', 0) }],
  machY: ['metal_paint', '#e0a11b', .4, .2, { n: .2, k: .4, d: .3, m: .3, por: .05, flags: ['METAL'], cap: cap('#5a4a1c', 0) }], tyre: ['asphalt', '#232425', .85, 0, { n: .4, k: .4, d: 0, m: .5, por: .2, cap: cap('#111111', 0) }], brickE: ['plaster', '#8c5b43', .9, 0, { n: .9, k: .6, d: .6, m: .8, por: .7, flags: ['WALL'], cap: cap('#8c5a48', 1) }],
  plywood: ['concrete', '#b8915f', .78, 0, { n: .35, k: .25, d: .25, m: .7, por: .6, cap: cap('#8a6a40', 1) }],
  roofCtx: ['metal_old', '#b5b3ac', .6, .25, { n: .4, k: .9, d: .7, m: .9, por: .1, flags: ['METAL', 'CORR'], tint: 1, cap: cap('#47586a', 0) }], houseCtx: ['plaster', '#d8d2c4', .9, 0, { n: .6, k: .8, d: .9, m: .7, por: .6, flags: ['WALL', 'WIN'], tint: 1, cap: cap('#8c5a48', 1) }], road: ['asphalt', '#5a5b5e', .88, 0, { n: 1, k: .9, d: 0, m: .8, por: .7, flags: ['GROUND', 'ROAD'], tint: 1 }], soilCtx: ['soil', '#86715a', .95, 0, { n: 1, k: .9, d: 0, m: 1, por: .9, flags: ['GROUND', 'FLATC'], tint: 1 }], wallCtx: ['plaster', '#cfcabf', .9, 0, { n: .6, k: .8, d: .9, m: .7, por: .6, flags: ['WALL'], tint: 1, cap: cap('#8c5a48', 1) }], tileCtx: ['rooftile', '#a5573a', .85, 0, { n: 1, k: 1, d: 0, m: .8, por: .6, tint: 1, cap: cap('#8c4a34', 1) }],
};
export async function loadMats(tier, onp = () => { }) {
  LOW = tier === 'low';
  const idx = PK.json('tex/index.json'); const tl = new THREE.TextureLoader(); const cache = {}; const M = {}, wait = [];
  const tex = (slot, k, srgb) => { const key = slot + k; if (cache[key]) return cache[key]; let ok; wait.push(new Promise(r => ok = r)); const t = tl.load(PK.url(`tex/${{ high: '2k', med: '1k', low: '512' }[tier]}/${slot}_${k}.webp`), () => { onp(); ok(t); }, undefined, () => ok(null)); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = tier === 'high' ? 8 : 4; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return cache[key] = t; };
  for (let [name, [slot, col, ro, me, f]] of Object.entries(TABLE)) { const ix = idx[slot] || { meters: 2, avg: [.5, .5, .5], rough: .6 }; const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: ro, metalness: me }); if (KO && name === 'floor') ro = .30;
    m.name = name; const u = { tC: { value: tex(slot, 'c', true) }, tN: { value: tex(slot, 'n') }, tO: { value: tex(slot, 'orm') }, uAvg: { value: new THREE.Vector3(...ix.avg) }, uTint: { value: sr(KO && KTINT[name] || col) }, uSf: { value: new THREE.Vector4(1 / ix.meters, f.k, ro, ix.rough || .6) }, uSg: { value: new THREE.Vector4(f.n, f.d, f.m, f.por) } };
    patch(m, { id: !f.noid && !f.tint && !['asphalt', 'grass', 'gravel'].includes(name), surf: 1, tint: f.tint, flags: f.flags, uniforms: u, cap: f.cap, key: name.length && (f.flags || []).join() + (f.tint ? 't' : '') }); m.userData.slot = slot; m.userData.tx = [u.tC.value, u.tN.value, u.tO.value]; M[name] = m; }
  // polos
  const plain = (name, p, o = {}) => { const m = new (o.phys ? THREE.MeshPhysicalMaterial : THREE.MeshStandardMaterial)(p); m.name = name; M[name] = patch(m, { id: 1, cap: o.cap || cap('#222222', 0), transparent: p.transparent, key: name, frag: o.frag, flags: o.flags }); return m; };
  if (KO) plain('glass', { color: 0x12191c, roughness: .045, metalness: 0, transparent: true, opacity: .62, envMapIntensity: 1.15 }, { flags: ['GLASS'], frag: (f) => f.replace('outgoingLight=kFog(outgoingLight);', '{ float nv=abs(dot(normal,normalize(vViewPosition))); float fr=.13+.87*pow(1.-nv,5.); diffuseColor.a=mix(.60,1.,fr); outgoingLight=totalDiffuse+totalSpecular*mix(5.2,1.1,smoothstep(.1,.75,fr))/diffuseColor.a; } outgoingLight=kFog(outgoingLight);') }); // kaca: tint netral gelap, pantulan langit tidak ikut memudar oleh alfa
  else plain('glass', { color: 0x1b2a30, roughness: .06, metalness: 0, transparent: true, opacity: .55, envMapIntensity: 1 }); plain('fibre', { color: 0xc9d6cf, roughness: .5, transparent: true, opacity: .82 });
  plain('mark', { color: 0xd8d8d2, roughness: .8 }); if (KO) plain('pond', { color: 0x262c1d, roughness: .07, metalness: 0, envMapIntensity: 1.1 }, { frag: (f) => f.replace('#include <clearcoat_normal_fragment_begin>', '{ vec2 q=vWP.xz*.35; vec2 a=texture2D(uNoise,q+uTime*vec2(.010,.004)).rg-texture2D(uNoise,q*2.3-uTime*vec2(.013,.009)).gb; normal=normalize(normal+(viewMatrix*vec4(a.x*.05,0.,a.y*.05,0.)).xyz); }\n#include <clearcoat_normal_fragment_begin>') });
  else plain('pond', { color: 0x34461f, roughness: .16, metalness: 0, envMapIntensity: .55 }); plain('markY', { color: 0xd9a514, roughness: .6 });
  { // muka kompleks (gen/fasad*.js): warna INScom, panel ACP, kaca kantor reflektif, bidang yang menyala malam (uNight)
    const nyala = (name, p, frag) => { const m = new THREE.MeshStandardMaterial(p); m.name = name; M[name] = patch(m, { id: 1, cap: cap('#222222', 0), transparent: p.transparent, key: name, frag: (f) => f.replace('kGT=giCoord(kGP,kWN)', 'kGT=giCoord(kGP+kWN*1.2,kWN)').replace('#include <opaque_fragment>', frag + '\n#include <opaque_fragment>') }); };
    plain('acpK', { color: 0x2b3035, roughness: .34, metalness: .3 }); plain('pvS', { color: 0x0c1730, roughness: .12, metalness: .35 });
    nyala('acpW', { color: 0xd9dad6, roughness: .36, metalness: .05 }, 'outgoingLight+=vec3(1.,.86,.68)*uNight*.075;'); nyala('kayuK', { color: 0x9a6a42, roughness: .55 }, 'outgoingLight+=vec3(1.,.55,.26)*uNight*.10;'); nyala('biruI', { color: 0x0093dd, roughness: .38 }, 'outgoingLight+=vec3(0.,.29,.72)*uNight*1.3;'); nyala('oranyeI', { color: 0xe67817, roughness: .38 }, 'outgoingLight+=vec3(.79,.19,.01)*uNight*1.3;');
    nyala('dalamK', { color: 0x8d887d, roughness: .8 }, 'outgoingLight+=vec3(1.,.74,.45)*uNight*1.15;'); nyala('lampuK', { color: 0xf2efe6, roughness: .4 }, 'outgoingLight+=vec3(1.,.86,.64)*(.10+uNight*2.4);');
    nyala('kacaK', { color: 0x9db6c1, roughness: .03, metalness: 1, transparent: true, opacity: .62 }, '{ float fr=pow(1.-abs(dot(normalize(vNormal),normalize(vViewPosition))),3.); diffuseColor.a=mix(mix(.62,.97,fr)*(1.-uNight*.3),mix(.04,.34,fr),uDlm); outgoingLight*=mix(1.,.55,uDlm); }'); }
  const gh = new THREE.MeshStandardMaterial({ color: 0x9fc3dd, transparent: true, opacity: .1, depthWrite: false, side: THREE.DoubleSide, roughness: 1 }); M.ghost = patch(gh, { id: 1, transparent: true, key: 'ghost', frag: (f) => f.replace('#include <opaque_fragment>', '{ float fr=pow(1.-abs(dot(normalize(vNormal),normalize(vViewPosition))),2.); outgoingLight=vec3(.5,.75,.95)*uCapK*(.35+fr*.9); diffuseColor.a=.045+fr*.22; }\n#include <opaque_fragment>') });
  M._idx = idx; M._wait = Promise.all(wait); return M;
}
export class IdState { constructor(n) { this.h = Math.ceil((n + 1) / 256); this.d = new Uint8Array(256 * this.h * 4); this.t = new THREE.DataTexture(this.d, 256, this.h); this.t.needsUpdate = true; U.uIdT.value = this.t; this.hid = new Set(); this.hi = new Map(); }
  hide(ids, v) { for (const i of ids) v ? this.hid.add(i) : this.hid.delete(i); this.flush(); } light(map) { this.hi = map; this.flush(); }
  flush() { this.d.fill(0); for (const [i, [c, a]] of this.hi) { const q = new THREE.Color(c); const s = [q.r, q.g, q.b].map(v => Math.sqrt(v) * 255); this.d.set([s[0], s[1], s[2], Math.max(2, Math.min(250, a * 250))], i * 4); } for (const i of this.hid) this.d[i * 4 + 3] = 255; this.t.needsUpdate = true; } }
