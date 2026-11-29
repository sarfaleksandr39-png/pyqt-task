b = [i for i in range(24, 90)]
c = [j for j in range(47, 116)]
for a in range(1000, 0, -1):
  c = True
  for x in range(1, 1000):
    d = (x in c) <= ((not(x in a) and (x in b)) <= (not(x in c)))
    if not d:
      c = False
      break
  if c:
    print(a)
    break


p = [i for i in range(25, 65)]
q = [i for i in range(40, 116)]
a = []
for x in range(1, 200):
  d = (x in p) <= (((x in q) and not(x in a)) <= (not(x in p)))
  if not d:
    a.append(x)
print(a)


p = [i for i in range(25, 65)]
q = [i for i in range(40, 116)]
a = [i for i in range(1, 200)]
for x in range(1, 200):
  d = (x in p) <= (((x in q) and not(x in a)) <= (not(x in p)))
  if not d:
    a.remove(x)
print(a)


