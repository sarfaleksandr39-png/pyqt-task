from functools import *
import sys
sys.setrecursionlimit(30000)
@cache
def f(x, y):
  if x == y:
    return 1
  if x < y or x == 42:
    return 0
  return f(x - 1, y) + f(x // 3, y) + f(x // 4, y)

for i in [25, 250]:
  for j in range(i, 2026):
    f(j, i)

  
print(f(2025, 250) * f(250, 25))


def f(x, y, v, b, n):
  if x == y and v and b and n:
    return 1
  if x > y:
    return 0
  return f(x + 1, y, 1, b, n) + f(x + 2, y, v, 1, n) + f(x * 2, y, v, b, 1)
print(f(3, 25, 0, 0, 0))



from functools import *
@cache
def f(x, y, v, b, n, m):
  if x > y or v == 2 or b == 2 or n == 2 or m == 2:
    return 0
  if x == y:
      return 1
  return f(x + 1, y, v + 1, 0, 0, 0) + f(x + 2, y, 0, b + 1, 0, 0) + f(x + 4, y, 0, 0, n + 1, 0) + f(x + 8, y, 0, 0, 0, m + 1)

print(f(16, 48, 0, 0, 0, 0))