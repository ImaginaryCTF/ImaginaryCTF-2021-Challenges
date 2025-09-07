# Prisoner's dilemma
**Category:** Misc
**Difficulty:**: Easy/Medium
**Author:** Robin_Jadoul

## Description

So you thought https://stackoverflow.com/questions/11828270/how-do-i-exit-the-vim-editor could help you? Think again...

*Note*: you're *not* looking for `flag.txt` this time, but there's another file you can read.

## Distribution

- `key`
- `ssh user@<ip> -p <port>`

## Deploy notes

- Non-standard container setup, see `Dockerfile` because SSH access, use docker-compose

## Solution

There are probably still multiple approaches on how to do this.
I personally went with the `=` register, that allows me to evaluate vimscript functions.

We can get a directory listing with `i<C-R>=readdir(".")<CR>`, which will show us the filename to look for. Afterwards, we can get the file contents through `<C-R>=readfile("0696b44f21ad9d1f.ext")<CR>`.

Quitting cleanly afterwards can be done by typing `quit` in insert mode, as that is functionality provided by the challenge.
