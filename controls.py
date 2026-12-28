"""Independent controls for constants, the core transform and the filter."""

from math import comb
import sympy as s
import mpmath as mp


def algebra():
    r, n, z = s.symbols("r n z", positive=True)
    for t, u in [
        (n, r**n * s.exp(-r / n)),
        (n + 1, r**n * s.exp(-r / (n + 1)) * (1 - r / (n * (n + 1)))),
    ]:
        expr = -s.diff(u, r, 2) + (n * (n - 1) / r**2 - 2 / r + 1 / t**2) * u
        assert s.simplify(expr) == 0
    shell = 2 * s.integrate((1 / r - 1 / z) * r ** (2 * n), (r, 0, z))
    assert s.simplify(shell - z ** (2 * n) / (n * (2 * n + 1))) == 0
    print("Coulomb levels and shell factor exact")
    for m, d in [(2, 5), (3, 7), (6, 9)]:
        U = s.Poly((s.chebyshevt(d, z) / z).cancel() ** 2 / d**2, z)
        P = sum(
            comb(2 * m - 1, i) * (1 - U) ** i * U ** (2 * m - 1 - i)
            for i in range(m, 2 * m)
        )
        assert P.degree() == 2 * (2 * m - 1) * (d - 1)
        assert min(i[0] for i in P.monoms()) == 2 * m
        assert all(i[0] % 2 == 0 for i in P.monoms())
        print("filter", m, d, P.degree(), "first order", 2 * m)


def core():
    # Compare the central point charge with an outer unit shell, ignoring the rms constraint in this identity.
    mp.mp.dps = 72
    for n in (2, 3, 6, 12):
        a = mp.mpf(n)
        b = 1 / a**2
        direct = mp.quad(
            lambda r: 2
            * (r - 1)
            * r ** (2 * n - 1)
            * mp.exp(-r / a)
            * mp.hyp0f1(a + mp.mpf(".5"), (b - 2) * r * r / 4),
            [0, 1],
        )

        # Iterate the multiplicative transform on radial monomials.
        def coefficients(point):
            c = [mp.mpf(1), -1 / a if point else mp.mpf(0)]
            for j in range(2, 64):
                c.append(
                    ((b - (0 if point else 2)) * c[-2] - (2 if point else 0) * c[-1])
                    / (j * (2 * n + j - 1))
                )
            return c

        total = mp.fsum(
            -2 * x * y / ((2 * n + i + j) * (2 * n + i + j + 1))
            for i, x in enumerate(coefficients(True))
            for j, y in enumerate(coefficients(False))
        )
        assert abs(direct - total) < mp.mpf("1e-60")
        print(
            "point-shell core at n =",
            n,
            "absolute error",
            mp.nstr(abs(direct - total), 4),
        )


if __name__ == "__main__":
    algebra()
    core()
