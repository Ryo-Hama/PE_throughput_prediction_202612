from wide import *
spec3=[('U',i,n,k) for i in [-49.625,-49.25,-48.5,-46,-43] for n,k in [(640,2),(290,4)]]+[('N',i,n,k) for i in [19,19.75,19.96875] for n,k in [(910,2),(450,4)]]
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:list(pool.map(dp,spec3))
