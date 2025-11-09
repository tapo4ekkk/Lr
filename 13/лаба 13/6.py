file=open('6.txt','r')
a=file.read()
b=list(a)
for i in range(len(b)):
    if b.index(b[i])%2!=0:
        b[i]='!'
b=''.join(b)
file=open('6.txt','w')
file.write(b)