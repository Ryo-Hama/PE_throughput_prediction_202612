from fresh import *
jobs=[('N',s,465,4,0) for s in [2,1.996875,1.9875,1.975,1.9,-2]]
jobs+=[('N',s,2900,3,0) for s in [-5,-4.9984375,-4.9875,-4.95,4.95,4.9875,5]]
jobs+=[('N',s,5200,1,0) for s in [-5,-4.9984375,-4.9875,-4.95,4.95,4.9875,5]]
with cf.ProcessPoolExecutor(5) as pool:list(pool.map(run,jobs))
