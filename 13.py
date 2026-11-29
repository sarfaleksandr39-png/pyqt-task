from ipaddress import *


def f(x):
    return bin(int(x)).count('1')
    
c = 0
a = ip_network('101.157.240.0/255.255.252.0', 0)
for i in a:
    v = str(i).split('.')
    if f(v[0]) + f(v[1]) > f(v[2]) + f(v[3]):
        c += 1
print(c)



from ipaddress import *
c = 0
a = ip_network('61.58.73.42/255.255.252.0', 0)
for i in a.hosts():
    if bin(int(i)).count('1') % 2 == 1:
        c += 1
print(c)


from ipaddress import *
c = 0
a = ip_network('192.168.32.160/28', 0)
for i in a:
    if (bin(int(i))[2:].zfill(32)).count('0') > 21:
        c += 1
print(c)


from ipaddress import *
for s in range(255, 0, -1):
    a = ip_network(f'248.112.{s}.35/28', 0)
    v = True
    for i in a:
        if (bin(int(i))[2:].zfill(32))[:16].count('0') <= (bin(int(i))[2:].zfill(32))[16:].count('0'):
            continue
        else:
            v = False
            break
    if v:
        print(s)
        break
        
        
