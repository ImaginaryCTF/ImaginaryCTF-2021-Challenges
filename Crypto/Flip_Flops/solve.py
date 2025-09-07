from pwn import *
import binascii

conn = process(["python3", "-u", "flop.py"])

conn.sendline("1")
conn.sendline((b"A"*16 + b"fimmeflag").hex())
conn.recvuntil("in hex): ")

b = list(binascii.unhexlify(conn.recvline().strip()))
b[0] = b[0] ^ 1
b = b"".join(bytes([n]) for n in b).hex()

conn.sendline("2")
conn.recvuntil("in hex): ")
conn.sendline(b)

print(conn.recvline().strip().decode())
