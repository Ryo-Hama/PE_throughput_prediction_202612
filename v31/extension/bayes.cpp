#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;
using U=uint64_t;using W=__uint128_t;
struct Edge{int h,off;U w;};
extern "C" void lower(int mtotal,int k,int L,int init,int step,int chunk,U*p,U*q,U*b,U*c,U*out){
 const U Q=1ULL<<60;
 int zz[]={0,5,19,49,79,138,200,318};int stride=k*((318+step-1)/step)+1;
 vector<vector<Edge>> edges(L+1);
 for(int i=0;i<=L;i++)for(int j=0;j<8;j++){
  W f=W(i)*p[j],g=W(L-i)*q[j],m=f+g;int t=L*f/m;
  W rem=L*f-t*m;
  for(int h=0;h<2;h++){
   U weight=(h?rem:m-rem)/L;
   if(weight)edges[i].push_back({t+h,(zz[j]+step-1)/step,weight});
  }
 }
 vector<U>a((L+1)*stride);vector<W>d(a.size());a[init*stride]=Q;
 for(int r=0;r<k;r++){
  for(int i=0;i<=L;i++)for(int j=0;j<=r*((318+step-1)/step);j++){
   U v=a[i*stride+j];if(!v)continue;
   for(auto e:edges[i])d[e.h*stride+j+e.off]+=W(v)*e.w;
  }
  for(size_t j=0;j<a.size();j++){a[j]=d[j]>>60;d[j]=0;}
 }
 int n=318*(mtotal-k)+1;
 for(int i=0;i<=L;i++){
  vector<U> C(n+1);vector<int> J;
  for(int j=0;j<n;j++){
   U u=(W(i)*b[j]+W(L-i)*c[j])/L;
   C[j+1]=C[j]+u;if(u)J.push_back(j);
  }
  W val=0;int prev=0;
  for(int j=0;j<stride;j+=chunk){
   U mass=0;for(int r=j;r<min(j+chunk,stride);r++)mass+=a[i*stride+r];
   if(!mass)continue;
   int base=mtotal*651+8*(j+chunk-1)*step;
   U best=C[min(n,1+(2*base+168*prev)/152)]-C[prev];
   for(int x:J){if(C[n]-C[x]<=best)break;
    int h=min(n,1+(2*base+21*8*x)/(19*8));
    if(C[h]-C[x]>best){best=C[h]-C[x];prev=x;}
   }
   val+=W(mass)*(C[n]-best);
  }
  out[i]=val>>60;
 }
}
