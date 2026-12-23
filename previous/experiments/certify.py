from mpmath import iv as I
from subprocess import check_output
I.dps=50
S=2**60
def probs(j):
 a=35*(1+I.mpf(j)/1000)
 c=[I.mpf(0)]
 for r in [5,7,9,20,25,40]:
  area=I.pi*r*r
  if r==40:
   z=I.sqrt(r*r-a*a);area-=4*(r*r*I.atan2(z,a)-a*z)
  c.append(area/(4*a*a))
 c.append(I.mpf(1))
 return [v-u for u,v in zip(c,c[1:])]
x=[I.mpf(10)/i for i in (261,244,204,153,119,85,58)]
mu=sum(p*t for p,t in zip(probs(0),x))
def certify(j,b,n,upper):
 p=probs(j);k=[int((v*S).a) for v in p]
 assert all(0<=t and t<=v*S for t,v in zip(k,p))
 h=(x[-1]-x[0])/b[-1];e=[t-x[0]-h*i for i,t in zip(b,x)]
 L=(mu*19/20-x[0]-(min(t.a for t in e) if upper else max(t.b for t in e)))/h
 H=(mu*21/20-x[0]-(max(t.b for t in e) if upper else min(t.a for t in e)))/h
 cuts=[]
 for i in range(1,n+1):
  c=int((i*L).a)+1;d=int((i*H).a)
  assert c-1<i*L and c>i*L and d<i*H and d+1>i*H
  cuts.extend([c,d])
 inp=' '.join(map(str,[n]+b+k+cuts))
 rows=[list(map(int,r.split())) for r in check_output(['./lower'],input=inp.encode()).splitlines()]
 assert len(rows)==n
 return [(l+S-t,h+S-t) if upper else (l,h) for l,h,t in rows]
fine=[0,589,2362,5967,10087,17503,29586]
coarse=[0,111,445,1124,1900,3297,5573]
a=sum(certify(10,fine,169,False)[-1])
print('lower169',a,a/S,flush=True);assert 20*a>S
for sign,j,t in [(-1,-10,45),(1,10,39)]:
 g=sum(p*I.exp(I.mpf(t)/100*(sign*(v/mu-1)-I.mpf(1)/20)) for p,v in zip(probs(j),x))
 print(g,flush=True)
 if sign<0:G=g**411
 else:assert (G+g**411)*20<1
with open('certificate.csv','w') as f:
 print('n,upper_numerator,denominator',file=f)
 for start,end,jj in [(170,185,[-10,-9,-8,-6,-4,-2,0,2,4,6,8,9,9.5,9.75,10]),(186,410,[-10,-9,-8,-6,-4,-2,0,2,4,6,8,9,10])]:
  W=[certify(j,coarse,end,True) for j in jj]
  for n in range(start,end+1):
   z=max(A[n-1][0]+B[n-1][1] for A,B in zip(W,W[1:]))
   print(n,z,S,sep=',',file=f);assert 20*z<S,(n,z/S)
print('PASS')
