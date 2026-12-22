// gibake - offline irradiance volume baker.  gcc -O3 -march=native -ffast-math -pthread gibake.c -o gibake -lm
// usage: gibake scene.bin cfg.json outdir     (formats: see README block at the end of givol.js)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <ctype.h>
#include <time.h>
#include <pthread.h>
#include <immintrin.h>
#include <sys/stat.h>
#define PI 3.14159265358979f
#define MAXS 24
#define MAXL 512
typedef struct{float x,y,z;}v3;
static inline v3 V(float x,float y,float z){v3 r={x,y,z};return r;}
static inline v3 add(v3 a,v3 b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}
static inline v3 sub(v3 a,v3 b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline v3 mul(v3 a,float s){return V(a.x*s,a.y*s,a.z*s);}
static inline float dot(v3 a,v3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline v3 cross(v3 a,v3 b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float len(v3 a){return sqrtf(dot(a,a));}
static inline v3 nrm(v3 a){float l=len(a);return l>1e-20f?mul(a,1/l):V(0,1,0);}
static inline float lum3(const float*c){return .2126f*c[0]+.7152f*c[1]+.0722f*c[2];}
static inline float clampf(float x,float a,float b){return x<a?a:x>b?b:x;}
static double now(){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static void die(const char*m,const char*a){fprintf(stderr,"gibake: %s %s\n",m,a?a:"");exit(1);}

// ---------- JSON (numbers, nested arrays/objects) ----------
typedef struct J{char t;double n;char*s;int c;struct J**v;char**k;}J; // t: n s a o b z
static const char*jp;
static void ws(){while(*jp&&isspace((unsigned char)*jp))jp++;}
static char*jstr(){char*b=malloc(strlen(jp)+1);int n=0;jp++;while(*jp&&*jp!='"'){if(*jp=='\\'&&jp[1])jp++;b[n++]=*jp++;}if(*jp)jp++;b[n]=0;return realloc(b,n+1);}
static J*jparse(){ws();J*j=calloc(1,sizeof(J));
  if(*jp=='{'||*jp=='['){char e=*jp=='{'?'}':']';j->t=e=='}'?'o':'a';jp++;ws();
    while(*jp&&*jp!=e){char*k=0;if(e=='}'){if(*jp!='"')die("bad json near",jp);k=jstr();ws();if(*jp==':')jp++;}
      J*v=jparse();j->v=realloc(j->v,(j->c+1)*sizeof(J*));j->k=realloc(j->k,(j->c+1)*sizeof(char*));j->v[j->c]=v;j->k[j->c++]=k;ws();if(*jp==','){jp++;ws();}else if(*jp!=e)die("bad json near",jp);}
    if(*jp)jp++;return j;}
  if(*jp=='"'){j->t='s';j->s=jstr();return j;}
  if(!strncmp(jp,"true",4)){jp+=4;j->t='b';j->n=1;return j;}
  if(!strncmp(jp,"false",5)){jp+=5;j->t='b';return j;}
  if(!strncmp(jp,"null",4)){jp+=4;j->t='z';return j;}
  char*e;j->n=strtod(jp,&e);if(e==jp)die("bad json near",jp);jp=e;j->t='n';return j;}
static J*jg(J*o,const char*k){if(!o||o->t!='o')return 0;for(int i=0;i<o->c;i++)if(!strcmp(o->k[i],k))return o->v[i]->t=='z'?0:o->v[i];return 0;}
static double jnum(J*o,const char*k,double d){J*j=jg(o,k);return j&&(j->t=='n'||j->t=='b')?j->n:d;}
static int jarr(J*a,float*out,int n){if(!a||a->t!='a')return 0;int i;for(i=0;i<n&&i<a->c;i++)out[i]=a->v[i]->n;return i;}

// ---------- scene ----------
static int NT;static float*TP,*TA,*TE;static uint32_t*TF;static v3*TN;
static float trans(uint32_t f){return f&1?.45f:f&2?.5f:0;}
// ---------- BVH: binned SAH binary -> 4 wide ----------
typedef struct{__m128 v0[3],e1[3],e2[3];int id[4];}Tri4;
typedef struct{__m128 lo[3],hi[3];int ch[4];}Node4; // ch>=0 node, <0 leaf ~idx, INT_MAX empty
typedef struct{float lo[3],hi[3];int l,r,s,n;}BN;
static BN*bn;static int nbn;static int*ord;static float*cen,*tb;static Node4*N4;static int nn4;static Tri4*T4;static int nt4;
static float area(const float*l,const float*h){float a=h[0]-l[0],b=h[1]-l[1],c=h[2]-l[2];return a*b+b*c+c*a;}
static void gro(float*l,float*h,const float*b){for(int k=0;k<3;k++){if(b[k]<l[k])l[k]=b[k];if(b[k+3]>h[k])h[k]=b[k+3];}}
static int build(int s,int n){int me=nbn++;BN b;for(int k=0;k<3;k++){b.lo[k]=1e30;b.hi[k]=-1e30;}
  float cl[3]={1e30,1e30,1e30},ch[3]={-1e30,-1e30,-1e30};
  for(int i=s;i<s+n;i++){gro(b.lo,b.hi,tb+6*ord[i]);for(int k=0;k<3;k++){float c=cen[3*ord[i]+k];if(c<cl[k])cl[k]=c;if(c>ch[k])ch[k]=c;}}
  b.s=s;b.n=n;b.l=b.r=-1;
  if(n>4){enum{B=16};float best=1e30;int ba=-1,bb=0;
    for(int k=0;k<3;k++){if(ch[k]-cl[k]<1e-6f)continue;float sc=B*.9999f/(ch[k]-cl[k]);int cnt[B]={0};float bx[B][6];for(int i=0;i<B;i++)for(int q=0;q<3;q++){bx[i][q]=1e30;bx[i][q+3]=-1e30;}
      for(int i=s;i<s+n;i++){int t=ord[i],q=(cen[3*t+k]-cl[k])*sc;cnt[q]++;gro(bx[q],bx[q]+3,tb+6*t);}
      float ra[B];int rc[B];float l[3]={1e30,1e30,1e30},h[3]={-1e30,-1e30,-1e30};int c=0;
      for(int i=B-1;i>0;i--){if(cnt[i])gro(l,h,bx[i]);c+=cnt[i];rc[i]=c;ra[i]=c?area(l,h):0;}
      for(int q=0;q<3;q++){l[q]=1e30;h[q]=-1e30;}c=0;
      for(int i=0;i<B-1;i++){if(cnt[i])gro(l,h,bx[i]);c+=cnt[i];if(!c||!rc[i+1])continue;float co=area(l,h)*c+ra[i+1]*rc[i+1];if(co<best){best=co;ba=k;bb=i;}}}
    int m;if(ba<0)m=s+n/2;else{float sc=B*.9999f/(ch[ba]-cl[ba]);int i=s,j=s+n-1;while(i<=j){if((int)((cen[3*ord[i]+ba]-cl[ba])*sc)<=bb)i++;else{int t=ord[i];ord[i]=ord[j];ord[j--]=t;}}m=i;if(m==s||m==s+n)m=s+n/2;}
    b.l=build(s,m-s);b.r=build(m,s+n-m);}
  bn[me]=b;return me;}
static int leaf4(BN*b){Tri4*t=&T4[nt4];for(int q=0;q<4;q++){int id=q<b->n?ord[b->s+q]:-1;t->id[q]=id;const float*p=id>=0?TP+9*id:0;
    for(int k=0;k<3;k++){((float*)&t->v0[k])[q]=p?p[k]:0;((float*)&t->e1[k])[q]=p?p[3+k]-p[k]:0;((float*)&t->e2[k])[q]=p?p[6+k]-p[k]:0;}}return ~(nt4++);}
static int coll(int b){int me=nn4++;int c[4]={b,-1,-1,-1},n=1;
  if(bn[b].l>=0){c[0]=bn[b].l;c[1]=bn[b].r;n=2;while(n<4){int bi=-1;float ba=-1;for(int i=0;i<n;i++)if(bn[c[i]].l>=0){float a=area(bn[c[i]].lo,bn[c[i]].hi);if(a>ba){ba=a;bi=i;}}if(bi<0)break;int o=c[bi];c[bi]=bn[o].l;c[n++]=bn[o].r;}}
  for(int i=0;i<4;i++){for(int k=0;k<3;k++){((float*)&N4[me].lo[k])[i]=i<n?bn[c[i]].lo[k]-1e-4f:1e30f;((float*)&N4[me].hi[k])[i]=i<n?bn[c[i]].hi[k]+1e-4f:-1e30f;}}
  for(int i=0;i<4;i++){int v=0x7fffffff;if(i<n)v=bn[c[i]].l<0?leaf4(&bn[c[i]]):coll(c[i]);N4[me].ch[i]=v;}
  return me;}
typedef struct{float t;int id;}Hit;
static inline float inv1(float d){return fabsf(d)<1e-9f?(d<0?-1e9f:1e9f):1/d;}
static float GY=0;static int hasG=0;static float GA[3]={.25,.25,.25},GL=.25;
#define TRAV(ANY) \
  __m128 ox=_mm_set1_ps(o.x),oy=_mm_set1_ps(o.y),oz=_mm_set1_ps(o.z),dx=_mm_set1_ps(d.x),dy=_mm_set1_ps(d.y),dz=_mm_set1_ps(d.z);\
  __m128 ix=_mm_set1_ps(inv1(d.x)),iy=_mm_set1_ps(inv1(d.y)),iz=_mm_set1_ps(inv1(d.z)),zero=_mm_setzero_ps(),one=_mm_set1_ps(1);\
  __m128 T=_mm_set1_ps(tmax);int st[96];float sd[96];int sp=0;if(NT){st[0]=0;sd[0]=0;sp=1;}\
  while(sp){int c=st[--sp];if(sd[sp]>tmax)continue;\
   if(c<0){Tri4*t=&T4[~c];\
    __m128 px=_mm_fmsub_ps(dy,t->e2[2],_mm_mul_ps(dz,t->e2[1])),py=_mm_fmsub_ps(dz,t->e2[0],_mm_mul_ps(dx,t->e2[2])),pz=_mm_fmsub_ps(dx,t->e2[1],_mm_mul_ps(dy,t->e2[0]));\
    __m128 det=_mm_fmadd_ps(t->e1[0],px,_mm_fmadd_ps(t->e1[1],py,_mm_mul_ps(t->e1[2],pz)));\
    __m128 ok=_mm_cmpgt_ps(_mm_andnot_ps(_mm_set1_ps(-0.f),det),_mm_set1_ps(1e-12f));__m128 inv=_mm_div_ps(one,_mm_blendv_ps(one,det,ok));\
    __m128 sx=_mm_sub_ps(ox,t->v0[0]),sy=_mm_sub_ps(oy,t->v0[1]),sz=_mm_sub_ps(oz,t->v0[2]);\
    __m128 u=_mm_mul_ps(inv,_mm_fmadd_ps(sx,px,_mm_fmadd_ps(sy,py,_mm_mul_ps(sz,pz))));\
    __m128 qx=_mm_fmsub_ps(sy,t->e1[2],_mm_mul_ps(sz,t->e1[1])),qy=_mm_fmsub_ps(sz,t->e1[0],_mm_mul_ps(sx,t->e1[2])),qz=_mm_fmsub_ps(sx,t->e1[1],_mm_mul_ps(sy,t->e1[0]));\
    __m128 v=_mm_mul_ps(inv,_mm_fmadd_ps(dx,qx,_mm_fmadd_ps(dy,qy,_mm_mul_ps(dz,qz))));\
    __m128 tt=_mm_mul_ps(inv,_mm_fmadd_ps(t->e2[0],qx,_mm_fmadd_ps(t->e2[1],qy,_mm_mul_ps(t->e2[2],qz))));\
    ok=_mm_and_ps(ok,_mm_and_ps(_mm_cmpge_ps(u,_mm_set1_ps(-1e-6f)),_mm_and_ps(_mm_cmpge_ps(v,_mm_set1_ps(-1e-6f)),_mm_and_ps(_mm_cmple_ps(_mm_add_ps(u,v),_mm_set1_ps(1.000001f)),_mm_and_ps(_mm_cmpgt_ps(tt,_mm_set1_ps(1e-5f)),_mm_cmplt_ps(tt,T))))));\
    int m=_mm_movemask_ps(ok);if(m){float tv[4];_mm_storeu_ps(tv,tt);while(m){int q=__builtin_ctz(m);m&=m-1;ANY}}\
    continue;}\
   Node4*n=&N4[c];\
   __m128 a0=_mm_mul_ps(_mm_sub_ps(n->lo[0],ox),ix),a1=_mm_mul_ps(_mm_sub_ps(n->hi[0],ox),ix),b0=_mm_mul_ps(_mm_sub_ps(n->lo[1],oy),iy),b1=_mm_mul_ps(_mm_sub_ps(n->hi[1],oy),iy),c0=_mm_mul_ps(_mm_sub_ps(n->lo[2],oz),iz),c1=_mm_mul_ps(_mm_sub_ps(n->hi[2],oz),iz);\
   __m128 tn=_mm_max_ps(_mm_max_ps(_mm_min_ps(a0,a1),_mm_min_ps(b0,b1)),_mm_max_ps(_mm_min_ps(c0,c1),zero)),tf=_mm_min_ps(_mm_min_ps(_mm_max_ps(a0,a1),_mm_max_ps(b0,b1)),_mm_min_ps(_mm_max_ps(c0,c1),T));\
   int m=_mm_movemask_ps(_mm_cmple_ps(tn,tf));float tv[4];_mm_storeu_ps(tv,tn);int base=sp;\
   while(m){int q=__builtin_ctz(m);m&=m-1;if(n->ch[q]==0x7fffffff)continue;int i=sp++;while(i>base&&sd[i-1]<tv[q]){sd[i]=sd[i-1];st[i]=st[i-1];i--;}sd[i]=tv[q];st[i]=n->ch[q];}\
  }
// closest hit; id -1 miss, -2 analytic ground
static Hit closest(v3 o,v3 d,float tmax){Hit h={tmax,-1};
  if(hasG&&d.y<0&&o.y>GY){float t=(GY-o.y)/d.y;if(t<tmax){tmax=t;h.t=t;h.id=-2;}}
  TRAV(if(tv[q]<tmax&&t->id[q]>=0){tmax=tv[q];h.t=tmax;h.id=t->id[q];T=_mm_set1_ps(tmax);})
  return h;}
// transmittance along segment
static float through(v3 o,v3 d,float tmax){float tr=1;
  TRAV(int id=t->id[q];if(id>=0&&tv[q]>1e-5f){float f=trans(TF[id]);if(f==0)return 0;tr*=f;if(tr<.02f)return 0;})
  return tr;}

// ---------- config ----------
static float mn[3],sz[3],st3[3];static int D[3],NP,NR,BO,NS,NLm,HALF,IM,DN;static v3 SUN[MAXS];
typedef struct{v3 p;float c[3];int spot;v3 d;float ci,co;int rt;}Lamp;static Lamp LP[MAXL];static float lclear=.2f;
static int NL; // floats per probe: 4 sky, 4 per sun (rgb, lum m1y), 6 lamp (rgb, lum m1)
static v3*PP;static uint8_t*VAL,*IND;static float*X,*Dir;static int*NRAY;
typedef struct{float t;int id;}Ray;static Ray**RAYS;static float (*QR)[9];
static v3*FD[2];static int FN[2];
static inline int idx(int x,int y,int z){return x+D[0]*(y+D[1]*z);}
static uint32_t pcg(uint32_t*s){uint32_t o=*s;*s=o*747796405u+2891336453u;uint32_t w=((o>>((o>>28)+4))^o)*277803737u;return(w>>22)^w;}
static float rnd(uint32_t*s){return(pcg(s)>>8)*(1.f/16777216.f);}
static uint32_t hsh(uint32_t a){a=(a^61)^(a>>16);a*=9;a^=a>>4;a*=0x27d4eb2d;a^=a>>15;return a;}
static void fib(v3*o,int n){for(int i=0;i<n;i++){float y=1-2*(i+.5f)/n,r=sqrtf(1-y*y),a=i*2.39996323f;o[i]=V(r*cosf(a),y,r*sinf(a));}}
static v3 rot(const float*m,v3 d){return V(m[0]*d.x+m[1]*d.y+m[2]*d.z,m[3]*d.x+m[4]*d.y+m[5]*d.z,m[6]*d.x+m[7]*d.y+m[8]*d.z);}
static void rrot(float*m,uint32_t*s){float u=rnd(s),a=2*PI*rnd(s),b=2*PI*rnd(s),p=sqrtf(1-u),q=sqrtf(u);float x=p*sinf(a),y=p*cosf(a),z=q*sinf(b),w=q*cosf(b);
  m[0]=1-2*(y*y+z*z);m[1]=2*(x*y-z*w);m[2]=2*(x*z+y*w);m[3]=2*(x*y+z*w);m[4]=1-2*(x*x+z*z);m[5]=2*(y*z-x*w);m[6]=2*(x*z-y*w);m[7]=2*(y*z+x*w);m[8]=1-2*(x*x+y*y);}

// ---------- threading ----------
static int cur,tot,chunk=64;static void(*jobf)(int);
static void*wk(void*a){(void)a;for(;;){int i=__sync_fetch_and_add(&cur,chunk);if(i>=tot)break;int e=i+chunk<tot?i+chunk:tot;for(;i<e;i++)jobf(i);}return 0;}
static int NTH=2;
static void par(void(*f)(int),int n){jobf=f;cur=0;tot=n;pthread_t t[64];for(int i=1;i<NTH;i++)pthread_create(&t[i],0,wk,0);wk(0);for(int i=1;i<NTH;i++)pthread_join(t[i],0);}

// ---------- probe placement ----------
static v3 AX[14];
static void jplace(int i){int x=i%D[0],y=(i/D[0])%D[1],z=i/(D[0]*D[1]);float s=fminf(st3[0],fminf(st3[1],st3[2]));
  v3 p=V(mn[0]+(x+.5f)*st3[0],mn[1]+(y+.5f)*st3[1],mn[2]+(z+.5f)*st3[2]);VAL[i]=1;
  if(hasG&&p.y<GY+.15f*s){if(GY-p.y<.75f*st3[1])p.y=GY+.2f*s;else VAL[i]=0;}
  for(int pass=0;pass<3&&VAL[i];pass++){int bk=0,hit=0;float bd=1e9;int bi=-1;float fd=1e9;int fi=-1;
    for(int k=0;k<14;k++){Hit h=closest(p,AX[k],1000);if(h.id==-1)continue;if(h.id==-2){if(h.t<fd){fd=h.t;fi=k;}continue;}
      uint32_t f=TF[h.id];if(f&2)continue;int back=dot(TN[h.id],AX[k])>0&&!(f&5);hit++;if(back){bk++;if(h.t<bd){bd=h.t;bi=k;}}else if(h.t<fd){fd=h.t;fi=k;}}
    if(bk>=8){if(bd<.2f*s&&pass<2)VAL[i]=2,p=add(p,mul(AX[bi],bd+.12f*s));else VAL[i]=0;continue;}
    float c=.18f*s;if(fi>=0&&fd<c){v3 q=add(p,mul(AX[fi],fd-c));if(closest(p,mul(AX[fi],-1),c-fd+.05f*s).id==-1)p=q;}
    break;}
  PP[i]=p;}

// ---------- edges: blocked segments between neighbouring probes ----------
typedef struct{uint8_t b;float f,sx,sz;}Edge; // b:1 blocked (2 = one end lies in a solid), f:split fraction (lattice), sx/sz slope of y split
static Edge*ED; // 3 per probe (+x,+y,+z)
static Hit solidHit(v3 o,v3 d,float tmax){float t0=0;for(int k=0;k<8;k++){Hit h=closest(o,d,tmax-t0);if(h.id<0){h.t+=t0;return h;}if(!(TF[h.id]&3)){h.t+=t0;return h;}float a=h.t+1e-3f;o=add(o,mul(d,a));t0+=a;if(t0>=tmax)break;}Hit m={tmax,-1};return m;}
static void jedge(int i){int c[3]={i%D[0],(i/D[0])%D[1],i/(D[0]*D[1])};
  for(int a=0;a<3;a++){Edge*e=&ED[3*i+a];memset(e,0,sizeof*e);if(c[a]+1>=D[a])continue;int j=i+(a==0?1:a==1?D[0]:D[0]*D[1]);
    float org=mn[a]+(c[a]+.5f)*st3[a];
    if(!VAL[i]&&!VAL[j])continue;
    if(!VAL[i]||!VAL[j]){e->b=2;e->f=VAL[i]?1:0; // surface as seen from the valid end
      v3 q=V(mn[0]+(c[0]+.5f)*st3[0],mn[1]+(c[1]+.5f)*st3[1],mn[2]+(c[2]+.5f)*st3[2]);if(VAL[i])(&q.x)[a]+=st3[a];v3 o=VAL[i]?PP[i]:PP[j],d=sub(q,o);float l=len(d);d=mul(d,1/l);
      Hit h=solidHit(o,d,l);if(h.id>=0){v3 m=add(o,mul(d,h.t));e->f=clampf(((&m.x)[a]-org)/st3[a],0,1);}continue;}
    v3 d=sub(PP[j],PP[i]);float l=len(d);d=mul(d,1/l);Hit h=solidHit(PP[i],d,l);if(h.id==-1)continue;
    Hit g=solidHit(PP[j],mul(d,-1),l);v3 m0=add(PP[i],mul(d,h.t)),m1=g.id==-1?m0:sub(PP[j],mul(d,g.t));v3 m=mul(add(m0,m1),.5f);
    e->b=VAL[i]==2||VAL[j]==2?2:1;e->f=((a==0?m.x:a==1?m.y:m.z)-org)/st3[a];
    if(a==1&&h.id>=0){v3 n=TN[h.id];if(fabsf(n.y)>.3f){e->sx=-n.x/n.y*st3[0]/st3[1];e->sz=-n.z/n.y*st3[2]/st3[1];}}}}

// ---------- cells ----------
static uint8_t*CB; // rgb8: for each of the 8 sides (octants) of the cell walls, 3 bits = axes that must snap to that side
static uint8_t*CE; // rgba8: split x,y,z ; a = y slope nibbles
static const int SM[3][3]={{1,4,5},{2,8,10},{3,12,15}}; // edges (u + 2w) that touch the fragment's side
static int cellOn=0;
static inline float dec(uint8_t c){return c/127.f-.5f;}
static int differs(int i,int j){const float*a=X+(size_t)i*NL,*b=X+(size_t)j*NL;
  #define CHK(u,w,fl) if(fabsf((u)-(w))>.22f*((u)>(w)?(u):(w))+(fl))return 1;
  CHK(a[0],b[0],.0015f) for(int k=0;k<NS;k++){float u=lum3(a+4+4*k),w=lum3(b+4+4*k);CHK(u,w,.0008f)} float u=lum3(a+4+4*NS),w=lum3(b+4+4*NS);CHK(u,w,.004f*lum3(a+4+4*NS)+1e-4f)
  return 0;}
static void jcell(int i){int c[3]={i%D[0],(i/D[0])%D[1],i/(D[0]*D[1])};uint8_t*o=CE+4*i;o[0]=o[1]=o[2]=255;o[3]=0x88;CB[3*i]=CB[3*i+1]=CB[3*i+2]=0;unsigned eb[3]={0,0,0};
  if(c[0]+1>=D[0]||c[1]+1>=D[1]||c[2]+1>=D[2])return;int sd[3]={1,D[0],D[0]*D[1]};
  int use=0;for(int a=0;a<3&&!use;a++)for(int q=0;q<4;q++){int p=i+(q&1?sd[(a+1)%3]:0)+(q&2?sd[(a+2)%3]:0);int b=ED[3*p+a].b;if(b==2||(b&&differs(p,p+sd[a]))){use=1;break;}}
  if(!use)return;
  for(int a=0;a<3;a++){int u=(a+1)%3,w=(a+2)%3;float s=0,n=0,kx=0,kz=0;
    for(int pass=0;pass<2;pass++){if(pass){if(!n)break;kx/=n;kz/=n;}
      for(int q=0;q<4;q++){int p=i+(q&1?sd[u]:0)+(q&2?sd[w]:0);Edge*e=&ED[3*p+a];if(!e->b)continue;
        if(!pass){n++;eb[a]|=1u<<q;kx+=clampf(e->sx,-.87f,.87f);kz+=clampf(e->sz,-.87f,.87f);}
        else{float fu=(q&1)-.5f,fw=(q>>1)-.5f;s+=clampf(e->f,-.4f,1.4f)-(a==1?kz*fu+kx*fw:0);}}} // a==1: u=z,w=x
    if(!n)continue;s/=n;int cc=(int)((s+.5f)*127+.5f);o[a]=cc<0?0:cc>254?254:cc;
    if(a==1){int x=(int)floorf(kx*8+8.5f),z=(int)floorf(kz*8+8.5f);x=x<0?0:x>15?15:x;z=z<0?0:z>15?15:z;o[3]=x<<4|z;}}
  // smallest set of snapped axes that leaves no blocked edge between the probes used by a side
  if(eb[0]|eb[1]|eb[2])for(int oc=0;oc<8;oc++){static const int sub[8]={0,2,1,4,3,6,5,7};int wl=(eb[0]?1:0)|(eb[1]?2:0)|(eb[2]?4:0),m=wl;
    for(int z=0;z<8;z++){int r[3],ok=1;if(sub[z]&~wl)continue;for(int a=0;a<3;a++)r[a]=sub[z]>>a&1?oc>>a&1:2;for(int a=0;a<3;a++)if(r[a]==2&&(eb[a]&SM[r[(a+1)%3]][r[(a+2)%3]]))ok=0;if(ok){m=sub[z];break;}}
    for(int a=0;a<3;a++)if(m>>a&1){int bit=3*oc+a;CB[3*i+bit/8]|=1<<(bit&7);}}}
// 8 node weights at a point (mirrors GLSL giCoord + trilinear)
static int lookup(v3 p,int*id,float*w){float t[3]={(p.x-mn[0])/st3[0]-.5f,(p.y-mn[1])/st3[1]-.5f,(p.z-mn[2])/st3[2]-.5f};
  if(t[0]<-1||t[2]<-1||t[0]>D[0]||t[2]>D[2]||t[1]>D[1])return 0;int c[3];float f[3];
  for(int a=0;a<3;a++){float m=D[a]-1.001f;t[a]=clampf(t[a],0,m);c[a]=(int)t[a];f[a]=t[a]-c[a];}
  int i=idx(c[0],c[1],c[2]);
  if(cellOn){const uint8_t*e=CE+4*i;float g[3]={f[0],f[1],f[2]};
    unsigned cb=CB[3*i]|CB[3*i+1]<<8|CB[3*i+2]<<16;
    if(cb){float k[3]={dec(e[0]),dec(e[1])+((e[3]>>4)-8)*.125f*(g[0]-.5f)+((e[3]&15)-8)*.125f*(g[2]-.5f),dec(e[2])};int oc=0;for(int a=0;a<3;a++)if(e[a]!=255&&g[a]>=k[a])oc|=1<<a;
      for(int a=0;a<3;a++)if(cb>>(3*oc+a)&1)f[a]=oc>>a&1;}}
  int n=0;for(int q=0;q<8;q++){float ww=(q&1?f[0]:1-f[0])*(q&2?f[1]:1-f[1])*(q&4?f[2]:1-f[2]);if(ww<1e-4f)continue;id[n]=i+(q&1)+(q&2?D[0]:0)+(q&4?D[0]*D[1]:0);w[n++]=ww;}return n;}

// ---------- direct stage: trace, shade with sun/lamps, store hits ----------
static float lampE(const Lamp*l,v3 p,v3*dir,float*dist){v3 d=sub(l->p,p);float r2=dot(d,d),r=sqrtf(r2);*dist=r;d=mul(d,1/(r+1e-9f));*dir=d;float e=1/(r2<.09f?.09f:r2);
  if(l->spot){float c=-dot(d,l->d);float t=clampf((c-l->co)/(l->ci-l->co+1e-6f),0,1);e*=t*t*(3-2*t);}return e;}
static void sunAt(v3 p,v3 n,const float*alb,float w,float*o,v3 wd){for(int k=0;k<NS;k++){float c=dot(n,SUN[k]);if(c<=0)continue;float t=through(p,SUN[k],1e4);if(t<=0)continue;c*=t*w;
    float r=alb[0]*c,g=alb[1]*c,b=alb[2]*c;float*q=o+4+4*k;q[0]+=r;q[1]+=g;q[2]+=b;q[3]+=(.2126f*r+.7152f*g+.0722f*b)*wd.y;}}
static float LCUT=1e-4f,LR2=1e12f; // potong lampu jauh (kompleks besar)
static void lampAt(v3 p,v3 n,const float*alb,float w,float*o,v3 wd,uint32_t*s,int ns){if(!NLm)return;float cdf[MAXL];float sum=0;
  for(int k=0;k<NLm;k++){v3 q=sub(LP[k].p,p);if(dot(q,q)>LR2){cdf[k]=sum;continue;}v3 d;float r;float e=lampE(&LP[k],p,&d,&r)*lum3(LP[k].c);float c=dot(n,d);sum+=c>0?e*c:0;cdf[k]=sum;}
  if(sum<1e-7f)return;for(int j=0;j<ns;j++){float u=(j+rnd(s))/ns*sum;int k=0;while(k<NLm-1&&cdf[k]<u)k++;v3 d;float r;lampE(&LP[k],p,&d,&r);float tr=r>lclear?through(p,d,r-lclear):1;if(tr<=0)continue;
    float L=tr*sum/lum3(LP[k].c)*w/ns;float c[3]={alb[0]*LP[k].c[0]*L,alb[1]*LP[k].c[1]*L,alb[2]*LP[k].c[2]*L},l=lum3(c);float*q=o+4+4*NS;q[0]+=c[0];q[1]+=c[1];q[2]+=c[2];q[3]+=l*wd.x;q[4]+=l*wd.y;q[5]+=l*wd.z;}}
static void jdirect(int i){float*o=Dir+(size_t)i*NL;memset(o,0,NL*4);if(!VAL[i])return;uint32_t s=hsh(i+1);v3 p=PP[i];int set=0,n=FN[0];
  // indoor test: few rays see the sky -> use the dense set
  {int sky=0,m=FN[0]<128?FN[0]:128;for(int k=0;k<m;k++){v3 d=FD[0][k*FN[0]/m];if(d.y>0&&closest(p,d,1e4).id==-1)sky++;}if(sky<m*.13f&&IM>1){set=1;n=FN[1];IND[i]=1;}}
  rrot(QR[i],&s);Ray*R=malloc(n*sizeof(Ray));RAYS[i]=R;NRAY[i]=n;float w=1.f/n;int bk=0;
  for(int k=0;k<n;k++){v3 d=rot(QR[i],FD[set][k]);v3 q=p;float t0=0;Hit h;
    for(int g=0;;g++){h=closest(q,d,1e4);if(h.id>=0&&g<12){float f=trans(TF[h.id]);if(f>0&&rnd(&s)<f){float a=h.t+2e-3f;q=add(q,mul(d,a));t0+=a;continue;}}break;}
    R[k].t=t0+h.t;R[k].id=h.id;
    if(h.id==-1){float L=d.y>0?1:hasG?GL:.25f;o[0]+=L*w;o[1]+=L*w*d.x;o[2]+=L*w*d.y;o[3]+=L*w*d.z;
      if(d.y<0&&!hasG)for(int z=0;z<NS;z++)if(SUN[z].y>0){float c=.25f*SUN[z].y*w;float*u=o+4+4*z;u[0]+=c;u[1]+=c;u[2]+=c;u[3]+=c*d.y;}
      continue;}
    v3 nn;const float*alb;if(h.id==-2){nn=V(0,1,0);alb=GA;}else{nn=TN[h.id];if(dot(nn,d)>0){nn=mul(nn,-1);if(!(TF[h.id]&7))bk++;}alb=TA+3*h.id;
      const float*e=TE+3*h.id;if(e[0]+e[1]+e[2]>0){float c[3]={e[0]*PI*w,e[1]*PI*w,e[2]*PI*w},l=lum3(c);float*u=o+4+4*NS;u[0]+=c[0];u[1]+=c[1];u[2]+=c[2];u[3]+=l*d.x;u[4]+=l*d.y;u[5]+=l*d.z;}}
    v3 hp=add(add(q,mul(d,h.t)),mul(nn,2e-3f));
    sunAt(hp,nn,alb,w,o,d);lampAt(hp,nn,alb,w,o,d,&s,set?1:3);}
  if(bk>.6f*n){VAL[i]=0;memset(o,0,NL*4);free(R);RAYS[i]=0;NRAY[i]=0;return;}
  for(int k=0;k<NLm;k++){if(LP[k].rt)continue;{v3 q=sub(LP[k].p,p);if(dot(q,q)>LR2)continue;}v3 d;float r;float e=lampE(&LP[k],p,&d,&r);if(lum3(LP[k].c)/(r*r+1)<LCUT)continue;float tr=0,tw=0;for(int j=0;j<8;j++){v3 q=p;if(j){v3 a=V((rnd(&s)-.5f)*st3[0],(rnd(&s)-.5f)*st3[1],(rnd(&s)-.5f)*st3[2]);float l=len(a);if(closest(p,mul(a,1/l),l+.02f).id!=-1)continue;q=add(p,a);}
      v3 dd;float rr;float ee=lampE(&LP[k],q,&dd,&rr);tw++;if(ee>0)tr+=ee*(rr>lclear?through(q,dd,rr-lclear):1);}e=tr/tw*.25f;if(e<=0)continue;
    float c[3]={LP[k].c[0]*e,LP[k].c[1]*e,LP[k].c[2]*e},l=lum3(c);float*u=o+4+4*NS;u[0]+=c[0];u[1]+=c[1];u[2]+=c[2];u[3]+=l*d.x;u[4]+=l*d.y;u[5]+=l*d.z;}}
// ---------- indirect gather from previous volume ----------
static float*Xn;
static void jgather(int i){float*o=Xn+(size_t)i*NL;memcpy(o,Dir+(size_t)i*NL,NL*4);if(!VAL[i])return;int n=NRAY[i];float w=1.f/n;v3*F=FD[n==FN[1]&&IND[i]?1:0];
  for(int k=0;k<n;k++){Ray r=RAYS[i][k];if(r.id==-1)continue;v3 d=rot(QR[i],F[k]);v3 nn;const float*alb;if(r.id==-2){nn=V(0,1,0);alb=GA;}else{nn=TN[r.id];if(dot(nn,d)>0)nn=mul(nn,-1);alb=TA+3*r.id;}
    v3 p=add(add(PP[i],mul(d,r.t)),mul(nn,.2f*st3[0]));int id[8];float ww[8];int m=lookup(p,id,ww);float al=lum3(alb)*w;
    if(!m){float L=al*(.5f+.5f*nn.y+GL*(.5f-.5f*nn.y));o[0]+=L;o[1]+=L*d.x;o[2]+=L*d.y;o[3]+=L*d.z;continue;}
    float a[4+4*MAXS+6];memset(a,0,NL*4);for(int q=0;q<m;q++){const float*x=X+(size_t)id[q]*NL;float u=ww[q];for(int z=0;z<NL;z++)a[z]+=x[z]*u;}
    float L=al*fmaxf(a[0]*.1f,a[0]+2*(a[1]*nn.x+a[2]*nn.y+a[3]*nn.z));o[0]+=L;o[1]+=L*d.x;o[2]+=L*d.y;o[3]+=L*d.z;
    for(int z=0;z<NS;z++){float*c=a+4+4*z,l=lum3(c);if(l<1e-7f)continue;float g=fmaxf(.1f,1+2*c[3]/l*nn.y)*w;float R=c[0]*g*alb[0],G=c[1]*g*alb[1],B=c[2]*g*alb[2];float*u=o+4+4*z;u[0]+=R;u[1]+=G;u[2]+=B;u[3]+=(.2126f*R+.7152f*G+.0722f*B)*d.y;}
    float*c=a+4+4*NS,l=lum3(c);if(l>1e-7f){float g=fmaxf(.1f,1+2*(c[3]*nn.x+c[4]*nn.y+c[5]*nn.z)/l)*w;float q[3]={c[0]*g*alb[0],c[1]*g*alb[1],c[2]*g*alb[2]},e=lum3(q);float*u=o+4+4*NS;u[0]+=q[0];u[1]+=q[1];u[2]+=q[2];u[3]+=e*d.x;u[4]+=e*d.y;u[5]+=e*d.z;}}}
// ---------- denoise: 7-tap, never across a blocked edge, per layer range weight ----------
static float*dsrc,*ddst;static int dpass;
static void jden(int i){float*o=ddst+(size_t)i*NL;const float*s=dsrc+(size_t)i*NL;memcpy(o,s,NL*4);if(!VAL[i])return;int g0=dpass>0&&!IND[i]?NS+1:0; // outdoors only the lamp layer gets more passes

  int c[3]={i%D[0],(i/D[0])%D[1],i/(D[0]*D[1])},sd[3]={1,D[0],D[0]*D[1]};int nb[6],n=0;
  for(int a=0;a<3;a++){if(c[a]+1<D[a]&&!ED[3*i+a].b&&VAL[i+sd[a]])nb[n++]=i+sd[a];if(c[a]>0&&!ED[3*(i-sd[a])+a].b&&VAL[i-sd[a]])nb[n++]=i-sd[a];}
  float rs=IND[i]?.6f:.15f;float wt[MAXS+2];for(int g=0;g<NS+2;g++)wt[g]=1;
  for(int q=0;q<n;q++){const float*b=dsrc+(size_t)nb[q]*NL;for(int g=g0;g<NS+2;g++){int at=g==0?0:4*g,ct=g==NS+1?6:4;float la=g?lum3(s+at):s[0],lb=g?lum3(b+at):b[0];float dl=(la-lb)/((g==NS+1?.6f:rs)*.5f*(la+lb)+1e-6f);float w=.6f/(1+dl*dl);
      wt[g]+=w;for(int z=0;z<ct;z++)o[at+z]+=w*b[at+z];}}
  for(int g=g0;g<NS+2;g++){int at=g==0?0:4*g,ct=g==NS+1?6:4;float w=1/wt[g];for(int z=0;z<ct;z++)o[at+z]*=w;}}
static void denoise(float*a,float*tmp){for(dpass=0;dpass<DN;dpass++){dsrc=a;ddst=tmp;par(jden,NP);memcpy(a,tmp,(size_t)NP*NL*4);}}
// fill invalid probes from valid neighbours, nearest shells first
static void dilate(float*a){uint8_t*f=malloc(NP),*g=malloc(NP);memcpy(f,VAL,NP);
  for(int it=0;it<200;it++){int ch=0,left=0;memcpy(g,f,NP);for(int z=0,i=0;z<D[2];z++)for(int y=0;y<D[1];y++)for(int x=0;x<D[0];x++,i++){if(f[i])continue;float w=0;float*o=a+(size_t)i*NL;memset(o,0,NL*4);
      for(int c=-1;c<=1;c++)for(int b=-1;b<=1;b++)for(int e=-1;e<=1;e++){int X0=x+e,Y0=y+b,Z0=z+c;if(X0<0||Y0<0||Z0<0||X0>=D[0]||Y0>=D[1]||Z0>=D[2])continue;int j=idx(X0,Y0,Z0);if(!f[j])continue;float q=1.f/(e*e+b*b+c*c);w+=q;for(int k=0;k<NL;k++)o[k]+=q*a[(size_t)j*NL+k];}
      if(w>0){for(int k=0;k<NL;k++)o[k]/=w;g[i]=1;ch++;}else left++;}
    memcpy(f,g,NP);if(!ch||!left)break;}
  free(f);free(g);}

static int fcmp(const void*a,const void*b){float x=*(float*)a,y=*(float*)b;return x<y?-1:x>y;}
static float pct(float*v,int n,float p){qsort(v,n,4,fcmp);float r=v[(int)((n-1)*p)];return r>1e-6f?r:1e-6f;}
static uint8_t q8(float x){x=x*255+.5f;return x<0?0:x>255?255:(uint8_t)x;}
static uint8_t s8(float x){return q8(clampf(x,-1,1)*.5f*254/255+127.f/255);} // signed, 127 = 0

int main(int ac,char**av){if(ac<4){fprintf(stderr,"usage: gibake scene.bin cfg.json outdir\n");return 1;}double t0=now(),t1;
  // scene
  FILE*f=fopen(av[1],"rb");if(!f)die("cannot open",av[1]);char mg[4];uint32_t nt;if(fread(mg,1,4,f)!=4||memcmp(mg,"KIG1",4)||fread(&nt,4,1,f)!=1)die("bad scene",av[1]);
  TP=malloc(36L*nt+4);TA=malloc(12L*nt+4);TE=malloc(12L*nt+4);TF=malloc(4L*nt+4);TN=malloc(12L*nt+4);NT=0;
  for(uint32_t i=0;i<nt;i++){struct{float p[9],a[3],e[3];uint32_t f;}r;if(fread(&r,64,1,f)!=1)die("truncated scene",av[1]);v3 a=V(r.p[0],r.p[1],r.p[2]),b=V(r.p[3],r.p[4],r.p[5]),c=V(r.p[6],r.p[7],r.p[8]);v3 n=cross(sub(b,a),sub(c,a));if(!(dot(n,n)>1e-16f))continue;
    memcpy(TP+9*NT,r.p,36);for(int k=0;k<3;k++)TA[3*NT+k]=clampf(r.a[k],0,.95f);memcpy(TE+3*NT,r.e,12);TF[NT]=r.f;TN[NT]=nrm(n);NT++;}
  fclose(f);
  // cfg
  f=fopen(av[2],"rb");if(!f)die("cannot open",av[2]);fseek(f,0,SEEK_END);long L=ftell(f);rewind(f);char*b=malloc(L+1);if(fread(b,1,L,f)!=(size_t)L)die("read",av[2]);b[L]=0;fclose(f);jp=b;J*C=jparse();
  float dm[3];if(jarr(jg(C,"min"),mn,3)<3||jarr(jg(C,"size"),sz,3)<3||jarr(jg(C,"dim"),dm,3)<3)die("cfg needs min,size,dim",0);for(int k=0;k<3;k++){D[k]=dm[k];st3[k]=sz[k]/D[k];if(D[k]<2)die("dim must be >=2",0);}
  NP=D[0]*D[1]*D[2];NR=jnum(C,"rays",128);BO=jnum(C,"bounces",2);HALF=jnum(C,"half",0);IM=jnum(C,"indoorMul",16);DN=jnum(C,"denoise",4);NTH=jnum(C,"threads",2);lclear=jnum(C,"lampClear",.2);LCUT=jnum(C,"lampCut",1e-4);{float q=jnum(C,"lampR",1e6);LR2=q*q;}
  if(NTH<1)NTH=1;if(NTH>64)NTH=64;if(IM<1)IM=1;
  J*s=jg(C,"suns");if(s)for(int i=0;i<s->c&&NS<MAXS;i++){float d[3]={0,1,0};jarr(s->v[i]->t=='a'?s->v[i]:jg(s->v[i],"dir"),d,3);SUN[NS++]=nrm(V(d[0],d[1],d[2]));}
  s=jg(C,"lamps");if(s){if(s->c>MAXL)fprintf(stderr,"warning: only the first %d of %d lamps are used\n",MAXL,s->c);for(int i=0;i<s->c&&NLm<MAXL;i++){Lamp*l=&LP[NLm];memset(l,0,sizeof*l);float p[3],q[5];if(jarr(jg(s->v[i],"p"),p,3)<3||jarr(jg(s->v[i],"c"),l->c,3)<3)die("lamp needs p and c",0);if(lum3(l->c)<=0)continue;l->p=V(p[0],p[1],p[2]);
    if(jarr(jg(s->v[i],"spot"),q,5)==5){l->spot=1;l->d=nrm(V(q[0],q[1],q[2]));l->ci=q[3];l->co=q[4];}l->rt=jnum(s->v[i],"rt",0);NLm++;}}
  s=jg(C,"ground");if(s){hasG=1;GY=jnum(s,"y",0);jarr(jg(s,"albedo"),GA,3);}GL=lum3(GA);
  NL=4+4*NS+6;
  // bvh
  if(NT){ord=malloc(4L*NT);cen=malloc(12L*NT);tb=malloc(24L*NT);for(int i=0;i<NT;i++){ord[i]=i;for(int k=0;k<3;k++){float a=TP[9*i+k],c=TP[9*i+3+k],d=TP[9*i+6+k];tb[6*i+k]=fminf(a,fminf(c,d));tb[6*i+3+k]=fmaxf(a,fmaxf(c,d));cen[3*i+k]=.5f*(tb[6*i+k]+tb[6*i+3+k]);}}
    bn=malloc(sizeof(BN)*2L*NT);build(0,NT);N4=aligned_alloc(64,sizeof(Node4)*((long)nbn+64)/64*64+64);T4=aligned_alloc(64,((sizeof(Tri4)*(long)(nbn+1))/64+1)*64);coll(0);free(bn);free(cen);free(tb);free(ord);}
  printf("scene %d tris, bvh %d nodes, grid %dx%dx%d=%d probes, %d suns, %d lamps  %.1fs\n",NT,nn4,D[0],D[1],D[2],NP,NS,NLm,now()-t0);fflush(stdout);
  for(int i=0,k=0;i<27;i++){int x=i%3-1,y=i/3%3-1,z=i/9-1,m=abs(x)+abs(y)+abs(z);if(m==1||m==3)AX[k++]=nrm(V(x+1e-4f,y+2e-4f,z+3e-4f));}
  PP=malloc(sizeof(v3)*NP);VAL=calloc(NP,1);IND=calloc(NP,1);ED=calloc(3L*NP,sizeof(Edge));CE=malloc(4L*NP);CB=calloc(NP,3);size_t VB=(size_t)NP*NL*4;X=calloc(1,VB);Dir=calloc(1,VB);Xn=calloc(1,VB);float*tmp=malloc(VB);
  RAYS=calloc(NP,sizeof(void*));NRAY=calloc(NP,4);QR=malloc(36L*NP);
  for(int k=0;k<2;k++){FN[k]=k?NR*IM:NR;FD[k]=malloc(sizeof(v3)*FN[k]);fib(FD[k],FN[k]);}
  t1=now();par(jplace,NP);par(jdirect,NP);int nv=0,ni=0;for(int i=0;i<NP;i++){nv+=VAL[i]>0;ni+=IND[i];}
  printf("direct: %d valid, %d indoor probes  %.1fs\n",nv,ni,now()-t1);fflush(stdout);
  t1=now();par(jedge,NP);int nb=0;for(int i=0;i<3*NP;i++)nb+=ED[i].b;
  memcpy(X,Dir,VB);denoise(X,tmp);dilate(X);par(jcell,NP);cellOn=1;printf("edges: %d blocked  %.1fs\n",nb,now()-t1);fflush(stdout);
  t1=now();for(int it=0;it<BO;it++){par(jgather,NP);float*q=X;X=Xn;Xn=q;denoise(X,tmp);dilate(X);par(jcell,NP);}
  int nc=0;for(int i=0;i<NP;i++)nc+=CE[4*i]!=255||CE[4*i+1]!=255||CE[4*i+2]!=255;
  printf("bounces: %d passes, %d split cells  %.1fs\n",BO,nc,now()-t1);
  // ---------- encode ----------
  float*v=malloc(4L*NP);float sc[MAXS+2],op[MAXS][3];
  for(int i=0;i<NP;i++)v[i]=X[(size_t)i*NL];sc[0]=fmaxf(pct(v,NP,.9995f),.5f+.5f*GL);
  for(int k=0;k<=NS;k++){for(int i=0;i<NP;i++){float*c=X+(size_t)i*NL+4+4*k;v[i]=fmaxf(c[0],fmaxf(c[1],c[2]));}sc[k+1]=pct(v,NP,k==NS?.9985f:.9998f);}
  for(int k=0;k<NS;k++)for(int c=0;c<3;c++)op[k][c]=SUN[k].y>0?.5f*GA[c]*SUN[k].y:0;
  mkdir(av[3],0777);char pa[4096];snprintf(pa,4096,"%s/gi.bin",av[3]);FILE*o=fopen(pa,"wb");if(!o)die("cannot write",pa);
  uint8_t*B=malloc(4L*NP);long off=0,offs[MAXS+4];int no=0;
  #define OUT(bpp) offs[no++]=off;if(fwrite(B,bpp,NP,o)!=(size_t)NP)die("write",pa);off+=(long)(bpp)*NP;
  memcpy(B,CE,4L*NP);OUT(4)
  long cbo=off;if(fwrite(CB,3,NP,o)!=(size_t)NP)die("write",pa);off+=3L*NP;
  for(int i=0;i<NP;i++){float*c=X+(size_t)i*NL;float l=fmaxf(c[0],1e-6f);B[4*i]=q8(sqrtf(clampf(l/sc[0],0,1)));for(int k=0;k<3;k++)B[4*i+1+k]=s8(c[1+k]/l);}OUT(4)
  for(int i=0;i<NP;i++){float*c=X+(size_t)i*NL+4+4*NS;for(int k=0;k<3;k++)B[4*i+k]=q8(sqrtf(clampf(c[k]/sc[NS+1],0,1)));float u=0,w=0;for(int k=0;k<NS;k++){float*q=X+(size_t)i*NL+4+4*k;u+=q[3]/sc[k+1];w+=lum3(q)/sc[k+1];}B[4*i+3]=s8(w>1e-6f?u/w:0);}OUT(4)
  for(int i=0;i<NP;i++){float*c=X+(size_t)i*NL+4+4*NS;float l=fmaxf(lum3(c),1e-9f);for(int k=0;k<3;k++)B[3*i+k]=s8(c[3+k]/l);}OUT(3)
  for(int k=0;k<NS;k++){if(!HALF){for(int i=0;i<NP;i++){float*c=X+(size_t)i*NL+4+4*k;for(int q=0;q<3;q++)B[4*i+q]=q8(sqrtf(clampf(c[q]/sc[k+1],0,1)));B[4*i+3]=s8(c[3]/fmaxf(lum3(c),1e-9f));}OUT(4)}
    else{for(int i=0;i<NP;i++){float*c=X+(size_t)i*NL+4+4*k,e[3];for(int q=0;q<3;q++)e[q]=sqrtf(clampf(c[q]/sc[k+1],0,1));float y=.25f*e[0]+.5f*e[1]+.25f*e[2],co=0,cg=0;if(y>1e-4f){co=(e[0]-e[2])/y;cg=(e[1]-.5f*(e[0]+e[2]))/y;}
        int a=(int)floorf(co/.6f*7+7.5f),g=(int)floorf(cg/.4f*7+7.5f);a=a<0?0:a>14?14:a;g=g<0?0:g>14?14:g;B[2*i]=q8(y);B[2*i+1]=a<<4|g;}OUT(2)}}
  fclose(o);
  snprintf(pa,4096,"%s/gi.json",av[3]);o=fopen(pa,"w");if(!o)die("cannot write",pa);
  fprintf(o,"{\"version\":1,\"bin\":\"gi.bin\",\"min\":[%g,%g,%g],\"size\":[%g,%g,%g],\"dim\":[%d,%d,%d],\"groundLum\":%g,\"half\":%s,\n\"suns\":[",mn[0],mn[1],mn[2],sz[0],sz[1],sz[2],D[0],D[1],D[2],hasG?GL:.25f,HALF?"true":"false");
  for(int k=0;k<NS;k++)fprintf(o,"%s{\"dir\":[%g,%g,%g],\"scale\":%g,\"open\":[%g,%g,%g]}",k?",":"",SUN[k].x,SUN[k].y,SUN[k].z,sc[k+1],op[k][0],op[k][1],op[k][2]);
  fprintf(o,"],\n\"skyScale\":%g,\"lampScale\":%g,\"channels\":[\n{\"name\":\"cell\",\"fmt\":\"rgba8\",\"offset\":%ld},\n{\"name\":\"sides\",\"fmt\":\"rgb8\",\"offset\":%ld},\n{\"name\":\"sky\",\"fmt\":\"rgba8\",\"offset\":%ld},\n{\"name\":\"lamp\",\"fmt\":\"rgba8\",\"offset\":%ld},\n{\"name\":\"lampDir\",\"fmt\":\"rgb8\",\"offset\":%ld}",sc[0],sc[NS+1],offs[0],cbo,offs[1],offs[2],offs[3]);
  for(int k=0;k<NS;k++)fprintf(o,",\n{\"name\":\"sun%d\",\"fmt\":\"%s\",\"offset\":%ld}",k,HALF?"ycc16":"rgba8",offs[4+k]);
  fprintf(o,"],\"bytes\":%ld}\n",off);fclose(o);
  if(jnum(C,"dump",0)){snprintf(pa,4096,"%s/dump.f32",av[3]);o=fopen(pa,"wb");fwrite(X,1,VB,o);fclose(o);snprintf(pa,4096,"%s/valid.u8",av[3]);o=fopen(pa,"wb");for(int i=0;i<NP;i++)fputc((VAL[i]>0)|IND[i]<<1,o);fclose(o);}
  printf("wrote %s/gi.bin %.2f MB  total %.1fs\n",av[3],off/1048576.0,now()-t0);return 0;}
