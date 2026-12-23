from wide import *
spec5=[('U',-99.99609375,2550,1),('U',-99.99609375,1150,3),('N',-49.984375,5200,1),('N',-49.984375,2380,3)]
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:list(pool.map(dp,spec5))
