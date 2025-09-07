## Playtest by Robin_Jadoul

from pwn import *
import os
io = process(["python", "flop.py"])

io.sendline("1")
io.sendline((b"A" * 8 + b"gimmefla").hex())
io.recvuntil("in hex): ")
ct1 = io.recvline().strip().decode()[:32] # ignore the padding block

for _ in range(1024): # Needs in expectation 256 attempts
    io.sendline("2")
    io.sendline(ct1 + os.urandom(16).hex()) # Send a random second block, hope the decryption will start with a g
    io.recvuntil("in hex): ")
    if b"Bad" not in (x := io.recvline()):
        print(x.decode())
        break
