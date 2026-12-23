#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
using U=unsigned long long;
int main(){
 int N,b[7];U p[7];cin>>N; for(auto &x:b)cin>>x;for(auto &x:p)cin>>x;
 vector<U>a(N*b[6]+1),v(a.size()); a[0]=1ULL<<60;
 int l=0,r=1;
 for(int n=1;n<=N;n++){
 int c,d;cin>>c>>d;
 int end=r+b[6];
 for(int j=l;j<end;j++){
 __uint128_t sum=0;
 for(int i=0;i<7;i++)if(j-b[i]>=l&&j-b[i]<r)sum+=(__uint128_t)p[i]*a[j-b[i]];
 v[j]=sum>>60;
 }
 a.swap(v);r=end;
 while(l<r&&!a[l])l++;
 while(r>l&&!a[r-1])r--;
 U low=0,high=0,total=0;
 for(int j=l;j<r;j++){total+=a[j];if(j<c)low+=a[j];if(j>d)high+=a[j];}
 cout<<low<<" "<<high<<" "<<total<<"\n";
 }
}
