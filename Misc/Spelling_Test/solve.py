from autocorrect import Speller #pip install autocorrect
spell = Speller()

f = open("words.txt")
a = f.readlines()
lines = []
flagchars = []


for x in a: lines.append(x.strip())

for x in lines:
    checked = spell(x)
    if x != spell(x):
        print(f"{checked} was mispelled as {x}")
        for y in range(len(x)):
            if x[y-1] != checked[y-1]:
                flagchars.append(x[y-1])

print("".join(flagchars))
input()
