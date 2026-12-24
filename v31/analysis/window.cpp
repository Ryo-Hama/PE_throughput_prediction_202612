#include <vector>
#include <cmath>
using namespace std;
extern "C" double calc(double *a,int A,double *b,int B,int base,int step,double rest,double *plug,double *out){
 vector<double> c(B+1);for(int j=0;j<B;j++)c[j+1]=c[j]+b[j];
 double yes=0,s=0;
 for(int i=0;i<A;i++)if(a[i]>1e-23){
 int x=base+i*step,h=0; double best=0;
 for(int j=0;j<B;j++)if(b[j]>1e-23){
 h=min<long long>(B,1+(2*x+21LL*j*step)/(19*step));
 best=max(best,c[h]-c[j]);}
 out[i]=1-best;yes+=best*a[i];
 int l=max(0,(int)ceil((.95*(x+rest)-x)/step)),r=min<long long>(B,1+(int)floor((1.05*(x+rest)-x)/step));
 if(l<r)s+=a[i]*(c[r]-c[l]);
 }
 *plug=1-s;return 1-yes;
}
