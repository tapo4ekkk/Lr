f = open('12345.txt' , 'r')
l = f.readlines()
i = int(input())
l.insert(i-1 , '\n')
f = open('12345.txt' , 'w')
for x in l:
    f.write(x)