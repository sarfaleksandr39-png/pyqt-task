v = 0
for i in range(3000, 3771):
    if int(str(i)[0]) > 7 or int(str(i)[1]) > 7 or int(str(i)[2]) > 7 or int(str(i)[3]) > 7:
        continue
    else:
        h = ''
        for j in str(i):
            if int(j) % 2 == 0:
                h += 'c'
            else:
                h += 'u'
        if str(i)[0] == '3' and str(i)[3] == '0' and 'cc' not in h and len(set(str(i))) == 4:
            v += 1
print(v)



from itertools import*
v = 0
for i in permutations('0123456789ABC', 7):
    b = ''.join(i)
    if b[0] == '0':
        continue
    for i in '13579':
        b = b.replace(i, '1')
    if '1B' not in b and 'B1' not in b:
        v += 1
print(v)

from itertools import*
v = 0
for i in permutations('0123456', 5):
    b = ''.join(i)
    if b[0] == '0':
        pass
    else:
        for j in '0246':
            b = b.replace(j, '2')
        if b.count('22') >= 2 and '222' not in b:
            v += 1
print(v)

