file=open('4.txt','r')
d=[]
a=file.readlines()
print(a)
b=list(map(int, a))
print(b)
for i in range(len(b)-1):
    if b[i-1]<b[i]>b[i+1]:
        d.append(b[i])
print(d[len(d)-1])