import bayes
from core import *
for g,w,k,L,i,step,chunk in [('U',5,40,64,32,5,6),('U',10,51,64,32,5,6),('N',2,56,64,28,1,12),('N',5,67,64,28,1,12),('N',10,72,96,39,1,5)]:
 bayes.ends=lambda g,w: (F(37,2),F(22)) if (g,w)==('N',10) else ends(g,w)
 x=bayes.bayes(g,w,k,L,i,step,chunk)
 print(g,w,k,L,i,step,chunk,x,100*x/Q,flush=True)
