from core import *
import csv,sys
fn=c.CDLL('./libstate.so').joint;fn.argtypes=[c.c_int,c.c_void_p,c.c_void_p];fn.restype=None
m,k=map(int,sys.argv[1:3]);assert 1<=k<=82
path='pair'+str(m)
def table(s):
 p=np.array(inputs('N',s)[0],np.int64)
 a=np.zeros((3*k+1,k*318+1),np.int64);fn(k,p.ctypes.data,a.ctypes.data)
 C=np.r_[0,build('N',s,[m-k])[m-k].cumsum()]
 return a,C
def search():
 V=[table(F(s)) for s in [19,21]]
 A=np.array([a for a,c in V]);B=np.array([c for a,c in V])/Q
 H,I=np.where(A.max(0)>3000);X=651*m+8*I;A=A[:,H,I]/Q
 J=(-X*12)%19
 def calc(j):
  r=(1+(2*X+21*8*j)//152).clip(0,B.shape[1]-1)
  return B[:,r]-B[:,j]
 l0=0.;h0=1.
 for _ in range(15):
  p=(l0+h0)/2
  W=np.array([p,1-p])[:,None]*A
  l=np.full(len(I),int(3*(m-k)));h=np.full(len(I),int(6*(m-k)))
  for _ in range(12):
   t=(l+h)//2
   test=(W*(calc(J+19*t)-calc(J+19*(t+1)))).sum(0)>0
   l=np.where(test,l,np.minimum(t+1,h));h=np.where(test,t,h)
  y=J+19*l;d=1-(A*calc(y)).sum(1)
  print(p,d,flush=True)
  if d[0]>d[1]:l0=p
  else:h0=p
  if abs(d[0]-d[1])<.00002:break
 if max(d)>=.05:sys.exit(1)
 Y=np.zeros((3*k+1,k*318+1),dtype=np.uint16);Y[H,I]=y
 np.savez_compressed(path+'.npz',Y=Y)
if len(sys.argv)==3:search()
Y=np.load(path+'.npz')['Y']
out=csv.writer(open(path+'.csv','w',newline=''))
def point(s):
 a,c=table(s);h,i=np.nonzero(a)
 j=Y[h,i].astype(np.int64);assert min(j)>=0 and max(j)<len(c)-1
 x=651*m+8*i
 end=(1+(2*x+168*j)//152).clip(0,len(c)-1)
 u=1-F(int(a[h,i].astype(object)@(c[end]-c[j]).astype(object)),Q**2)
 print(s,float(u),flush=True)
 assert u<F(1,20)
 return u
def run(a,b,l,h):
 c=factor('N',a,b,m);u=max(l,h)*c
 if u<=F(1,20):
  out.writerow([a,b,l,h,c,u]);return u
 t=(a+b)/2;v=point(t)
 return max(run(a,t,l,v),run(t,b,v,h))
z=run(F(19),F(21),point(F(19)),point(F(21)))
print('N',5,m,k,z,file=open('extraPair','a'))
