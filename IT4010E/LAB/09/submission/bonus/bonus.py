"""Bonus: break ElGamal in Z_p^* when p - 1 is smooth (Pohlig-Hellman).

Usage:  python bonus.py challenge.json
Only the Python standard library and PyNaCl are used.
"""

import hashlib
import json
import math
import random
import sys

import nacl.bindings as sodium
from nacl.exceptions import CryptoError

NONCE = bytes(sodium.crypto_secretbox_NONCEBYTES)


# ---------------------------------------------------------------- factoring
def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    while True:
        c = random.randrange(1, n)
        x = y = random.randrange(0, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def factor(n: int) -> dict[int, int]:
    """Trial division by small primes, then Pollard's rho."""
    f: dict[int, int] = {}
    q = 2
    while q < 100000 and q * q <= n:
        while n % q == 0:
            f[q] = f.get(q, 0) + 1
            n //= q
        q += 1 if q == 2 else 2
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_probable_prime(m):
            f[m] = f.get(m, 0) + 1
            continue
        d = pollard_rho(m)
        stack += [d, m // d]
    return f


# ----------------------------------------------------- discrete logarithm
def bsgs(g: int, h: int, p: int, q: int) -> int:
    """Return x in [0, q) with g^x = h (mod p), where g has order q."""
    m = math.isqrt(q) + 1
    table = {}
    cur = 1
    for j in range(m):
        table.setdefault(cur, j)
        cur = cur * g % p
    factor_giant = pow(g, -m, p)
    gamma = h
    for i in range(m + 1):
        if gamma in table:
            return (i * m + table[gamma]) % q
        gamma = gamma * factor_giant % p
    raise ValueError("no logarithm found")


def dlog_prime_power(g: int, h: int, p: int, q: int, e: int) -> int:
    """x mod q^e such that g^x = h, for the prime power q^e dividing p - 1."""
    order = p - 1
    g0 = pow(g, order // q, p)            # element of order q
    x = 0
    for k in range(e):
        # remove the known digits, then project to the subgroup of order q
        hk = pow(h * pow(g, -x, p) % p, order // q ** (k + 1), p)
        d = bsgs(g0, hk, p, q)
        x += d * q ** k
    return x


def crt(residues: list[tuple[int, int]]) -> int:
    x, mod = 0, 1
    for r, m in residues:
        t = (r - x) * pow(mod, -1, m) % m
        x += mod * t
        mod *= m
    return x % mod


def pohlig_hellman(g: int, h: int, p: int) -> int:
    parts = []
    for q, e in factor(p - 1).items():
        parts.append((dlog_prime_power(g, h, p, q, e), q ** e))
    return crt(parts)


# -------------------------------------------------------------- decryption
def decrypt(a: int, p: int, u: int, c: bytes) -> bytes:
    length = (p.bit_length() + 7) // 8
    v = pow(u, a, p)
    k = hashlib.sha256(u.to_bytes(length, "big") + v.to_bytes(length, "big")).digest()
    try:
        return sodium.crypto_secretbox_open_easy(c, NONCE, k)
    except CryptoError as error:
        raise ValueError("decryption failed") from error


def main() -> None:
    with open(sys.argv[1]) as fh:
        data = json.load(fh)
    p, g, h, u = (int(data[k], 16) for k in ("p", "g", "h", "u"))
    c = bytes.fromhex(data["c"])

    a = pohlig_hellman(g, h, p)
    assert pow(g, a, p) == h, "wrong logarithm"
    print(hex(a))
    print(decrypt(a, p, u, c).decode())


if __name__ == "__main__":
    main()
