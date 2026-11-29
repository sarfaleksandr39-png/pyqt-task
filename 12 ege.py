from itertools import *
from functools import *

lru_cache(None)
def f(x):
    v = ''
    for i in x:
        if i == '0':
            v += '2'
        if i == '1':
            v += '0'
        if i == '2':
            v += '1'
    return v

b = []

for i in product('012', repeat=700):
    if i.count('1') < 500:
        if sum([int(j) for j in i]) == sum([int(j) for j in f(i)]) * 3:
            b.append(i.count('2'))
print(min(b))

