def d(x):
    dels=[] 
    for d in range(2, int(x0.5)+1):
        if x%d == 0:
            dels.append(d)
            dels.append(x//d)
    return set(dels)

def p(x):
    return x>1 and all(x%i!=0 for i in range(2, int(x0.5)+1))

for i in range(1475000, 1474000, -1):
    dels = [j for j in d(i) if p(j)==1]
    s = sum(dels)
    if s!=0 and s%6==0 and s<=42000:
        print(i, s)
