# Password Protected
**Category:** Forensics
**Difficulty:** Easy/Medium
**Author:** Eth007

## Description

I made a pwn challenge for you guys to test. To make sure only the best hackers test my challenge, I made sure that I encrypted my files with a 16 character long randomly generated password. Good luck!

Note: I do all my pwn on Ubuntu 18.

## Distribution

- `encrypted.zip` `leaks.txt`

## Deploy notes

N/A

## Solution

ZipCrypto has a known plaintext attack, allowing people to compare the libc with a libc that they can download. We can just download the libc from libc.blukat.me using the provided leaks and then just check all three results, seeing if they have the same CRC as the file in the zip. Now, we can use bkcrack (https://github.com/kimci86/bkcrack) to execute the attack and decrypt the file.
