import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'font.family':'Liberation Serif','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
f,(a,b)=plt.subplots(1,2,figsize=(11.5,4.2),layout='constrained',gridspec_kw={'width_ratios':[1.35,1]})
x=[16,32,64,96,128,160,192,256,384]
for lab,y,col in [('±2%',[15,27,45,55,57,52,42,11,0],'#54938a'),('±5%',[15,28,47,59,68,73,76,79,75],'#ae5e22'),('±10%',[15,28,48,62,73,82,88,98,109],'#144b72')]:
 a.plot(x,y,'o-',ms=4.4,label=lab,color=col)
 if lab=='±10%':
  for i,t in zip(x[4:],y[4:]):a.annotate(str(t),(i,t),xytext=(0,7),textcoords='offset points',ha='center',color=col)
a.set(title='(a) Certified minima by scale uncertainty',xticks=[16,64,128,192,256,384],ylim=(-5,126),ylabel='Minimum rate reports')
a.legend(frameon=False,loc='lower center',ncol=3,bbox_to_anchor=(.58,.01))
b.set(title='(b) Gaussian ±10% at larger group sizes',xticks=[384,512,768,1024,1536],ylim=(100,155),xlim=(295,1660))
b.axhline(147,lw=1.3,ls='--',color='#66727a')
b.text(325,149,'Eventual minimum = 147',color='#48535a')
b.plot(384,109,'o',color='#144b72');b.text(384,112,'109',ha='center')
for i,l,h in [(512,111,119),(768,120,125),(1024,127,130)]:
 b.vlines(i,l,h,color='#144b72',lw=2);b.plot([i,i],[l,h],'_',ms=9,color='#144b72');b.text(i,h+2,f'{l}–{h}',ha='center')
b.annotate('',(1536,141),(1536,132),arrowprops={'arrowstyle':'->','color':'#144b72','lw':1.7});b.plot(1536,132,'_',color='#144b72');b.text(1536,128,'≥132',ha='center')
for ax in [a,b]:ax.grid(axis='y',color='#dfebef');ax.set_axisbelow(True);ax.set_xlabel('Connected stations')
f.suptitle('Reporting limits under Gaussian spatial uncertainty   |   5% tolerance, 95% reliability',fontsize=15)
f.supxlabel('Lines join tested sizes only. Bars are proved bounds, not confidence intervals. The onset of the eventual minimum is unknown.',fontsize=10)
f.savefig('WLAN_limits.pdf')
