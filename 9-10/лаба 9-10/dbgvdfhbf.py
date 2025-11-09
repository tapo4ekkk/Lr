a=[[36,64,44,29,53,9,54,61],
    [67,60,37,11,14,12,15,89]]
d=0
e=0
for i in range (len(a)):
    if d>a[e]:
        d=a[e]
        e+=1
    else:
        e+=1
print(d)