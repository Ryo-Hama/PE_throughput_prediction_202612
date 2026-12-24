"""Independent check: rational enclosure by splitting exponents, reverse endpoint scan.
Also bounds the conditional-mean-fill rule using interval bounds on the mean."""
from fractions import Fraction as Rat
from math import factorial
import numpy as np,csv
if not __debug__:raise SystemExit('disable -O')
Q=10**17
def lower(law):
 edges=[0,5,7,9,20,25,40,50,60]
 if law=='U120':return [(b*b-a*a)*Q//3600 for a,b in zip(edges,edges[1:])]
 def surv(d):
  x=Rat(d*d,6400)
  h=sum((-x)**i/factorial(i) for i in range(21))
  return (h-x**21/factorial(21))**8,h**8
 t=list(map(surv,edges))
 return [int(Q*(l-u)/(1-t[-1][0])) for (l,_),(_,u) in zip(t,t[1:])]
def sums(p,z,keep):
 v={0:Q};out={}
 for n in range(1,max(keep)+1):
  w={}
  for i,b in zip(z,p):
   for j,a in v.items():w[i+j]=w.get(i+j,0)+a*b
  v={j:a//Q for j,a in w.items() if a>=Q}
  if n in keep:
   ids=sorted(v)
   out[n]=np.array(ids,dtype=np.int64),[v[i] for i in ids]
 return out
def verify(law,typ,k):
 p=lower(law); assert min(p)>0 and sum(p)<=Q
 if typ=='B':T=[(235*27+1086*(432//r)) for r in [54,48,36,24,18,12,9,6]]
 else:T=[651,691,803,1043,1283,1755,2251,3195]
 v=sums(p,T,{k-1,k,k+1,127-k,128-k,129-k})
 ml=sum(i*j for i,j in zip(p,T));mh=ml+(Q-sum(p))*max(T)
 for a in ([k-1,k,k+1] if (typ,law)==('O','N20') else [k-1,k]):
  S,A=v[a];Y,B=v[128-a];acc=np.cumsum([0]+B,dtype=np.int64)
  assert int(acc[-1])==sum(B)<=Q and sum(A)<=Q
  best=lowerpass=upperpass=0
  def mass(s,t,u):
   # 19*t <= 20Q*(s+y) <= 21*u
   left=np.searchsorted(Y,(19*t+20*Q-1)//(20*Q)-s)
   right=np.searchsorted(Y,21*u//(20*Q)-s,side='right')
   return int(acc[right])-int(acc[left])
  for s,c in zip(S,A):
   s=int(s)
   z=Y+s
   start=np.searchsorted(21*z,19*z)
   best+=int(np.max(acc[1:]-acc[start]))*c
   l=s*Q+(128-a)*ml;h=s*Q+(128-a)*mh
   lowerpass+=mass(s,h,l)*c
   upperpass+=mass(s,l,h)*c
  joint=sum(A)*sum(B)
  assert joint>=best>=lowerpass and joint>=upperpass>=lowerpass
  lo,hi=joint-best,Q*Q-best
  assert (20*lo>Q*Q if a<k else 20*hi<=Q*Q)
  if a<=k:
   r=ref[typ,law,a]
   assert max(Rat(lo,Q**2),r[0])<=min(Rat(hi,Q**2),r[1])
  if (typ,law)==("O","N20"):assert (20*(joint-upperpass)>Q*Q if a<=k else 20*(Q*Q-lowerpass)<=Q*Q)
  yield [typ,law,a,lo,hi,joint-upperpass,Q*Q-lowerpass,Q*Q]
ref={(r['model'],r['law'],int(r['k'])):tuple(Rat(int(r[t+'_numerator']),int(r['denominator'])) for t in ['lo','hi']) for r in csv.DictReader(open('certificate.csv'))}
with open('reverse.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('model law k opt_lo opt_hi fill_lo fill_hi denominator'.split())
 for t,g,k in [('B','N20',61),('B','U120',46),('O','N20',51),('O','U120',39)]:
  for x in verify(g,t,k):
   w.writerow(x);print(x[:3],[round(100*j/x[-1],10) for j in x[3:-1]],flush=True)
