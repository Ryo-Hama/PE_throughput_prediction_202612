import ctypes as c,sys
from fractions import Fraction as F
from math import factorial
from decimal import Decimal as D,getcontext
getcontext().prec=70
Q=2**61
z=[0,5,19,49,79,138,200,318]
def expneg(x):
 assert 0<=x<=7
 a=sum((-x)**i/factorial(i) for i in range(80))
 return a,a+x**80/factorial(80)
def law(s):
 u=[expneg(F(d*d,2)/F(s)**2) for d in [0,5,7,9,20,25,40,50,60]]
 p=[int(Q*(x[0]-y[1])/(1-u[-1][0])) for x,y in zip(u,u[1:])]
 assert min(p)>0 and 0<=Q-sum(p)<=8
 return p
def expbr(x):
 y=abs(x);assert y<7
 a=sum(y**i/factorial(i) for i in range(48));b=a+2*y**48/factorial(48)
 return (a,b) if x>=0 else (1/b,1/a)
def KL(p,g):
 base=law('20')
 # rational normal equations, fitted log coefficients are just witnesses
 X=[[1]*8,z,g]
 log=[int((D(x)/y).ln()*10**12) for x,y in zip(p,base)]
 def dot(a,b):return sum(x*y*v for x,y,v in zip(a,b,p))
 mat=[[F(dot(x,y)) for y in X+[log]] for x in X]
 for j in range(3):
  mat[j]=[u/mat[j][j] for u in mat[j]]
  for i in range(3):
   if i!=j:mat[i]=[x-mat[i][j]*y for x,y in zip(mat[i],mat[j])]
 a,b=[F(round(r[-1]),10**12) for r in mat[1:]]
 t=[expbr(a*i+b*j) for i,j in zip(z,g)]
 S=sum(x*u[1] for x,u in zip(base,t))
 # upper log(1+x) <= x-x^2/2+x^3/3 for x>-1
 cost=0
 for u,v,(l,h) in zip(p,base,t):
  x=F(u+8,Q)*S/(v*l)-1
  d=x-x*x/2+x**3/3
  cost+=d*F(u+8 if d>=0 else u,Q)
 assert cost>=0
 return F(-(-cost*10**24//1),10**24)
cases={160:(81,['18','19.65','22'],[286,249,465],39,23),192:(87,['18','19.55','22'],[275,263,462],39,23),256:(97,['18','19.5','22'],[267,275,458],38,22),384:(108,['18','18.92','20.5','22'],[168,300,65,467],35,20)}
def run(m):
 k,ss,w,T,beta=cases[m];t=F(T,100)
 assert expbr(t)[1]-1-t<=t*F(beta,100) and sum(w)==1000
 g=[5,5,3,1,1,0,6,3] if m<256 else [14,13,9,4,3,0,12,4]
 p=[law(s) for s in ss]
 penalty=sum(KL(x,g)*y for x,y in zip(p,w))*k/(1000*t)
 lib=c.CDLL('./independent.so');lib.verify.restype=c.c_int64
 val=lib.verify(m,k,len(w),beta,(c.c_int*8)(*g),(c.c_int64*(8*len(w)))(*sum(p,[])),(c.c_int*len(w))(*w))
 low=F(val,Q)-penalty
 print(m,k,val,penalty,low,float(100*low),flush=True)
 assert low>F(1,20)
if __name__=='__main__':run(int(sys.argv[1]))
