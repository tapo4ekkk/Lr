file=open('123.txt', 'r')
b='qwerty'
a=file.read()
file=open('123.txt', 'w')
file.write(b)
file=open('123.txt', 'a')
file.write(a)