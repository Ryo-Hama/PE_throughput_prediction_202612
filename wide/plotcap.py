import matplotlib.pyplot as plt
import numpy as np
a=np.loadtxt('cap.csv',delimiter=',',skiprows=1,usecols=(2,4)).reshape(2,3,5,2)
fig,ax=plt.subplots(1,2,figsize=(8,3.2),layout='constrained')
for b,t,s in zip(ax,['U120','N20'],a):
 for v,l,c in zip(s,['+2%','−5%','−10%'],['#007779','#b74a21','#534186']):
  b.plot(*v.T,'o-',color=c,label=l,ms=4)
 b.axhline(5,ls='--',color='gray');b.set(xticks=v[:,0],xlabel='Association limit C',title=t,ylim=(0,100));b.grid(axis='y',alpha=.2);b.legend(frameon=False,ncol=3,fontsize=8,loc='upper left')
ax[0].set_ylabel('Saturated risk lower bound (%)')
fig.savefig('capacity.png',dpi=300)
