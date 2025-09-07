# New technology
**Category:** Crypto
**Difficulty:** Easy/Medium
**Author:** Robin_Jadoul

## Description

If it's not Windows New Technology, what else could NT stand for?

## Distribution

- The file `new_technology.py` containing a comment with the output of a single execution

## Deploy notes

N/A

## Solution

We're given some number $N = \prod p_i^{e_i}$ for some large primes $p_i$ and small exponents $e_i$. The (symmetric) key under which the flag is encrypted is then $$\sum_{d_1 \mid N} \sum_{d_2 \mid d_1} d_2 * \phi(d_2) * \phi\left(\frac{d_1}{d_2}\right)$$ where $\phi(n)$ is Euler's totient function.

We can either:

- Look at the corresponding Dirichlet series of this calculation, to find a nicer solution that doesn't require us to factor $N$
- Try out this derivation with some small values for $N$ and observe that the symmetric key is always $N^2$

From there, it's just a matter of squaring the given $N$ and decrypting the given ciphertext with that.
