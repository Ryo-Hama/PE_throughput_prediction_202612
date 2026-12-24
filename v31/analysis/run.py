import numpy as np
from scipy.optimize import brentq
from scipy.stats import binom,norm
R=np.array([54,48,36,24,18,12,9,6])
d=np.array([5,7,9,20,25,40,50,60])
b=117.5+8688/R
data=20+4*np.ceil((8464+22)/(4*R))
ack=20+4*np.ceil((112+22)/(4*np.where(R>=24,24,np.where(R>=12,12,6))))
alt=117.5+data+ack
import csv,ctypes as c
