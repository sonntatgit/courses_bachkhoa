---
title: "Practice Exercise 15: Elliptic Curve Cryptography (ECC) Implementation"
subtitle: "Introduction to Cryptography and Security"
---

# 1. Context & Objective

**Elliptic Curve Cryptography (ECC)** is a powerful public-key mechanism that offers the same level of security as RSA but with significantly smaller key sizes.

This exercise focuses on implementing the fundamental group operations on a **Weierstrass Curve** defined over a finite field $\mathbb{F}_p$. These operations—**Point Addition** and **Scalar Multiplication**—are the "building blocks" for protocols like **ECDH** (Key Exchange) and **ECDSA** (Digital Signatures).

---

## 2. Mathematical Definition

We define the curve $E$ over a prime field $\mathbb{F}_p$ by the equation:

$$
y^2 \equiv x^3 + ax + b \pmod{p}
$$

### 2.1. Point Addition Logic

Given two points $P = (x_1, y_1)$ and $Q = (x_2, y_2)$:

1.  **Identity:**
    If $P$ is Infinity, result is $Q$. If $Q$ is Infinity, result is $P$.

2.  **Inverse:**
    If $x_1 = x_2$ and $y_1 \equiv -y_2 \pmod{p}$, result is Infinity.

3.  **Slope Calculation ($\lambda$):**
    *   **Case 1: $P \neq Q$ (Addition):**
        $$
        \lambda \equiv \frac{y_2 - y_1}{x_2 - x_1} \pmod{p}
        $$
    *   **Case 2: $P = Q$ (Doubling):**
        $$
        \lambda \equiv \frac{3x_1^2 + a}{2y_1} \pmod{p}
        $$

4.  **Result Point $R(x_3, y_3)$:**
    $$x_3 \equiv \lambda^2 - x_1 - x_2 \pmod{p}$$ 
    $$y_3 \equiv \lambda(x_1 - x_3) - y_1 \pmod{p}$$ 

### 2.2. Scalar Multiplication

To compute $k \cdot P$ (adding $P$ to itself $k$ times), use the **Double-and-Add** algorithm to achieve logarithmic time complexity $O(\log k)$.

---

## 3. Programming Task

**Your Goal:** Complete the `EllipticCurve` Python class below by implementing the logic inside the `add` and `multiply` methods.

### Skeleton Code

```python
import sys

class Point:
    """Represents a point on the Elliptic Curve."""
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def is_infinity(self):
        """Checks if the point is the Point at Infinity (Identity)."""
        return self.x is None and self.y is None

    def __repr__(self):
        if self.is_infinity():
            return "Point(Infinity)"
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

class EllipticCurve:
    """
    Implementation of the curve y^2 = x^3 + ax + b (mod p).
    """
    def __init__(self, a, b, p):
        self.a = a
        self.b = b
        self.p = p

    def mod_inverse(self, a):
        """Calculates modular multiplicative inverse of a mod p."""
        # Python 3.8+ supports pow(a, -1, p) natively
        return pow(a, -1, self.p)

    def add(self, P, Q):
        """
        TODO: Implement Point Addition: R = P + Q.
        
        Steps:
        1. Handle Identity: If P is Infinity, return Q. If Q is Infinity, return P.
        2. Handle Vertical Points: If P.x == Q.x and (P.y + Q.y) % p == 0, return Point(None, None).
        3. Calculate Slope (lambda):
           - Use standard slope formula if P != Q.
           - Use tangent formula if P == Q (Doubling).
           - Remember to use self.mod_inverse() for division.
        4. Calculate x3, y3.
        5. Return Point(x3, y3).
        """
        # --- YOUR CODE HERE ---
        return Point(None, None) # Placeholder

    def multiply(self, k, P):
        """
        TODO: Implement Scalar Multiplication: k * P
        
        Steps:
        1. Initialize 'result' as Point(None, None) (Infinity).
        2. Create a copy of P (let's call it 'add_ptr').
        3. Loop while k > 0:
           - If (k & 1) == 1: result = result + add_ptr
           - add_ptr = add_ptr + add_ptr (Double it)
           - k = k >> 1 (Shift right)
        4. Return result.
        """
        # --- YOUR CODE HERE ---
        return Point(None, None) # Placeholder

# --- TEST AREA ---
if __name__ == "__main__":
    # Curve: y^2 = x^3 + 2x + 2 (mod 17)
    curve = EllipticCurve(a=2, b=2, p=17)
    G = Point(5, 1)

    print("--- 1. Basic Verification ---")
    try:
        P2 = curve.multiply(2, G)
        P3 = curve.multiply(3, G)
        print(f"2G: {P2} (Expected: (6, 3))")
        print(f"3G: {P3} (Expected: (10, 6))")
    except Exception as e:
        print(f"Error: {e}")

    print("\n--- 2. ECDH Simulation ---")
    nA = 3
    nB = 7
    
    PA = curve.multiply(nA, G) # Alice's Public Key
    PB = curve.multiply(nB, G) # Bob's Public Key
    
    # ECDH: Shared Secret Calculation
    Secret_Alice = curve.multiply(nA, PB)
    Secret_Bob = curve.multiply(nB, PA)
    
    print(f"Alice's Secret: {Secret_Alice}")
    print(f"Bob's Secret:   {Secret_Bob}")
    
    if Secret_Alice == Secret_Bob and not Secret_Alice.is_infinity():
        print(">> SUCCESS: Shared secrets match!")
    else:
        print(">> FAIL: Logic incomplete or incorrect.")
```