from spellchecker import SpellChecker

spell = SpellChecker()

# find those words that may be misspelled
misspelled = spell.unknown([w.strip() for w in open('words.txt').readlines()])

flag = ""
for word in misspelled:
    for l, c in zip(word, spell.correction(word)):
      if l != c:
        print(c)
