a=[52,80,90,79,77,15,83,9,17,50,67]
b=[5,53,33,23,40,120,35,96,24,46,22,26,55]
c=0
d=0
e=0
f=0
g=100
h=0
for i in range (len(a)):
    if a[c]%5==0:
        d=a.index(a[c])
        c=0
        break
    else:
        c+=1
for i in range (len(b)):
    if b[c]%5==0:
        e=b.index(b[c])
        c=0
        break
    else:
        c+=1
if d<e:
    for i in range (len(a)):
        if f<a[c]:
            f=a[c]
            c+=1
        else:
            c+=1
    a[a.index(f)]=0
    c=0
    for i in range (len(b)):
        if g>b[c]:
            g=b[c]
            c+=1
        else:
            c+=1
    h=b.index(g)
    for i in range (len(b)-(b.index(g)+1)):
        h+=1
        b[h]*=2
    print(a)
    print(b)
if d>e:
    for i in range (len(b)):
        if f<b[c]:
            f=b[c]
            c+=1
        else:
            c+=1
    b[b.index(f)]=0
    c=0
    for i in range (len(a)):
        if g>a[c]:
            g=a[c]
            c+=1
        else:
            c+=1
    h=a.index(g)
    for i in range (len(a)-(a.index(g)+1)):
        h+=1
        a[h]*=2
    print(a)
    print(b)