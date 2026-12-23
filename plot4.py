import csv
import matplotlib.pyplot as plt
import numpy as np
a=np.genfromtxt('finite.csv',delimiter=',',names=True)
data=[]
for n in np.unique(a['N']):
 row=[int(n)]
 for sign in [-1,1]:
  y=a[(a['N']==n)&(a['c']*sign>0)]
  for col in ['risk_pct','local_pct']:
   row.append(float(y[col][y['side']==120][0]-y[col][y['side']==132][0]))
 data.append(row)
with open('difference.csv','w') as f:
 w=csv.writer(f);w.writerow('N neg_est neg_limit pos_est pos_limit'.split());w.writerows(data)
for jp in [False,True]:
 plt.rcParams.update({'pdf.fonttype':42,'font.size':9,'font.family':'Noto Sans CJK JP' if jp else 'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
 fig,axes=plt.subplots(1,2,figsize=(8.4,2.8),layout='constrained',sharey=True)
 for i,ax in enumerate(axes):
  ax.axhline(0,color='#a6b3b8',lw=.85)
  ax.plot(range(5),[r[2+i*2] for r in data],ls='--',color='#b64618',label='局所極限' if jp else 'Local limit')
  ax.plot(range(5),[r[1+i*2] for r in data],color='#00686b',marker='o',label='シミュレーション' if jp else 'Simulation')
  ax.set_xticks(range(5),[str(r[0]) for r in data])
  ax.set(ylim=(-3.5,2.6),xlabel='総端末数（4倍刻み）' if jp else 'Potential stations (factor of four)',title=['c = −0.23','c = +0.23'][i])
  ax.legend(frameon=False,loc='lower right' if i==0 else 'upper right',fontsize=8)
 axes[0].set_ylabel('失敗確率の差（ポイント）' if jp else 'Risk difference (pp)')
 fig.savefig('JP_4.png' if jp else 'Figure_4.pdf',dpi=350)
