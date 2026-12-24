from core import *
lib2=c.CDLL('./liblower.so');lib2.lower.argtypes=[c.c_int]*5+[c.c_void_p]*5;lib2.lower.restype=None
def bayes(g,w,k,L=64,i=32,step=5,chunk=6):
 A,B=ends(g,w)
 if g=='U':B=F(120)
 p,q=[np.array(inputs(g,s)[0],dtype=np.int64) for s in [A,B]]
 b,d=[build(g,s,[128-k])[128-k] for s in [A,B]]
 out=np.zeros(L+1,np.int64)
 lib2.lower(k,L,i,step,chunk,*[x.ctypes.data for x in (p,q,b,d,out)])
 return int(out.sum())
if __name__=='__main__':
 for g,w,k in [('U',5,40),('U',10,50),('N',2,55),('N',5,64),('N',10,68)]:
  print(g,w,k,bayes(g,w,k)*100/Q,flush=True)
