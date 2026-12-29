"""Independent mixed boundary conditions and energy integral on a finite interval."""

import numpy as np
from scipy.integrate import solve_bvp
from scipy.special import roots_legendre


def profile(T):
    def rhs(t, z):
        u, r, v, s = z
        return np.array([r, u * v * v, s, v * u * u])

    def bc(left, r):
        return np.array([left[0] - left[2], left[1] + left[3], r[1] - 1, r[2]])

    x = np.linspace(0, T, 220)
    g = 0.82 * np.exp(-x - 0.2 * x * x)
    z = np.array(
        [
            x + 0.65 + 0.17 * np.exp(-2 * x),
            1 - 0.34 * np.exp(-2 * x),
            g,
            -(1 + 0.4 * x) * g,
        ]
    )
    sol = solve_bvp(rhs, bc, x, z, tol=4.0e-11, max_nodes=40000)
    assert sol.success
    return sol.sol


if __name__ == "__main__":
    for T in [3, 5, 7, 9]:
        P = profile(T)
        x, w = roots_legendre(150)
        u, r, v, s = P((x + 1) * T / 2)
        start = P(0)
        energy = w @ ((r - 1) ** 2 + s**2 + u * u * v * v) * T / 4 - start[0]
        print(
            "T",
            T,
            "V(0)",
            start[0],
            "intercept",
            P(T)[0] - T,
            "action",
            energy,
            "action times -1.5",
            -1.5 * energy,
            flush=True,
        )
