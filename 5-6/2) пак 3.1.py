import random
a=[]
for i in range(20):
    a.append(random.randint((-99),99))
print(a)
c=0
for i in range(20):
    if a[c]>0:
        del a[c]
        c=0
        break
    else:
        c+=1
d=0
print(a)
for i in range(18):
    if a[d]>a[c+1]:
        d=c+1
        c+=1
    else:
        c+=1
del a[d]
print(a)