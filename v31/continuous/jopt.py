from joint import *
from scipy.special import softmax
from scipy.optimize import minimize
V=[table(s) for s in [F(18),F(98,5),F(22)]]
A=np.array([a for a,c in V]);B=np.array([c for a,c in V])/Q
H,I=np.where(A.max(0)>0);X=651*128+8*I;A=A[:,H,I]/Q
J=(-X*12)%19
print(len(I),flush=True)
def calc(j):
 r=(1+(2*X+21*8*j)//152).clip(0,B.shape[1]-1)
 return B[:,r]-B[:,j]
def f(w):
 p=w[:,None]*A
 l=np.full(len(I),150);h=np.full(len(I),450)
 for _ in range(9):
  m=(l+h)//2
  test=(p*(calc(J+19*m)-calc(J+19*(m+1)))).sum(0)>0
  l=np.where(test,l,m+1);h=np.where(test,m,h)
 idx=J+19*l
 d=(A*calc(idx)).sum(1)
 return 1-d,idx
w=np.array([.29,.213,.497])
for i in range(4):
 d,y=f(w);print(w,d,flush=True)
 jac=np.array([(f(w+delta)[0]-d)/.001 for delta in [[.001,0,-.001],[0,.001,-.001]]]).T
 v=np.linalg.solve(jac[:2]-jac[2],d[2]-d[:2])
 w=w+np.r_[v,-v.sum()]
Y=np.full((220,73*318+1),5400,dtype=np.uint16);Y[H,I]=y
np.savez_compressed('decision.npz',Y=Y)
