import random, heapq, collections
random.seed(bytes.fromhex("70b5abe38df262e0295e151c794cdc760163e730ae9493665ba584f328451b3aea8e821ac5a9ae2633120e29119b6cf83fc0072611893011af8684ec1b37f3ad"))
weights = {i:random.random() for i in range(256)}
# normalize
denom = sum(weights.values())
for i in range(256): weights[i] /= denom

Node = collections.namedtuple("Node", "w l r v")
nodes = [Node(v, (), (), k) for k, v in weights.items()]
heapq.heapify(nodes)
while len(nodes) > 1:
    l = heapq.heappop(nodes)
    r = heapq.heappop(nodes)
    heapq.heappush(nodes, Node(l.w + r.w, l, r, None))
root = nodes[0]
tree = [None for _ in range(256 * 2 - 1)]
unused = set(range(len(tree)))
def assign(n):
    idx = random.choice(list(unused))
    unused.remove(idx)

    _, l, r, v = n

    if v is not None:
        tree[idx] = v
    else:
        li = assign(l)
        ri = assign(r)
        tree[idx] = -len(tree) * li - ri
    return idx

D = {}
def walk(n, V):
    _, l, r, v = n
    if v is None:
        walk(l, (V << 1))
        walk(r, (V << 1) | 1)
    else:
        D[v] = V
walk(root, 1)

flag = open("flag.txt").read().strip()
checks = []
for c in flag[::-1]:
    random.seed(c)
    checks.append([random.randint(-1, 1) for _ in range(0x10)])
print(checks)
print("\n" + "-" * 80 + "\n")


def checker_function(f):
    import random
    _____ = True
    for ___, ____ in zip(f[::-1], [[1, 0, 0, 1, 0, -1, 1, -1, -1, 0, 0, -1, 0, 0, -1, 1], [1, 1, 1, 0, -1, 0, -1, -1, 1, 1, -1, 1, 0, 0, 0, -1], [0, 0, 1, 0, -1, 1, -1, -1, 0, 0, 1, 1, -1, -1, 0, -1], [0, 1, 0, 1, -1, -1, 1, 0, -1, 0, 1, 1, 1, -1, -1, 0], [0, 0, 0, 0, -1, 1, 0, -1, -1, -1, 1, 1, -1, -1, 0, 0], [0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, -1, 1, -1, 0], [0, 1, 0, 1, -1, -1, 1, 0, -1, 0, 1, 1, 1, -1, -1, 0], [-1, 0, -1, 1, 1, 1, -1, 0, 1, -1, -1, 0, -1, 0, 1, 1], [0, 1, -1, 1, 1, 1, 1, 1, -1, 1, -1, 1, 0, 1, -1, 0], [0, 0, 0, 0, -1, 1, 0, -1, -1, -1, 1, 1, -1, -1, 0, 0], [0, 0, 1, 1, -1, 1, -1, 0, 1, 1, -1, 1, 1, 1, -1, -1], [0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, -1, 1, -1, 0], [-1, 1, 0, -1, 1, 1, 1, 0, 1, -1, 0, 0, -1, 1, 0, -1], [0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, -1, 1, -1, 0], [0, 0, 0, 0, -1, 1, 0, -1, -1, -1, 1, 1, -1, -1, 0, 0], [0, 0, -1, 1, -1, 0, 0, 0, -1, -1, -1, 1, -1, 1, 1, -1], [0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, -1, 1, -1, 0], [0, 0, 1, 0, -1, 1, -1, -1, 0, 0, 1, 1, -1, -1, 0, -1], [0, 0, -1, 1, -1, 1, -1, -1, 1, -1, -1, -1, 0, 1, 0, 0], [0, 0, -1, 1, -1, 1, -1, -1, 1, -1, -1, -1, 0, 1, 0, 0], [0, -1, 0, 0, -1, -1, -1, -1, -1, 0, -1, 0, -1, 0, 0, -1], [0, -1, 0, -1, 1, 1, 0, 1, -1, 1, 1, 0, 0, 1, -1, -1], [0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, -1, 1, -1, 0], [0, 0, 1, -1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, -1], [0, 0, 0, 0, -1, 1, 0, -1, -1, -1, 1, 1, -1, -1, 0, 0], [0, 0, -1, 1, -1, 0, 0, 0, -1, -1, -1, 1, -1, 1, 1, -1], [1, 1, 1, 0, -1, 0, -1, -1, 1, 1, -1, 1, 0, 0, 0, -1], [0, 0, 1, 0, -1, 1, -1, -1, 0, 0, 1, 1, -1, -1, 0, -1], [0, 1, 0, 1, -1, -1, 1, 0, -1, 0, 1, 1, 1, -1, -1, 0], [0, 0, 0, 0, -1, 1, 0, -1, -1, -1, 1, 1, -1, -1, 0, 0], [1, 1, 1, 1, -1, 1, 1, 0, -1, 0, 0, -1, 1, 0, -1, 1], [0, -1, 1, -1, 1, 0, 1, -1, -1, 0, -1, -1, 0, 0, -1, -1], [1, 1, 1, 0, -1, 0, -1, -1, 1, 1, -1, 1, 0, 0, 0, -1], [0, -1, -1, -1, 1, -1, 1, 1, -1, -1, 0, 0, 0, -1, -1, 0], [0, 0, -1, -1, -1, -1, -1, 1, 1, 0, -1, -1, 0, -1, -1, 1]]):
        random.seed(___)
        _ = []
        for __ in range(0x10):
            _.append(random.randint(-1, 1))
        if _ != ____:
            _____ = False
    return _____

bytecode = checker_function.__code__.co_code
encoded_bytecode = [D[c] for c in bytecode]

start = assign(root)
random.seed(sum(flag.encode()))
perm = list(range(len(tree)))
random.shuffle(perm)
ntree = [None for _ in range(len(tree))]
for i, j in enumerate(perm):
    ntree[j] = tree[i]

print(f"_ = {start}")
print(f"__ = {ntree}")
print(f"___ = {encoded_bytecode}")

print("\n" + "-" * 80 + "\n")

C = checker_function.__code__
print(f"types.CodeType({C.co_argcount}, {C.co_posonlyargcount}, {C.co_kwonlyargcount}, {C.co_nlocals}, {C.co_stacksize}, {C.co_flags}, bytes(__________), {C.co_consts}, {C.co_names}, {C.co_varnames}, '', '', 0, b'', {C.co_freevars}, {C.co_cellvars})")
