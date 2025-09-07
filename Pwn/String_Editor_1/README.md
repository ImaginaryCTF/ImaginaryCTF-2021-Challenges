# String Editor 1
**Category:** Pwn
**Difficulty:** Medium
**Author:** Eth007

## Description

Editing strings as a service? wow.

## Distribution

- `stredit`
- `libc.so.6`
- nc

## Deploy notes

- Run with `flag.txt`, standard ubuntu 18 libc

## Solution

We can write to an out of bounds index of the array. As we have a free libc leak and heap leak, we overwrite __free_hook with system and then free /bin/sh to get a shell.
