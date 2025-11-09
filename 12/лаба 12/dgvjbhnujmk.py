file=open('z3.in.txt', 'r')
a=int(file.read())
b=0
c=a
d=0
for i in range (a):
    for y in range (a):
        if a%c==0:
            b+=1
        c-=1
    if b==5:
        d+=a
    b=0
    a-=1
    c=a
file2=open('z3.out.txt', 'w')
file2.write('%u' % d)