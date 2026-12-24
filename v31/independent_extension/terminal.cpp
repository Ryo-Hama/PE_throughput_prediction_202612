#include <algorithm>
#include <vector>
#include <cstdint>
using namespace std;
using U=uint64_t;using W=__uint128_t;
extern "C" void con(int k,U*p,int*z,U*A){
 int n=z[7]*k+1;vector<W>B(n);A[0]=1000000000000000000ULL;int l=0,h=0;
 for(int r=0;r<k;r++){
  for(int a=0;a<8;a++)for(int i=l;i<=h;i++)B[i+z[a]]+=W(A[i])*p[a];
  h+=z[7];for(int i=l;i<=h;i++){A[i]=B[i]/1000000000000000000ULL;B[i]=0;}
  while(l<h&&!A[l])l++;while(h>l&&!A[h])h--;
 }
}
