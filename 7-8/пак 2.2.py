s = "chfvgybhu"
index_x = None
index_w = None
try:
    index_w = s.index('w')
except:
    index_w = -1
try:
    index_x = s.index('x')
except:
    index_x = -1
if index_x == -1 or index_w == -1:
    if index_x == -1 and index_w == -1:
        print('Нету ни x, ни w')
    elif index_x == -1:
        print('Нету x')
    elif index_w == -1:
        print('Нету w')
elif index_x > index_w:
    print('w встречается раньше')
elif index_x < index_w:
    print('x встречается раньше')