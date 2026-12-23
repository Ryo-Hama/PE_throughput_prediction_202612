from wide import *
import matplotlib.pyplot as plt
import numpy as np
from margins import stats
with open('bias_curve.csv','w') as f:
 w=csv.writer(f);w.writerow('width_pct N20_fixed N20_minimax U120_fixed U120_minimax tolerance'.split())
 for j in range(101):
  w.writerow([j/10]+[float(z.mid)*100 if j else 0 for g in 'NU' for z in stats(g,j)]+[5])
z=np.loadtxt('bias_curve.csv',delimiter=',',skiprows=1)
fig,ax=plt.subplots(1,2,figsize=(8,3.2),layout='constrained')
for i,a in enumerate(ax):
 a.plot(z[:,0],z[:,1+i*2],color='#006c70',label='Nominal forecast',lw=2.2)
 a.plot(z[:,0],z[:,2+i*2],color='#ab4920',ls='--',label='Best fixed forecast')
 a.axhline(5,color='#455566',ls=':',label='Tolerance')
 a.set(ylim=(0,8),xlim=(0,10),xticks=[0,2,5,7,10],xlabel='Uncertainty half-width (%)',title=['Gaussian, 20 m per axis','Uniform square, 120 m side'][i])
 a.spines[['right','top']].set_visible(False)
 a.legend(loc='upper left',fontsize=8,frameon=False)
ax[0].set_ylabel('Worst limiting absolute bias (%)')
fig.savefig('width.png',dpi=350)
