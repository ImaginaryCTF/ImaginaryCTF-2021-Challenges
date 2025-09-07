# Short story
**Category:** Forensics
**Difficulty:** Easy/Medium
**Author:** Robin_Jadoul

## Description

Do you like my short story? I feel like it's already too long...

## Distribution

- `story.txt`

## Deploy notes

N/A

## Solution

The key takeaway from the description and the title is that length matters.
If we map out all lengths of words, everything is in the range `[1, 16]`, which makes it seem a lot like hexadecimal digits.
If we map every word `w` to `hex(|w| - 1)`, we find the bytes for the flag are being spelled out.
