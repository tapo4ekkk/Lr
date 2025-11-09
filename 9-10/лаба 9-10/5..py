a=[[36,64,44,29,53,9,54,61],
    [67,60,37,11,14,12,15,89]]
b=0
c=0
d=0
for i in range (len(a[0])):
    if b<a[0][c]:
        b=a[0][c]
        c+=1
    else:
        c+=1
c=0
for i in range (len(a[1])):
    if d<a[1][c]:
        d=a[1][c]
        c+=1
    else:
        c+=1
c=0
print(b,d)
if b>d:
    for i in range (len(a[0])):
        a[0][c]=1
        c+=1
else:
    for i in range (len(a[0])):
        a[0][c]=-1
        c+=1
print(a[0])