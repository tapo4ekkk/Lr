d=0
file=open('12345.txt','w')
file.write('1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n11\n12')
file=open('12345.txt','r')
a=file.readlines()
a=list(map(int,a))
print(a)
for i in range (len(a)):
    if a[i]%2==0:
        d+=a[i]
print(d)