with open('17 (14).txt', 'r') as f:
    v = [int(i.strip()) for i in f.readlines()]
z = 0
c = []
b = max(filter(lambda x: str(x)[-2:] == '47', v))
for j in range(len(v) - 3):
    if v[j] + v[j + 1] + v[j + 2] + v[j + 3] <= b and len(list(filter(lambda x: x > 1000, [v[j], v[j + 1], v[j + 2], v[j + 3]]))) == 2:
        z += 1
        c.append(sum([v[j], v[j + 1], v[j + 2], v[j + 3]]))
print(z, max(c))

a = [int(i) for i in open('1717.txt')]
m = max(i for i in a if str(abs(i))[-2:] == '25')
c = []
for t in zip(a, a[1:], a[2:]):
    if not(all(len(str(abs(t[i]))) == 4 for i in range(3))) and sum(t) <= m:
        c.append(sum(t))
print(len(c), max(c))