from validate import *
lib=c.CDLL('./tailcheck.so');lib.check.argtypes=[c.c_int]*3+[P,P];lib.check.restype=I
a=inputs('N',F('18.6894'))[0];b=inputs('N',22)[0]
r=lib.check(146,16000,7520,a.ctypes.data,b.ctypes.data)
print('146 lower',r);assert 20*r>Q
z=[0,10,21,87,197,400,779,1162]
lib.chance.argtypes=[P,c.c_int];lib.chance.restype=I
worst=0
for line in open('t147'):
 if line.strip()=='done':break
 k,d,e,s,t,j,x,_=line.split()
 if 20*int(x)>=Q:continue
 p=inputs('N',F(s))[0];q=inputs('N',F(t))[0]
 r=max(Q-lib.chance(p.ctypes.data,int(j)),Q-lib.chance(q.ctypes.data,-int(j)))
 assert r*20<Q
 worst=max(r,worst)
print('147 upper',worst)
