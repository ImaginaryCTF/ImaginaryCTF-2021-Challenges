import random, collections, string
with open("flag.txt", "rb") as f:
    FLAG = f.read().strip()

random.seed(17902763517015898)

def clean(x):
    return ''.join(c if c in string.ascii_letters else " " for c in x.lower())

with open("reference.txt") as f:
    atotc = clean(f.read()).split()

succ = collections.defaultdict(collections.Counter)
by_len = collections.defaultdict(collections.Counter)
for i in range(len(atotc) - 1):
    a = atotc[i]
    b = atotc[i + 1]
    succ[a][b] += 1
    by_len[len(a)][a] += 1
by_len[len(atotc[-1])][atotc[-1]] += 1

def sample(ctr : collections.Counter):
    choice = random.randrange(sum(ctr.values()))
    for w, v in ctr.most_common():
        choice -= v
        if choice <= 0:
            return w
    assert False

story = []
last = None
for h in FLAG.hex():
    L = int(h, 16) + 1
    available = collections.Counter({w:v for w, v in succ[last].items() if w in by_len[L]})
    if not available:
        print("a fail")
        available = by_len[L]
    story.append(sample(available))
    last = story[-1]

with open("story.txt", "w") as f:
    f.write(" ".join(story) + "\n")
