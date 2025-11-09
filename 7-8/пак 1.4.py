a='Один из способов'
if len(a)>6:
    print(a[:3])
    print(a[len(a)-3:])
else:
    b=a[:1]
    for i in range(len(a)):
        print(b)