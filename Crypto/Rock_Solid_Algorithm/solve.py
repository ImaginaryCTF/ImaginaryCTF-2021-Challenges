#!/usr/bin/env python3

import gmpy2
from Crypto.Util.number import long_to_bytes

n = int(open("secure.txt").readlines()[0].split("=")[1])
e = int(open("secure.txt").readlines()[1].split("=")[1])
c = int(open("secure.txt").readlines()[2].split("=")[1])

for k in range(0,100):
    res = long_to_bytes(gmpy2.iroot(c+k*n, 5)[0])
    if b"ictf{" in res:
        print(k, res.decode())
        break
