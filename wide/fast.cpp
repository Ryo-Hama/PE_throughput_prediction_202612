#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
using U=unsigned long long;
int main(){
 int N,b[8];U p[8];cin>>N;for(auto &x:b)cin>>x;for(auto &x:p)cin>>x;
 vector<U>a(N*b[7]+1),v(a.size());a[0]=1ULL<<60;
 int l=0,r=1;
 for(int n=1;n<=N;n++){
  int c,d,e,f;cin>>c>>d>>e>>f;
  int end=r+b[7];
  U total=0,ll=0,lu=0,hl=0,hu=0;
  for(int j=l;j<end;j++){
   __uint128_t sum=0;
   if(j>=l+b[7]&&j<r){
    #pragma GCC unroll 8
    for(int i=0;i<8;i++)sum+=(__uint128_t)p[i]*a[j-b[i]];
   }else for(int i=0;i<8;i++)if(j-b[i]>=l&&j-b[i]<r)sum+=(__uint128_t)p[i]*a[j-b[i]];
   v[j]=sum>>60;total+=v[j];
   if(j<c)ll+=v[j];if(j<e)lu+=v[j];if(j>d)hl+=v[j];if(j>f)hu+=v[j];
  }
  a.swap(v);r=end;
  while(l<r&&!a[l])l++;while(r>l&&!a[r-1])r--;
  cout<<ll<<" "<<lu<<" "<<hl<<" "<<hu<<" "<<total<<"\n";
 }
}
