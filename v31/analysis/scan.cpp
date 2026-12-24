#include <cmath>
#include <vector>
#include <cstdio>
using namespace std;
int main(){
int d[]={5,7,9,20,25,40,50,60},z[][8]={{0,1,4,10,16,28,40,64},{0,5,19,49,79,138,200,318}};
for(int g=0;g<2;g++)for(int sig=10;sig<=200;sig++){
double s=sig/10.,q=1-exp(-1800/(s*s)),pr=1,p[8],mu=0,base=g?651./8:(235.*432/17376+8);
for(int i=0;i<8;i++){double r=exp(-d[i]*d[i]/(2*s*s));p[i]=(pr-r)/q;pr=r;mu+=p[i]*z[g][i];}
int len=420*z[g][7]+1;vector<double>a(len),b(len),w(421),f(421);a[0]=w[0]=1;int first=0,last=0;
for(int n=1;n<=420;n++){
int m=(n-1)*z[g][7];while(m>0&&a[m]<1e-28)m--;
fill(b.begin(),b.end(),0.);
for(int i=0;i<8;i++)for(int j=0;j<=m;j++)b[j+z[g][i]]+=p[i]*a[j];
a.swap(b);
for(int j=0;j<=m+z[g][7];j++)if(abs(j-n*mu)>.05*n*(base+mu))f[n]+=a[j];
double risk=0;
for(int j=n;j>=1;j--){w[j]=q*w[j-1]+(1-q)*w[j];risk+=w[j]*f[j];}
w[0]*=1-q;risk/=1-w[0];
if(!first&&risk<=.05)first=n;
if(first&&risk>.05)last=n;
if(sig==24&&n==4)printf("2.4 %d %.9f\n",g,risk);}
if(last)printf("%d %.1f %d %d\n",g,s,first,last);
}}
