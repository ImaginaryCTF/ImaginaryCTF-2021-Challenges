# Flip Flops
**Category:** Crypto
**Difficulty:** Easy/Medium
**Author:** Eth007

## Description

Yesterday, Roo bought some new flip flops. Let's see how good at flopping you are.

## Distribution

- `flop.py`
- nc

## Deploy notes

Run `flop.py`, Pycryptodome installed, `flag.txt` in the same directory

## Solution

Our goal is to make an input that will decrypt to something containing `gimmeflag`. Even though we can't directly encrypt `gimmeflag`, we can use AES CBC bit flipping to make an input that has the string in it. Flipping one bit in the first block's ciphertext will flip the corresponding bit in the next block's plaintext. We send `6161616161616161616161616161616166696d6d65666c6167`, hex for `aaaaaaaaaaaaaaaafimmeflag`, flip the last bit in the first character of the ciphertext, and send it back in for decryption. This flips the last bit in the `f` in `aaaaaaaaaaaaaaaafimmeflag`, making the second block contain `gimmeflag`. This fulfills the requirement, so we get the flag.

