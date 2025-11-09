import random
a=[]
for i in range(10):
    a.append(random.randint(0,99))
print(a)
c=0
d=0
e=0
for i in range(9):
    if a[c]>=a[c+1]:
        d+=1
        if d-1==0:
            d+=1
    else:
        if d>e:
            e=d
        d=0
    c+=1
if d>e:
    e=d
print(e)