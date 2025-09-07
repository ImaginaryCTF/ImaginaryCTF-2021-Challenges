#!/usr/bin/env python3

from Crypto.Util.number import long_to_bytes, bytes_to_long

p = 82820875767540480278499859101602250644399117699549694231796720388646919033627
c = 26128737736971786465707543446495988011066430691718096828312365072463804029545
roocursion_c = 15673067813634207159976639166112349879086089811595176161282638541391245739514

roocursion = bytes_to_long(b":roocursion:")
roocursion_inv = pow(roocursion, -1, p)
s = (roocursion_c * roocursion_inv) % p
flag = (pow(s, -1, p) * c) % p

print(long_to_bytes(flag))
