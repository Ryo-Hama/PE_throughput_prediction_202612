from up import *
from scipy.optimize import minimize
def solve(job):
 g,w,m,k=job
 a,b=ends(g,w)
 if g=='U':b=F(120)
 ss=[a,b] if w<10 or g=='U' else [a,(a+b)/2,b]
 def make(s):
  v=build(g,s,[k,m-k])
  return v[k]/Q,np.r_[0,v[m-k].cumsum()]/Q
 A,B=map(np.array,zip(*(make(s) for s in ss)))
 i=np.where(A.max(0)>0)[0];A=A[:,i];X=m*651+8*i;J=(-12*X)%19
 def calc(y):return B[:,np.minimum(B.shape[1]-1,1+(2*X+168*y)//152)]-B[:,y]
 def pred(p):
  W=A*np.r_[p,1-sum(p)][:,None]
  lo=np.zeros_like(X);hi=lo+(318*(m-k)-18)//19
  for _ in range(14):
   t=(lo+hi)//2;y=19*t+J
   left=(W*(calc(y)-calc(np.minimum(y+19,B.shape[1]-1)))).sum(0)>=0
   lo=np.where(left,lo,np.minimum(t+1,hi));hi=np.where(left,t,hi)
  y=J+19*lo
  return 1-(A*calc(y)).sum(1),y
 def obj(p):
  d,y=pred(p)
  return -d@np.r_[p,1-sum(p)],d[-1]-d[:-1]
 r=minimize(obj,np.full(len(ss)-1,1/len(ss)),method='SLSQP',jac=True,bounds=[(0,1)]*(len(ss)-1),constraints=[dict(type='ineq',fun=lambda p:1-sum(p))],options={'ftol':1e-13})
 d,y=pred(r.x)
 print(job,d,flush=True)
 if max(d)>=.05:return
 Y=np.zeros(k*318+1,dtype=np.int64);Y[i]=y
 path=f'win{g}{w}_{m}_{k}'
 np.save(path,Y)
 return verify(g,w,m,k)
def verify(g,w,m,k):
 path=f'win{g}{w}_{m}_{k}'
 Y=np.load(path+'.npy')
 a,b=ends(g,w)
 if g=='U':b=F(120)
 i=np.arange(len(Y));u=1+(2*(651*m+8*i)+168*Y)//152
 assert min(Y)>=0 and max(Y)<=318*(m-k)
 def point(s):
  v=build(g,s,[k,m-k]);c=np.r_[0,v[m-k].cumsum()]
  z=1-F(int(v[k].astype(object)@(c[u.clip(0,len(c)-1)]-c[Y]).astype(object)),Q**2)
  if z>=F(1,20):raise ValueError
  return z
 cells=[]
 def cover(a,b,l,h):
  t=factor(g,a,b,m)*max(l,h)
  if t<=F(1,20):cells.append((a,b,l,h,t));return
  c=(a+b)/2;v=point(c);cover(a,c,l,v);cover(c,b,v,h)
 try:cover(a,b,point(a),point(b))
 except ValueError:return
 with open(path+'.csv','w') as f:csv.writer(f).writerows(cells)
 with open('extra','a') as f:print(g,w,m,k,max(z[-1] for z in cells),file=f)
if __name__=='__main__':
 jobs=[('N',2,m,k) for m,k in [(32,27),(64,45),(256,10)]]+[('N',5,m,k) for m,k in [(96,59),(160,73),(192,76),(256,78),(256,79),(384,74),(384,75)]]+[('N',10,m,k) for m,k in [(96,62),(96,63),(160,83),(160,84),(160,85),(192,91),(192,92),(256,103),(384,118)]]
 with mp.Pool(4) as p:p.map(solve,jobs,1)
