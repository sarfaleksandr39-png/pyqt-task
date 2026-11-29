with open('qwe.txt', 'r') as f:
    v = [i.split('\t') for i in f.readlines()]
w = 0
for i in v:
    b = [int(j) for j in i]
    d = False
    s = False
    h = 0
    for j in b:
        if j % 2 == 0:
            h += 1
    if h == 1:
        d = True
    q = []
    for t in b:
        if t in q:
            d = True
        q.append(t)
    if (d and not s) or (not d and s):
        w += 1
print(w)
        

for i in open('912.txt'):
    v = [int(x) for x in i.split()]
    n = sorted(v)
    if v[0] > v[1] > v[2] > v[3] > v[4] > v[5] > v[6] and (n[0] + n[6]) / 2 > (sum(n) - n[0] - n[6]) / 5:
        print(v, sum(v))
        
      

