"""Task 5: two attacks.  Fill in every function marked TODO."""

import textbook

# Modulus of the textbook scheme (p = 467 in this lab).
_P = getattr(textbook, "p", getattr(textbook, "P", 467))


def reuse_attack(ct1: bytes, ct2: bytes, m1: bytes) -> bytes:
    """Recover m2 from two ciphertexts made with the same ephemeral b.

    ct1 and ct2 are ciphertexts of your modern ElGamal (elgamal.encrypt)
    for the same public key and the same b.  The plaintext m1 of ct1 is
    known, and m2 has the same length as m1.  No key is available.
    """
    # ct = u (32 bytes) || tag (16 bytes) || body (len(m) bytes)
    # Same b  =>  same u, same v, same k = H(u, v); the nonce is constant,
    # so both messages are XORed with the SAME keystream:
    #   body1 = m1 xor ks,  body2 = m2 xor ks
    #   =>  m2 = body2 xor body1 xor m1
    body1 = ct1[48:]
    body2 = ct2[48:]
    n = len(m1)
    return bytes(x ^ y ^ z for x, y, z in zip(body1[:n], body2[:n], m1))


def double_message(ct: tuple[int, int]) -> tuple[int, int]:
    """Turn a textbook ElGamal ciphertext of m into a ciphertext of 2m mod p.

    No key is available.
    """
    # (B, c) = (g^b, m * k).  Then (B, 2c mod p) = (g^b, 2m * k) decrypts to 2m.
    B, c = ct
    return (B, (2 * c) % _P)
