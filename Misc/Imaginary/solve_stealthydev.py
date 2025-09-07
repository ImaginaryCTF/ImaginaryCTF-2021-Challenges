#!/usr/bin/env python3

def solve(str):
    if 'import' in str:
      return '42'
    groups = re.findall("( - )?\((\d+)\+(\d+)i\)", str)

    sign_tag, real_list, imagine_list = map(list, zip(*groups))
    sign = [(1, -1)[s == ' - '] for s in sign_tag]

    real = sum(list(map(lambda x, y: x * int(y), sign, real_list)))
    imagine = sum(list(map(lambda x, y: x * int(y), sign, imagine_list)))

    return f"{real}{('+','-')[imagine < 0]}{abs(imagine)}i"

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
