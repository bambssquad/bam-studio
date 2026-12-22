/* gempa.js: respons gempa rumah, elastis linear, superposisi mode, redaman 5%.
   const Q=new Gempa(modeJson.KA);
   Q.step(dt,ax,ay)      percepatan tanah m/s2 di AKHIR langkah, dianggap linear dari nilai sebelumnya. Solusi eksak (Nigam-Jennings), stabil untuk dt berapa pun.
   Q.putar(rek,t,dt)     majukan rekaman dari t ke t+dt dengan sublangkah 0,01 dtk (pakai ini untuk rekaman, supaya puncak tidak hilang di 30 fps).
   Q.tulis(out,skala)    menambah perpindahan (m x skala) ke Float32Array RGBA, N titik pertama. Perpindahan relatif terhadap tanah.
   Q.info()              {atap:[mm,mm], drift:[lt1x,lt1y,lt2x,lt2y] mm, V:[kNx,kNy], diam:bool}; nilai saat ini, bertanda.
   Q.V()                 [kNx,kNy] gaya geser dasar elastis saat ini.
   Q.rasio()             rasio pergeseran sekarang terhadap batas; Q.puncak = {atap,drift,V,rasio} nilai mutlak terbesar sejak reset().
   Batas pergeseran: 0,020 h; dibagi rho 1,3 hanya untuk rangka pemikul momen (SNI 1726, sama dengan solver.js). Batas SNI itu untuk perpindahan inelastis. Di sini gempa dipakai
   penuh (tidak dibagi R), jadi perpindahan elastis yang keluar kira-kira sama dengan perpindahan inelastis (equal displacement) dan
   dibandingkan LANGSUNG dengan batas. Cek statik di solver.js memakai Cd/R x elastis (5/5 untuk dinding penumpu, 5,5/8 untuk rangka SRPMK), jadi rasio di sini memang lebih
   besar dari angka solver untuk gempa yang setara; Q.rasioSNI() = rasio() x Cd/R untuk pembanding setara.
   V di sini juga gaya elastis tak tereduksi: jauh di atas Vd (geser rencana = elastis / R) itu wajar, artinya rangka leleh di gempa nyata.
   Batasan: tidak ada leleh, retak bertahap, benturan, atau tanah nonlinear. Kekakuan = penampang retak kondisi kekuatan, pondasi berpegas. */
class Gempa{
  constructor(d){
    this.d=d;const K=d.T.length,N=d.N;this.K=K;this.N=N;
    this.w=Float64Array.from(d.T,T=>2*Math.PI/T);this.gx=d.gx;this.gy=d.gy;
    this.phi=d.phi.map((b,k)=>{const s=atob(b),n=s.length>>1,o=new Float32Array(n),f=d.sk[k];for(let i=0;i<n;i++){let v=s.charCodeAt(2*i)|s.charCodeAt(2*i+1)<<8;if(v>32767)v-=65536;o[i]=v*f}return o});
    // baris mode untuk tiap kolom: pergeseran lt1, lt2, dan atap
    const row=(a,b,c)=>Float64Array.from(this.phi,p=>p[3*b+c]-(a<0?0:p[3*a+c]));
    this.r=[[],[],[],[]];this.ra=[[],[]];
    for(const[a,b]of d.k1)for(const c of[0,1])this.r[c].push(row(a,b,c));
    for(const[a,b]of d.k2)for(const c of[0,1]){this.r[2+c].push(row(a,b,c));this.ra[c].push(row(-1,b,c))}
    this.lim=[d.h[0],d.h[0],d.h[1],d.h[1]].map(h=>.020/(d.rho||1.3)*h*1000); // rho hanya untuk rangka pemikul momen
    this.q=new Float64Array(K);this.v=new Float64Array(K);this.u=new Float32Array(3*N);this._dt=0;this.reset();
  }
  reset(){this.q.fill(0);this.v.fill(0);this.ax=this.ay=0;this.puncak={atap:[0,0],drift:[0,0,0,0],V:[0,0],rasio:0}}
  _ko(h){ // koefisien eksak untuk langkah h, dihitung ulang hanya bila h berubah
    const z=.05;this._dt=h;this.c=[];
    for(let k=0;k<this.K;k++){const w=this.w[k],wd=w*Math.sqrt(1-z*z),e=Math.exp(-z*w*h);this.c.push([w,wd,z*w,e*Math.sin(wd*h),e*Math.cos(wd*h),1/(w*w),2*z/(w*w*w)])}
  }
  _maju(h,ax,ay){
    if(h!==this._dt)this._ko(h);const q=this.q,v=this.v;
    for(let k=0;k<this.K;k++){
      const c=this.c[k],p0=-(this.gx[k]*this.ax+this.gy[k]*this.ay),b=(-(this.gx[k]*ax+this.gy[k]*ay)-p0)/h,B=b*c[5],A=p0*c[5]-b*c[6],C1=q[k]-A,C2=(v[k]+c[2]*C1-B)/c[1];
      q[k]=C1*c[4]+C2*c[3]+A+B*h;v[k]=(C2*c[1]-c[2]*C1)*c[4]-(C1*c[1]+c[2]*C2)*c[3]+B;
    }
    this.ax=ax;this.ay=ay;
  }
  step(dt,ax,ay){
    if(!(dt>0))return;if(dt>.25)dt=.25;
    const n=Math.max(1,Math.ceil(dt/.0125-1e-9)),x0=this.ax,y0=this.ay; // sublangkah hanya supaya puncak tercatat rapat
    for(let i=1;i<=n;i++){this._maju(dt/n,x0+(ax-x0)*i/n,y0+(ay-y0)*i/n);this._catat()}
  }
  putar(rek,t,dt){if(!(dt>0))return;const n=Math.max(1,Math.ceil(dt/.01-1e-9)),h=dt/n;for(let i=1;i<=n;i++){const a=rek.at(t+i*h);this._maju(h,a[0],a[1]);this._catat()}}
  _dot(r){let s=0;const q=this.q;for(let k=0;k<this.K;k++)s+=r[k]*q[k];return s}
  _max(L){let m=0;for(const r of L){const s=this._dot(r);if(Math.abs(s)>Math.abs(m))m=s}return m*1000}
  V(){let x=0,y=0;for(let k=0;k<this.K;k++){const f=this.w[k]*this.w[k]*this.q[k];x+=this.gx[k]*f;y+=this.gy[k]*f}return[x,y]}
  _ukur(){return{atap:this.ra.map(L=>this._max(L)),drift:this.r.map(L=>this._max(L)),V:this.V()}}
  _catat(){const i=this._ukur(),p=this.puncak;for(const k of['atap','drift','V'])for(let j=0;j<i[k].length;j++)p[k][j]=Math.max(p[k][j],Math.abs(i[k][j]));p.rasio=Math.max(p.rasio,this._ras(i.drift))}
  _ras(d){let m=0;for(let j=0;j<4;j++)m=Math.max(m,Math.abs(d[j])/this.lim[j]);return m}
  rasio(){return this._ras(this.r.map(L=>this._max(L)))}
  rasioSNI(){return this.rasio()*this.d.Cd/this.d.R}
  info(){const i=this._ukur();i.diam=!this.ax&&!this.ay&&this.q.every((q,k)=>Math.abs(q)+Math.abs(this.v[k])/this.w[k]<2e-5);return i}
  tulis(out,s=1){
    const u=this.u,n=3*this.N;u.fill(0);
    for(let k=0;k<this.K;k++){const p=this.phi[k],f=this.q[k]*s;if(Math.abs(f*this.d.sk[k])*32000<1e-6)continue;for(let i=0;i<n;i++)u[i]+=p[i]*f}
    for(let i=0,j=0;i<n;i+=3,j+=4){out[j]+=u[i];out[j+1]+=u[i+1];out[j+2]+=u[i+2]}
  }
}
/* Gerakan tanah buatan: jumlah sinus dengan fase tetap x amplop, bukan rekaman gempa nyata.
   Amplitudo rekaman "sni" dicocokkan secara iteratif ke spektrum desain SNI 1726 (SDS 0,629, SD1 0,507, tanah SD, redaman 5%),
   masing-masing arah penuh 100%, selisih di 0,2-1,5 dtk paling besar 12%. "mce" = 1,5 x "sni". */
Gempa.rekaman=(()=>{
  const D={"b":{"dur":22,"tr":2.5,"ts":9.0,"c":[{"A":[0.04551,0.02848,0.01811,0.01227,0.0084,0.00626,0.00471,0.00344,0.00282,0.00294,0.00393,0.00562,0.00718,0.00774,0.00687,0.00508,0.00374,0.00491,0.01104,0.02806,0.0396,0.02617,0.01647,0.01422,0.01573,0.01001,0.00573,0.00558,0.00816,0.01503,0.02536,0.00715,0.00476,0.00696,0.01406,0.01683,0.01477,0.01582,0.01727,0.03129,0.07348,0.14397,0.14062,0.04069,0.0136,0.01514,0.00829,0.01113,0.0102,0.00886,0.02275,0.02742,0.01649,0.00843,0.00681,0.01055,0.03184,0.03421,0.02404,0.02224,0.0347,0.02209,0.00875,0.00573,0.00706,0.01438,0.01654,0.01816,0.01727,0.01645,0.02095,0.01185,0.01279,0.01675,0.02599,0.01212,0.00846,0.0105,0.01848,0.01777,0.01246,0.01281,0.01506,0.01128,0.01097,0.02091,0.0163,0.00945,0.00633,0.00736,0.00682,0.01396,0.01168,0.00885,0.00848,0.00554,0.00924,0.01093,0.01321,0.0062,0.00366,0.00361,0.00603,0.00907,0.00694,0.00892,0.00832,0.00891,0.00977,0.00801],"p":[0.808,3.137,3.779,0.18,0.929,5.832,0.442,0.815,5.959,3.907,2.318,3.213,4.165,1.73,0.867,4.951,4.212,3.219,5.132,3.45,6.163,1.285,3.479,3.039,2.22,3.717,1.478,5.04,5.45,0.809,2.935,1.741,0.522,5.629,2.701,0.928,4.231,1.271,5.664,1.364,0.208,1.261,2.172,2.946,5.693,4.382,2.132,0.106,1.004,6.261,2.888,4.342,0.343,0.214,5.315,3.694,1.94,1.994,0.561,1.085,0.154,5.272,2.93,0.799,4.645,1.229,0.389,3.76,5.628,0.169,5.059,1.195,0.584,0.113,1.841,4.569,3.099,5.359,1.365,1.98,1.622,6.147,5.913,2.141,2.739,1.975,4.69,0.251,0.424,2.539,1.54,5.311,4.661,3.429,4.156,4.35,4.908,5.828,0.941,3.934,0.902,2.784,4.94,5.622,4.77,0.222,2.258,1.025,6.276,0.905]},{"A":[0.00874,0.00267,0.00156,0.00174,0.00138,0.00072,0.00066,0.00138,0.00574,0.03442,0.03177,0.0244,0.02778,0.04322,0.01877,0.0014,0.00019,0.00011,0.00026,0.00166,0.02051,0.0468,0.02193,0.00992,0.01122,0.02462,0.02901,0.02497,0.02364,0.00767,0.00409,0.00505,0.00577,0.00229,0.002,0.03436,0.01007,0.01102,0.03794,0.00618,0.00485,0.00661,0.01531,0.04942,0.06143,0.0372,0.02035,0.00926,0.00844,0.01672,0.01364,0.01739,0.02752,0.04224,0.02313,0.01713,0.01624,0.0109,0.01219,0.0163,0.01542,0.01416,0.03109,0.01662,0.00747,0.02241,0.01454,0.00854,0.0073,0.00964,0.01605,0.01596,0.01705,0.00724,0.01317,0.01781,0.02556,0.00836,0.01342,0.01423,0.01466,0.01003,0.00495,0.00608,0.00838,0.02665,0.00585,0.00453,0.01349,0.01159,0.01305,0.01219,0.01137,0.00962,0.00753,0.00958,0.01456,0.01115,0.00546,0.01345,0.00699,0.00205,0.00171,0.00379,0.00438,0.00508,0.00341,0.00374,0.00199,0.00828],"p":[0.14,0.675,4.07,6.036,4.84,5.707,1.432,1.595,2.196,2.871,3.478,5.074,1.403,3.927,4.66,1.72,5.255,0.458,1.209,3.814,4.814,5.166,0.316,5.328,5.914,5.192,4.414,5.745,5.387,3.339,4.676,0.608,5.293,3.285,2.073,1.065,6.176,0.968,5.873,4.009,1.312,0.341,4.794,1.81,3.137,4.624,1.248,1.21,3.258,1.525,5.428,2.181,3.777,3.779,4.067,0.811,0.666,5.807,3.67,3.353,4.936,3.772,2.663,0.636,3.815,0.217,1.29,5.587,3.63,2.119,4.653,3.462,5.786,2.179,1.324,3.036,3.22,5.933,0.801,5.939,1.178,6.218,1.284,5.94,4.41,3.46,4.158,3.135,2.674,1.014,3.373,1.228,6.237,0.672,2.705,5.081,4.22,1.239,2.409,3.173,0.047,4.074,0.999,3.197,3.993,3.106,2.182,5.326,5.077,2.182]}]},"a":{"dur":15,"tr":1.5,"ts":5.0,"c":[{"A":[0.01504,0.01238,0.01094,0.01007,0.00955,0.01029,0.01088,0.00944,0.00852,0.00801,0.00787,0.00802,0.00839,0.00878,0.00901,0.00928,0.00968,0.01019,0.01092,0.01212,0.01395,0.01645,0.01922,0.02512,0.02734,0.02227,0.01885,0.01673,0.01534,0.01446,0.01376,0.01201,0.01281,0.01452,0.01691,0.02133,0.0288,0.03175,0.0339,0.03778,0.03942,0.03043,0.02332,0.01847,0.01454,0.01236,0.0129,0.01736,0.01641,0.01465,0.0163,0.01993,0.01955,0.02019,0.01708,0.01295,0.01057,0.01354,0.01457,0.01605,0.01612,0.01053,0.00758,0.0081,0.00935,0.01643,0.01816,0.01064,0.00875,0.00929,0.00909,0.00865,0.0127,0.01451,0.01301,0.01586,0.02438,0.02294,0.01943,0.01504,0.01128,0.01107,0.01309,0.01872,0.01943,0.01169,0.01266,0.01715,0.0109,0.00775,0.00754,0.00871,0.00967,0.01073,0.0089,0.00853,0.00748,0.00779,0.0088,0.00931,0.00924,0.00972,0.0099,0.01102,0.01038,0.01194,0.00979,0.00822,0.0061,0.00759],"p":[5.058,5.076,3.238,1.796,0.339,2.409,2.567,0.284,0.306,6.278,4.099,1.473,2.733,6.121,5.64,5.304,2.466,3.098,4.252,0.382,3.491,1.706,5.527,0.403,4.267,5.467,1.428,5.626,5.48,0.116,4.445,0.008,3.163,2.744,1.277,2.042,5.066,1.988,0.936,4.389,2.818,5.02,1.48,2.009,5.026,3.186,3.182,1.484,0.091,5.864,0.539,5.309,2.311,5.975,2.51,5.884,3.494,1.509,4.658,4.237,4.299,2.914,1.394,4.027,0.673,4.349,3.992,2.366,5.017,1.219,2.453,5.014,2.391,4.482,3.849,5.912,6.231,4.547,5.082,0.96,4.479,5.326,2.521,3.476,3.013,6.023,1.994,2.526,0.006,2.64,3.967,5.875,5.804,2.057,6.213,1.179,5.173,0.988,2.545,0.462,5.391,5.207,0.878,3.312,1.622,3.09,3.476,0.668,5.431,1.751]},{"A":[0.02365,0.02067,0.01926,0.01692,0.01409,0.01176,0.01011,0.00884,0.00796,0.00746,0.00736,0.00776,0.00877,0.01056,0.01122,0.01242,0.01553,0.02183,0.03082,0.04029,0.0423,0.04326,0.04387,0.04201,0.03968,0.03646,0.02873,0.02737,0.0308,0.02526,0.02044,0.01857,0.01643,0.01758,0.02386,0.02621,0.03249,0.03597,0.0381,0.03896,0.02762,0.01672,0.01457,0.01805,0.02569,0.02829,0.02458,0.02377,0.0345,0.03575,0.03863,0.03531,0.03235,0.03536,0.0365,0.02531,0.02278,0.0224,0.01999,0.02166,0.02731,0.02123,0.02563,0.03321,0.02274,0.01521,0.01792,0.02115,0.01638,0.01367,0.01292,0.01922,0.02004,0.01791,0.02301,0.01995,0.01726,0.02061,0.01704,0.01359,0.01691,0.02326,0.01778,0.01651,0.0181,0.01702,0.01507,0.01177,0.00891,0.00774,0.00961,0.01327,0.01475,0.01077,0.00709,0.00638,0.007,0.00954,0.00865,0.00806,0.00859,0.01068,0.01283,0.01321,0.00972,0.00725,0.00675,0.00773,0.0074,0.00927],"p":[5.31,1.011,3.504,2.313,1.351,2.424,2.69,3.841,4.627,0.096,1.596,3.796,0.526,6.269,5.23,0.231,3.566,3.829,0.044,1.125,1.036,2.903,3.563,2.839,5.779,5.12,2.521,1.277,2.251,5.416,2.192,6.227,3.555,1.488,4.139,4.148,3.233,1.754,3.958,3.011,4.105,3.407,0.762,5.71,0.108,1.953,1.077,2.155,3.88,3.461,4.499,3.075,5.287,2.186,3.443,3.169,0.139,1.432,0.526,1.563,0.041,1.842,2.349,4.064,5.301,2.611,3.969,3.266,1.45,1.25,2.842,4.991,3.728,4.394,4.588,3.904,1.535,2.775,3.227,0.07,1.857,2.257,0.065,3.532,3.449,0.562,1.566,5.682,2.754,1.636,5.42,2.863,3.929,5.679,3.424,0.99,4.486,5.878,2.628,4.158,5.493,0.981,4.916,2.977,3.472,5.807,5.109,0.842,2.606,4.246]}]},"d":{"dur":25,"tr":4.0,"ts":16.0,"f":[0.95,0.9885,1.0269,1.0654,1.1038,1.1423,1.1808,1.2192,1.2577,1.2962,1.3346,1.3731,1.4115,1.45,0.4,0.4791,0.5739,0.6875,0.8235,0.9865,1.1817,1.4155,1.6955,2.031,2.4329,2.9143,3.4909,4.1816,5.0089,6.0],"c":[{"A":[1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16],"p":[0.538,1.488,5.035,3.658,0.591,2.721,3.01,1.004,4.615,0.714,2.458,3.247,2.706,3.687,4.636,6.008,1.786,4.075,4.374,1.839,0.009,6.116,1.875,1.973,5.603,3.677,2.961,4.859,0.191,4.442]},{"A":[1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,1.0,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16,0.16],"p":[2.054,6.203,2.003,4.955,5.466,2.457,2.751,2.342,0.672,3.009,1.516,1.616,1.161,1.218,5.113,2.658,1.608,3.713,3.797,4.064,5.726,0.944,2.333,1.788,0.105,1.141,2.48,2.471,3.875,2.842]}]}},g=9.81,h=.01;
  const buat=(r,pga)=>{ // -> {x,y,pga}; pga null = pakai amplitudo apa adanya
    const n=Math.round(r.dur/h)+1,f=r.f||Array.from({length:110},(_,i)=>.3*Math.pow(16/.3,i/109)),td=r.dur-r.ts;
    const o=r.c.map(({A,p})=>{const a=new Float32Array(n);for(let i=0;i<n;i++){const t=i*h,e=t<r.tr?(t/r.tr)**2:t>r.ts?Math.exp(-3.2*(t-r.ts)/td)*Math.min(1,Math.max(0,(r.dur-t)/1.5)):1;let s=0;for(let k=0;k<f.length;k++)s+=A[k]*Math.sin(2*Math.PI*f[k]*t+p[k]);a[i]=s*e}return a});
    let m=0;for(const a of o)for(const v of a)m=Math.max(m,Math.abs(v));const k=pga?pga/m:1;return{x:o[0].map(v=>v*k*g),y:o[1].map(v=>v*k*g),pga:m*k}};
  const jadi=(id,nama,ket,r,pga,kali=1)=>{let c=null;const ambil=()=>c||(c=buat(r,pga)); // dihitung sekali, saat pertama dipakai
    return{id,nama,ket,dur:r.dur,h,get pga(){return ambil().pga*kali},get data(){const b=ambil();return kali===1?b:{x:b.x.map(v=>v*kali),y:b.y.map(v=>v*kali)}},
      at(t){const b=ambil(),i=t/h,j=Math.floor(i);if(!(i>=0)||j>=b.x.length-1)return[0,0];const u=i-j;return[(b.x[j]*(1-u)+b.x[j+1]*u)*kali,(b.y[j]*(1-u)+b.y[j+1]*u)*kali]}}};
  return[
    jadi('kecil','Gempa kecil','Gerakan tanah buatan, puncak 0,08 g. Terasa jelas di dalam rumah.',D.a,.08),
    jadi('sni','Gempa rencana SNI','Gerakan tanah buatan yang spektrumnya dicocokkan ke spektrum desain SNI 1726 untuk lokasi ini.',D.b),
    jadi('mce','Gempa terbesar yang diperkirakan (MCE)','Gerakan tanah buatan, 1,5 kali gempa rencana SNI.',D.b,null,1.5),
    jadi('lunak','Tanah lunak, goyang panjang','Gerakan tanah buatan dengan ayunan lambat 0,7 sampai 1 detik, dekat periode alami rumah, jadi goyangannya menumpuk.',D.d,.12)];
})();
/* Gempa.jari(x,y,dt): posisi seret (meter tanah) -> percepatan tanah halus [ax,ay] m/s2 untuk Q.step.
   Tanah mengejar jari lewat filter orde 2 teredam kritis 2,5 Hz, percepatan dibatasi 1,2 g. Yang dikembalikan rata-rata selama dt.
   Panggil Gempa.jari.reset(x,y) saat jari mulai menyentuh; saat dilepas, teruskan memanggil dengan posisi terakhir (atau 0,0) sampai tenang.
   Gempa.jari.tanah = [x,y] posisi tanah hasil filter, untuk menggeser gambar tanah. */
Gempa.jari=(()=>{
  const w=2*Math.PI*2.5,mx=1.2*9.81;let p=null,v=[0,0];
  const J=(x,y,dt)=>{
    if(!p)J.reset(x,y);if(!(dt>0))return[0,0];if(dt>.1)dt=.1;const n=Math.ceil(dt*400),h=dt/n,v0=v[0],v1=v[1];
    for(let i=0;i<n;i++){let a=w*w*(x-p[0])-2*w*v[0],b=w*w*(y-p[1])-2*w*v[1];const m=Math.hypot(a,b);if(m>mx){a*=mx/m;b*=mx/m}v[0]+=a*h;v[1]+=b*h;p[0]+=v[0]*h;p[1]+=v[1]*h}
    const o=[(v[0]-v0)/dt,(v[1]-v1)/dt];if(Math.hypot(o[0],o[1])<1e-4)o[0]=o[1]=0;return o};
  J.reset=(x=0,y=0)=>{p=[x,y];v=[0,0];J.tanah=p};J.tanah=[0,0];return J;
})();
if(typeof module!=='undefined')module.exports=Gempa;
