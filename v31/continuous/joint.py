from core import *
fn=c.CDLL('./libstate.so').joint;fn.argtypes=[c.c_void_p,c.c_void_p];fn.restype=None
def table(s):
 p=np.array(inputs('N',s)[0],np.int64)
 a=np.zeros((220,73*318+1),np.int64);fn(p.ctypes.data,a.ctypes.data)
 C=np.r_[0,build('N',s,[55])[55].cumsum()]
 return a,C
