from fnmatch import *
b = 0
for i in range(124*100000, 20*100000000, 124):
    b = 0
    if fnmatch(str(i), '1*28?64'):
        for l in range(14, 95, 10):
            if i % l == 0:
                b += 1
        if b == 5:
            print(i, i // 124)

from fnmatch import *
for i in range(1917, 10000000000, 1917):
    if fnmatch(str(i), '3?12?14*5'):
        print(i, i // 1917)




from fnmatch import *

v = [2, 3]
for i in range(4, 100000):
    c = True
    for j in v:
        if i % j == 0:
            c = False
            break
    if c:
        v.append(i)


for i in range(0, 10000000):
    n = 0
    if fnmatch(str(i), '34?8*9'):
        for k in v:
            if i % k == 0:
                n += 1
            if n == 5:
                print(i, k)
                break