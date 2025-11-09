N=int(input('введите кол-во строк '))
K=int(input('введите кол-во знаков в строке '))
file=open('123.txt', 'w')
for x in range(N):
    file.write('\n')
    for y in range(K):
        file.write('*')