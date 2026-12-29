"""Auxiliary corner computation, with artificial outer boundary data. Not a limit proof."""

import numpy as np
from scipy.sparse.linalg import spsolve
import scipy.sparse as sp
from box import ELL, matrices
from profile1d import profile


def grid(R, h):
    pts = [0, h]
    while 2 * pts[-1] < 0.94 * R:
        pts.append(pts[-1] * 2)
    return np.r_[pts, R]


def cell(p, R, P):
    x, m, X, _ = matrices(p, grid(R, 0.8 / R**0.5))
    y, w, Y, _ = matrices(p, grid(R, 1.0))
    K = sp.kron(X, sp.diags(w), format="csr") + sp.kron(sp.diags(m), Y, format="csr")
    mass = np.outer(m, w).ravel()
    N = len(m) * len(w)
    i, j = np.indices((len(x), len(y)))
    active = ((i < len(x) - 1) & (j > 0) & (j < len(y) - 1)).ravel()
    ids = np.flatnonzero(active)
    back = np.flatnonzero(active & (i.ravel() > 0))
    rows = np.r_[ids, N + ids[i.ravel()[ids] == 0], N + back]
    cols = np.r_[
        np.arange(len(ids)), np.arange(len(y) - 2), len(ids) + np.arange(len(back))
    ]
    T = sp.coo_matrix(
        (np.ones(len(rows)), (rows, cols)), shape=(2 * N, len(ids) + len(back))
    ).tocsr()
    a, b = np.meshgrid(x, y, indexing="ij")
    r = np.hypot(a, b)
    t = a * np.sqrt(b)
    U, _, V, _ = P(np.minimum(t, 9))
    q = a * b
    z = ELL * b / np.sqrt(np.maximum(r + a, 1.0e-40))
    ramp = np.minimum(b, 1) ** 0.5
    h = ramp * (z + np.where(t < 9, np.sqrt(b) * (U - t - ELL), 0))
    v = ramp * np.where(t < 9, np.sqrt(b) * V, 0)
    h[-1] = z[-1]
    v[-1] = 0
    q = q.ravel()
    base = np.r_[h.ravel(), v.ravel()]
    base[np.r_[ids, N + ids]] = 0
    f = np.r_[w * y, np.zeros(N - len(w))]
    c = np.r_[h.ravel()[ids], v.ravel()[back]]
    for it in range(12):
        h, v = np.split(base + T @ c, 2)
        u = h + q
        residual = T.T @ np.r_[K @ h + mass * u * v**2 - f, K @ v + mass * u**2 * v]
        B = sp.diags(mass * 2 * u * v)
        H = sp.bmat(
            [[K + sp.diags(mass * v**2), B], [B, K + sp.diags(mass * u**2)]],
            format="csr",
        )
        d = spsolve((T.T @ H @ T).tocsc(), residual)
        if max(abs(d)) < 1e-10:
            break
        c -= d
    else:
        raise ArithmeticError
    assert max(abs(h[: len(w)] - v[: len(w)])) < 1e-10
    E = (h @ (K @ h) + v @ (K @ v) + mass @ (u * u * v * v)) / 2 - f @ h
    return E + (4 * ELL / 15) * R**2.5 - ELL**2 * R * np.arcsinh(1) / 2, abs(
        residual
    ).max()


if __name__ == "__main__":
    P = profile(9)
    for R in [4, 8, 16, 32, 64]:
        for p in [7, 9]:
            E, res = cell(p, R, P)
            print(
                "R",
                R,
                "order",
                p,
                "finite part %.10f" % E,
                "max residual %.3g" % res,
                flush=True,
            )
