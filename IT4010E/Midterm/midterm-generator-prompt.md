Write a new midterm exam (about 80 minutes, closed book, calculators allowed) for an introductory cryptography course.

Use about 10–12 short questions that together cover most of these topics:

- number theory for cryptography (modular inverses, cyclic groups, generators, orders);
- RSA (encryption/decryption, attacks or misuse such as malleability or bad parameters);
- discrete-log schemes: Diffie–Hellman, Elgamal encryption and signatures, including attacks such as ephemeral-key reuse;
- elliptic curves over small prime fields (point arithmetic, ECDH, scalar multiplication);
- symmetric ciphers: one-time pad, stream ciphers and LFSRs, block-cipher modes of operation, arithmetic in $GF(2^8)$ as used in AES;
- security notions such as perfect secrecy.

Vary the question types: some direct computations, some attacks that exploit a weakness, some "explain why" or "is it secure?" questions, and some that combine two ideas. Small aids (e.g., a table of multiples or of inverses) are welcome when they keep hand computation reasonable. Do not copy standard textbook examples; invent new settings and numbers.

Keep every question solvable by hand with a calculator in about 5–10 minutes, with a unique answer and all needed conventions stated. Use $g$ for a generator, $g^d$ for a public key and $k_E$ for an ephemeral key.

Check the exam twice before showing it: first verify every number by actual computation (points on the curve, generators, inverses, tables, signatures, unique answers); then reread each question independently for missing data, ambiguous conventions and solvability within the time. Fix anything that fails and repeat the check.

Do not give the answers yet. After the exam, list the questions and offer to work through any of them interactively: for the question I choose, guide me step by step (key idea, intermediate results to check, final answer), so that we build the solution together.

Below is an earlier midterm of this course. Use it as a reference for the level, length and style of the questions, but do not reuse its numbers or simply rephrase its questions.

---

**Reference midterm** (80 minutes; no documents; calculators permitted)

1. Determine the number of generators of $\mathbb{Z}_{25}^*$, then find one and explain why it is a generator.

2. Consider the RSA encryption scheme with parameters $p = 101$ and $q = 127$. The public key is $e = 280001$. Compute the ciphertext of $x = 977$.

3. The ciphertext $y = 1604$ of an unknown plaintext $x$ was produced with the RSA public key $(n, e) = (2263, 17)$.
   (a) Compute the ciphertext of $2x$ from $y$ and the public key.
   (b) Use the result to find $x$ without the private key.

4. Encrypt the message $m = 55$ with the Elgamal cryptosystem ($p = 467$ and $g = 2$), private key $a = 107$ and ephemeral key $b = 215$. Provide the corresponding ciphertext $(B, c)$.

5. On the curve $E : y^2 \equiv x^3 + 2x + 2 \pmod{17}$, $\#E = 19$, Alice and Bob run a Diffie–Hellman key exchange with the base point $P = (0, 6)$. Alice sends $aP = (6, 3)$ and Bob sends $bP = (7, 11)$. Find Alice's private key $a$ and the shared secret $\mathsf{DH}_P(aP, bP) = abP$.
   Note: The point $G = (5, 1)$ is another generator of $E$, and the table lists its first multiples. It is only an aid for the computations: you may use it, but you do not have to.

   | $k$  | 1      | 2      | 3       | 4      | 5       | 6        | 7      | 8       | 9      |
   |------|--------|--------|---------|--------|---------|----------|--------|---------|--------|
   | $kG$ | (5, 1) | (6, 3) | (10, 6) | (3, 1) | (9, 16) | (16, 13) | (0, 6) | (13, 7) | (7, 6) |

6. Bob uses the Elgamal signature scheme with the public key $(p, g, g^d) = (467, 2, 132)$ and the private key $d$. A message $x$ is signed with an ephemeral key $k_E$ as $r \equiv g^{k_E} \bmod p$ and $s \equiv (x - d \cdot r)\, k_E^{-1} \bmod (p - 1)$. Oscar observes two signed messages, $\bigl(x_1, (r, s_1)\bigr) = \bigl(100, (29, 51)\bigr)$ and $\bigl(x_2, (r, s_2)\bigr) = \bigl(331, (29, 354)\bigr)$. Explain how Oscar sees that $k_E$ was reused, then compute $k_E$ and Bob's private key $d$.

7. Suppose you know that the one-time pad ciphertext of the message "gui duc 102d" is `6c73d5240a948c86981bc294` (the plaintext is in 8-bit ASCII and the ciphertext is in hexadecimal). What is the ciphertext of the message "gui duc 301d" under the same OTP key? Give it in hexadecimal.

8. Assume a toy block cipher $e()$ for 5-bit blocks whose encryption, for a given key, is the bit permutation $e(b_1 b_2 b_3 b_4 b_5) = (b_2 b_3 b_1 b_4 b_5)$. Encrypt the message $x = 01101\ 11011\ 11110\ 00110$ with the modes CBC, CFB and CTR, and provide the corresponding ciphertexts. Use $\mathrm{IV} = 01101$.

9. A linear feedback shift register (LFSR) of degree 4 is defined by the feedback polynomial $P(x) = x^4 + x + 1$ ($p_3 = 0$, $p_2 = 0$, $p_1 = 1$, $p_0 = 1$) and initialized with $(s_3, s_2, s_1, s_0) = (1, 0, 1, 0)$.
   (a) Determine the pseudorandom bit sequence produced by the LFSR.
   (b) Encrypt "LALA" with the 5-bit encoding ($L = 01011$, $A = 00000$) by XORing the plaintext with the LFSR sequence.

10. In $GF(2^8)$ with the AES polynomial $P(x) = x^8 + x^4 + x^3 + x + 1$, every element is written as a byte in hexadecimal: bit $i$ is the coefficient of $x^i$, e.g., $x^3 + x + 1 = \texttt{0B}$. A secret key $(K, A)$ of two bytes encrypts a byte $M$ as $C = (K \cdot M + A) \bmod P(x)$. An attacker knows the two plaintext–ciphertext pairs $(M_1, C_1) = (\texttt{49}, \texttt{B9})$ and $(M_2, C_2) = (\texttt{02}, \texttt{67})$. Recover the key $(K, A)$, using the table below for the inverse you need. (The entry in row X and column Y is the inverse of the byte XY.)

    | X\Y | 0  | 1  | 2  | 3  | 4  | 5  | 6  | 7  | 8  | 9  | A  | B  | C  | D  | E  | F  |
    |-----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|----|
    | 0   | 00 | 01 | 8D | F6 | CB | 52 | 7B | D1 | E8 | 4F | 29 | C0 | B0 | E1 | E5 | C7 |
    | 4   | 1D | FE | 37 | 67 | 2D | 31 | F5 | 69 | A7 | 64 | AB | 13 | 54 | 25 | E9 | 09 |
    | D   | 7A | 07 | AE | 63 | C5 | DB | E2 | EA | 94 | 8B | C4 | D5 | 9D | F8 | 90 | 6B |

11. A cipher with plaintexts $m \in \{0, 1, \ldots, 5\}$ and keys $k \in \{0, 1, \ldots, 5\}$ is given by the table of ciphertexts $c = E(k, m)$, with one row per key and one column per plaintext. The key is chosen uniformly at random. Is this cipher perfectly secret? Justify your answer.

    | key \ plaintext | 0 | 1 | 2 | 3 | 4 | 5 |
    |-----------------|---|---|---|---|---|---|
    | 0               | 2 | 5 | 4 | 0 | 3 | 1 |
    | 1               | 3 | 0 | 5 | 4 | 1 | 2 |
    | 2               | 5 | 3 | 2 | 1 | 0 | 4 |
    | 3               | 4 | 2 | 1 | 3 | 5 | 0 |
    | 4               | 0 | 1 | 5 | 2 | 4 | 3 |
    | 5               | 1 | 4 | 0 | 5 | 2 | 3 |
