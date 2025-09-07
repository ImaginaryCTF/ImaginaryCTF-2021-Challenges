from pwn import *
from Crypto.Util.number import bytes_to_long, long_to_bytes
import hashlib

N = 0xbb00128c1c1555dc8fc1cd09b3bb2c3efeaae016fcb336491bd022f83a10a501175c044843dbec0290c5f75d9a93710246361e4822331348e9bf40fc6810d5fc7315f37eb8f06fb3f0c0e9f63c2c207c29f367dc45eef2e5962eff35634b7a29d913a59cd0918fa395571d3901f8abd83322bd17b60fd0180358b7e36271adcfc1f9105b41da6950a17dba536a2b600f2dc35e88c4a9dd208ad85340de4d3c6025d1bd6e03e9449f83afa28b9ff814bd5662018be9170b2205f38cf3b67ba5909c81267daa711fcdb8c7844bbc943506e33f5f72f603119526072efbc5ceae785f2af634e6c7d2dd0d51d6cfd34a3bc2b15a752918d4090d2ca253df4ef47b8b
e = 0x10001
P = 0x199e1926f2d2d5967b1d230b33de0a249f958e5b962f8b82ca042970180fe1505607fe4c8cde04bc6d53aec53b4aa25255ae67051d6ed9b602b1b19e128835b20227db7ee19cf88660a50459108750f8b96c71847e4f38a79772a089aa46666404fd671ca17ea36ee9f401b4083f9ca76f5217588c6a15baba7eb4a0934e2026937812c96e2a5853c0e5a65231f3eb9fdc283e4177a97143fe1a3764dc87fd6d681f51f49f6eed5ab7ddc2a1da7206f77b8c7922c5f4a5cfa916b743ceeda943bc73d821d2f12354828817ff73bcd5800ed201c5ac66fa82df931c5bbc76e03e48720742ffe673b7786e40f243d7a0816c71eb641e5d58531242f7f5cfef60e5b
g = 2

def H(x):
    return bytes_to_long(hashlib.sha512(b"domain" + x).digest() + hashlib.sha512(b"separation" + x).digest())

def oracle(c):
    global io
    try:
        io.recvuntil("> ")
        io.sendline(hex(c)[2:])
        io.recvuntil("r: ")
        r = int(io.recvline())
        io.recvuntil("s: ")
        s = int(io.recvline())
        e = H(str(r).encode() + b"Haha, arbitrary message")
        if (e & 1) == 0:
            return oracle(c)
        # 1 == odd, 0 == even
        parity_k = pow(r, (P - 1)//2, P) == P - 1
        parity_s = s & 1
        return parity_k ^ parity_s
    except EOFError:
        io = start()
        return oracle(c)

def break_parity_oracle(ct, pub, oracle):
    e, N = pub
    def double(x):
        return (pow(2, e, N) * x) % N

    orig = ct
    r = 0
    rounds = N.bit_length()
    for _ in range(rounds):
        print(".", end="", flush=True)
        ct = double(ct)
        r = (r << 1) | (oracle(ct) & 1)
    res = (r * N) >> rounds
    for i in range(-1, 2):
        if pow(res + i, e, N) == orig:
            return long_to_bytes(res + i)
    print("Could not be properly certain of the correct result, more than off by one")
    return long_to_bytes(res)

def start():
    # return process(["python", "-u", "zkpod.py"])
    return remote("143.244.152.111","42012")
io = start()
io.recvuntil("flag: ")
flag = int(io.recvline(), 16)
print(break_parity_oracle(flag, (e, N), oracle))
