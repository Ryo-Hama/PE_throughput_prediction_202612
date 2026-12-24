from validate import *
times=[651,691,803,1043,1283,1755,2251,3195]
def mean(s):
 p=inputs('N',s)[0]
 l=sum(int(x)*t for x,t in zip(p,times))
 return F(l,Q),F(l+3195*(Q-sum(map(int,p))),Q)
R=next(F(line.split()[4])/Q for line in open('tail.log') if line.split()[3]=='146')
x=mean(F('18.6894'))[1];y=mean(F(22))[0]
eps=(19*y-21*x)/41
assert eps>0 and R>F(1,20)
margin=F(1,200)
start=F('1476.1');stop=F('1441.3')
assert 21*start/20>y+margin and 19*stop/20<mean(F(18))[0]-margin
assert 19*start/20+margin<21*stop/20-margin
hi=0;t=10**7;N=0
for line in open('t147'):
 if line.strip()=='done':break
 k,a,b,l,h,j,r,_=line.split()
 if 20*int(r)>=Q:continue
 assert int(k)==147 and 0<int(j)<t
 a,b,l,h=map(F,[a,b,l,h])
 assert a<b==start and mean(l)[0]>=19*b/20+margin and mean(h)[1]<=21*a/20-margin
 t=int(j);start=a;hi=max(hi,F(r)/Q);N+=1
assert start==stop
print('thresholds',N,'lower',float(R),'upper',float(hi),'gaps',float(eps),float(margin))
# Hoeffding 2 exp(-2m eps^2/2544^2). Use exp(1)>2.7
for h,slack in [(eps,R-F(1,20)),(margin,F(1,20)-hi)]:
 n=next(i for i in range(100) if 2*F(10,27)**i<slack)
 print(n,int(n*2544**2/(2*h*h))+1)
