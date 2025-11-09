import numpy as np
a=int(input('кол-во спортсменов ',))
b=0
c=''
x=[]
d=[]
for i in np.arange (a):
    b=int(input('результат '))
    x.append(b)
    c=str(input('фамилия '))
    d.append(c)
e=np.max(x)
print (e)
print (d[x.index(e)])