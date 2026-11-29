from functools import *

@lru_cache(None)
def f(x, y):
    if x == y:
        return 1
    if x > y or x == 33:
        return 0
    return f(x + 1, y) + f(x * 2, y) + f(x ** 2, y)

print(f(8, 32) * f(32, 115))



z = set()
def f(x):
  if x >= 100:
    return
  if x % 2 == 1:
    z.add(x)
  f(x + 3)
  f(x * 3)
f(10)
print(len(z))


from itertools import *
c = 0
for k in [1, 2, 3]:
    for i in product('123', repeat=k):
        g = 4
        for j in i:
            if j == '1':
                g += 1
            elif j == '2':
                g += 2
            elif j == '3':
                g *= 3
        if g % 2 == 0:
            c += 1
print(c)

z = set()
def f(x, y):
  if y == 4:
    z.add(x)
    return
  f(x + 2, y + 1)
  f(x * 3, y + 1)
f(1, 0)
print(len(z))