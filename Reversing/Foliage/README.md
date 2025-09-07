# Foliage
**Category:** Reversing
**Difficulty:** Hard
**Author:** Robin_Jadoul

## Description

Welcome to the woods. Consider yourself lost with only one way out.
It's dangerous out here, take this binary

## Distribution

- The `foliage` binary
- nc

## Deploy notes

- Run the binary with `flag.txt` present

## Solution

As a first step, we've got some amount of reverse engineering to do to figure out what the binary is doing, and what it wants from us. Luckily, the symbols have not been stripped, so we can see function names to help us on our way.

Some things we encounter:

- A linear congruential generator (LCG) used as PRNG. This is used with two different seeds, one of which is given to us
- With this LCG, the binary proceeds to build an in-memory representation of a binary tree. Through the private seed it keeps track of some "chosen" descendants in every node.
- Once we indicate we're ready to play by sending `42`, the binary generates a bunch of challenges.
    - A challenge consists of two nodes, the "chosen" descendants of the left and right child of a random node
    - The correct answer to a challenge consists of the lowest common ancestor of the two nodes given: the node they were chosen from
- If we send all correct answers before time runs out, we're given the flag.

So solve this, we must first mirror the LCG-guided tree building, so that we know which data structure to answer queries on. Note that we don't know which LCA nodes are chosen or what their "chosen" descendants are. 
Because the randomness will with high probability result in a (mostly) balanced binary tree, we can be happy with the naive solution to find the LCA, and don't have to resolve to more asymptotically efficient options such as binary lifting.
One final thing to notice is that all input and output is given in batch. This could help us find an even more efficient solution should we require it (which luckily, we don't), and we can drastically cut back network communication by sending and receiving everything at once, and not having to go back and forth every time. This last observation is crucial to stay within the required time limit when solving this on the network, rather than locally.
