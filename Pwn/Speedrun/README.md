# Speedrun
**Category:** Pwn
**Difficulty:** Medium
**Author:** Eth007

## Description

I've seen some teams solve pwn challenges almost instantly. I'm sure y'all wonder how. Well, you're about to find out!

## Distribution

- speedrun.py
- possibly libc, to make it easier? I think that not providing it is ok as leaks are trivial
- nc

## Deploy notes

Run speedrun.py, /tmp should be writable. Might need to auto clear /tmp once in a while

## Solution

Ret2libc with an automated script, sample attached (Robin pls fix it, it fails half of the time for some reason)
