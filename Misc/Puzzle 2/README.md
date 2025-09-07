# Puzzle 2

**Category:** Game Hacking

**Difficulty:** Easy/Medium

**Author:** Et3rnos

## Description

The evil presidential candidate Et3rnos is now forcing this poor game's players to vote on him in order to access the flag room. Can you teach him a lesson and get access to it without voting on him? Flag is in the format ICTF{[A-Z_]+}

## Distribution

- puzzle_2.zip

## Solution

Recompile the game assembly with dnSpy in order for the pillars not to show up.

An example would be adding a `Start` function to the `Pillar` class and add the following code to it: `Destroy(gameObject)`

The flag is: ICTF{SPY_KIDS_ASSEMBLE}
