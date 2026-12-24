import csv,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
def read(n):return list(csv.DictReader(open(n+'.csv')))
p=read('minimax');q=read('independent')
def key(x):return x['law'],int(x['width'])
assert {key(x):x['k'] for x in p}=={key(x):x['k'] for x in q}
f=read('certified')
assert {(x['law'],x['width'],x['m'],x['rule'].replace('fill','midpoint')):x['k'] for x in f}=={(x['g'],x['width'],x['m'],x['rule'].replace('fill','midpoint')):x['k'] for x in read('check108')}
assert len(f)==108 and len(p)==6
for x in p:assert float(x['lower_pct'])>5>float(x['upper_pct'])
for x in q:assert float(x['risk_lower_previous_pct'])>5>float(x['risk_upper_current_pct'])
mpl.rcParams.update({'font.family':'Liberation Serif','pdf.fonttype':42,'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(1,2,figsize=(7.15,2.95),layout='constrained',sharey=True)
with open('value.csv','w') as out:
 w=csv.writer(out);w.writerow(['Family','Half-width (%)','Minimum','Midpoint','Sample','Saved vs sample','Extra vs nominal','Mid minus minimum'])
 for ax,(name,opt,mid,sample) in zip(axes,[('N20',51,52,81),('U120',39,39,76)]):
  rows=[[0,opt,mid,sample]]
  for x in p:
   g,b=key(x)
   if g!=name[0]:continue
   d={y['rule']:int(y['k']) for y in f if key(y)==(g,b) and y['m']=='128'}
   rows.append([b,int(x['k']),d['midpoint'],d['sample']])
  for b,k,h,s in rows:w.writerow([name,b,k,h,s,s-k,k-opt,h-k])
  for i,(lab,c,ls) in enumerate([('Minimum','#005980','o-'),('Midpoint','#b54b09','s--'),('Sample','#116e52','^:')]):
   ax.plot([r[0] for r in rows],[r[i+1] for r in rows],ls,label=lab,color=c,ms=5,mfc='white' if i==1 else c,lw=1.6,zorder=5-i)
  ax.set(xticks=[0,2,5,10],ylim=(31,97),xlabel='Scale half-width (%)',title=name)
  ax.grid(axis='y',color='#dce3e5',lw=.6)
axes[0].set_ylabel('Required reports')
fig.legend(*axes[0].get_legend_handles_labels(),loc='outside upper center',ncol=3,frameon=False)
fig.savefig('f6.pdf')
