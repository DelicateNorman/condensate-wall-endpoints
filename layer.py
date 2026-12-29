"""Enclose the unit-slope intercept of the one-dimensional inner layer."""

from flint import arb as R, ctx

ctx.prec = 220
h = R(1) / 32
unit = R(0, 1)


def dot(a, b, n):
    return sum(a[j] * b[n - j] for j in range(n + 1))


def eval2(a):
    y = a[-1]
    dy = R(0)
    for x in a[-2::-1]:
        dy = h * dy + y
        y = h * y + x
    return y, dy


def shoot(p, steps=160, N=62):
    u, v, r, s = R(1), R(1), p, -p
    for it in range(steps):
        D = max(2, u.abs_upper(), v.abs_upper())
        assert abs(r) < D * D and abs(s) < D * D
        t = h * D
        assert t < 1
        U, V = [u, r], [v, s]
        A, B = [], []
        for j in range(N - 1):
            A.append(dot(U, U, j))
            B.append(dot(V, V, j))
            m = (j + 2) * (j + 1)
            U.append(dot(U, B, j) / m)
            V.append(dot(V, A, j) / m)
        tail = unit * D * t ** (N + 1) / (1 - t)
        first = unit * D**2 * t**N * (N + 1 - N * t) / (1 - t) ** 2
        u, r = eval2(U)
        v, s = eval2(V)
        u += tail
        v += tail
        r += first
        s += first
    return u, v, r, s


def verify(lo, hi, claim):
    a, b = R(lo), R(hi)
    assert R("0.71") < a < b
    assert shoot(a)[3] > 0 and shoot(b)[1] < 0
    p = (a + b) / 2 + unit * (b - a) / 2
    u, v, r, s = shoot(p)
    A = (2 * p**2 - 1).sqrt()
    assert A > 0 and u > 0
    tail = abs(v) ** 2 * (1 / (4 * u) + A / (4 * u**3))
    ell = (u - 160 * h * A + unit * tail) / A.sqrt()
    assert R(claim[0]) < ell < R(claim[1])
    print("Limiting slope before normalization", A, "tail bound", tail.abs_upper())
    print("Unit intercept", ell, "energy constant", 2 * ell / 3)


if __name__ == "__main__":
    import json
    import sys

    if not __debug__:
        raise RuntimeError("enable assertions")
    with open(sys.argv[1] if len(sys.argv) > 1 else "layer.json") as f:
        verify(**json.load(f))
