#include <algorithm>
#include <vector>
#include <cstdint>
#include <array>
using namespace std;
using U=uint64_t;using W=__uint128_t;
constexpr int scale=10000000;
struct Node{array<int,4> a;int j;};
extern "C" U risk(int m,int k,int n,int d,int group,int beta,U*mass,U*cdf,int hmax){
 const int len=k*318+1;W total=0;
 vector<Node> tree(4*d);vector<int> js;
 for(int i=0;i<len;i+=group){
  int e=min(i+group,len),X=m*651+8*(e-1);js.clear();
  bool active=false;
  for(int a=0;a<n&&!active;a++)for(int h=0;h<=hmax&&!active;h++)for(int x=i;x<e;x++)if(mass[(a*(hmax+1)+h)*len+x])active=true;
  if(!active)continue;
  int l=1;while(l<d)l*=2;
  for(int j=0;j<d-1;j++){
   int t=min(d-1,1+(2*X+168*j)/152);
   bool dom=!js.empty();
   for(int a=0;a<n;a++){
    U* c=cdf+a*d;int v=(c[d-1]-(c[t]-c[j]))/100000000000ULL;
    tree[l+j].a[a]=v;
    if(dom&&v<tree[l+js.back()].a[a])dom=false;
   }
   if(!dom){
    while(!js.empty()){
     bool del=true;for(int a=0;a<n;a++)if(tree[l+j].a[a]>tree[l+js.back()].a[a])del=false;
     if(del)js.pop_back();else break;
    }
    js.push_back(j);
   }
  }
  int N=js.size();int b=1;while(b<N)b*=2;
  for(int j=0;j<N;j++)tree[b+j]=tree[l+js[j]];for(int j=N;j<b;j++)tree[b+j]=tree[b+N-1];
  for(int j=b-1;j>=1;j--)for(int a=0;a<n;a++)tree[j].a[a]=min(tree[2*j].a[a],tree[2*j+1].a[a]);
  int prev=b;
  for(int h=0;h<=hmax;h++){
   U W0[4]={},sum=0;
   for(int a=0;a<n;a++)for(int x=i;x<e;x++){U t=mass[(a*(hmax+1)+h)*len+x];W0[a]+=t;sum+=t;}
   if(sum<1000)continue;
   // heuristic center from pooled weights. no merging of actions
   auto eval=[&](int j){double v=0;for(int a=0;a<n;a++)v+=double(W0[a])*tree[j].a[a];return v;};
   double v=eval(prev);
   auto opt=[&](auto&&self,int j)->void{
    if(eval(j)>=v)return;
    if(j>=b){v=eval(j);prev=j;return;}
    self(self,2*j);self(self,2*j+1);
   };opt(opt,1);
   const auto center=tree[prev].a;
   for(int x=i;x<e;x++){
    U w[4]={},S=0;
    for(int a=0;a<n;a++){w[a]=mass[(a*(hmax+1)+h)*len+x];S+=w[a];}
    if(S<100)continue;
    U div=S/1000000000+1,ws=0;
    for(int a=0;a<n;a++){w[a]/=div;ws+=w[a];}
    auto fun=[&](int j){U v=0;for(int a=0;a<n;a++){
      int64_t y=tree[j].a[a],u=y-center[a];
      v+=w[a]*(scale+y-(beta*u*u+999999999LL)/1000000000LL);
    }return v;};
    U best=fun(prev);
    auto scan=[&](auto&&self,int j)->void{
     U y=fun(j);if(y>=best)return;
     if(j>=b){best=y;return;}
     self(self,2*j);self(self,2*j+1);
    };scan(scan,1);
    if(best>ws*scale)total+=W(best-ws*scale)*div;
   }
  }
 }
 return total/scale;
}
