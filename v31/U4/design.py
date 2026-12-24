from speed import *
m,k=384,109
ss=[18,18.92,20.5,22]
p=np.array([.168,.300,.065,.467])
V=[joint(s,m,k) for s in ss]
H,I=np.nonzero(np.maximum.reduce([a for a,b in V])>1000)
X=(651*m+8*I).astype(np.int32)
A=np.array([a[H,I] for a,b in V])/Q;B=np.array([b for a,b in V])/Q
Y=np.zeros(len(I),np.int32);R=np.zeros(4)
fast.opt(len(I),4,B.shape[1],*ptr(X,A,B,p),770,1732,*ptr(Y,R))
print(1-R,flush=True)
t=np.zeros_like(V[0][0],dtype=np.uint16);t[H,I]=Y
np.savez_compressed('rule.npz',Y=t)
