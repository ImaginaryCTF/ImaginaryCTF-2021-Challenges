# String Editor 2
**Category:** Pwn
**Difficulty:** Medium
**Author:** Eth007

## Description

The last version was WAY too vulnerable. Who had the idea to leave debug info in?
Changelog:
- removed debug info
- new sponsors who won't leak our secrets
- ui improvements
- new util tab
- you can't edit stuff other than your string anymore

## Distribution

- `stredit2`
- `libc.so.6`
- nc

## Deploy notes

- Run with `flag.txt`, standard ubuntu 18 libc

## Solution

As with before, we can write to an out of bounds index of the array. However, our string is now a global variable instead of being stored on the heap. We also do not have any leaks. However, there is only partial RELRO, so we can edit the GOT. The `strcpy()` function is a good target because we control when it is called, and it is called with an argument we control (our string). So, we first overwrite `strcpy` with `printf` to get a format string vulnerability. Then we send `%13$p` to get a libc leak. After that we can overwrite `strcpy` with system and edit our string to be `/bin/sh\x00`. This spawns a shell becuase now `strcpy(target, "***************")` is equivalent to `system(target, "***************")`, and because `system()` only takes one argument the second one is ignored. With a shell spawned, we can now read the flag.
