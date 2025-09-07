# linonophobia
**Category:** Pwn
**Difficulty:** Medium
**Author:** Eth007

## Description

im scared of format strings

## Distribution

- `linonophobia`
- nc

## Deploy notes

- Run with `flag.txt`

## Solution

Note that the printf(buf) is fake because the program overwrites the printf GOT entry with puts(). So, the program essentially reads in 300 bytes, prints it out (verbosely, not as a format string).

Overflow the first byte of the canary (which is always a NULL byte) with a newline to make it part of our string, then puts() will print it out. With the canary leaked, we can do a standard bof to ret2libc.
