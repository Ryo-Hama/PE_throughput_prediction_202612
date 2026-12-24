#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;
using U=uint64_t;using W=__uint128_t;
extern "C" void gen(U*p,int n,U**save){
 int z[]={0,5,19,49,79,138,200,318};
 vector<U>a(318*n+1);vector<W>b(a.size());a[0]=1ULL<<60;
 int l=0,h=0;
 for(int m=0;m<=n;m++){
  if(save[m])copy(a.begin()+l,a.begin()+h+1,save[m]+l);
  if(m==n)break;
  for(int r=0;r<8;r++) for(int i=l;i<=h;i++)b[i+z[r]]+=W(p[r])*a[i];
  h+=318;
  for(int i=l;i<=h;i++){a[i]=b[i]>>60;b[i]=0;}
  while(l<h&&!a[l])l++;
  while(h>l&&!a[h])h--;
 }
}
