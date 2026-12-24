#include "verify.cpp"
// precompute lower laws for 0..384 observed or unobserved stations
extern "C" void fixed(I *p,I *cases,int n,I *result){
 vector<Row> v(385),cum(385);v[0]={q};
 for(int m=1;m<=384;m++){
  v[m].resize(318*m+1);
  for(int j=0;j<8;j++){
   int d=offset(R[j]);
   for(int l=0;l<int(v[m-1].size());l++)if(v[m-1][l])
     v[m][l+d]+=product(v[m-1][l],p[j]);
  }
 }
 for(int t=0;t<n;t++){
  I*row=cases+4*t;
  int m=row[0],k=row[1],r=m-k;
  if(cum[r].empty()){
    cum[r].resize(v[r].size()+1);partial_sum(v[r].begin(),v[r].end(),cum[r].begin()+1);
  }
  auto &c=cum[r];I yes=0,no=0;
  for(int j=0;j<int(v[k].size());j++){
   I a=v[k][j];if(!a)continue;
   I x=k*651+8*j,y=x+r*651;
   I den=row[2]?1000000000LL:k;
   I l=row[2]?x*den+row[2]*r:x*m;
   I u=row[2]?x*den+row[3]*r:x*m;
   auto count=[&](I low,I high){
    I beg=max(I(0),(19*low-20*den*y+160*den-1)/(160*den));
    I end=21*high<20*den*y?0:min(I(c.size())-1,1+(21*high-20*den*y)/(160*den));
    return beg>=end?I(0):c[end]-c[beg];
   };
   yes+=product(a,count(u,l));no+=product(a,c.back()-count(l,u));
  }
  result[2*t]=no;result[2*t+1]=q-yes;
 }
}
