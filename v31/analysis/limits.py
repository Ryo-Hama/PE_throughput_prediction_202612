import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt,csv
plt.rcParams.update({'font.family':'Liberation Serif','pdf.fonttype':42,'font.size':11,'axes.spines.top':False,'axes.spines.right':False})
def read(n):return list(csv.reader(open(n+'.csv')))[1:]
colors=['#005980','#ad430c','#116e52']
def panels():
 f,ax=plt.subplots(1,2,figsize=(9,3.25),layout='constrained')
 for a in ax:a.grid(axis='y',alpha=.22);a.set_xlabel('Connected stations')
 return f,ax
f,ax=panels()
for a,g,n in zip(ax,'NU',['N20','U120']):
 for i,w in enumerate(['2','5','10']):
  r=[x for x in read('Full54') if x[:2]==[g,w]]
  a.plot([int(x[2]) for x in r],[int(x[3]) for x in r],['o-','s--','^-'][i],color=colors[i],label='±'+w+'%',ms=4)
 a.set(title=n,ylabel='Minimum reports',ylim=(-4,119));a.legend(frameon=False,ncol=3,fontsize=9)
f.savefig('f4.pdf')
f,(a,b)=panels()
for i in [1,2]:
 r=[x for x in read('WLAN_N10')[3:] if x[i]]
 a.plot([int(x[0]) for x in r],[int(x[i]) for x in r],['','o-','s--'][i],label=['','Lower','Upper'][i],color=colors[i-1])
a.axhline(147,color=colors[2],ls=':',label='Eventual minimum')
a.set(ylabel='Reports',ylim=(100,151),xticks=[384,768,1024,1536]);a.legend(frameon=False,fontsize=9)
for i in [5,6]:
 r=read('Pinsker')
 b.plot([int(x[0]) for x in r],[float(x[i]) for x in r],['s--','o-'][i-5],color=colors[i-5],label=['Pinsker ceiling','Multipoint lower II'][i-5])
b.axhline(5,color=colors[2],ls=':',label='Target')
b.set(ylabel='Exclusion test (%)',xticks=[160,192,256,384],ylim=(4.49,5.17));b.legend(frameon=False,fontsize=9)
f.savefig('f5.pdf')
