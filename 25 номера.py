'''from fnmatch import fnmatch
for x in range(1917, 10**10, 1917):
    if fnmatch(str(x), '3?12?14*5'):
        print(x, x//1917)'''

        
'''def d(x):
    dels=[] 
    for d in range(1, int(x**0.5)+1):
        if x%d == 0:
            dels.append(d)
            dels.append(x//d)
    return set(dels)

for i in range(500_000, 501_000):
    dels = d(i)
    r = sum(dels)
    if r%10 == 6:
        print(i, r)'''


'''def d(x):
    dels=[] 
    for d in range(2, int(x**0.5)+1):
        if x%d == 0:
            dels.append(d)
            dels.append(x//d)
    return set(dels)

def p(x):
    return x>1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))

for i in range(1475000, 1474000, -1):
    dels = [j for j in d(i) if p(j)==1]
    s = sum(dels)
    if s!=0 and s%6==0 and s<=42000:
        print(i, s)'''

'''def d(x):
    dels=[] 
    for d in range(2, int(x**0.5)+1):
        if x%d == 0:
            dels.append(d)
            dels.append(x//d)
    return set(dels)

def p(x):
    return x>1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))

for x in range(5_400_000, 5_410_000):
    dels = [i for i in d(x) if p(i)==1]
    if len(dels)>0:
        m=max(dels)+min(dels)
    if  m>60000 and str(m)==str(m)[::-1]:
        print(x,m)'''

'''def d(x):
    dels=[] 
    for d in range(2, int(x**0.5)+1):
        if x%d == 0:
            dels.append(d)
            dels.append(x//d)
    return set(dels)

def p(x):
    return x>1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))

for x in range(8_117_600_756,8_117_650_756):
    dels = [i for i in d(x) if p(i)==1]
    if len(dels)>0:
        m=max(dels)-min(dels)
    if p(m)==1 and str(m).count('1')>=4:
        print(x, m)'''

'''def d(x):
    dels=[] 
    for d in range(2, int(x**0.5)+1):
        if x%d == 0:
            dels.append(d)
            dels.append(x//d)
    return set(dels)

def p(x):
    return x>1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))

for i in range(1_103_285_717,1_200_300_717):
    dels = [j for j in d(i) if p(j)==1]
    if len(dels) == 2 and str(dels[0]).count('16') == 1 and str(dels[1]).count('16') == 1:
        print(i, min(dels))'''



