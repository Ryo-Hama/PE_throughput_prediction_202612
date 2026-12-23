from test.fresh import *
from math import erfc,sqrt
import json
from matplotlib import pyplot as plt
import numpy as np
plt.rcParams.update({'pdf.fonttype':42,'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.18})
out=[]
for g in 'UN':
 for w in (2,5,10):
  l,u=mu(g,-w),mu(g,w)
  def sd(j):
   q,f=geo(g,j)
   return 2/(l+u)*t.sqrt(dot(f,[(v-mu(g,j))**2 for v in X])/q)
  left=sd(-w);small=sd(0 if g=='U' else w);large=sd(w)
  vals=[left,small,large]+[(u*left+l*h)/(u+l) for h in (small,large)]
  out.append([g,w]+[float(v.mid) for v in vals])
  assert (vals[-2]<vals[-1] if g=='U' else vals[-2].mid==vals[-1].mid)
with open('scales.csv','w') as f:
 wr=csv.writer(f);wr.writerow('model width sL sHmin sHmax Sminus Splus'.split());wr.writerows(out)
def phi(c,s):return 50*erfc(c/(sqrt(2)*s))
x=np.arange(-80,81)/100
r=out[2]
z=np.array([[c,phi(c,r[-1] if c>=0 else r[-2]),phi(c,r[-1]),phi(c,out[5][-1]),phi(c,r[-1] if c>=0 else r[-2])-phi(c,r[-1])] for c in x])
np.savetxt('transition.csv',z,delimiter=',',header='c,U10,endpoint_only,N10,diff_pp',comments='')
colors=['#006c70','#b3471e','#54418d']
def fig():
 return plt.subplots(1,2,figsize=(8.2,3.05),layout='constrained')
def line(a,x,y,i,label,markers=False):
 a.plot(x,y,['-','--',':'][i],color=colors[i],marker='os^'[i] if markers else None,ms=4,lw=1.8,label=label)
def save(f,i):
 for a in f.axes:
  if a.get_legend_handles_labels()[0]:a.legend(frameon=False,fontsize=8)
 f.savefig('Figure_'+str(i)+'.pdf')
f,(a,b)=fig();v,h=map(np.array,json.load(open('thin.json')))
for i,q in enumerate(['1','0.75','0.50']):
 line(a,v[:,0],v[:,i+1],i,'q = '+q,True)
for i,lbl in enumerate(['Peak (pp)','Upper bound (pp)','RMS at 200 (%)']):line(b,h[:,0],h[:,i+1],i,lbl,True)
a.set(xlabel='Potential stations',ylabel='Failure probability (%)');b.set(xlabel='Connection probability',ylabel='Percentage points or %')
save(f,1)
f,ax=fig();v=np.loadtxt('bias_curve.csv',delimiter=',',skiprows=1)
for j,a in enumerate(ax):
 for i,lbl in enumerate(['Nominal','Minimax','Tolerance']):line(a,v[:,0],v[:,5 if i==2 else i+1+2*j],i,lbl)
 a.set(xlabel=['N20 half-width (%)','U120 half-width (%)'][j],ylabel='Worst absolute bias (%)',ylim=(0,8))
save(f,2)
f,(a,b)=fig()
for i,j in enumerate([1,3]):line(a,x,z[:,j],i,['U120','N20'][i])
a.set(xlabel='Local offset c',ylabel='Limiting minimax risk (%)')
line(b,x,z[:,4],1,'');b.set(xlabel='Local offset c',ylabel='U120 difference (pp)')
save(f,3)
