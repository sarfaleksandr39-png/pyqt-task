q = 0
d = -2000000
with open('17 (13).txt', 'r') as f:
    v = [int(i.strip()) for i in f.readlines()]
b = list(range(10, 100))
n = min([abs(j) for j in filter(lambda x: x in b, v)])
def h(m, c):
    if (m in b and c not in b) or (m not in b and c in b):
        return True
for k in range(len(v) - 1):
    if h(v[k], v[k + 1]) and v[k] + v[k + 1] % n == 0:
        q += 1
        if v[k] + v[k + 1] > d:
            d = v[k] + v[k + 1]
print(q, d)



for a in range(5000):
    c = True
    for x in range(300):
        if not ((x & 91) == 0) or (((x & 77) == 0) <= ((x & a) != 0)):
            c = False
            break
    if c:
        print(a)
        break