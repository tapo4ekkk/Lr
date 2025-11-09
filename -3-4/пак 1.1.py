import math
import numpy as np
a=[]
for x in np.arange (0, 2.5, 0.5):
    y=2*x+1
    a.append(y)
b=np.flip(a)
print (b)