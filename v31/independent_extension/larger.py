from validate import *
import sys
m,k,L,i,chunk=map(int,sys.argv[1:6])
A=F(sys.argv[6]);a=inputs('N',A)[0];b=inputs('N',22)[0]
r=C.converse(m,a.ctypes.data,b.ctypes.data,k,L,i,chunk)
print(m,k,L,i,chunk,A,r,r*100/Q,flush=True)
