with open("story.txt") as f:
    t = f.read().split()
print(bytes.fromhex(''.join(hex(i - 1)[2:] for i in map(len, t))).decode())
