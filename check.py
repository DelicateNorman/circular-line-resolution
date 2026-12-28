"""Check a lower-bound witness for the all-lines modulus, using exact arithmetic."""

import json
from math import factorial
from fractions import Fraction as Q
from flint import fmpq as R, fmpq_poly as P
import sys


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def rat(x):
    need(type(x) is str, "use rational strings")
    v = Q(x)
    return R(v.numerator, v.denominator)


def integral(f, h):
    return f.integral()(h)


def spline(row, end):
    x, a, b, c = row
    y, u, v, w = end
    h = y - x
    p = P([a, b, c / 2])
    A = u - p(h)
    B = h * (v - p.derivative()(h))
    C = h**2 * (w - c)
    return p + P(
        [
            0,
            0,
            0,
            (10 * A - 4 * B + C / 2) / h**3,
            (-15 * A + 7 * B - C) / h**4,
            (6 * A - 3 * B + C / 2) / h**5,
        ]
    )


def level(n, p, rows):
    knots = [tuple(map(rat, row)) for row in rows]
    need(knots[0][0] == 0 and knots[-1][1:] == (0, 0, 0), "endpoints")
    s = t = z = R(0)
    for row, end in zip(knots, knots[1:]):
        x, y = row[0], end[0]
        need(
            x < y and not any(x < R(i, 5) < y for i in range(1, 6)),
            "split intervals at every shell",
        )
        a = sum(10 * p[i] / i for i in range(1, 6) if R(i, 5) > x)
        b = sum(2 * p[i] for i in range(6) if R(i, 5) <= x)
        r = P([x, 1])
        f = spline(row, end)
        d = f.derivative()
        u = r**n * f
        g = -(r ** (n - 1)) * (r * d.derivative() + 2 * n * d + (a * r + b) * f)
        s += integral(u * u, y - x)
        t += integral(u * g, y - x)
        z += integral(g * g, y - x)
    need(s > 0, "zero trial")
    e = t / s
    gap = -R(1, (n + 1) ** 2) - e
    need(gap > 0, "no Temple gap")
    var = z / s - e**2
    need(var >= 0, "inconsistent residual")
    return e - var / gap, e


def bound(n):
    return R(3, 5) * R(2, n) ** (2 * n + 1) / (n * (2 * n + 1) * factorial(2 * n))


def dec(x):
    return float(Q(str(x)))


def verify(data, eps, dist, verbose=True):
    need(len(data) == 2 and eps > 0 and dist > 0, "pair and positive claims required")
    levels = []
    weights = []
    for item in data:
        p = list(map(rat, item["weights"]))
        need(len(p) == 6 and min(p) >= 0 and sum(p) == 1, "probability")
        need(sum(i * i * c for i, c in enumerate(p)) == 15, "second moment")
        weights.append(p)
        intervals = []
        for n, rows in enumerate(item["levels"], 1):
            lo, hi = level(n, p, rows)
            intervals.append((lo, hi))
            if verbose:
                print(
                    "level", n, "Rayleigh %.15g" % dec(hi), "width %.4g" % dec(hi - lo)
                )
        levels.append(intervals)
    count = len(levels[0])
    need(count >= 1 and count == len(levels[1]), "matching prefixes")
    w = sum(abs(sum(weights[0][:i]) - sum(weights[1][:i])) for i in range(1, 6)) / 5
    need(w >= dist, "distance")
    diff = [max(b - c, d - a) for (a, b), (c, d) in zip(*levels)]
    diff.extend([bound(count + 1), bound(count + 2)])
    worst = max(x + y for x, y in zip(diff, diff[1:]))
    if verbose:
        print(
            "distance", w, "tail starts", count + 1, "all-line bound %.9g" % dec(worst)
        )
    need(worst <= eps, "line tolerance")
    return w, worst


if __name__ == "__main__":
    with open(sys.argv[1]) as f:
        verify(json.load(f), rat(sys.argv[2]), rat(sys.argv[3]))
    print("PASS")
