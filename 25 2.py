for i in range(33333, 55556):
    v = set()
    c = set()
    for j in range(2, int(i ** 0.5) + 1):
        if i % j != 0:
            continue
        c.add(j)
    for k in c:
        g = True
        for l in range(2, int(k ** 0.5) + 1):
            if k % l == 0:
                g = False
                break
        if g:
            v.add(k)
    
    
    if v != set():
        if i % sum(v) == 0 and sum(v) > 250:
            print(i, sum(v))


a = 0
for i in range(700001, 800000):
    v = set()
    c = set()
    for j in range(2, int(i ** 0.5) + 1):
        if i % j != 0:
            continue
        c.add(j)
        c.add(i // j)
    if len(c) == 2 and abs(sorted(list(c))[0] - sorted(list(c))[1]) <= 15:
        print(i, abs(sorted(list(c))[0] - sorted(list(c))[1]))
        a += 1
    if a == 6:
        break

from itertools import *

v = [2, 3]
for i in range(4, int(965324 / 6) + 1):
    c = True
    for j in v:
        if i % j == 0:
            c = False
            break
    if c:
        v.append(i)

for a, s, d in combinations([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211], 3):
    if 326782 <= a * s * d <= 965324 and abs(max([a, s, d]) - min([a, s, d])) <= 12:
        print(a * s * d, abs(max([a, s, d]) - min([a, s, d])))


v = [2, 3]
for i in range(4, 200000):
    c = True
    for j in v:
        if i % j == 0:
            c = False
            break
    if c:
        v.append(i)
f = list(filter(lambda x: str(x).count('7') == 1, v))

b = 0
for j in range(1326235, 1400000):
    for k in f:
        if j % k == 0 and (j // k) in f:
            print(j, k, j // k)
            b += 1
            break
    if b == 5:
        break




m = 0
for i in range(500001, 600000):
    c = set()
    for j in range(1, int(i ** 0.5) + 1):
        if i % j == 0:
            c.add(j)
            c.add(i // j)
    if str(sum(c))[-1] == '6':
        print(i, sum(c))
        m += 1
    if m == 5:
        break