# The First Fit
**Category:** Pwn
**Difficulty:** Easy/Medium
**Author:** Eth007

## Description

Let's get started with a simple heap exploit!

## Distribution

- `heap_intro`
- `heap_intro.c`

## Deploy notes

- Just run with `flag.txt`, libc unimportant

## Solution

Use after free. Free the a chunk, then allocate the b chunk. Then you have control of b because it has the same address as a. Fill a with /bin/sh, and call system() on b (which now also has /bin/sh). Get a shell.

