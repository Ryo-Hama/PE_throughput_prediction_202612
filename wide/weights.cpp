#include <iostream>
#include <vector>
using U=unsigned long long;
int main(){
 int k; U a,c;std::cin>>k>>a>>c;
 std::vector<U> w(k+1);w[0]=1ULL<<60;
 for(int n=1;n<=k;n++){
  for(int i=n;i>0;i--)w[i]=((__uint128_t)a*w[i-1]+(__uint128_t)c*w[i])>>60;
  w[0]=((__uint128_t)c*w[0])>>60;
 }
 for(auto x:w)std::cout<<x<<" ";
}
