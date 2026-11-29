from itertools import *
c = 0
f = []
for j in permutations('оуаюе'):
    f.append(''.join(j))
for i in permutations('хочунабюджет'):
    w = ''.join(i)
    if all(k not in w for k in f):
        c += 1
print(c)
