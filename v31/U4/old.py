from second import *
A=np.ascontiguousarray(np.load('r384_109.npz')['Y'],dtype=np.uint16)
assert A.shape==Y.shape and (A==np.load('r384_109.npz')['Y']).all()
t=F(7200,1681)
u=[exp(t*F(i*i,3600)) for i in [0,5,7,9,20,25,40,50,60]]
p=[int(Q*(x[0]-y[1])/(1-u[-1][0])) for x,y in zip(u,u[1:])]
ans=(c.c_uint64*2)()
f((c.c_uint64*8)(*p),A.ctypes.data,ans,True)
risk=F((ans[0]<<64)+ans[1],Q*Q)
print(risk,float(risk*100));assert risk>F(4956378,10**8)
