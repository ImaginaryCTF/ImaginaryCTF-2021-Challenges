# Roll it back
**Category:** Crypto
**Difficulty:** Medium/Hard
**Author:** Robin_Jadoul

## Description

Once you figure out what this is doing, it *could* be a straight line to the finish.

## Distribution

- `roll_it_back.py`, which contains the output of it having run

## Deploy notes

N/A

## Solution

After spending some time figuring out what this is doing, we either figure out this is in fact an LFSR, or we can end up taking the right step of modelling it as a binary vector as we would do anyway.

If we model the state transition of the LFSR as a linear map, we can take its inverse to the 421337th power, apply it to the given state, and recover the original state: the flag.

To see how to model this linear map, consider the bits of the state as a binary vector (a vector over GF(2)). Then the matrix has the following (block) form:

$$
\left[
\begin{array}{c}
\begin{array}{c c}
0 & I_{l - 1}
\end{array} \\\\
v
\end{array}
\right]
$$

where $v_i$ is the indicator if bit $i$ is used in the state transition (i.e. if `(t >> i) & 1` is 1).
