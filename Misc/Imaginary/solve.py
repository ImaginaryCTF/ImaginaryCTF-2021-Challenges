#!/usr/bin/env python3

def solve(string):
        if "import" in string:
                return "42"
        l = string.split()
        total_r = 0
        total_i = 0
        state = 1
        for n in l:
                if state == 0:
                        if n == '+':
                                state = 1
                        elif n == '-':
                                state = -1
                else:
                        parts = [int(n.split('+')[0][1:]), int(n.split('+')[1][:-2])]
                        total_r += parts[0]*state
                        total_i += parts[1]*state
                        state = 0
        o = f"{total_r}+{total_i}i"
        if total_i<0:
                o = o.replace('+', '')
        return o

if __name__ == "__main__":
	from pwn import *
	conn = process(["python3", "imaginary.py"])
	conn.recvlines(11)
	for n in range(300):
		prob = conn.recvline().decode().strip()
		ans = solve(prob)
		print(prob, ans)
		conn.recvuntil("> ")
		conn.sendline(ans)
		conn.recvline()
	print(conn.stream().decode())

