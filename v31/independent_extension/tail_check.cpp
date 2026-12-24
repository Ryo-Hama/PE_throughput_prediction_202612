#include <cstdint>
#include <algorithm>
#include <vector>
using namespace std;using I=int64_t;using W=__int128_t;
const I one=1000000000000000000LL;
extern "C" I check(int k,int L,int j,I*p,I*q){
 vector<I>a(L+1);a[j]=one;
 for(int r=0;r<k;r++){
  vector<I>b(L+1);
  for(int i=0;i<=L;i++)if(a[i]){
   for(int u=0;u<8;u++){
    W x=W(i)*p[u],y=W(L-i)*q[u],d=x+y;
    int h=L*x/d;
    for(int z=h;z<=min(L,h+1);z++){
     I w=(d-abs(L*x-z*d))/L;
     b[z]+=W(w)*a[i]/one;
    }
   }
  }
  a.swap(b);
 }
 I v=0;for(int i=0;i<=L;i++)v+=W(a[i])*min(i,L-i)/L;return v;
}
extern "C" I chance(I*p,int j){
 int z[]={0,10,21,87,197,400,779,1162};
 vector<I>a(1,one);
 for(int i=0;i<147;i++){
  vector<I>b(a.size()+1162);
  for(int t=0;t<int(a.size());t++)if(a[t]){
   for(int s=0;s<8;s++)b[t+z[s]]+=W(a[t])*p[s]/one;
  }
  a.swap(b);
 }
 I v=0;for(int i=0;i<int(a.size());i++)if(j>0?i<j:i>=-j)v+=a[i];return v;
}
