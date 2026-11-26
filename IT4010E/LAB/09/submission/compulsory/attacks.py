"""Task 5: two attacks.  Fill in every function marked TODO."""

import textbook


def reuse_attack(ct1: bytes, ct2: bytes, m1: bytes) -> bytes:
    """Recover m2 from two ciphertexts made with the same ephemeral b.

    ct1 and ct2 are ciphertexts of your modern ElGamal (elgamal.encrypt)
    for the same public key and the same b.  The plaintext m1 of ct1 is
    known, and m2 has the same length as m1.  No key is available.
    """
    # ct = u (32 bytes) || tag (16 bytes) || body (len(m) bytes).
    # Same b => same u, v and k = H(u, v); the nonce is constant, so both
    # bodies are XORed with the same keystream ks:
    #   body1 = m1 xor ks,  body2 = m2 xor ks  =>  m2 = body1 xor body2 xor m1
    body1 = ct1[48:]
    body2 = ct2[48:]
    return bytes(x ^ y ^ z for x, y, z in zip(body1, body2, m1))


def double_message(ct: tuple[int, int]) -> tuple[int, int]:
    """Turn a textbook ElGamal ciphertext of m into a ciphertext of 2m mod p.

    No key is available.
    """
    # (B, c) = (g^b, m*k mod p)  ->  (B, 2c mod p) = (g^b, 2m*k mod p).
    B, c = ct
    return (B, (2 * c) % textbook.P)
