from test.fresh import *
from fractions import Fraction
from decimal import Decimal as D,getcontext,ROUND_FLOOR
getcontext().prec=48;getcontext().rounding=ROUND_FLOOR
def weights(q,n):
 a=int((Z*q).a);b=int((Z*(1-q)).a)
 assert a<=Z*q and b<=Z*(1-q)
 v=D(1)
 for _ in range(n):v=v*b/Z
 w=[int(v*Z)]
 for i in range(1,n+1):
  v=v*(n-i+1)*a/i/b;w.append(int(v*Z))
 assert 0<=Z-sum(w)<10*n
 return w
l,u=mu('U',-10),mu('U',0)
p=2/(u+l)
def sd(s):
 q,f=geo('U',s)
 return p*t.sqrt(dot(f,[(x-mu('U',s))**2 for x in X])/q)
def certify(N,s,c):
 sl=sd(-10);sh=sd(0 if c<0 else 10)
 d=c*(sl-sh)/(u*sl+l*sh)
 pn=p+d/t.sqrt(N);eps=(u-l)/(u+l)+c/t.sqrt(N)
 q,f=geo('U',s);w=weights(q,N)
 b=G[2];step=(X[-1]-X[0])/b[-1]
 e=[x-X[0]-i*step for x,i in zip(X,b)]
 avg=dot(f,e);var=dot(f,[(v-avg)**2 for v in e]);lo=min(v.a for v in e);hi=max(v.b for v in e)
 data=[N]+b+[int((v*Z).a) for v in f]
 for m in range(1,N+1):
  rad=t.sqrt(38*var/m)+38*(hi-lo)/(3*m)
  a=max(lo,(avg-rad).a);z=min(hi,(avg+rad).b)
  L,R,A,B=[m*((1+i*eps)/pn-X[0]-v)/step for i,v in [(-1,z),(1,a),(-1,a),(1,z)]]
  assert L.a>0
  data.extend([int(L.a) if int(L.a)==L.a else int(L.a)+1,int(R.b)+1,int(A.b)+1,int(B.a)])
 raw=subprocess.check_output(['./down'],input=' '.join(map(str,data)).encode())
 assert len(raw.splitlines())==N
 low=0;high=0;err=27021600
 assert err>=Z*t.exp(-19)
 for m,line in enumerate(raw.splitlines(),1):
  j,k,h,g=map(int,line.split())
  low+=w[m]*max(0,j+k-2*err)
  high+=w[m]*min(Z,2*Z-h-g+2*err)
 return Fraction(low,Z*(Z-w[0])),Fraction(high+Z*(Z-sum(w)),Z*sum(w[1:]))
with open('cert_local.csv','w') as out:
 writer=csv.writer(out);writer.writerow('N side lower_pct upper_pct lower_fraction upper_fraction'.split())
 for n in (400,1600):
  v=[]
  for side in (120,132):
   a,b=certify(n,0 if side==120 else 10,-M(23)/100);v.append((a,b))
   writer.writerow([n,side,float(a*100),float(b*100),str(a),str(b)])
   print(n,side,float(a*100),float(b*100),flush=True)
  assert (v[0][1]<v[1][0] if n==400 else v[1][1]<v[0][0])
