from test.fresh import *
import math
with open('units.csv','w') as o:
 wr=csv.writer(o);wr.writerow('law width Hmin Hmax nominal pRelative pAbsolute nominalMax relativeMax absoluteMax bPercent criticalScale'.split())
 for g in 'UN':
  for w in [2,5,10]:
   l,u=mu(g,-w),mu(g,w)
   a,b=1/u,1/l
   p=1/mu(g,0);r=2/(l+u)
   def sd(s):
    q,f=geo(g,s)
    return r*t.sqrt(dot(f,[(v-mu(g,s))**2 for v in X])/q)
   z=(u*sd(-w)+l*sd(w))/(u+l)
   row=[a,b,p,r,(a+b)/2,max(p-a,b-p),b-r,(b-a)/2,100*(u-l)/(u+l)]
   wr.writerow([g,w]+[float(v.mid) for v in row]+[float(z.mid) if g=='N' else ''])
