with open('26txt.txt', 'r') as f:
    v = [i for i in f.readlines()]
x = []
q = int(v[0].split()[0])
w = int(v[0].split()[1])
e = sorted([int(i) for i in v[1:]])
for j in range(w + 1):
    if q > 0:
        q -= e[j]
        x.append(e[j])
    else:
        q += e[j - 1]
        break
b = [str(k) for k in x]
x.pop()
if (max(x) + q) in e:
    print((max(x) + q), b.count(str(min(x))))

