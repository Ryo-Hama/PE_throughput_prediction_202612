from enclose import *
from itertools import accumulate
def one(s):
 sign=1 if s==5 else -1
 dr=-sign
 q=geo('N',5 if s==5 else 0)[0]
 ref=mu('N',0)
 x=[20/M(k+dr) for k in [522,488,408,306,238,170,116,94]]
 def base(k,sgn,tau,x):
  v=dot(geo('N',k)[1],[t.exp(M(tau)*(sgn*(a/ref-1)-M('.05'))) for a in x])
  assert v<1
  return 1-q+q*v
 near=base(s,sign,'.045' if sign==1 else '.052',x)
 far=base(0,-sign,'.19',[20/M(k-dr) for k in [522,488,408,306,238,170,116,94]])
 J=16000
 def denom(n):return 1-(1-q)**n
 tail=(near**(J+1)+far**(J+1))/denom(J+1)
 print(s,tail,flush=True)
 assert tail<M('.05')
 _,rows=run_bounds('N',s,ref,J,dr,start=100,end=1001 if s==5 else 501)
 h=list(accumulate([r[3 if s==5 else 2] for r in rows[::-1]],max))[::-1]
 def upper(n):
  w=weights(q,n)
  rat=Fraction(sum(a*b for a,b in zip(w[1:],h))+Z*(Z-sum(w)),Z*sum(w[1:]))
  return M(rat.numerator)/rat.denominator+far**n/denom(n)
 lo,hi=5000,8000
 assert upper(hi)<M('.05')
 while hi-lo>1:
  n=(hi+lo)//2
  if upper(n)<M('.05'):hi=n
  else:lo=n
 print(s,hi,upper(hi),flush=True)
 return [s,hi,float((upper(hi)*100).b),float((tail*100).b)]
if __name__=='__main__':
 with open('robust.csv','w') as f:
  w=csv.writer(f);w.writerow('side verified_k finite_upper_pct tail_upper_pct'.split())
  with cf.ProcessPoolExecutor(2) as pool:
   for r in pool.map(one,[5,-5]):w.writerow(r)
