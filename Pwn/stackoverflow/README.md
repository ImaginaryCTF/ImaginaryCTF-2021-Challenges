# stackoverflow
**Category:** Pwn
**Difficulty:** Easy
**Author:** Eth007

## Description

Welcome to Stack Overflow! Get answers to all your programming questions right here!

## Distribution

- `stackoverflow`

## Deploy notes

- Run with `flag.txt`

## Solution

The scanf() function is not checking the length of the data read in. This means that you can overwrite the next variable on the stack, which when set to `0x69637466` will spawn a shell. So, enter in 40 bytes of junk (the size of the buffer) and then put in `0x69637466`, in little endian. This gives a payload of `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaftci`. 
