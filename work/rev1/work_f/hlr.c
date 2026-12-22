/* Garis tersembunyi analitik: tiap segmen dipotong thd semua segitiga penutup (proyeksi ortogonal).
   tri: nt*9 (x,y,d)*3 ; d = kedalaman ke arah pengamat (besar = dekat). seg: ne*6. eps: toleransi (m) per segmen.
   out: pasangan t0,t1 terlihat; cnt per segmen. */
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double X0,Y0,CS; static int NX,NY; static int *head,*nxt,*item; static int nit,cap;
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return x<y?-1:x>y;}
static const double *T; static int NT; static double *PL; /* bidang d=a x+b y+c */
void hlr_init(int nt,const double*tri,double x0,double y0,double x1,double y1,double cs){
  int i,j,k; T=tri;NT=nt;X0=x0;Y0=y0;CS=cs;NX=(int)((x1-x0)/cs)+1;NY=(int)((y1-y0)/cs)+1;
  free(head);free(nxt);free(item);free(PL); head=malloc(sizeof(int)*NX*NY);for(i=0;i<NX*NY;i++)head[i]=-1; cap=nt*8+1024;nit=0;nxt=malloc(sizeof(int)*cap);item=malloc(sizeof(int)*cap);
  PL=malloc(sizeof(double)*3*nt);
  for(i=0;i<nt;i++){const double*t=tri+9*i;double ax=t[0],ay=t[1],bx=t[3]-ax,by=t[4]-ay,cx=t[6]-ax,cy=t[7]-ay,D=bx*cy-by*cx;
    if(fabs(D)<1e-10){PL[3*i]=NAN;continue;}
    double bd=t[5]-t[2],cd=t[8]-t[2]; PL[3*i]=(bd*cy-cd*by)/D; PL[3*i+1]=(bx*cd-cx*bd)/D; PL[3*i+2]=t[2]-PL[3*i]*ax-PL[3*i+1]*ay;
    double mx=fmin(ax,fmin(t[3],t[6])),Mx=fmax(ax,fmax(t[3],t[6])),my=fmin(ay,fmin(t[4],t[7])),My=fmax(ay,fmax(t[4],t[7]));
    int i0=(int)((mx-x0)/cs),i1=(int)((Mx-x0)/cs),j0=(int)((my-y0)/cs),j1=(int)((My-y0)/cs);
    if(i0<0)i0=0;if(j0<0)j0=0;if(i1>=NX)i1=NX-1;if(j1>=NY)j1=NY-1;
    for(j=j0;j<=j1;j++)for(k=i0;k<=i1;k++){ /* tolak sel yang seluruhnya di luar salah satu sisi */
      double qx=x0+k*cs,qy=y0+j*cs;int e,out=0;double s=D>0?1:-1;
      for(e=0;e<3&&!out;e++){const double*p=t+3*e,*q=t+3*((e+1)%3);double nx=-(q[1]-p[1])*s,ny=(q[0]-p[0])*s;
        double v=(qx-p[0])*nx+(qy-p[1])*ny+(nx>0?nx*cs:0)+(ny>0?ny*cs:0); if(v<0)out=1;}
      if(out)continue;
      if(nit>=cap){cap*=2;nxt=realloc(nxt,sizeof(int)*cap);item=realloc(item,sizeof(int)*cap);}
      item[nit]=i;nxt[nit]=head[j*NX+k];head[j*NX+k]=nit++;}
  }}
int hlr_run(int ne,const double*seg,const double*eps,double inset,double mingap,double*out,int*cnt,int maxout){
  int e,i,total=0;int*stamp=calloc(NT,sizeof(int));int hc=4096;double*H=malloc(sizeof(double)*2*hc);
  for(e=0;e<ne;e++){const double*s=seg+6*e;double dx=s[3]-s[0],dy=s[4]-s[1],dd=s[5]-s[2],L=hypot(dx,dy);int nh=0;cnt[e]=0;
    if(L<1e-6)continue;
    int i0=(int)((fmin(s[0],s[3])-X0)/CS),i1=(int)((fmax(s[0],s[3])-X0)/CS),j0=(int)((fmin(s[1],s[4])-Y0)/CS),j1=(int)((fmax(s[1],s[4])-Y0)/CS);
    if(i0<0)i0=0;if(j0<0)j0=0;if(i1>=NX)i1=NX-1;if(j1>=NY)j1=NY-1;int a,b,n;
    for(b=j0;b<=j1;b++)for(a=i0;a<=i1;a++){double cx=X0+(a+.5)*CS-s[0],cy=Y0+(b+.5)*CS-s[1];if(fabs(cx*dy-cy*dx)/L>CS*.7072)continue;
      for(n=head[b*NX+a];n>=0;n=nxt[n]){i=item[n];if(stamp[i]==e+1)continue;stamp[i]=e+1;if(isnan(PL[3*i]))continue;
        const double*t=T+9*i;double D=(t[3]-t[0])*(t[7]-t[1])-(t[4]-t[1])*(t[6]-t[0]);double sg=D>0?1:-1,lo=0,hi=1;int k,ok=1;
        for(k=0;k<3&&ok;k++){const double*p=t+3*k,*q=t+3*((k+1)%3);double nx=-(q[1]-p[1])*sg,ny=(q[0]-p[0])*sg,nl=hypot(nx,ny);if(nl<1e-12)continue;nx/=nl;ny/=nl;
          double f0=(s[0]-p[0])*nx+(s[1]-p[1])*ny-inset,f1=(s[3]-p[0])*nx+(s[4]-p[1])*ny-inset;
          if(f0<0&&f1<0)ok=0;else if(f0<0){double tt=f0/(f0-f1);if(tt>lo)lo=tt;}else if(f1<0){double tt=f0/(f0-f1);if(tt<hi)hi=tt;}}
        if(!ok||hi<=lo)continue;
        double g0=PL[3*i]*s[0]+PL[3*i+1]*s[1]+PL[3*i+2]-s[2]-eps[e],g1=PL[3*i]*s[3]+PL[3*i+1]*s[4]+PL[3*i+2]-s[5]-eps[e];
        double ga=g0+(g1-g0)*lo,gb=g0+(g1-g0)*hi;
        if(ga<=0&&gb<=0)continue; if(ga<0)lo=lo+(hi-lo)*ga/(ga-gb); else if(gb<0)hi=lo+(hi-lo)*ga/(ga-gb);
        if(hi<=lo)continue; if(nh>=hc){hc*=2;H=realloc(H,sizeof(double)*2*hc);} H[2*nh]=lo;H[2*nh+1]=hi;nh++;}}
    qsort(H,nh,2*sizeof(double),cmp);double cur=0,mg=mingap/L;
    for(i=0;i<=nh;i++){double lo=i<nh?H[2*i]:1.0,hi=i<nh?H[2*i+1]:1.0;
      if(lo-cur>mg){if(total>=maxout)goto done;out[2*total]=cur;out[2*total+1]=lo;total++;cnt[e]++;} if(hi>cur)cur=hi;}
  }
done: free(stamp);free(H);return total;}
/* kedalaman teratas pada titik (untuk uji garis luar) */
void hlr_top(int n,const double*p,double*d){int q;for(q=0;q<n;q++){double x=p[2*q],y=p[2*q+1];d[q]=-1e18;int a=(int)((x-X0)/CS),b=(int)((y-Y0)/CS);if(x<X0||y<Y0||a>=NX||b>=NY)continue;int m;
  for(m=head[b*NX+a];m>=0;m=nxt[m]){int i=item[m];if(isnan(PL[3*i]))continue;const double*t=T+9*i;int k,ps=0,ng=0;for(k=0;k<3;k++){const double*u=t+3*k,*v=t+3*((k+1)%3);double c=(v[0]-u[0])*(y-u[1])-(v[1]-u[1])*(x-u[0]);if(c>0)ps++;if(c<0)ng++;}
    if(ps&&ng)continue;double z=PL[3*i]*x+PL[3*i+1]*y+PL[3*i+2];if(z>d[q])d[q]=z;}}}
