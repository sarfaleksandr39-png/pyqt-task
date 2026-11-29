from itertools import *
v = 0
for i in permutations('кобура'):
    c = ''
    for j in i:
        if j in 'кбр':
            c += 'g'
        else:
            c += 's'
    if c == 'gsgsgs' or c == 'sgsgsg':
        v += 1
print(v)