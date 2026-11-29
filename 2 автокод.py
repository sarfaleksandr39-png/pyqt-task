from itertools import*


def f(x, y, w):
    return (x <= y) and (w or (not w))


for x in product([0, 1], repeat=3):
    tab = [(1, 1, 0), (x[0], 1, x[1]), (1, 0, 1), (1, x[2], 1)]
    if len(tab) == (len(set(tab))):
        for p in permutations('xyw'):
            if [f(**dict(zip(p, t))) for t in tab] == [0, 0, 1, 1]:
                print(*p, sep='')
print(2 ** 16)