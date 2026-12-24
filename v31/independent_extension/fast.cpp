#include <vector>
#include <algorithm>
#include <cstdint>
#include <cmath>
using namespace std;
using U=uint64_t;using W=__uint128_t;
extern "C" void joint(int k,U*p,U*out,int* g,int maxg){
 int z[]={0,5,19,49,79,138,200,318};int w=k*318+1;
 vector<W>b(w*(maxg*k+1));out[0]=1000000000000000000ULL;
 vector<int>lo(maxg*k+1,w),hi(maxg*k+1,-1);lo[0]=hi[0]=0;
 for(int n=1;n<=k;n++){
  vector<int>L(maxg*k+1,w),H(maxg*k+1,-1);
  for(int h=0;h<=maxg*(n-1);h++)if(lo[h]<=hi[h]){
   for(int i=0;i<8;i++){
    int j=h+g[i];L[j]=min(L[j],lo[h]+z[i]);H[j]=max(H[j],hi[h]+z[i]);
    W*dst=b.data()+j*w+z[i];U*src=out+h*w;
    for(int t=lo[h];t<=hi[h];t++)dst[t]+=W(src[t])*p[i];
   }
   fill(out+h*w+lo[h],out+h*w+hi[h]+1,0);
  }
  for(int j=0;j<=maxg*n;j++){
   int a=L[j],c=H[j];lo[j]=w;hi[j]=-1;
   for(int i=a;i<=c;i++){
    int t=j*w+i;U v=b[t]/1000000000000000000ULL;b[t]=0;
    if(v){out[t]=v;lo[j]=min(lo[j],i);hi[j]=i;}
   }
  }
 }
}
extern "C" void opt(int n,int l,int d,int*X,double*A,double*B,double*p,int lo,int hi,int*Y,double*r){
 for(int i=0;i<n;i++){
  double w[32];for(int a=0;a<l;a++)w[a]=p[a]*A[a*n+i];
  int j0=(19-(X[i]*12)%19)%19;
  auto val=[&](int t){
   int j=j0+19*t,h=1+(2*X[i]+168*j)/152;
   double sum=0;for(int a=0;a<l;a++)sum+=w[a]*(B[a*d+h]-B[a*d+j]);return sum;
  };
  int a=lo,b=hi;
  while(b-a>4){int s=(a+b)/2;if(val(s)<val(s+1))a=s+1;else b=s;}
  int t=a;for(int j=a+1;j<=b;j++)if(val(j)>val(t))t=j;
  int j=Y[i]=j0+19*t,h=1+(2*X[i]+168*j)/152;
  for(int a=0;a<l;a++)r[a]+=A[a*n+i]*(B[a*d+h]-B[a*d+j]);
 }
}
