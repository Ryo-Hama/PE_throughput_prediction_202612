from wide import *
spec4=[('U',-97,2900,1),('U',-97,1200,3),('U',-99.97,2900,1),('U',-99.97,1200,4),('N',-49.5,5300,1),('N',49.5,5300,1)]
spec4=[(g,(-99.96875 if t==-99.97 else t),n,k) for g,t,n,k in spec4]
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:list(pool.map(dp,spec4))
