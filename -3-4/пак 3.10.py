a=int(input('первый год ',))
b=int(input('второй год ',))
d=0
for i in range (a,b):
    if i % 400 == 0:
        d = d + 1
for i in range (a,b):
    if i % 4 ==0 and i % 100 != 0:
        d = d + 1
c=365*(b-a)+d
print(c)