#include <algorithm>
#include <cstdint>
#include <vector>
#include <cassert>
#include <numeric>
using namespace std;
using I=int64_t;using Wide=__int128;
constexpr I q=1000000000000000000LL;
I product(I a,I b){return Wide(a)*b/q;}
int R[]={54,48,36,24,18,12,9,6};
int offset(int r){
 int a=r>=24?24:r>=12?12:6;
 int n=(8486+4*r-1)/(4*r)+(134+4*a-1)/(4*a);
 return (235+80+8*n-651)/8;
}
using Row=vector<I>;
Row dist(const I*p,int n){
 Row r(1,q);
 for(int i=1;i<=n;i++){
  Row t(i*318+1);
  for(int j=0;j<(int)r.size();j++)if(r[j])
   for(int b=0;b<8;b++)t[j+offset(R[b])]+=product(p[b],r[j]);
  r.swap(t);
 }
 return r;
}
// Maximum covered residual mass, fixing the UPPER endpoint and inverting the inequality
I miss(const Row& c,int z){
 I best=0;
 int lo=0;
 for(int hi=0;hi<int(c.size())-1;hi++){
  if(c[hi+1]==c[hi])continue;
  while(19LL*(z+8*hi)>21LL*(z+8*lo))++lo;
  best=max(best,c[hi+1]-c[lo]);
 }
 return c.back()-best;
}
struct Move{int src;I weight;};
// state (posterior index, exact observed offset); gather predecessors, floor each edge
extern "C" I converse(int m,I*p,I*b,int k,int L,int initial,int group){
 Row f=dist(p,m-k),g=dist(b,m-k);
 const int W=318*k+1;
 vector<vector<Move>> trans(L+1);
 for(int i=0;i<=L;i++)for(int h=0;h<8;h++){
  Wide A=Wide(i)*p[h],B=Wide(L-i)*b[h];
  for(int j=0;j<=L;j++){
   Wide val=A+B-abs(Wide(L)*A-j*(A+B));
   if(val>0)trans[j].push_back({i*W-offset(R[h]),I(val/L)});
  }
 }
 Row prev((L+1)*W+636),next(prev.size()); prev[318+initial*W]=q;
 vector<int> active(L+1);active[initial]=1;
 for(int n=1;n<=k;n++){
  vector<int> now(L+1);
  fill(next.begin(),next.end(),0);
  for(int j=0;j<=L;j++){
   I* dst=&next[318+j*W];
   for(Move e:trans[j]){
    int h=(e.src+318)/W,off=h*W-e.src;
    if(!active[h])continue;
    const I* from=&prev[318+h*W];
    for(int x=0;x<=318*(n-1);x++)if(from[x]){
     I u=product(from[x],e.weight);
     dst[x+off]+=u;now[j]|=(u>0);
    }
   }
  }
  active.swap(now);prev.swap(next);
 }
 I total=0;
 for(int j=0;j<=L;j++){
  Row c(f.size()+1);for(int x=0;x<(int)f.size();x++)c[x+1]=c[x]+I((Wide(j)*f[x]+Wide(L-j)*g[x])/L);
  for(int i=0;i<W;i+=group){
   int end=min(W,i+group);
   I weight=accumulate(prev.begin()+318+j*W+i,prev.begin()+318+j*W+end,I(0));
   if(weight)total+=product(weight,miss(c,651*m+8*(end-1)));
  }
 }
 return total;
}
// contract two-dimensional sum on the same grid for both N and U
extern "C" I direct(int m,I*p,int k,int mode,I A,I B,uint16_t*Y,I*U){
 int stride=mode==1?3*k+1:(mode==2?k+1:1);
 int scores[]={3,3,2,1,1,0,3,2};
 Row r(1,q);
 for(int n=1;n<=k;n++){
  Row t((318*n+1)*stride);
  for(int j=0;j<(int)r.size();j++)if(r[j]){
   for(int h=0;h<8;h++){
    int a=mode==1?scores[h]:(mode==2?h==7:0);
    t[j+stride*offset(R[h])+a]+=product(r[j],p[h]);
   }
  }
  r.swap(t);
 }
 Row v=dist(p,m-k);Row c(v.size()+1);partial_sum(v.begin(),v.end(),c.begin()+1);
 I value=0;
 for(int j=0;j<(int)r.size();j++)if(r[j]){
  int i=j/stride,h=j%stride,s=651*k+8*i,base=s+651*(m-k);
  if(mode==3){value+=product(r[j],miss(c,base));continue;}
  I den=100000000,num=A*s+B;
  if(mode==1||mode==4){num=20*(base+8*Y[h*(318*k+1)+i]);den=19;}
  if(mode==2){num=s*1000+U[h];den=1000;}
  if(mode==5){num=A*s+B+1;}
  auto ok=[&](int y){return 20*den*(base+8*y);};
  int l=0,u=v.size();
  while(l<u){int w=(l+u)/2;if(ok(w)<19*num)l=w+1;else u=w;}
  if(mode==5)num-=2;int first=l;u=v.size();
  while(l<u){int w=(l+u)/2;if(ok(w)<=21*num)l=w+1;else u=w;}
  value+=product(r[j],c[l]-c[first]);
 }
 return mode==3?value:q-value;
}
extern "C" void sumlaw(I*p,int n,I*v){auto a=dist(p,n);partial_sum(a.begin(),a.end(),v+1);}
