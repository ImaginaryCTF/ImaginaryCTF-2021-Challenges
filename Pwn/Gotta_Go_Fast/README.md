# Gotta Go Fast
**Category:** Pwn
**Difficulty:** Medium/hard
**Author:** Robin_Jadoul

## Description

People keep volunteering to be tributes. I really think they should stop doing that, I've seen the management system get messed up by this.

## Distribution

- `gotta_go_fast`
- `gotta_go_fast.c`
- nc

## Deploy notes

- Run `gotta_go_fast_deploy` with libc and ld present
- It's a slightly different binary from the one provided to fix libc regardless of the container it's on

## Solution

Unlike memory pile before, now we cannot use the tcache. Instead, we can only use the fastbins, which have protections against being misused. The one protection we really need to care about is that the arbitrary address we want to allocate needs to have the correct size for the fastbin we're using.

This means that we need to find an address that has that size (though it doesn't need to be aligned to a word boundary) stored there, closely before our actual overwrite target. Luckily, we have something that has exactly what we need just before `__malloc_hook`. So we can allocate there, overwrite `__malloc_hook` with a one-gadget, and get a shell.

However, this also means we first need to leak the base address of libc. To do this, observe that PIE is not enabled on the binary, so while full RELRO is active, and we can't overwrite anything in the GOT, we are able to read from it. We were conveniently given a primitive to read a single arbitrary address, so we can read the GOT with this. Leaking two separate addresses from the GOT (this can be in separate processes, since we only care about the lower 12 bits, which are constant, independent from ASLR) allows us to use https://libc.blukat.me or https://libc.rip to determine the correct libc version. Afterwards, we just need to leak a single address like that to determine the libc base address and deteremine where `__malloc_hook` is.
