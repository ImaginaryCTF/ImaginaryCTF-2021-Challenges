# Nesting Snakes

**Category:** Rev
**Difficulty:** Medium/Hard
**Author:** Robin_Jadoul

## Description

I know turtles go all the way down, but what about snakes?

## Distribution

- `nesting_snakes`

## Deploy notes

N/A

## Solution

We've got several layers:
- First some pyinstaller with encryption, we can dump the main module by breaking in the right python function when it starts interpreting it and all other files by inspecting the `MEI` folder in `/tmp` at that time.
- Now the `stuff` module is encrypted further, with pyconcrete this time; we can again dump the code from memory, or find the decryption key be reverse engineering the extension module (we can easily reference the pyconcrete source code to see how that works exactly)
- Now `main` is calling into `stuff` to generate a new function based on some static data and the flag
    - This is essentially decoding with a huffman tree, with some minor twists
    - The sum of all flag bytes is used to "randomize" the huffman tree, so we need some brute force to find the right sum and the right decoded function
- This function is fed the flag and returns if it's correct
    - It simply checks each flag character (in reverse) if it yields the correct sequence of random numbers in {-1, 0, 1} when seeding random with that char
