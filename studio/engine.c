#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#define F float
static inline F fl(F x){return floorf(x);}
static inline F h3(int x,int y,int z){uint32_t h=(uint32_t)x*374761393u+(uint32_t)y*668265263u+(uint32_t)z*2147483647u*3u+(uint32_t)z*1274126177u;h=(h^(h>>13))*1274126177u;return (F)((h^(h>>16))&0xffffff)/16777215.f;}
static F vn(F x,F y,F z){int X=(int)fl(x),Y=(int)fl(y),Z=(int)fl(z);x-=X;y-=Y;z-=Z;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
 #define L(a,b,t) ((a)+((b)-(a))*(t))
 F a=L(h3(X,Y,Z),h3(X+1,Y,Z),x),b=L(h3(X,Y+1,Z),h3(X+1,Y+1,Z),x),c=L(h3(X,Y,Z+1),h3(X+1,Y,Z+1),x),d=L(h3(X,Y+1,Z+1),h3(X+1,Y+1,Z+1),x);return L(L(a,b,y),L(c,d,y),z);}
static F fb(F x,F y,F z,int o){F s=0,a=.5f;for(int i=0;i<o;i++){s+=a*vn(x,y,z);x=x*2.03f+11.3f;y=y*2.03f+5.7f;z=z*2.03f+2.9f;a*=.5f;}return s;}
static inline F cl(F x){return x<0?0:x>1?1:x;}
static inline F ss(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline void add(uint8_t*p,F r,F g,F b,F a){ // a: arka plani kapatma orani
 F B=p[0]*(1-a)+b*255,G=p[1]*(1-a)+g*255,R=p[2]*(1-a)+r*255;p[0]=B>255?255:B;p[1]=G>255?255:G;p[2]=R>255?255:R;}
void sun(uint8_t*buf,int W,int H,F cx,F cy,F R,F t,F br,int y0,int y1){
 #pragma omp parallel for schedule(dynamic,16)
 for(int y=y0;y<y1;y++)for(int x=0;x<W;x++){
  F dx=(x+.5f-cx)/R,dy=(y+.5f-cy)/R,d2=dx*dx+dy*dy,d=sqrtf(d2);if(d>2.6f)continue;uint8_t*p=buf+4*(y*W+x);
  F e=cl((1-d)*R+.5f);F r=0,g=0,b=0;
  if(e>0){F z=sqrtf(fmaxf(0,1-d2)),X=dx*4.2f,Y=dy*4.2f,Z=z*4.2f+t*.05f;
   F w=fb(X*1.2f+t*.03f,Y*1.2f,Z*1.2f,3),q=fb(X*2.2f+w*2.6f,Y*2.2f+w*2.2f-t*.05f,Z*2.2f+t*.04f,4),gr=fb(X*13+q*3,Y*13-q*3,Z*13+t*.35f,3);
   F f=fb(X*5+q*4+3,Y*5-w*4,Z*5+t*.09f,4); F v=.30f+.95f*(q-.42f)*1.7f+.62f*(gr-.42f)+.5f*powf(cl(1-fabsf(f-.47f)*9),2.2f)*cl(q*2-.7f);
   F lim=.42f+.58f*powf(z,.45f);v=cl(v*lim+.16f*powf(1-z,3.5f)+.10f);
   r=cl(.34f+v*1.75f);g=cl(-.02f+v*1.12f+v*v*.25f);b=cl(-.20f+v*.62f+powf(v,4)*.7f);r*=br;g*=br;b*=br;add(p,r*e,g*e,b*e,e);}
  if(e<1){F a=atan2f(dy,dx),n=fb(cosf(a)*5+3,sinf(a)*5,d*2.2f-t*.22f,4),n2=fb(cosf(a)*16,sinf(a)*16+7,d*3-t*.35f,3);F k=d-1;if(k<0)k=0;
   F c=(.85f*expf(-k*26)+.42f*expf(-k*7)*(.35f+1.5f*n*n2*2)+.17f*expf(-k*2.3f)*(.5f+n))*br*(1-e)*ss(2.6f,1.6f,d);add(p,c*1.15f,c*.52f,c*.17f,0);}
 }}
static inline void smp(const uint8_t*T,int w,int h,int ch,F u,F v,F*o){u-=fl(u);u*=w;v=cl(v)*(h-1.001f);int x=(int)u,y=(int)v;F a=u-x,b=v-y;int x1=(x+1)%w;x%=w;for(int c=0;c<ch;c++){F p=T[(y*w+x)*ch+c],q=T[(y*w+x1)*ch+c],r=T[((y+1)*w+x)*ch+c],s=T[((y+1)*w+x1)*ch+c];o[c]=((p*(1-a)+q*a)*(1-b)+(r*(1-a)+s*a)*b)/255.f;}}
// govde: gunduz (BGR), gece (BGR veya 0), bulut (tek kanal veya 0)
void ball(uint8_t*buf,int W,int H,F cx,F cy,F R,const uint8_t*D,const uint8_t*N,const uint8_t*C,int w,int h,F lon,F lat,F lx,F ly,F lz,F atm,F clon){
 F cl_=cosf(lat),sl=sinf(lat);int m=(int)(R*(atm>0?1.28f:1.02f))+3;
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=(int)fmaxf(0,cy-m);y<(int)fminf(H,cy+m);y++)for(int x=(int)fmaxf(0,cx-m);x<(int)fminf(W,cx+m);x++){
  F dx=(x+.5f-cx)/R,dy=-(y+.5f-cy)/R,d2=dx*dx+dy*dy,d=sqrtf(d2),e=cl((1-d)*R+.5f);uint8_t*p=buf+4*(y*W+x);
  if(e>0){F k=d>.9999f?.9999f/d:1,X=dx*k,Y=dy*k,Z=sqrtf(fmaxf(0,1-X*X-Y*Y));F l=X*lx+Y*ly+Z*lz;
   F Y2=Y*cl_+Z*sl,Z2=-Y*sl+Z*cl_;F u=atan2f(X,Z2)/6.2831853f+lon,v=.5f-asinf(Y2>1?1:Y2<-1?-1:Y2)/3.14159265f;F c[3],n[3]={0,0,0},cc=0;
   smp(D,w,h,3,u,v,c);if(N)smp(N,w,h,3,u,v,n);if(C){smp(C,w,h,1,u+clon,v,&cc);}
   F q=atm>0?ss(-.16f,.42f,l)*(.25f+.85f*cl(l)):cl(l*1.35f)+.012f;F o[3];for(int i=0;i<3;i++){F base=powf(c[i],.86f)*1.18f;base=base*(1-cc*.92f)+cc*.96f;o[i]=base*q+(atm>0?base*(i==0?.26f:i==1?.17f:.10f)*ss(.25f,-.2f,l)+powf(n[i],.70f)*2.6f*ss(.12f,-.18f,l)*(1-cc*.5f):0);}
   if(atm>0){F f=powf(1-Z,3.2f)*ss(-.35f,.5f,l)*atm;o[0]+=f*1.05f;o[1]+=f*.62f;o[2]+=f*.24f;
     F hx=lx,hy=ly,hz=lz+1,hn=sqrtf(hx*hx+hy*hy+hz*hz);F s=(X*hx+Y*hy+Z*hz)/hn;int sea=c[0]>c[2]*1.35f;if(sea&&l>0)for(int i=0;i<3;i++)o[i]+=powf(cl(s),60)*.45f*(1-cc);}
   add(p,o[2]*e,o[1]*e,o[0]*e,e);}
  if(e<1&&atm>0){F l=(dx*lx+dy*ly)/(d+1e-6f)*.85f+.25f*lz,k=d-1;if(k<0)k=0;F a=(.62f*expf(-k*34)+.22f*expf(-k*11))*ss(-.35f,.6f,l)*atm*(1-e);add(p,a*.28f,a*.62f,a*1.1f,0);}
 }}
// Star with a colour tint, for size comparisons.
void star(uint8_t*buf,int W,int H,F cx,F cy,F R,F t,F br,F tr,F tg,F tb,int y0,int y1){
 #pragma omp parallel for schedule(dynamic,16)
 for(int y=y0;y<y1;y++)for(int x=0;x<W;x++){
  F dx=(x+.5f-cx)/R,dy=(y+.5f-cy)/R,d=sqrtf(dx*dx+dy*dy);F k=d-1;if(k*R>420||d>2.6f)continue;uint8_t*p=buf+4*(y*W+x);F e=cl((1-d)*R+.5f);
  if(e>0){F z=sqrtf(fmaxf(0,1-d*d)),s=R>900?6.f:4.2f,X=dx*s,Y=dy*s,Z=z*s+t*.05f,w=fb(X*1.2f,Y*1.2f+t*.02f,Z*1.2f,3),q=fb(X*2.2f+w*2.6f,Y*2.2f+w*2.2f,Z*2.2f,4),v=cl((.34f+1.5f*(q-.42f)+.5f*(w-.45f))*(.45f+.55f*powf(z,.45f))+.14f);
   add(p,cl(tr*(.38f+v*1.5f))*br*e,cl(tg*(.16f+v*1.45f))*br*e,cl(tb*(.08f+v*1.35f))*br*e,e);}
  if(e<1){if(k<0)k=0;F u=k*R/60.f;F c=(.75f*expf(-u*3.2f)+.30f*expf(-u*.9f)+.08f*expf(-u*.35f))*br*(1-e)*ss(400,120,k*R)*ss(1.5f,.5f,k);add(p,c*tr,c*tg*.72f,c*tb*.5f,0);}
 }}
// Procedural planets. kind 1: banded giant, kind 2: rocky.
void planet(uint8_t*buf,int W,int H,F cx,F cy,F R,int kind,const F*pal,F seed,F lon,F lx,F ly,F lz){
 int m=(int)(R*1.06f)+3;
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=(int)fmaxf(0,cy-m);y<(int)fminf(H,cy+m);y++)for(int x=(int)fmaxf(0,cx-m);x<(int)fminf(W,cx+m);x++){
  F dx=(x+.5f-cx)/R,dy=-(y+.5f-cy)/R,d=sqrtf(dx*dx+dy*dy),e=cl((1-d)*R+.5f);uint8_t*p=buf+4*(y*W+x);
  if(e>0){F k=d>.9999f?.9999f/d:1,X=dx*k,Y=dy*k,Z=sqrtf(fmaxf(0,1-X*X-Y*Y)),l=X*lx+Y*ly+Z*lz,c0=cosf(lon),s0=sinf(lon),mx=X*c0+Z*s0,mz=-X*s0+Z*c0,v;F c[3];
   if(kind==1){F w=fb(mx*3+seed,Y*9,mz*3,4)-.47f,q=fb(mx*7+seed,Y*26+w*5,mz*7,3)-.44f,b=Y*7.5f+w*1.5f+seed;v=.5f+.36f*sinf(b*1.7f)+.22f*sinf(b*4.3f+1)+q*.62f;
    F sx=(mx-.32f)/.23f,sy=(Y+.36f)/.115f,sp=mz>0?ss(1.15f,.75f,sqrtf(sx*sx+sy*sy)):0;v=cl(v);for(int i=0;i<3;i++){c[i]=v<.5f?pal[i]+(pal[3+i]-pal[i])*v*2:pal[3+i]+(pal[6+i]-pal[3+i])*(v-.5f)*2;c[i]+=(pal[9+i]-c[i])*sp*pal[12];}}
   else{F w=fb(mx*2.1f+seed,Y*2.1f,mz*2.1f,5),q=fb(mx*9+seed,Y*9+w*2,mz*9,4);v=cl(.5f+(w-.47f)*2.4f+(q-.45f)*.8f);for(int i=0;i<3;i++)c[i]=v<.5f?pal[i]+(pal[3+i]-pal[i])*v*2:pal[3+i]+(pal[6+i]-pal[3+i])*(v-.5f)*2;F cap=ss(.90f,.96f,fabsf(Y)+(q-.45f)*.12f)*pal[12];for(int i=0;i<3;i++)c[i]+=(pal[9+i]-c[i])*cap;}
   F q=ss(-.10f,.5f,l)*(.2f+.95f*cl(l))+.012f,rim=powf(1-Z,3)*.35f*cl(l+.3f);add(p,cl(c[0]*q+rim*pal[6])*e,cl(c[1]*q+rim*pal[7])*e,cl(c[2]*q+rim*pal[8])*e,e);}
 }}
// Sphere with a wedge removed. rad/col: layer edges from the centre outward.
void cutaway(uint8_t*buf,int W,int H,F cx,F cy,F R,const uint8_t*T,int w,int h,F lon,F tilt,F a,int n,const F*rad,const F*col,int hot,F t){
 int m=(int)(R*1.25f)+3;F ct=cosf(tilt),st=sinf(tilt),sa=sinf(a),ca=cosf(a);F L[3]={.42f,.40f,.81f};
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=(int)fmaxf(0,cy-m);y<(int)fminf(H,cy+m);y++)for(int x=(int)fmaxf(0,cx-m);x<(int)fminf(W,cx+m);x++){
  F vx=(x+.5f-cx)/R,vy=-(y+.5f-cy)/R,d=sqrtf(vx*vx+vy*vy);uint8_t*p=buf+4*(y*W+x);
  if(d>=1){F k=d-1,g=(.5f*expf(-k*34)+.16f*expf(-k*10))*ss(-.5f,.7f,(vx*.6f+vy*.5f)/d);add(p,g*.28f,g*.62f,g*1.1f,0);continue;}
  F e=cl((1-d)*R+.5f),z=sqrtf(fmaxf(0,1-d*d)),X=vx,Y=vy*ct+z*st,Z=-vy*st+z*ct;F o[3];
  int removed=a>.002f&&Z*sa>fabsf(X)*ca-1e-6f&&Z>0;
  if(removed){F best=1e9f;F bx=0,by=0,bz=0;int side=0;for(int s=-1;s<=1;s+=2){F nx=ca,nz=-s*sa,dn=-ct*nz,pn=X*nx+Z*nz;if(fabsf(dn)<1e-5f)continue;F q=-pn/dn;if(q<0||q>=best)continue;F hx=X,hy=Y-st*q,hz=Z-ct*q;if(hx*s*sa+hz*ca<0)continue;if(hx*hx+hy*hy+hz*hz>1.0002f)continue;best=q;bx=hx;by=hy;bz=hz;side=s;}
   if(best<1e8f){F r=sqrtf(bx*bx+by*by+bz*bz);int i=0;while(i<n-1&&r>rad[i])i++;F nz_=fb(bx*9+side*3,by*9,bz*9+t*(i<=hot?.25f:0),4);F in=i?rad[i-1]:0,f=(r-in)/(rad[i]-in);F sh=(.80f+.42f*(nz_-.45f)*2)*(side>0?1.f:.84f)*(1.06f-.2f*f);F edge=i<n-1?ss(.010f,.002f,fabsf(r-rad[i])):0;
    for(int c=0;c<3;c++)o[c]=col[i*3+c]*sh*(1-edge*.45f);if(hot>=0){F g=expf(-powf(r/(rad[hot]*1.25f),2)*1.4f);o[0]+=g*.55f;o[1]+=g*.36f;o[2]+=g*.12f;}}
   else {o[0]=o[1]=o[2]=.01f;}}
  else{F l=vx*L[0]+vy*L[1]+z*L[2];F u=atan2f(X,Z)/6.2831853f+lon,v=.5f-asinf(Y>1?1:Y<-1?-1:Y)/3.14159265f;F c[3];smp(T,w,h,3,u,v,c);F q=ss(-.2f,.5f,l)*(.25f+.85f*cl(l)),f=powf(1-z,3.2f)*.8f;o[0]=powf(c[2],.86f)*1.18f*q+f*.24f;o[1]=powf(c[1],.86f)*1.18f*q+f*.6f;o[2]=powf(c[0],.86f)*1.18f*q+f*1.02f;}
  add(p,cl(o[0])*e,cl(o[1])*e,cl(o[2])*e,e);
 }}
// Field of glowing dots on a tilted plane, one splat per item, filled outward from the middle.
void field(uint8_t*buf,int W,int H,long n,long hi,F camh,F camd,F pitch,F foc,F hy,F size,const F*c1,const F*c2,F yaw,F t){
 long m=(long)ceil(sqrt((double)n));if(m<1)m=1;F cp=cosf(pitch),sp=sinf(pitch),cw=cosf(yaw),sw=sinf(yaw);F o=(m-1)*.5f;
 F*acc=calloc((size_t)W*H*3,sizeof(F));
 for(long k=0;k<n;k++){ // square spiral ring order keeps the block centred while it grows
  long s=(long)floor((sqrt((double)k)+1)/2);F X,Z;if(k==0){X=Z=0;}else{long q=2*s,b=k-(2*s-1)*(2*s-1);long sd=b/q,r=b%q;if(sd==0){X=s;Z=-s+1+r;}else if(sd==1){X=s-1-r;Z=s;}else if(sd==2){X=-s;Z=s-1-r;}else{X=-s+1+r;Z=-s;}}
  F x=X*cw-Z*sw,z=X*sw+Z*cw;F yy=-camh,zz=z+camd;F Yc=yy*cp+zz*sp,Zc=-yy*sp+zz*cp;if(Zc<.2f)continue;F sx=W*.5f+foc*x/Zc,sy=hy-foc*Yc/Zc,r=foc*size/Zc;if(sx<-r-2||sx>W+r+2||sy<-r-2||sy>H+r+2)continue;const F*c=k<hi?c2:c1;F ds=sqrtf(X*X+Z*Z)/m,tw=(.82f+.18f*sinf(t*2.4f+k*1.7f))*(.80f+.42f*powf(.5f+.5f*sinf(ds*19.f-t*2.6f),3));
  if(r<1.f+.7f*((k*2246822519u>>18&255)/255.f)){F I=tw*(.7f+.6f*((k*2654435761u>>20&255)/255.f))*fmaxf(r*r*4.2f,.62f);int ix=(int)floorf(sx-.5f),iy=(int)floorf(sy-.5f);F fx=sx-.5f-ix,fy=sy-.5f-iy;for(int j=0;j<2;j++)for(int i=0;i<2;i++){int px=ix+i,py=iy+j;if(px<0||py<0||px>=W||py>=H)continue;F wt=I*(i?fx:1-fx)*(j?fy:1-fy);F*a=acc+3*((long)py*W+px);a[0]+=c[0]*wt;a[1]+=c[1]*wt;a[2]+=c[2]*wt;}}
  else{int R=(int)(r*2.6f)+1;for(int py=(int)sy-R;py<=(int)sy+R;py++)for(int px=(int)sx-R;px<=(int)sx+R;px++){if(px<0||py<0||px>=W||py>=H)continue;F dx=(px+.5f-sx)/r,dy=(py+.5f-sy)/r,d=sqrtf(dx*dx+dy*dy);F core=cl((1-d)*r+.5f),g=.34f*expf(-d*d*.9f);F wt=(core*(.55f+.45f*sqrtf(fmaxf(0,1-d*d)))+g*(1-core))*tw;F wh=core*powf(fmaxf(0,1-((dx+.3f)*(dx+.3f)+(dy+.35f)*(dy+.35f))*2.2f),3)*.6f;F*a=acc+3*((long)py*W+px);for(int i=0;i<3;i++)a[i]+=c[i]*wt+wh;}}}
 #pragma omp parallel for
 for(long i=0;i<(long)W*H;i++){F*a=acc+3*i;if(a[0]+a[1]+a[2]>0)add(buf+4*i,1.15f*(1-expf(-a[0])),1.15f*(1-expf(-a[1])),1.15f*(1-expf(-a[2])),0);}
 free(acc);}
// Noise plate used for rock, cloud and water textures.
void plate(F*out,int w,int h,F sx,F sy,F seed,int oct){
 #pragma omp parallel for
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){F a=fb(x*sx+seed,y*sy,seed*.7f,3);out[y*w+x]=fb(x*sx+a*1.5f+seed,y*sy+a*1.5f,seed,oct);}}
