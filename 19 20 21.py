def f(a, b, n, m):
    if n > m:
        return False
    if (a + b) >= 81:
        return n % 2 == 0
    if n % 2 == 0:
        return all([f(a + 1, b, n + 1, m), f(a, b + 1, n + 1, m), f(a * 2, b, n + 1, m), f(a, b * 2, n + 1, m)])
    return any([f(a + 1, b, n + 1, m), f(a, b + 1, n + 1, m), f(a * 2, b, n + 1, m), f(a, b * 2, n + 1, m)])
for s in range(1, 74):
    if not f(7, s, 0, 2) and f(7, s, 0, 4):
        print(s)


from functools import cache

@cache
def f(a, n, k, m):
    if a > 40:
        return n == 4
    if n > k:
        return False
    moves = []
    if m != 1:
        moves.append(f(a + 3, n + 1, k, 1))
    if m != 2:
        moves.append(f(a + 6, n + 1, k, 2))
    if m != 3:
        moves.append(f(a * 2, n + 1, k, 3))
    if n % 2 == 1:
        return any(moves)
    else:
        return all(moves)
for s in range(36, 1, -1):
    if not f(s, 0, 2, 0) and f(s, 0, 4, 0):
        print(f"Искомое S: {s}")


def f(a, n = 0):
    c = sorted(a)
    if n > 2:
        return False
    if max(c) >= 100:
        return n == 2
    x = c[-1]
    y = c[-2]
    c.remove(x)
    c.remove(y)
    c.append(x + y)

    if n % 2 == 0:
        return f(tuple(c), n + 1)
    return f(tuple(c), n + 1)
    
for i in range(14, 100):
    if f(tuple([j for j in range(1, i + 1)])):
        print(i)


def f(a, n = 0):
    c = sorted(a)
    if n > 3:
        return False
    if max(c) >= 100:
        return n == 3
    x = c[-1]
    y = c[-2]
    c.remove(x)
    c.remove(y)
    c.append(x + y)

    if n % 2 == 1:
        return f(tuple(c), n + 1)
    return f(tuple(c), n + 1)
    
for i in range(14, 100):
    if f(tuple([j for j in range(1, i + 1)])):
        print(i)


def f(a, n, m):
    c = sorted(a)
    if n > m:
        return False
    if max(c) >= 100:
        return n == 4
    x = c[-1]
    y = c[-2]
    c.remove(x)
    c.remove(y)
    c.append(x + y)

    if n % 2 == 1:
        return f(tuple(c), n + 1, m)
    return f(tuple(c), n + 1, m)
    
for i in range(14, 100):
    if not f(tuple([j for j in range(1, i + 1)]), 0, 2) and f(tuple([j for j in range(1, i + 1)]), 0, 4):
        print(i)



def f(a, n, m):
    if n > m:
        return False
    if a <= 15:
        return n % 2 == 0
    x = [f(a - 3, n + 1, m),
         f(a - 4, n + 1, m),
         f(a // 2, n + 1, m),] 
    if n % 2 == 0:
        return all(x)
    return any(x)
for i in range(100, 15, -1):
    if not f(i, 0, 2) and f(i, 0, 4):
        print(i)


def f(x, y, n):
    if x + y >= 154:
        return n % 2 == 0
    if n == 0:
        return 0
    h = [f(x + 4, y, n - 1), f(x * 2, y, n - 1), f(x, y + 4, n - 1), f(x, y * 2, n - 1)]
    return any(h) if (n - 1) % 2 == 0 else all(h)

print([s for s in range(1, 143) if f(11, s, 2)])
print([s for s in range(1, 143) if f(11, s, 3) and not f(11, s, 1)])
print([s for s in range(1, 143) if f(11, s, 4) and not f(11, s, 2)])
    



def f(x, n, m):
    if n > m:
        return False
    if  x < 32:
        return n % 2 == 0
    if n % 2 == 0:
        if x % 4 == 0:
            return all([f(x - 2, n + 1, m), f(x - 3, n + 1, m), f(x // 4, n + 1, m)])
        else:
            return all([f(x - 2, n + 1, m), f(x - 3, n + 1, m)])
    else:
        if x % 4 == 0:
            return any([f(x - 2, n + 1, m), f(x - 3, n + 1, m), f(x // 4, n + 1, m)])
        else:
            return any([f(x - 2, n + 1, m), f(x - 3, n + 1, m)])
for i in range(200, 31, -1):
    if not f(i, 0, 2) and f(i, 0, 4):
        print(i)

      