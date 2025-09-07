# Formatting
**Category:** Misc
**Difficulty:** Easy
**Author:** Eth007

## Description

Wait, I thought format strings were only in C???

## Distribution

- stonks.py
- nc

## Deploy notes

- Set up flag.txt in the same dir as stonks.py

## Solution

The user input is being used with .format() in an unsafe way. A payload of `{a.__init__.__globals__}` will show all global variables, showing us the flag.
