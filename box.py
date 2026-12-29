"""Floating diagnostic on an additional midheight-symmetric branch, not a certificate."""

from scipy.fft import dstn
from scipy.special import roots_legendre
import numpy as np
from scipy.special import roots_jacobi, eval_legendre
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve

ELL = 0.6484406277000335


def mesh(L, h):
    nodes = []
    a = h
    while a < min(1.5, 0.8 * L):
        nodes.append(a)
        a *= 3
    a = nodes[-1] if nodes else 0
    return np.r_[0, nodes, np.linspace(a, L, int(np.ceil((L - a) / 1.5)) + 1)[1:]]


def matrices(p, intervals):
    t = np.r_[-1, roots_jacobi(p - 1, 1, 1)[0], 1]
    v = eval_legendre(p, t)
    w = 2 / (p * (p + 1) * v * v)
    D = v[:, None] / v[None, :] / (t[:, None] - t[None, :] + np.eye(p + 1))
    D -= np.diag(D.sum(axis=1))
    K = D.T @ (w[:, None] * D)
    n = p * (len(intervals) - 1) + 1
    x = np.zeros(n)
    mass = np.zeros(n)
    stiffness = np.zeros((n, n))
    for i, (a, b) in enumerate(zip(intervals, intervals[1:])):
        ids = slice(i * p, i * p + p + 1)
        scale = (b - a) / 2
        x[ids] = a + scale * (t + 1)
        mass[ids] += scale * w
        stiffness[ids, ids] += K / scale
    return x, mass, sp.csr_matrix(stiffness), D[0] * 2 / (intervals[1] - intervals[0])


class Box:
    def __init__(self, L, H, n=64):
        self.L = L
        self.H = H
        self.fx = np.arange(1, n) * np.pi / L
        self.fy = np.arange(1, n) * np.pi / H
        lam = self.fx[:, None] ** 2 + self.fy[None, :] ** 2
        assert lam[0, 0] < 1
        u = np.ones_like(lam)

        def sine(z):
            return dstn(z, type=1, norm="ortho")

        for _ in range(1500):
            v = sine(sine(3 * u - u**3) / (2 + lam))
            if abs(v - u).max() < 4e-15:
                break
            u = v
        else:
            raise ArithmeticError("scalar iteration")
        self.coeff = 2 * sine(u) / n
        self.base = -np.sum(u**4) * L * H / (4 * n * n)
        self.c = self.fx @ self.coeff @ self.fy
        z, w = roots_legendre(90)
        y = H * (z + 1) ** 2 / 8
        self.leading = 2 * ELL / 3 * w @ (self.slope(y) ** 1.5 * H * (z + 1) / 2)
        self.norm = 2 * self.c ** (2 / 3)

    def slope(self, y):
        return self.fx @ self.coeff @ np.sin(np.outer(self.fy, y))

    def scalar(self, x, y):
        return np.sin(np.outer(x, self.fx)) @ self.coeff @ np.sin(np.outer(self.fy, y))

    def operators(self, p, dx, dy, extra=False):
        breaks = mesh(self.L, dx)
        if extra:
            breaks = np.sort(np.r_[breaks, 2 * dx, 5 * dx])
        x, m, X, _ = matrices(p, breaks)
        y, d, Y, _ = matrices(p, mesh(self.H / 2, dy))
        K = sp.kron(X[:-1, :-1], sp.diags(d[1:]), format="csr") + sp.kron(
            sp.diags(m[:-1]), Y[1:, 1:], format="csr"
        )
        mass = np.outer(m[:-1], d[1:]).ravel()
        return x[:-1], y[1:], mass, K

    def linear(self, p, h):
        x, y, m, K = self.operators(p, h, h)
        S = self.scalar(x, y).ravel()
        B = K + sp.diags(m * (3 * S * S - 1))
        k = len(y)
        f = ELL * np.sqrt(self.slope(y))
        z = np.r_[f, spsolve(B[k:, k:], -B[k:, :k] @ f)]
        return z @ (B @ z)

    def mixed(self, p, delta, verbose=False):
        x, y, m, D = self.operators(p, delta, delta ** (2 / 3) / 2, True)
        g = delta**-4
        S = self.scalar(x, y)
        n, k = S.size, len(y)
        M = D - sp.diags(m)
        trace = sp.eye(k, n, format="csr")
        T = sp.vstack(
            [
                sp.eye(n, 2 * n - k),
                sp.hstack([trace, sp.csr_matrix((k, n - k))]),
                sp.hstack([sp.csr_matrix((n - k, n)), sp.eye(n - k)]),
            ],
            format="csr",
        )
        a = self.slope(y)
        t = x[:, None] * np.sqrt(a) / delta
        scale = delta * np.sqrt(a) * np.minimum(1, y / delta ** (2 / 3))
        v = 0.728 * scale * np.exp(-0.95 * t - 0.26 * t * t)
        u = S + scale * (ELL + (0.728 - ELL) * np.exp(-2 * t)) * np.exp(-x[:, None])
        z = np.r_[u.ravel(), v[1:].ravel()]
        for j in range(17):
            u, v = np.split(T @ z, 2)
            F = (
                T.T
                @ np.r_[
                    M @ u + m * u * (u * u + g * v * v),
                    M @ v + m * v * (v * v + g * u * u),
                ]
            )
            UV = sp.diags(m * 2 * g * u * v)
            A = sp.bmat(
                [
                    [M + sp.diags(m * (3 * u * u + g * v * v)), UV],
                    [UV, M + sp.diags(m * (3 * v * v + g * u * u))],
                ],
                format="csr",
            )
            H = T.T @ A @ T
            step = spsolve(H.tocsc(), F)
            if verbose:
                print(j, len(z), abs(step).max(), abs(F).max(), flush=True)
            if abs(step).max() < 1e-11:
                break
            z -= step
        else:
            raise ArithmeticError("Newton")
        quart = m @ (u**4 + v**4 + 2 * g * u * u * v * v)
        val = -quart / 2
        assert abs(u @ (M @ u) + v @ (M @ v) + quart) < 1e-9
        return val, np.min(v), np.min(u - v), j, float(abs(F).max())


if __name__ == "__main__":
    for L, H in [(6, 6), (5, 7), (7, 5)]:
        P = Box(L, H)
        Q = Box(L, H, 96)
        print(
            "Half box",
            L,
            H,
            "baseline corner slope coefficient and leading gain",
            P.base,
            P.c,
            P.leading,
        )
        assert (
            max(
                abs(getattr(P, key) - getattr(Q, key))
                for key in ["base", "c", "leading"]
            )
            < 2e-10
        )
        # Compare two boundary meshes without extrapolation for the response.
        B0 = P.linear(8, 0.00025)
        B = P.linear(8, 0.000025)
        print("Quadratic coefficients", B0, B, flush=True)
        for t in [0.05, 0.0125, 0.003125, 0.00078125]:
            for p in [7, 9]:
                val, neg, flip, j, res = P.mixed(p, t)
                d = val - P.base + P.leading * t
                rem = (d - B * t * t) / (P.norm * t ** (8 / 3))
                print(
                    "delta",
                    t,
                    "order",
                    p,
                    "Newton",
                    j,
                    "max residual %.2g" % res,
                    "v min %.3g" % neg,
                    "gap min %.2g" % flip,
                    "quadratic %.9f" % (d / t**2),
                    "scaled %.8f" % rem,
                    flush=True,
                )
