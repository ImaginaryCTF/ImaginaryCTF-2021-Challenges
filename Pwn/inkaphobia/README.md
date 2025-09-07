# inkaphobia
**Category:** Pwn
**Difficulty:** Medium
**Author:** Eth007

## Description

Seems that random.org limits how much entropy you can use per day. So why not reuse entropy?

## Distribution

- `inkaphobia`
- `libc.so.6`
- nc

## Deploy notes

- Run with `flag.txt`

## Solution

The RNG uses the address of a variable as the random number, essentially reusing the randomness from ASLR. (hence the reference to reusing entropy in the description) Because we are allowed to get the address mod any number less than 127, we can solve for the address using CRT. 

Because we can "generate" 6 random numbers, this is enough to get the address mod 101*103*107*109*113*127. As this is not enough to find the address, we begin adding the modulo to our result until we get a number that is within the range of possible addresses on the stack. (it was enough in most cases to just check if the most significant byte was 0x7f). 

With our stack address leaked, we can use the format string vulnerability to write a ropchain to the stack, getting a second pass and leaking libc. After that we rop to `system("/bin/sh")` and win!

(Note that writing to __malloc_hook, __free_hook, or the GOT were not possible because of the call to mprotect() and full RELRO).
