with open('24.txt', 'r') as f:
  v = f.read().strip()
m = 0
c = 0
w = 'DOG'
for i in range(len(v)):
  if v[i] == w[c % 3]:
    c += 1
    m = max(m, c)
  else:
    if v[i] == 'D':
      c = 1
    else:
      c = 0
print(m)


with open('24 (6).txt', 'r') as f:
  v = f.read().strip()
b = ''
for i in v:
  if i.isdigit():
    b += i
  else:
    b += ' '
print(max(list(map(int, b.strip().split()))))



with open('24 (9).txt', 'r') as f:
  v = f.read().strip()
w = 'SQRP'
m = 0
c = 0
p = 0
t = 1
for i in range(3, len(v) + 1):
  if v[i - 3] == w[c % 4]:
    c += 1
    if t == 1:
      if i >= 4 and v[i - 4] == 'P':
        p += 1
      if i >= 5 and v[i - 5:i - 3] == 'RP':
        p += 2
      if i >= 6 and v[i - 6:i - 3] == 'QRP':
        p += 3
    t = 0
  else:
    m = max(c + p, m)
    c = 0
    t = 1
    p = 0
print(m)
         