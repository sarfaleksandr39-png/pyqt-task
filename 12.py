v = open('23.txt')
f = v.readlines()
d = 0
for i in f:
    b = sorted(list(map(int, i[:-1].split())))
    if (b[2] < 0 and b[4] > 0) or (b[1] < 0 and b[4] > 0 and b[2] == 0 and b[3] == 0):
        if abs(b[0]) > b[4]:
            d += 1
print(d)
    