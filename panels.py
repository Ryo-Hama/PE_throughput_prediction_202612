import numpy as np, matplotlib.pyplot as plt,csv,json
from scipy.stats import binomtest
a=np.genfromtxt('finite.csv',delimiter=',',names=True)
data=[]
for n in np.unique(a['N']):
 row=[int(n)]
 for sign in [-1,1]:
  y=a[(a['N']==n)&(a['c']==sign*.23)]
  b,c=[y[y['side']==v][0] for v in [120,132]]
  u,v=[binomtest(int(z['failures']),int(z['trials'])).proportion_ci(.995) for z in [b,c]]
  row.extend([b['risk_pct']-c['risk_pct'],b['local_pct']-c['local_pct'],100*(u.low-v.high),100*(u.high-v.low)])
 data.append(row)
with open('diff_ci.csv','w') as f:
 w=csv.writer(f);w.writerow('N neg limit_neg low_neg high_neg pos limit_pos low_pos high_pos'.split());w.writerows(data)
l,r=[np.array(z).T for z in json.load(open('thin.json'))]
for ja in [0,1]:
 def tr(a,b):return b if ja else a
 plt.rcParams.update({'pdf.fonttype':42,'font.size':9,'font.family':tr('DejaVu Sans','Noto Sans CJK JP'),'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.2})
 f,ax=plt.subplots(1,3,figsize=(9,3),layout='constrained')
 for v,q,col,mark in zip(l[1:],[1,.75,.5],['#04645f','#af4321','#514582'],'o^s'):ax[0].plot(l[0],v,marker=mark,color=col,ms=3,label=f'q={q}')
 ax[0].set(xlabel='N',ylabel=tr('Failure probability (%)','失敗確率（％）'),xticks=[1,3,6,9,12],ylim=(62,82));ax[0].legend(ncol=1,fontsize=7,loc='lower right')
 ax[1].plot(r[0],r[1],'o-',ms=3,color='#04645f',label=tr('Peak','最大上昇幅'))
 ax[1].plot(r[0],r[2],'--',color='#af4321',label=tr('Bound','上界'));ax[1].legend(fontsize=8)
 ax[1].set(xlabel='q',ylabel=tr('Largest increase (pp)','最大上昇幅（ポイント）'))
 ax[2].plot(r[0],r[3],'s-',ms=3,color='#514582');ax[2].set(xlabel='q',ylabel=tr('RMS relative error at N=200 (%)','200台での相対誤差の二乗平均平方根（％）'))
 f.savefig('JP_1.png' if ja else 'Figure_1.pdf',dpi=320);plt.close(f)
 f,ax=plt.subplots(1,2,figsize=(8.6,3.25),layout='constrained')
 for i,j in enumerate([1,5]):
  x=np.arange(5);m,b,lo,hi=np.array(data).T[j:j+4]
  ax[i].axhline(0,color='#888',lw=.7)
  ax[i].plot(x,b,'--',color='#af4321',label=tr('Local limit','局所極限'))
  ax[i].errorbar(x,m,yerr=[m-lo,hi-m],fmt='o-',ms=4,capsize=5,lw=1.35,color='#04645f',label=tr('Estimate and 99% interval','推定値と99％区間'))
  ax[i].set_xticks(x,[str(a[0]) for a in data],fontsize=8)
  ax[i].set(xlabel=tr('Potential stations','総台数'),title=['c = −0.23','c = +0.23'][i],ylim=[(-1.25,3.05),(-3.8,.25)][i])
  ax[i].legend(fontsize=8,loc=['lower right','upper right'][i])
 ax[0].set_ylabel(tr('Risk difference (pp)','失敗確率の差（ポイント）'))
 f.savefig('JP_4.png' if ja else 'Figure_4.pdf',dpi=320);plt.close(f)
