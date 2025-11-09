file=open('123.txt','r')
a=file.read()
a=a.split()
del a [len(a)-1]
a=' '.join(a)
file=open('123.txt','w')
file.write(a)