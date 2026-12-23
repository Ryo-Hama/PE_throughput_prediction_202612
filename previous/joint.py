from fractions import Fraction as F
from subprocess import check_output
from mpmath import iv as I
I.dps=50
Q=2**60
q=I.pi/4
D=[0,5,7,9,20,25,40,50,60]
p=[F(v*v-u*u,3600) for u,v in zip(D,D[1:])]
x=[F(10,r) for r in [261,244,204,153,119,85,58,47]]
mu=sum(a*b for a,b in zip(x,p))
def iv(a):return I.mpf(a.numerator)/a.denominator
import csv
def geometry(t):
 a=I.mpf(t)/20
 A=3600*I.pi
 if t<1200:
  z=I.sqrt(3600-a*a)
  A-=4*(3600*I.atan2(z,a)-a*z)
 return A/(4*a*a),[I.pi*(v*v-u*u)/A for u,v in zip(D,D[1:8])]+[(A-2500*I.pi)/A]
def law(t):
 q,w=geometry(t)
 assert len(w)==8 and sum(w).a<=1<=sum(w).b
 return q,w
N=500
def moment(s,t):
 q=law(1212)[0];w=law(1188 if s<0 else 1212)[1]
 return 1-q+q*sum(a*I.exp(iv(t*(s*(v/mu-1)-F(1,20)))) for a,v in zip(w,x))
L=moment(-1,F(40,100));U=moment(1,F(43,100))
print('bases',L,U,flush=True)
assert (L**501+U**501)*20<1-(1-law(1212)[0])**501
def dp(t,n,b,upper):
 h=(x[-1]-x[0])/b[-1];e=[v-x[0]-h*j for v,j in zip(x,b)]
 k=[int((w*Q).a) for w in law(t)[1]]
 assert all(0<=i and i<=w*Q for w,i in zip(law(t)[1],k))
 a=[n]+b+k
 for m in range(1,n+1):
  l=m*(mu*F(19,20)-x[0]-(min(e) if upper else max(e)))/h
  u=m*(mu*F(21,20)-x[0]-(max(e) if upper else min(e)))/h
  a.extend([-(-l//1),u//1])
 rows=[list(map(int,r.split())) for r in check_output(['./eight'],input=' '.join(map(str,a)).encode()).splitlines()]
 assert len(rows)==n
 return [(l+Q-z,u+Q-z) if upper else (l,u) for l,u,z in rows]
coarse=[0,82,329,831,1405,2438,4121,5361]
fine=[0,269,1079,2726,4608,7996,13516,17583]
def mix(t,v,upper):
 q=law(t)[0];a=int((q*Q).a);c=int(((1-q)*Q).a)
 assert a<=q*Q and c<=(1-q)*Q
 if upper:
  for i in range(len(v)-2,-1,-1):v[i]=max(v[i],v[i+1])
 out=[];w=[Q]
 for n in range(1,len(v)+1):
  w=[(c*i+a*j)//Q for i,j in zip(w+[0],[0]+w)]
  miss=Q-sum(w)
  val=sum(i*j for i,j in zip(w[1:],v))
  out.append(min(F(1),F(val+miss*Q,Q*sum(w[1:]))) if upper else F(val,Q*(Q-w[0])))
 return out
low=mix(1212,[l+u for l,u in dp(1212,245,fine,False)],False)
print('last fail',max(i+1 for i,v in enumerate(low) if v*20>1),flush=True)
def run(t):
 print(t,flush=True)
 z=dp(t,N,coarse,True)
 if t>=1200:z[:245]=dp(t,245,fine,True)
 return z
A=run(1200);B=A
upper=[mix(1212,[l+u for l,u in A],True)]
for t,b in [(1196,1200),(1192,1196),(1188,1192)]:
 A=run(t);upper.append(mix(b,[l+u for (l,_),(_,u) in zip(A,B)],True));B=A
print([max(i+1 for i,v in enumerate(row) if v*20>1) for row in upper])
with open('joint.csv','w') as f:
 w=csv.writer(f);w.writerow(['N','right_lower','120_121.2','119.6_120','119.2_119.6','118.8_119.2','upper','exact_upper','exact_lower'])
 for i,v in enumerate(zip(*upper)):
  w.writerow([i+1,float(low[i]) if i<len(low) else '',*map(float,v),float(max(v)),str(max(v)),str(low[i]) if i<len(low) else ''])
assert 20*low[238]>1 and all(20*v<1 for row in upper for v in row[239:])
print("verified 240")
assert 20*(I.mpf('0.992414')**469+I.mpf('0.991878')**469)<1-(1-law(1212)[0])**469
