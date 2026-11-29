for i in range(30, 37):
    z = int('LANCELOT', i)
    x = int('ELSA', i)
    c = int('DRAGON', i)
    v = int('CAT', i)
    if (z + x + c + v) % 1747 == 0:
        print((z + x + c + v) // 1747)