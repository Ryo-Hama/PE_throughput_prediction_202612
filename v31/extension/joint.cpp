#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;
using U=uint64_t;using W=__uint128_t;
extern "C" void joint(int k,U*p,U*a){
 int z[]={0,5,19,49,79,138,200,318},g[]={3,3,2,1,1,0,3,2};int w=k*318+1;
 vector<W>b(250*w);a[0]=1ULL<<60;
 int lo[250]={},hi[250]={};
 for(int m=0;m<k;m++){
  for(int h=0;h<=3*m;h++)for(int i=lo[h];i<=hi[h];i++){
   int x=i+w*h;U v=a[x];if(!v)continue;
   for(int r=0;r<8;r++)b[x+w*g[r]+z[r]]+=W(p[r])*v;
   a[x]=0;
  }
  for(int h=0;h<=3*(m+1);h++){
   lo[h]=w;hi[h]=-1;
   for(int i=0;i<=(m+1)*318;i++){
    int x=h*w+i;
    if(b[x]){a[x]=b[x]>>60;b[x]=0;if(a[x]){lo[h]=min(lo[h],i);hi[h]=i;}}
   }
  }
 }
}
