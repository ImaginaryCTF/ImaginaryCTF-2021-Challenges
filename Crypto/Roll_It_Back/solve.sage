from itertools import *
def x(a,b):
    return bytes(islice((x^^y for x,y in zip(cycle(a), cycle(b))), max(*map(len, [a, b]))))
def t(x):
    return sum((((x & 28) >> 4) & 1) << i for i, x in enumerate(x))
T = t(x(b"jctf{not_the_flag}", b"*.*")) | 1
l = 420
flag = 2535320453775772016257932121117911974157173123778528757795027065121941155726429313911545470529920091870489045401698656195217643
flag = vector(GF(2), bin(flag)[2:].zfill(l))[::-1]

M = [[0] * (i + 1) + [1] + [0] * (l - 2 - i) for i in range(l - 1)]
M.append([(T >> i) & 1 for i in range(l)])
M = Matrix(GF(2), M)

res = (M^-421337 * flag)[::-1]
print(int("".join(map(str, res)), 2).to_bytes(420//8 + 1, "little").decode())
