from wide import *
spec6=[('U',-99.9921875,2550,1),('U',-99.9921875,1140,4),('N',-49.984375,2370,4)]
if __name__=='__main__':
 with ThreadPoolExecutor(3) as pool:list(pool.map(dp,spec6))
