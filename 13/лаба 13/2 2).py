file=open('12345.txt','w')
file2=open('четные.txt','w')
file3=open('нечетные.txt','w')
file.write('1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n11\n12')
file=open('12345.txt','r')
a=file.readlines()
a=list(map(int,a))
print(a)
for i in range (len(a)):
    if a[i]%2==0:
        file2.write('\n')
        file2.write('%u'%a[i])
    else:
        file3.write('\n')
        file3.write('%u'%a[i])