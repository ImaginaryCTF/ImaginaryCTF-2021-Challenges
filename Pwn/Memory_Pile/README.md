# Memory pile
**Category:** Pwn
**Difficulty:** Medium/Hard
**Author:** Robin_Jadoul

## Description

Memory leaks can be fun, but do you know what's even more fun? Heap exploits!

## Distribution

- `memory_pile`
- `libc-2.27.so`
- `ld-2.27.so`
- nc

## Deploy notes

- Same finary, just make sure ld, libc and flag.txt are there

## Solution

This is a basic heap exploit. We're working in glibc 2.27, which means the tcache is being used, and no proper checks for double frees are in effect in the tcache. The binary also kindly gives us the resolved address of a libc function, so we can very easily bypass ASLR.

We proceed as follows:

Allocate and fill an entry with `"/bin/sh"`, which we will later use as argument to `system`
Allocate an entry, and immediately free it again
Now write the address of `__free_hook` to it. This results in the forward pointer of this free chunk pointing to `__free_hook`, so when we next allocate a new entry, the tcache freelist will point there. The next chunk we allocate will be a pointer to `__free_hook`, and we can thus write the address of `system` to it (remember that we already had a libc leak, and the correct version of libc).
When we then free our very first entry, `__free_hook` is called with the pointer being freed, which is now equivalent with a call to `system("/bin/sh")`.

