import sys
from functools import lru_cache


sys.setrecursionlimit(20000)
sys.set_int_max_str_digits(50000)


@lru_cache(None)
def f(x):
    if x < 3:
        return 1
    if x > 2 and x % 2 == 0:
        return f(x - 1) * (x - 1)
    else:
        return f(x - 2) * (2 * x - 2)


for i in range(1, 10049):
    f(i)
    
print((f(10048) - f(10045)) // f(10043))
