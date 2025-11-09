b=int(input('кол-во км '))
n=int(input('кол-во дней '))
q=int(input('процент '))
q=(q+100)/100
d=b*((q**n-1)/(q-1))
print (d)