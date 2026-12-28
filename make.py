"""Produce trial data for the exact checker. Only the output is trusted after verification."""

from math import sqrt
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root
from scipy.linalg import null_space
from fractions import Fraction as Q
import json

radii = np.arange(6) / 5


def ode(a, b, n, E):
    def field(x, z):
        return z[1], (-(a + E) - b / x) * z[0] - 2 * n * z[1] / x

    return field


def solve(field, x, y, z):
    t = solve_ivp(
        field, (x, y), z, method="DOP853", rtol=1e-12, atol=1e-15, dense_output=True
    )
    if not t.success:
        raise ValueError("integration")
    return t.sol


def interior(n, E, p):
    out = []
    for j in range(5):
        a = 2 * np.sum(p[j + 1 :] / radii[j + 1 :])
        b = 2 * sum(p[: j + 1])
        if j == 0:
            c = [1, -b / (2 * n)]
            for m in range(2, 25):
                c.append((-b * c[-1] - (a + E) * c[-2]) / (m * (m + 2 * n - 1)))
            f = np.polynomial.Polynomial(c)

            def sol(x):
                return f(x), f.deriv()(x)
        else:
            sol = solve(ode(a, b, n, E), radii[j], radii[j + 1], out[-1](radii[j]))
        out.append(sol)
    return out


def exterior(n, E):
    k = sqrt(-E)
    R = 12 * n * n + 32 * n
    return solve(ode(0, 2, n, E), R, 1, [1, -k + (1 / k - n) / R])


def slope(v):
    return v[1] / v[0]


def match(n, p):
    def error(E):
        return slope(interior(n, E, p)[-1](1.0)) - slope(exterior(n, E)(1.0))

    return brentq(
        error, -1 / n**2 - 1e-12, -1 / n**2 + [0, 0.47, 0.013, 0.0001][n], xtol=5e-15
    )


def pair(t):
    base = np.array([0.06, 0.08, 0.10, 0.16, 0.28, 0.32])
    base[-1] += 0.6 - base @ radii**2
    base[0] += 1 - base.sum()
    A = null_space(np.stack([np.ones(6), radii**2]))
    es = [match(n, base) for n in range(1, 4)]

    def ls(p, ev):
        return np.array(
            [slope(interior(n, e, p)[-1](1.0)) for n, e in enumerate(ev, 1)]
        )

    der = np.array(
        [(ls(base + 1e-5 * v, es) - ls(base - 1e-5 * v, es)) / 2e-5 for v in A.T]
    ).T
    d = null_space(der)[:, 0]

    def residual(z):
        v = A @ z[:4]
        ev = z[4:]
        ref = np.array([slope(exterior(n, e)(1.0)) for n, e in enumerate(ev, 1)])
        return np.r_[ls(base + v, ev) - ref, ls(base - v, ev) - ref, z[:4] @ d - t]

    z = root(residual, np.r_[t * d, es], tol=1e-11)
    if max(abs(residual(z.x))) > 1e-11:
        raise ValueError("match")
    v = A @ z.x[:4]
    print(
        "common energies",
        z.x[4:],
        "min mass",
        min(base - abs(v)),
        "W",
        2 * sum(abs(np.cumsum(v))) / 5,
    )
    return [base + v, base - v]


def rounded(p):
    v = [Q(round(x * 10**14), 10**14) for x in p[1:-1]]
    a = Q(3, 5) - sum(x * Q(i, 5) ** 2 for i, x in enumerate(v, 1))
    return [1 - a - sum(v), *v, a]


def trial(n, p):
    E = match(n, p)
    inner = interior(n, E, p)
    outer = exterior(n, E)
    scale = inner[-1](1.0)[0] / outer(1.0)[0]
    grid = (
        [Q(i, 100) for i in range(101)]
        + [Q(1) + Q(i, 25) for i in range(1, 26)]
        + [Q(2) + Q(i, 10) for i in range(1, 81)]
        + [Q(10) + Q(i, 4) for i in range(1, 4 * (32 * n - 10))]
    )
    rows = []
    for x in grid:
        r = float(x)
        v, w = inner[min(int(5 * x), 4)](r) if x <= 1 else outer(r) * scale
        pot = -2 * sum(m / max(r, a) for m, a in zip(p, radii)) if r else 0.0
        acc = (
            ((pot - E) * v - 2 * n * w / r)
            if r
            else (-2 * sum(p[1:] / radii[1:]) - E - 2 * p[0] * w) / (2 * n + 1)
        )
        rows.append([str(x), *(str(round(y * 10**24)) for y in (v, w, acc))])
    print("level", n, "shooting", format(E, ".15g"))
    return rows + [[str(32 * n), "0", "0", "0"]]


def main():
    data = []
    for p in pair(0.10):
        q = rounded(p)
        data.append(
            dict(
                weights=list(map(str, q)),
                levels=[trial(n, np.array(list(map(float, q)))) for n in (1, 2, 3)],
            )
        )
    with open("shells.json", "w") as f:
        json.dump(data, f, separators=(",", ":"))


if __name__ == "__main__":
    main()
