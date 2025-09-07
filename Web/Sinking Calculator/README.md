# Sinking Calculator
**Category:** Web
**Difficulty:** Medium?
**Author:** Author

## Description

My computer architecture professor told me: "Every time you see a decimal, you should hate it!" I took his advice to heart, and made a calculator. But don't worry! I got rid of all the decimals. No floats here!

Flag is in the file `flag`.

## Distribution

app.py

## Deploy notes

Run app.py.

## Solution

There is a trivial SSTI in this webserver. However, there are two challenges in this problem. The first is that only the characters "0123456789-" are shown in the output. This can be circumvented by taking the `ord` of each character in the flag file when we read it. The second is that we can only input a query of 80 characters.

Here is my exploit, which is 77 characters:
```python
1.__class__(g.pop.__globals__.__builtins__.open("flag","rb").read().hex(),16)
```

Interesting bits:

`1.__class__` is equivalent to calling `int` in python. This doesn't work at the REPL - it requires parentheses around the 1 (like `(1).__class__`), as it tries to parse it as a float. However, this works inside a Jinja template (credit to Eth for discovering this).

`g.pop.__globals__.__builtins__` set the builtins to the variable `x`. `g` is the (Flask g object)[https://flask.palletsprojects.com/en/2.0.x/api/#flask.g], and pop is a method on this object. The method class in python has access to the globals, which has access to the builtins.

`.open("flag","rb").read().hex()` reads the flag and turns it to hex. It's a character shorter to do `[*g.pop.__globals__.__builtins__.open('flag', 'rb')][0]`, but Jinja doesn't like the star syntax.

Then, we can take the output and replace the decimal numbers with their corresponding characters, getting the flag.

It may also be possible to get a reverse shell, although I did not test this. Doing so in the character limit may be tricky, and hosting may prevent this. Additionally, it may be possible to get RCE and call `od f*`, although the same caveats apply. Finally, it may be possible to discard the `int` call, and simply output the hex, and bruteforce/guess the filtered hex digits from context, as the flag is entirely plain lowercase english.
