#include <vector>
#include <array>
#include <cassert>
#include <algorithm>
#include <cstdint>
#include <cstdio>
using namespace std;
using I=int64_t;using B=__int128;
constexpr I Q=I(1)<<61, D=I(1)<<24;
constexpr int z[]={0,5,19,49,79,138,200,318};
using Row=vector<I>;
using Vec=array<int,4>;
struct Slice{int first=0;Row data;};
vector<Slice> law(const I*p,const int*g,int n){
 vector<Slice>a(1);a[0].data={Q};
 int M=*max_element(g,g+8);
 for(int j=1;j<=n;j++){
  vector<Slice>b(j*M+1);
  for(int h=0;h<(int)b.size();h++){
   int lo=100000,hi=-1;
   auto loop=[&](auto f){
    for(int r=0;r<8;r++)if(h>=g[r]&&h-g[r]<(int)a.size()){
     auto &s=a[h-g[r]];if(!s.data.empty())f(s,s.first+z[r],p[r]);
    }
   };
   loop([&](Slice&s,int x,I){lo=min(lo,x);hi=max(hi,x+int(s.data.size()));});
   if(hi<=lo)continue;
   Row v(hi-lo);
   loop([&](Slice&s,int x,I y){
    for(int t=0;t<int(s.data.size());t++)v[x-lo+t]+=B(y)*s.data[t]>>61;
   });
   while(!v.empty()&&!v.back())v.pop_back();
   auto it=find_if(v.begin(),v.end(),[](I x){return x>0;});
   if(it!=v.end()){b[h].first=lo+int(it-v.begin());b[h].data.assign(it,v.end());}
  }
  a.swap(b);
 }
 return a;
}
extern "C" I verify(int m,int k,int n,int beta,int*g,I*p,int*w){
 assert(n<=4&&beta<=25&&k<=108);
 int R=318*(m-k)+1;int zeros[8]={};
 vector<vector<Slice>>a;
 vector<Row>C;
 for(int j=0;j<n;j++){
  a.push_back(law(p+8*j,g,k));auto v=law(p+8*j,zeros,m-k)[0];Row c(R+1);
  copy(v.data.begin(),v.data.end(),c.begin()+1+v.first);
  for(int t=1;t<=R;t++)c[t]+=c[t-1];C.push_back(move(c));
 }
 B total=0,attain=0;
 // Hierarchy of 8-way blocks over upper endpoints; no observation bins.
 vector<vector<Vec>> layers(1,vector<Vec>(R));
 while(layers.back().size()>1)layers.emplace_back((layers.back().size()+7)/8);
 int H=a[0].size(),Imax=k*318;
 vector<int>bot(Imax+1,H),top(Imax+1,-1);
 for(auto &u:a)for(int h=0;h<H;h++)for(int x=u[h].first;x<u[h].first+(int)u[h].data.size();x++){
  bot[x]=min(bot[x],h);top[x]=max(top[x],h);
 }
 for(int x=0;x<=Imax;x++){
  if(top[x]<bot[x])continue;
  int base=651*m+8*x;
  // 19(base+8*right) <= 21(base+8*left)
  for(int r=0;r<R;r++){
   int l=max(0,(152*r-2*base+167)/168);
   for(int j=0;j<n;j++)layers[0][r][j]=(C[j][R]-C[j][r+1]+C[j][l])>>37;
  }
  for(int j=1;j<int(layers.size());j++){
   auto &u=layers[j-1];auto &v=layers[j];
   for(int r=0;r<int(v.size());r++){
    v[r]=u[8*r];
    for(int t=8*r+1;t<min(8*r+8,int(u.size()));t++)
     for(int s=0;s<n;s++)v[r][s]=min(v[r][s],u[t][s]);
   }
  }
  int seed=R/3;
  for(int h=bot[x];h<=top[x];h++){
   array<I,4>v={};I sum=0;
   for(int j=0;j<n;j++){
    auto &s=a[j][h];int t=x-s.first;
    if(t>=0&&t<int(s.data.size()))v[j]=B(s.data[t])*w[j]/1000;
    sum+=v[j];
   }
   if(sum<1000)continue;
   I div=1+sum/(I(1)<<30);
   for(int j=0;j<n;j++)v[j]/=div;
   Vec center={};
   for(int pass=0;pass<2;pass++){
    auto value=[&](const Vec&loss){
     I cost=0;
     for(int j=0;j<n;j++){
      I y=loss[j],u=y-center[j];
      if(pass)y-=(beta*u*u+100*D-1)/(100*D);
      cost+=v[j]*y;
     }return cost;
    };
    I best=value(layers[0][seed]);
    auto walk=[&](auto&&f,int l,int idx)->void{
     if(l==0){I t=value(layers[0][idx]);if(t<best){best=t;seed=idx;}return;}
     for(int i=idx*8;i<min(idx*8+8,(int)layers[l-1].size());i++)
      if(value(layers[l-1][i])<best)f(f,l-1,i);
    };
    walk(walk,layers.size()-1,0);
    if(!pass){
     center=layers[0][seed];
     int left=max(0,(152*seed-2*base+167)/168);
     for(int j=0;j<n;j++)attain+=B(v[j])*div*(C[j][seed+1]-C[j][left]);
    }else total+=B(max(I(0),best))*div;
   }
  }
 }
 printf("success %lld\n",(long long)(attain>>61));fflush(stdout);return total/D;
}
