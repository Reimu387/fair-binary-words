# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Xuanming Zhang
"""Finite certificate for the maximum fair length of binary words.

Run with Python 3.9 or later. No packages or network access required.
Option --examples also checks the first three results on finite inputs.
The accompanying note proves why these finite checks suffice for all n.
"""
from functools import lru_cache
from itertools import product
from math import gcd
import sys


def check(condition, context):
    if not condition:
        raise AssertionError(context)


def D(w):
    """Sum of 1 positions from the left minus that from the right."""
    return sum(2*i + 1 - len(w) for i, bit in enumerate(w) if bit == "1")


ROW = (1, 1, 2, 2, 3, 3, 3, 3, 4, 4, 4, 5, 5, 5, 5, 6)


def B(n):
    q, r = divmod(n, 16)  # floor division, also for negative n
    return 5*q + ROW[r]


def target(n):
    return B(n) - int(n in (0, 4, 5))


def costs(w, cap=None):
    """Minimum number of nonempty fair pieces for each prefix."""
    cap = len(w) if cap is None else cap
    a = [0]
    for j in range(1, len(w) + 1):
        a.append(1 + min(a[i] for i in range(max(0, j-cap), j)
                         if D(w[i:j]) == 0))
    return a


@lru_cache(None)
def fair_suffixes(s):
    return tuple(j for j in range(1, len(s)+1) if D(s[-j:]) == 0)


def upper(r):
    """For target lengths congruent to r, keep only uncut prefixes."""
    states = {("", (0,))}
    seen = {}
    count = 0
    for k in range(100):  # guard only. Failure to close raises an error.
        if not states:
            return k, None, count
        shift = 5*(k//16)
        key = k % 16, frozenset((s, tuple(x-shift for x in d)) for s, d in states)
        if key in seen:
            return k, seen[key], count
        seen[key] = k
        count += len(states)
        if k % 16 == r:
            check(all(d[0] <= B(k) for _, d in states), ("upper", r, k))
        new = set()
        for s, d in states:
            for b in ("0" if k == 0 else "01"):  # complement symmetry
                t = s + b
                v = 1 + min(d[j-1] for j in fair_suffixes(t))
                if v > B(r) - B(r-k-1):
                    new.add((t[-11:], (v,) + d[:11]))
        states = new
    raise AssertionError(("no closure", r))


def base(n):
    return ("001011" + "00101011" * (n//8+1))[:n]


def witness(n):
    if n == 2:
        return "01"
    e = {4: "1", 5: "11", 9: "0", 12: "1"}.get(n % 16, "")
    return base(n-len(e)) + e


def lower():
    # Long factors are base[i:k] + e. Normalize the start, then the length.
    # For each valid class, D grows strictly away from zero every 8 letters.
    classes = 0
    products = []
    for i in range(14):
        for length in range(6, 14):
            for e, residue in (("", None), ("1", 3), ("11", 3), ("0", 0)):
                k = i + length - len(e)
                if residue is not None and k % 8 != residue:
                    continue
                check(k >= 6, ("endpoint", i, k, e))
                v = D(base(k)[i:] + e)
                step = D(base(k+8)[i:] + e) - v
                check(v*step > 0, ("long factor", i, k, e, v, step))
                # Cross-check the coefficient from the concatenation law.
                X, Y = base(k)[i:], base(k+8)[k:]
                b = (pair_difference(Y) + len(X)*Y.count("1") - len(Y)*X.count("1")
                     + len(Y)*e.count("1") - len(e)*Y.count("1"))
                check(step == b, ("coefficient", i, k, e))
                products.append(v*b)
                classes += 1
    check(classes == 154, classes)
    check(min(products) == 2, min(products))
    print("Minimum product in sign checks:", min(products))
    a = costs(base(26), cap=5)
    check(all(a[i+16] == a[i]+5 for i in range(6, 11)), a)
    for n in range(28):
        w = witness(n)
        check(len(w) == n and costs(w)[-1] == target(n), ("witness", n, w))
    print("Lower bound:", classes, "affine classes. Prefix costs:",
          a[6:11], "->", a[22:27])


def elementary_checks(limit=12):
    # Independent finite checks. Only n = 0, 4, 5 are needed by the proof.
    for n in range(limit+1):
        value = max(costs("".join(bits))[-1] for bits in product("01", repeat=n))
        check(value == target(n), ("small length", n, value))
    print("Exhaustive check passed through length", limit)


def pair_difference(w):
    """Count nonadjacent as well as adjacent 01 and 10 pairs directly."""
    zeros = ones = value = 0
    for c in w:
        if c == "1":
            value += zeros
            ones += 1
        else:
            value -= ones
            zeros += 1
    return value


def examples():
    # Each rotation orbit that contains a fair word is counted exactly once.
    for n in range(2, 18):
        best = [0] * (n+1)
        seen = set()
        for bits in product("01", repeat=n):
            w = "".join(bits)
            if w in seen or pair_difference(w):
                continue
            orbit = {w[i:] + w[:i] for i in range(n)}
            seen.update(orbit)
            k = w.count("1")
            best[k] = max(best[k], sum(pair_difference(t) == 0 for t in orbit))
        for k in range(1, n):
            expected = 0 if (n+1)*k % 2 else gcd(n, k)
            check(best[k] == expected, ("rotation", n, k, best[k]))
    print("Rotation maxima passed through length 17.")

    sample = "0001101"
    check(all(pair_difference(sample[:j]) or pair_difference(sample[j:])
              for j in range(8)), "unaligned sample")
    check(pair_difference(sample[-1] + sample[:-1]) == 0, "aligned sample")
    for p in range(1, 9):
        for bits in product("01", repeat=p):
            w = "".join(bits)
            for i in range(p):
                u, v = w[:i], w[i:]
                a, b = pair_difference(u), pair_difference(v)
                for q in range(6):
                    check(pair_difference(w*q+u) == a+q*(a+b), ("period", w, i, q))
    print("Period identity passed for p <= 8, 0 <= q <= 5.")

    t = "0"
    for _ in range(12):
        t += t.translate(str.maketrans("01", "10"))
    P = [1, 2, 4, 6]
    E = [1, 2, 2, 2]
    F = [1, 2, 2, 2, 2]
    for n in range(1, 97):
        k = n // 2
        if n >= 4:
            P.append(2*P[k+1] if n % 2 else P[k]+P[k+1])
            E.append(2*E[k+1] if n % 2 else P[n]-E[k]-E[k+1])
        j = n // 4
        if n >= 5:
            F.append(0 if n % 2 else (P[j]+E[j+1] if n % 4 == 0 else E[j+1]+E[j+2]))
        factors = {t[i:i+n] for i in range(len(t)-n+1)}
        actual = (len(factors), sum(w[0] == w[-1] for w in factors),
                  sum(pair_difference(w) == 0 for w in factors))
        check(actual == (P[n], E[n], F[n]), ("Thue-Morse", n, actual))
    print("Thue-Morse prefix of 4096 bits passed through factor length 96.")


def main():
    elementary_checks()
    print("Residue | closing layer | repeats layer | state count")
    total = 0
    for r in range(16):
        end, start, count = upper(r)
        total += count
        print(f"{r:7} | {end:13} | {str(start) if start is not None else 'empty':>13} | {count:11}")
    print("Total states checked:", total)
    lower()
    print("Certificate passed. Values from n = 0 through 36:")
    print([target(n) for n in range(37)])
    if "--examples" in sys.argv:
        examples()


if __name__ == "__main__":
    main()
