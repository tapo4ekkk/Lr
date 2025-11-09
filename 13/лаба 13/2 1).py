b=0
c=''
d=[]
file=open('1234.txt','r')
a=file.readlines()
print(a)
for i in range (len(a)):
    if b<len(a[i]):
        b=len(a[i])
for y in range (len(a)):
    if len(a[y])==b:
        d.insert(0,a[y])
print(d)
d=''.join(d)
file2=open('новый для второго.txt','w')
file2.write(d)