def to_3(x, y):
    d = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    x3 = ''
    while x > 0:
        z = x % y
        if z > 9:
            x3 += str(d[z - 10])
        else:
            x3 += str(z)
        x //= y
    return x3[::-1]

x = 5 * 7776 ** 7 + 4 * 1296 ** 6 + 3 * 216 - 7776
v = to_3(x, 36)
print(str(v).count('I') + str(v).count('U') + str(v).count('Z'))


m = 0
n = 0
for i in range(1, 3501):
  x = 12 ** 457 + 12 ** 48 - i
  b = to_3(x, 12)
  if b.count('0') > n:
    n = b.count('0')
    m = i
print(m)