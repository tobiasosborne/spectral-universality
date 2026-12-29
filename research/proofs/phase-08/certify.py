"""Exact vertical-line certificate for P8-WIND, using the standard library.

Run with Python 3.11 or later. Supply one JSON object on stdin, for example
{"moments":[1,"5/8"],"errors":[0,"1/1000"],"threshold":"1/2","rank_cap":2}
All numeric data are integers or rational strings. An optional rank cap is
a hypothesis, never inferred. A null count means that the cut is unresolved.
"""
from fractions import Fraction as Q
import json
from math import comb, factorial
import sys


def rational(x):
    """Reject floats and booleans, even when they happen to be exact."""
    if type(x) not in (int, str, Q):
        raise TypeError("use integers or rational strings")
    return Q(x)


def convolution(left, right):
    result = [Q(0)] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i+j] += x * y
    return result


def signature(matrix):
    """Congruence reduction on symmetric rational matrices."""
    total = 0
    while matrix:
        size = len(matrix)
        pivot = next((i for i in range(size) if matrix[i][i]), None)
        if pivot is not None:
            v = matrix[pivot]
            d = v[pivot]
            total += 1 if d > 0 else -1
            rest = [i for i in range(size) if i != pivot]
            matrix = [[matrix[i][j] - v[i] * v[j] / d for j in rest] for i in rest]
            continue
        pair = next(((i, j) for i in range(size) for j in range(i)
                     if matrix[i][j]), None)
        if pair is None:
            return total
        i, j = pair
        v, w = matrix[i], matrix[j]
        d = matrix[i][j]
        rest = [k for k in range(size) if k not in pair]
        matrix = [[matrix[k][l] - (v[k] * w[l] + w[k] * v[l]) / d
                   for l in rest] for k in rest]
    return total


def hermite(f, g):
    """Sum of sign(g) over distinct real roots of f. Low coefficients first."""
    if len(f) <= 1 or not f[-1]:
        raise ValueError("nonconstant polynomial with nonzero leading term required")
    degree = len(f) - 1
    rev = [Q(x) / f[-1] for x in reversed(f)]
    powers = [Q(degree)]
    for k in range(1, 2 * degree - 2 + len(g)):
        new = -sum((rev[j] * powers[k-j] for j in range(1, min(k, degree+1))), Q(0))
        if k <= degree:
            new -= k * rev[k]
        powers.append(new)
    entries = [sum((c * powers[j+k] for j, c in enumerate(g)), Q(0))
               for k in range(2 * degree - 1)]
    return signature([entries[i:i+degree] for i in range(degree)])


def determinant(moments):
    """Coefficients of x^M times the truncated D(-1/x), highest first."""
    poly = [Q(1)]
    for n in range(1, len(moments) + 1):
        poly.append(-sum(moments[k-1] * poly[n-k] for k in range(1, n+1)) / n)
    return poly


def radius(errors, threshold, rank_cap=None):
    """Rational error bound or None when the default tail test cannot help."""
    order = len(errors)
    r = 1 / threshold
    majorant = [Q(1)]
    error = Q(0)
    for n in range(1, order + 1):
        majorant.append(sum(errors[k-1] * majorant[n-k] for k in range(1, n+1)) / n)
        error += r**n * sum(majorant[j] / factorial(n-j) for j in range(1, n+1))
    if rank_cap is None or rank_cap > order:
        if r >= order + 2:
            return None
        ceiling = -(-r.numerator // r.denominator)
        error += (r**(order+1) / factorial(order+1)
                  * min(3**ceiling, 1 / (1 - r / (order+2))))
    return error


def vertical_line(poly, t):
    """Real and imaginary parts of poly(t+i*u) as polynomials in u."""
    d = len(poly) - 1
    real = [Q(0)] * (d+1)
    imag = real.copy()
    for k in range(d+1):
        coefficient = sum(poly[d-j] * comb(j, k) * t**(j-k) for j in range(k, d+1))
        (real if k % 2 == 0 else imag)[k] = (-1)**(k//2) * coefficient
    return real, imag


def right_count(poly, t, error):
    """P8-WIND steps 2–4. The polynomial must be monic."""
    if error is None or error >= 1:
        return None
    d = len(poly) - 1
    u, v = vertical_line(poly, t)
    gap = [a + b for a, b in zip(convolution(u, u), convolution(v, v))]
    for j in range(d+1):
        gap[2*j] -= error**2 * comb(d, j) * t**(2*(d-j))
    if gap[0] <= 0 or hermite(gap, [1]) != 0:
        return None
    for slope in range(1, 2*d + 2):
        f = [x - slope*y for x, y in zip(u, v)]
        derivative = [k * f[k] for k in range(1, d+1)]
        if hermite(f, [1]) != hermite(f, convolution(derivative, derivative)):
            continue
        g = [y + slope*x for x, y in zip(u, v)]
        twice = d + hermite(f, convolution(derivative, g))
        if twice % 2 or not 0 <= twice <= 2*d:
            raise ArithmeticError("invalid crossing count")
        return twice // 2
    raise ArithmeticError("no transverse slope found")


def certify(moments, errors, threshold, rank_cap=None):
    """Count weights strictly above the threshold, conditional on feasibility."""
    y = [rational(x) for x in moments]
    eps = [rational(x) for x in errors]
    t = rational(threshold)
    if not y or len(y) != len(eps) or min(eps) < 0 or not 0 < t <= 1:
        raise ValueError("require paired nonempty data, nonnegative errors, cut in (0,1]")
    if rank_cap is not None and (type(rank_cap) is not int or rank_cap < 0):
        raise ValueError("rank_cap must be a nonnegative integer")
    if any(value + err < 0 or value - err > 1 for value, err in zip(y, eps)):
        raise ValueError("box excludes every positive spectrum of trace at most one")
    error = radius(eps, t, rank_cap)
    count = right_count(determinant(y), t, error)
    return {"count": count, "threshold": str(t), "rank_cap": rank_cap,
            "determinant_bound": None if error is None else str(error)}


if __name__ == "__main__":
    try:
        print(json.dumps(certify(**json.load(sys.stdin))))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        sys.exit(f"invalid input: {exc}")
