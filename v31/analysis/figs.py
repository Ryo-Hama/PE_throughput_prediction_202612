import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,csv
plt.rcParams.update({'font.family':'Liberation Serif','pdf.fonttype':42,'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
def get(f):return list(csv.DictReader(open(f+'.csv')))
def save(n,ax):
 for a in ax:
  a.grid(axis='y',color='#dce3e5',lw=.6);a.set_axisbelow(True)
  a.legend(frameon=False,fontsize=9)
 plt.savefig('f%d.pdf'%(7 if n==5 else n),bbox_inches='tight',pad_inches=.10);plt.close()
C=['#005980','#ad430c']
def pair():return plt.subplots(1,2,figsize=(7.1,2.7),layout='constrained')[1]
a=pair();b=pair();c=pair();e=pair();f=pair()
for i,g in enumerate(['N20','U120']):
 def col(rows,key):return np.array([float(r[key]) for r in rows])
 r=[x for x in get('observations') if x['model']=='O' and x['distribution']==g]
 t=[x for x in get('metrics') if x['law']==g]
 n=col(t,'N');m=col(r,'m');k=col(r,'optimal_k')
 for l in (0,1):
  a[l].plot(n,col(t,'normal_k_cont')*(100/n if l else 1),color=C[i],ls=['-','--'][i],label=g)
  a[l].scatter(m,k*(100/m if l else 1),marker=['o','s'][i],color=C[i],s=22,zorder=3)
  a[l].set(xlabel='Connected stations, m',ylabel=['Rates queried, k','Fraction queried (%)'][l],xlim=(0,245),ylim=(0,[70,110][l]))
  c[l].plot(n,col(t,['MAPE_pct','risk_pct'][l]),color=C[i],ls=['-','--'][i],label=g)
  c[l].set(xlabel='Potential stations, N',ylabel=['Mean absolute relative error (%)','Failure probability (%)'][l],xscale='log')
 rr=[x for x in get('partial') if x['Model']=='O' and x['Law']==g]
 b[0].plot(range(129),col(rr,'opt_pct'),color=C[i],label=g,ls=['-','--'][i])
 if i==0:
  for field,s,color,label in [('opt_pct','-','#005980','Optimal'),('plug_pct','--','#ad430c','Mean fill'),('normal_mean_pct',':','#202020','Normal')]:
   b[1].plot(range(49,54),col(rr,field)[49:54],s,marker='o',ms=3,color=color,label=label)
 b[i].axhline(5,color='grey',lw=1,ls='-.');b[i].set(xlabel='Observed rates, k',ylabel='Failure probability (%)',xticks=[range(0,129,32),range(49,54)][i],ylim=[(0,14),(4.60,5.59)][i])
 d=[x for x in get('dcf') if x['law']==g]
 e[i].plot(col(d,'k'),col(d,'plug_pct'),color=C[i],marker='o',ms=4,label='DCF, expected counts')
 e[i].plot(range(129),col(rr,'plug_pct'),'--',color='#4a555e',label='OFDM, mean fill')
 e[i].axhline(5,color='gray',ls=':',lw=1)
 e[i].set(title=g,xticks=range(0,129,32),xlabel='Observed rates, k',ylabel='Failure probability (%)',ylim=(0,23 if not i else 15))
 p=get('proof')[:12]
c[1].axhline(5,color='gray',lw=.8,ls=':')
b[0].set_title('(a) Both spatial laws',fontsize=11);b[1].set_title('(b) N20 near the 5% limit',fontsize=11)
plt.close(f[0].figure)
for i,ax in [(2,a),(3,b),(4,c),(5,e)]:
 plt.figure(ax[0].figure.number);save(i,ax)
