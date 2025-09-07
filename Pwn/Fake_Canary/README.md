# Fake Canary
**Category:** Pwn
**Difficulty:** Easy/Medium
**Author:** Eth007

## Description

Here at Stack Smasher Inc, we protect all our stacks with industry grade canaries!

## Distribution

- `fake_canary`
- nc

## Deploy notes

- Run with `flag.txt`

## Solution

Overflow the buffer, put p64(0xdeadbeef) in the canary to keep the program from exiting, and put the address of win() in the return address.
