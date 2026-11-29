def f(n, m):
    if n % m == 0:
        return True
    else:
        return False


for a in range(1000, 0, -1):
  c = True
  for x in range(1, 1000):
    d = (not f(x, a)) <= (f(x, 12) <= (not f(x, 14)))
    if not d:
      c = False
      break
  if c:
    print(a)
    break
    