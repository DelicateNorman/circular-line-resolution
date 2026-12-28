"""Independent rational recomputation in Bernstein coordinates, and rejection checks."""

from math import comb
from fractions import Fraction as Q
from copy import deepcopy
import json
import check


def product(a, b):
    n, m = len(a) - 1, len(b) - 1
    c = [0] * (m + n + 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            c[i + j] += u * v * comb(n, i) * comb(m, j)
    return [v / comb(n + m, i) for i, v in enumerate(c)]


def dot(a, b, h):
    return h * sum(product(a, b)) / (len(a) + len(b) - 1)


def der(a, h):
    return [(len(a) - 1) * (v - u) / h for u, v in zip(a, a[1:])]


def alt(n, p, rows):
    S = T = Z = 0
    points = [[Q(v) for v in row] for row in rows]
    for (x, u, v, w), (y, a, b, c) in zip(points, points[1:]):
        h = y - x
        f = [
            u,
            u + v * h / 5,
            u + 2 * v * h / 5 + w * h * h / 20,
            a - 2 * b * h / 5 + c * h * h / 20,
            a - b * h / 5,
            a,
        ]
        r = [x, y]
        psi = f
        for _ in range(n - 1):
            psi = product(r, psi)
        g = product(r, psi)
        # centrifugal part, if present, is n(n-1) g / r^2
        cent = [Q(0)] * len(g)
        if n >= 2:
            cent = f
            for _ in range(n - 2):
                cent = product(cent, r)
            cent = [n * (n - 1) * t for t in product(cent, [Q(1)] * 3)]
        kinetic = product(der(der(g, h), h), [Q(1)] * 3)
        rv = [
            sum(-2 * m * (z / max(z, Q(i, 5)) if i else 1) for i, m in enumerate(p))
            for z in r
        ]
        pot = product(psi, rv)
        value = [j - k + val for j, k, val in zip(cent, kinetic, pot)]
        S += dot(g, g, h)
        T += dot(g, value, h)
        Z += dot(value, value, h)
    e = T / S
    return e - (Z / S - e * e) / (-Q(1, (n + 1) ** 2) - e), e


def main():
    with open("shells.json") as f:
        raw = json.load(f)
    for item in raw:
        for n, rows in enumerate(item["levels"], 1):
            first = check.level(n, list(map(check.rat, item["weights"])), rows)
            second = alt(n, list(map(Q, item["weights"])), rows)
            if tuple(Q(str(t)) for t in first) != second:
                raise ArithmeticError("mismatch")
            print("independent exact endpoints agree", n, flush=True)
    bad = deepcopy(raw)
    bad[0]["weights"][0] = "-1"
    wrong = deepcopy(raw)
    wrong[0]["weights"].reverse()
    mesh = deepcopy(raw)
    del mesh[1]["levels"][2][20]
    trial = deepcopy(raw)
    trial[0]["levels"][0][10][1] = "0"
    for data, eps, d in [
        (bad, "1", "1"),
        (wrong, "1", "1"),
        (mesh, "1", "1"),
        (trial, "1", "1"),
        (raw, "1e-10", ".04"),
        (raw, "1e-9", ".041"),
    ]:
        try:
            check.verify(data, check.rat(eps), check.rat(d), False)
        except ValueError as err:
            print("rejected:", err)
        else:
            raise ArithmeticError("accepted")


if __name__ == "__main__":
    main()
