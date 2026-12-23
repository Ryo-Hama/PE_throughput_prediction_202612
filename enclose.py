from test.fresh import *
from fractions import Fraction
from decimal import Decimal as D,getcontext,ROUND_FLOOR
getcontext().prec=48;getcontext().rounding=ROUND_FLOOR
def weights(q,n):
 if q==1:return [0]*n+[Z]
 a=int((Z*q).a);b=int((Z*(1-q)).a)
 assert a<=Z*q and b<=Z*(1-q)
 v=D(1)
 for _ in range(n):v=v*b/Z
 w=[int(v*Z)]
 for i in range(1,n+1):
  v=v*(n-i+1)*a/i/b;w.append(int(v*Z))
 assert 0<=Z-sum(w)<10*n
 return w
def run_bounds(g,s,ref,n,dr=0,grid=2,start=800,end=2801):
 q,f=geo(g,s)
 x=[20/M(k+dr) for k in [522,488,408,306,238,170,116,94]]
 if g=='S': x[-1]=x[-2]
 if not dr and g!='S':b=G[grid]
 else:
  import numpy as np
  y=np.array([float(((v-x[0])/(x[-1]-x[0])).mid) for v in x])
  L=np.arange(start,end)[:,None];v=L*y;idx=np.argmin(np.ptp(v-np.rint(v),axis=1)/L[:,0])
  b=list(np.rint(v[idx]).astype(int))
 step=(x[-1]-x[0])/int(b[-1])
 e=[v-x[0]-int(i)*step for v,i in zip(x,b)]
 avg=dot(f,e);var=dot(f,[(v-avg)**2 for v in e]);lo=min(v.a for v in e);hi=max(v.b for v in e)
 data=[n]+b+[int((v*Z).a) for v in f]
 for m in range(1,n+1):
  rad=t.sqrt(38*var/m)+38*(hi-lo)/(3*m)
  a=max(lo,(avg-rad).a);z=min(hi,(avg+rad).b)
  L,R,A,B=[m*(ref*i/20-x[0]-v)/step for i,v in [(19,z),(21,a),(19,a),(21,z)]]
  assert L.a>0
  data.extend([int(L.a) if int(L.a)==L.a else int(L.a)+1,int(R.b)+1,int(A.b)+1,int(B.a)])
 raw=subprocess.check_output(['./down'],input=' '.join(map(str,data)).encode())
 assert len(raw.splitlines())==n
 err=27021600
 assert err>=Z*t.exp(-19)
 rows=[]
 for line in raw.splitlines():
  j,k,h,v=map(int,line.split())
  rows.append([max(0,j-err),max(0,k-err),min(Z,Z-h+err),min(Z,Z-v+err)])
 return q,rows
def mix(q,rows,n):
 w=weights(q,n)
 low=sum(a*sum(r[:2]) for a,r in zip(w[1:],rows))
 high=sum(a*min(Z,sum(r[2:])) for a,r in zip(w[1:],rows))
 return Fraction(low,Z*(Z-w[0])),Fraction(high+Z*(Z-sum(w)),Z*sum(w[1:]))
def out(a,b):
 return [float(a*100),float(b*100),str(a),str(b)]
if __name__=='__main__':
 with open('table5_bounds.csv','w') as a,open('table3_bounds.csv','w') as h:
  f=csv.writer(a);u=csv.writer(h)
  f.writerow('law width N low_pct high_pct lower upper'.split());u.writerow('law width cap low_pct high_pct lower upper'.split())
  for g,w in [('N',5),('N',10),('U',10),('S',1),('U',2),('U',5),('N',2)]:
   ref=(mu(g,-w)+mu(g,w))/2
   q,r=run_bounds(g,w,ref,2315 if g=='N' and w>=5 else 512)
   if (g,w) in [('N',5),('N',10),('U',10),('S',1)]:
    for n in [32,128,512]+([2315] if g=='N' else []):
     f.writerow([g,w,n,*out(*mix(q,r,n))])
   if g=='S':continue
   _,p=run_bounds(g,-w,ref,512)
   for c in (32,64,128,256,512):
    i=c-1
    u.writerow([g,w,c,*out(Fraction(min(p[i][0],r[i][1]),Z),Fraction(min(p[i][2],r[i][3]),Z))])
   a.flush();h.flush()
 with open('box_bounds.csv','w') as f:
  a=csv.writer(f);a.writerow('scale delta N low_pct high_pct lower upper'.split())
  for s,dr in [(5,-1),(-5,1)]:
   q,r=run_bounds('N',s,mu('N',0),6800,dr)
   for n in [2315,5500,6000,6300,6500,6600,6650,6700,6800]:
    a.writerow([20+s/5,dr*.05,n,*out(*mix(q,r,n))])
   f.flush()
