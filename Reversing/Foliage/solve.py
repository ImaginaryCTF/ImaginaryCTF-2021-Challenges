from pwn import *

A = 6364136223846793005;
C = 1
class LCG:
    def __init__(self, seed):
        self.state = seed
    def next(self):
        self.state = ((A * self.state) + C) % (2**64)
        return self.state

class Tree:
    def __init__(self, i):
        self.index = i
        self.left = self.right = None
        self.parent = self
        self.level = 0
        self.lift = [None for _ in range(7)]

def choice(n, rng):
    return rng.next() % n

def swap(a, b):
    if a != b:
        subtrees[a], subtrees[b] = subtrees[b], subtrees[a]

def relevel(n):
    if n.left is not None:
        n.left.level = n.level + 1
        relevel(n.left)
    if n.right is not None:
        n.right.level = n.level + 1
        relevel(n.right)

def preprocess():
    for t in subtrees:
        t.lift[0] = t.parent
    for i in range(1, 7):
        for t in subtrees:
            t.lift[i] = t.lift[i - 1].lift[i - 1]

subtrees = [Tree(i) for i in range(500001)]
def init_tree(rng):
    offset = 0
    for i in range(len(subtrees)//2 + 1, len(subtrees)):
        parent = subtrees[i]
        swap(offset + choice(i - offset, rng), offset);
        swap(offset + 1 + choice(i - offset - 1, rng), offset + 1);
        parent.left = subtrees[offset]
        parent.right = subtrees[offset + 1]
        subtrees[offset].parent = parent
        subtrees[offset + 1].parent = parent
        offset += 2

    assert (sum(t.parent == t for t in subtrees)) == 1
    assert not any(t.parent is None for t in subtrees)
    for t in subtrees: assert t in [t.parent, t.parent.left, t.parent.right]

    root = subtrees[-1]
    assert root.parent == root
    root.level = 0
    relevel(root)
    subtrees.sort(key=lambda x: x.index)
    preprocess()
    return root

def solve_linear(a, b):
    while a.level > b.level:
        a = a.parent
    while b.level > a.level:
        b = b.parent
    while a.index != b.index:
        a = a.parent
        b = b.parent
    return a

def solve_log(a, b):
    for i in range(6, -1, -1):
        if a.lift[i].level >= b.level:
            a = a.lift[i]
        if b.lift[i].level >= a.level:
            b = b.lift[i]
    if a is b:
        return a
    for i in range(6, -1, -1):
        if a.lift[i] is not b.lift[i]:
            a = a.lift[i]
            b = b.lift[i]
    return a.parent

def main():
    if args.LOCAL:
        io = process(["./foliage"])
    else:
        io = remote("vm", 42424)
    io.recvuntil("Your seed: ")
    rng = LCG(int(io.recvline()))
    root = init_tree(rng)
    io.recvuntil("Ready? ")
    io.sendline("42")

    lines = io.recvuntil("Answers").splitlines()[:-1]

    res = []
    for line in lines:
        a, b = map(int, line.strip().split())
        a = subtrees[a]
        b = subtrees[b]

        res.append(solve_linear(a, b).index)
    io.sendline(" ".join(map(str, res)))
    io.stream()

main()
