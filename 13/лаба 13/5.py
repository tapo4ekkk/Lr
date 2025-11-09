c=0
d=0
file=open('5 1).txt','r')
a=file.readlines()
a=list(map(int, a))
print(a)
b=0
for i in range (len(a)):
    if b<a[i]:
        c=a.index(a[i])
        b=a[i]
b=100
for y in range (len(a)):
    if b>a[y]:
        d=a.index(a[y])
        b=a[y]
e=a[c]
f=a[d]
print(c)
print(d)
a.insert(c,f)
a.insert(d,e)
a.pop(c+2)
a.pop(d+1)
print(a)
file2=open('5 2).txt','w')
for i in range (len(a)):
    file2.write('\n')
    file2.write('%u'%a[i])