from core import *
lib2=c.CDLL('./liblower.so');lib2.lower.argtypes=[c.c_int]*6+[c.c_void_p]*5;lib2.lower.restype=None
def bayes(m,g,w,k,L=64,i=32,step=5,chunk=6):
 A,B=ends(g,w)
 if g=='U':B=F(120)
 p,q=[np.array(inputs(g,s)[0],dtype=np.int64) for s in [A,B]]
 b,d=[build(g,s,[m-k])[m-k] for s in [A,B]]
 out=np.zeros(L+1,np.int64)
 lib2.lower(m,k,L,i,step,chunk,*[x.ctypes.data for x in (p,q,b,d,out)])
 return int(out.sum())
