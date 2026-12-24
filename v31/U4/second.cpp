#include <algorithm>
#include <cstdint>
#include <vector>
#include <cassert>
using namespace std;
using U=uint64_t;using W=__uint128_t;
constexpr U Q=U(1)<<61;
struct Line{int l=1,r=0;vector<U> x;};
extern "C" void alternate(U*p,uint16_t* rule,U* ans,bool fail){
 int z[8],rates[]={54,48,36,24,18,12,9,6},score[]={3,3,2,1,1,0,3,2};
 for(int i=0;i<8;i++){
  int r=rates[i],a=r>=24?24:r>=12?12:6;
  z[i]=((8485/(4*r)+1)+(133/(4*a)+1))-42;
 }
 assert(z[0]==0&&z[7]==318);
 // reverse sums indexed by excess below slowest
 auto conv=[&](int N,bool obs){
  vector<Line> v(1);v[0]={0,0,{Q}};
  for(int n=1;n<=N;++n){
   vector<Line>w(obs?3*n+1:1);
   for(int h=0;h<(int)w.size();h++){
    Line &b=w[h];int l=318*n+1,r=-1;
    for(int i=0;i<8;i++){
     unsigned j=h-(obs?score[i]:0);
     if(j>=v.size()||v[j].l>v[j].r)continue;
     l=min(l,v[j].l+318-z[i]);r=max(r,v[j].r+318-z[i]);
    }
    if(r<l)continue;
    b.x.assign(r-l+1,0);
    for(int i=7;i>=0;--i){
     unsigned j=h-(obs?score[i]:0);
     if(j>=v.size()||v[j].l>v[j].r)continue;
     auto&a=v[j];int off=a.l+318-z[i]-l;
     for(int t=0;t<=a.r-a.l;t++)b.x[off+t]+=U((W(a.x[t])*p[i])>>61);
    }
    while(l<=r&&!b.x[r-l])--r;
    int d=0;while(l+d<=r&&!b.x[d])d++;
    b.x.erase(b.x.begin(),b.x.begin()+d);b.l=l+d;b.r=r;
   }
   v.swap(w);
  }
  return v;
 };
 auto v=conv(109,true);auto a=conv(275,false)[0];
 vector<U> c(275*318+2);
 for(int j=a.l;j<=a.r;++j)c[j+1]=a.x[j-a.l];
 for(int i=1;i<c.size();i++)c[i]+=c[i-1];
 W total=0;
 for(int h=0;h<v.size();++h){
  auto&b=v[h];
  for(int t=b.l;t<=b.r;t++){
   int i=109*318-t,j=rule[h*(109*318+1)+i];
   int f=384*651+8*(i+j),base=384*3195-8*t;
   int l=max(0,(19*base-21*f+151)/152),r=min(275*318,(base-f)/8);
   U win=l<=r?c[r+1]-c[l]:0;total+=W(b.x[t-b.l])*(fail?c.back()-win:win);
  }
 }
 assert(total<=W(Q)*Q);
 ans[0]=U(total>>64);ans[1]=U(total);
}
