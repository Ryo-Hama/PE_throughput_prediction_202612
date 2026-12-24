from speed import *
from decimal import localcontext
lib=c.CDLL('./libkl.so');lib.risk.argtypes=[c.c_int]*6+[P,P,c.c_int];lib.risk.restype=I
def dec(x):return D(int(x))
def cost(p,base,g):
 # log-linear surrogate; fitted coefficients are fixed rationals
 M=np.stack([np.ones(8),z,g],axis=1)
 a,b=np.linalg.lstsq(M*np.sqrt(p[:,None]),np.log(p/base)*np.sqrt(p),rcond=None)[0][1:]
 r=[D(int(v))*(D(str(a))*int(i)+D(str(b))*int(j)).exp() for i,j,v in zip(z,g,base)]
 # p_i true values lie within [p_i,p_i+10]/Q. term bound by sign
 V=D(0)
 for x,y in zip(p,r):
  t=((dec(x)+10)*sum(r)/(dec(Q)*y)).ln()+D('1e-48')
  V+=(dec(x)+(10 if t>=0 else 0))*t/dec(Q)
 return F(V+D('1e-45'))
def lower(m,k,ss,weights,g,group=5,beta=23,t=F(39,100)):
 assert sum(weights)==1000 and beta<=40 and (D(str(float(t))).exp()-1-D(str(float(t))))/D(str(float(t)))<D(beta)/100
 g=np.array(g,np.int32);base=inputs('N',F(20))[0]
 q=[];v=[];pen=0
 for s,w in zip(ss,weights):
  p=inputs('N',F(str(s)))[0]
  r=cost(p,base,g);pen+=k*r*F(w,1000)/t
  U=np.zeros((int(g.max())*k+1,k*318+1),np.int64)
  fast.joint(k,*ptr(p,U,g),int(g.max()))
  assert int(U.sum())<=Q
  U[:]=(U//1000)*w+((U%1000)*w)//1000
  q.append(U);v.append(dist(p,m-k))
 A=np.stack(q);B=np.stack(v);del q
 x=lib.risk(m,k,len(ss),B.shape[1],group,beta,*ptr(A,B),A.shape[1]-1)
 print(m,k,ss,weights,g,group,beta,t,x,pen,'pct',float(pen)*100,100*float(F(x,Q)-pen),flush=True)
if __name__=='__main__':
 m=int(sys.argv[1]);g=[5,5,3,1,1,0,6,3]
 if m==160:lower(m,81,[18,19.65,22],[286,249,465],g)
 if m==192:lower(m,87,[18,19.55,22],[275,263,462],g)
 if m==256:lower(m,97,[18,19.45,19.95,22],[265,253,24,458],g)
