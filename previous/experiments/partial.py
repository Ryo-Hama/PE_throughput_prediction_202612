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
def moment(s,t):
 return 1-q+q*sum(iv(a)*I.exp(iv(t*(s*(v/mu-1)-F(1,20)))) for a,v in zip(p,x))
L=moment(-1,F(41,100));U=moment(1,F(43,100))
print(L,U,flush=True)
N=460
assert (L**(N+1)+U**(N+1))*20<1-(1-q)**(N+1)
b=[0,82,329,831,1405,2438,4121,5361]
h=(x[-1]-x[0])/b[-1]
e=[t-x[0]-h*j for t,j in zip(x,b)]
def run(upper):
 cuts=[]
 for n in range(1,N+1):
  l=n*(mu*F(19,20)-x[0]-(min(e) if upper else max(e)))/h
  u=n*(mu*F(21,20)-x[0]-(max(e) if upper else min(e)))/h
  cuts.extend([-(-l//1),u//1])
 a=[N]+b+[v*Q//1 for v in p]+cuts
 rows=[list(map(int,row.split())) for row in check_output(['./eight'],input=' '.join(map(str,a)).encode()).splitlines()]
 assert len(rows)==N
 return [0]+[l+r+(Q-t if upper else 0) for l,r,t in rows]
lo=run(False);hi=run(True)
b=[0,829,3325,8400,14200,24640,41650,54183]
h=(x[-1]-x[0])/b[-1];e=[t-x[0]-h*j for t,j in zip(x,b)]
N=235
lo[:236]=run(False);hi[:236]=run(True)
N=460
a=int((q*Q).a);c=int(((1-q)*Q).a)
assert a<=q*Q and c<=(1-q)*Q
w=[Q];last=maybe=0
with open('partial.csv','w') as f:
 print('N,lo_num,lo_den,hi_num,hi_den',file=f)
 for n in range(1,N+1):
  w=[(c*i+a*j)//Q for i,j in zip(w+[0],[0]+w)]
  miss=Q-sum(w)
  low=F(sum(i*j for i,j in zip(w,lo)),Q*(Q-w[0]))
  high=min(F(1),F(sum(i*j for i,j in zip(w,hi))+miss*Q,Q*sum(w[1:])))
  assert low<=high
  if low*20>1:last=n
  if high*20>1:maybe=n
  print(n,low.numerator,low.denominator,high.numerator,high.denominator,sep=',',file=f)
print(last+1,maybe+1)
