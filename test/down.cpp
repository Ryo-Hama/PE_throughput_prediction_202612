#include <iostream>
#include <vector>
#include <cfenv>
#include <cassert>
using namespace std;
using U=unsigned long long;
constexpr double S=0x1p52;
int main(){
 int n;cin>>n; int b[8];double p[8];
 for(auto &i:b)cin>>i;
 for(auto &v:p){U k;cin>>k;v=k/S;}
 if(fesetround(FE_DOWNWARD)||fegetround()!=FE_DOWNWARD)return 3;
 int D=b[7];vector<double>a(2*D+1),y;a[D]=1;
 int left=0,right=1;
 for(int m=1;m<=n;m++){
 int L,H,A,B;cin>>L>>H>>A>>B;
 int len=right-left+D;
 y.resize(len+2*D);
 auto in=a.data()+D,out=y.data()+D;
 for(int k=0;k<len;k++){
 double t0=in[k]*p[0]+in[k-b[1]]*p[1],t1=in[k-b[2]]*p[2]+in[k-b[3]]*p[3];
 double t2=in[k-b[4]]*p[4]+in[k-b[5]]*p[5],t3=in[k-b[6]]*p[6]+in[k-D]*p[7];
 out[k]=(t0+t1)+(t2+t3);
 }
 int i=0,j=len;while(i<j&&out[i]<1e-22)i++;while(j>i&&out[j-1]<1e-22)j--;
 assert(i<j);
 auto mass=[&](int l,int h){
 double z[8]={};int start=max(l-left,i),stop=min(h-left,j);
 for(int k=start;k<stop;k++)z[k%8]+=out[k];
 double v=0;for(double x:z)v+=x;return U(v*S);};
 cout<<mass(0,L)<<' '<<mass(H,2000000000)<<' '<<mass(A,2000000000)<<' '<<mass(0,B)<<'\n';
 left+=i;right=left+j-i;
 a.resize(right-left+2*D);copy(out+i,out+j,a.data()+D);fill(a.end()-D,a.end(),0.);
 }
}
