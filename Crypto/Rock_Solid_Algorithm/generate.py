#!/usr/bin/env python3

import binascii
from Crypto.Util.number import getPrime

flag = int(binascii.hexlify(b'ictf{3_isnt_th3_0nly_sm4ll_3xp0n3nt}'), 16)

p = getPrime(715)
q = getPrime(715)
n = p*q
e = 5

enc = pow(flag, e, n)
print("n = " + str(n))
print("e = " + str(e))
print("c = " + str(enc))

