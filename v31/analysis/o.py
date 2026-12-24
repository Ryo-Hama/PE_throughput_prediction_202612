from fractions import Fraction as F
from math import factorial
import csv
assert __debug__
Q=10**70
def surv(d):
 x=F(25*d*d,338*512)
 h=sum((-x)**k/factorial(k) for k in range(41))
 l=h-x**41/factorial(41)
 a,b=int(Q*l),-((-Q*h)//1)
 for i in range(9):a,b=a*a//Q,(b*b+Q-1)//Q
 return a,b
S=[surv(d) for d in (0,5,7,9,20,25,40,50,60)]
assert S[-1][1]<=2
# unconditioned probability, truncated below
p=[max(0,s[0]-t[1]) for s,t in zip(S,S[1:])]
z=[0,5,19,49,79,138,200,318]
T=[651+8*i for i in z]
L=sum(a*b for a,b in zip(T,p)); H=L+(Q-sum(p))*max(T)
assert (sum(a*a*b for a,b in zip(T,p))+(Q-sum(p))*max(T)**2)*Q*400000 < L**2*401900
v={0:Q}
with open('proof.csv','w') as out:
 w=csv.writer(out);w.writerow(['N','lower_pct','upper_pct','missing_mass_units'])
 for n in range(1,40):
  u={}
  for i,x in v.items():
   for j,y in zip(z,p):u[i+j]=u.get(i+j,0)+x*y
  v={i:x//Q for i,x in u.items()}
  lo=0;hi=Q-sum(v.values())
  for i,x in v.items():
   s=20*Q*(n*T[0]+8*i)
   if s<19*n*L or s>21*n*H:lo+=x
   if s<19*n*H or s>21*n*L:hi+=x
  # all connected failure subset, complement of all connected success
  w.writerow([n,100*lo//(Q//10**9)/1e9,-(-100*hi//(Q//10**9))/1e9,Q-sum(v.values())])
  if n<=6:print(n,lo*100/Q,hi*100/Q)
  assert (lo*20>Q if n in (2,3) else hi*20<Q)
assert F(1900,40000)+F(80,Q)<F(1,20)
