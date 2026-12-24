import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,csv
plt.rcParams.update({'font.family':'Liberation Serif','pdf.fonttype':42,'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
f,ax=plt.subplots(2,2,figsize=(7.2,5.4),layout='constrained')
for i,g in enumerate(['N20','U120']):
 a,b=ax[:,i]
 def rows(name):return [r for r in csv.DictReader(open(name+'.csv')) if r['law']==g]
 for w,key,label,c,s in [(0,'midpoint_k','Known scale','#005980','o-'),(5,'midpoint_k','Midpoint ±5%','#bb510d','s--'),(5,'sample_k','Sample ±5%','#116e52','^:')]:
  v=[r for r in rows('budgets') if int(r['halfwidth_pct'])==w]
  a.plot([int(r['m']) for r in v],[int(r[key]) for r in v],s,color=c,ms=3.5,label=label)
 a.set(xlabel='Connected stations',ylabel='Required reports',title=g,ylim=(-4,155),xticks=[16,96,192,256,384])
 a.legend(frameon=False,fontsize=8.5,loc='upper left')
 v=sorted(rows('mismatch'),key=lambda r:float(r['scale_m']))
 b.plot([float(r['scale_m']) for r in v],[float(r['nominal_fill_risk_pct']) for r in v],'o-',color='#005980',ms=3)
 b.axhline(5,color='#bb510d',ls='--')
 b.set(ylabel='Failure probability (%)',xlabel=['True standard deviation (m)','True side length (m)'][i],title=['N20, m = 128, k = 52','U120, m = 192, k = 0'][i],ylim=(0,35))
 for q in [a,b]:q.grid(axis='y',color='#dce3e5',lw=.6);q.set_axisbelow(True)
f.savefig('f5.pdf',bbox_inches='tight',pad_inches=.08)
