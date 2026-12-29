"""A posteriori certificate for the arithmetic mean of weights in a window.

Usage follows certify.py with a centre, half_width and tolerance instead of
a threshold. Without a trusted gap, a nonzero count means total multiplicity
in the open window. Equal weights within it are not inferred.
"""
from fractions import Fraction as Q
import json
from math import comb
import sys

from certify import (convolution, determinant, hermite, radius, rational,
                     right_count, vertical_line)


def linear_power(a, b, order):
    """Coefficients of (a+b*u)^order, low to high."""
    return [comb(order, j) * a**(order-j) * b**j for j in range(order+1)]


def transform(poly, centre, width):
    """Descending coefficients of (1+u)^d P(c+w(1-u)/(1+u))."""
    d = len(poly) - 1
    out = [Q(0)] * (d+1)
    for k, v in enumerate(poly):
        a = linear_power(centre+width, centre-width, d-k)
        b = linear_power(Q(1), Q(1), k)
        for j, p in enumerate(convolution(a, b)):
            out[j] += v*p
    return out[::-1]


def disk_count(poly, centre, width):
    mapped = transform(poly, centre, width)
    if not mapped[0]:
        return None
    return right_count([x/mapped[0] for x in mapped], Q(0), Q(0))


def strictly_above(poly, centre, width, bound):
    """Is |P(x)| > bound*|x|^d everywhere on |x-c|=width?"""
    mapped = transform(poly, centre, width)
    d = len(poly)-1
    if abs(mapped[0]) <= bound * (centre-width)**d:
        return False
    re, im = vertical_line(mapped, Q(0))
    gap = [a+b for a, b in zip(convolution(re, re), convolution(im, im))]
    mag = linear_power((centre+width)**2, (centre-width)**2, d)
    for k, v in enumerate(mag):
        gap[2*k] -= bound**2 * v
    return gap[0] > 0 and not hermite(gap, [1])


def solve_first_column_value(multiplier, rhs):
    """Constant coefficient of rhs / multiplier modulo u^length-1."""
    n = len(rhs)
    rows = [[multiplier[(i-j) % n] for j in range(n)] + [rhs[i]] for i in range(n)]
    for k in range(n):
        pivot = next((j for j in range(k, n) if rows[j][k]), None)
        if pivot is None:
            raise ArithmeticError("singular cyclic multiplier")
        rows[k], rows[pivot] = rows[pivot], rows[k]
        factor = rows[k][k]
        rows[k] = [v / factor for v in rows[k]]
        for j in range(n):
            if k != j and rows[j][k]:
                scale = rows[j][k]
                rows[j] = [v-scale*w for v, w in zip(rows[j], rows[k])]
    return rows[0][-1]


def centre_sum(poly, centre, width, length):
    """Rational roots-of-unity average of (x-c)^2 P'(x)/P(x)."""
    d = len(poly)-1
    divisor = [Q(0)] * length
    rhs = [Q(0)] * length
    for j, p in enumerate(reversed(poly)):
        for k, v in enumerate(linear_power(centre, width, j)):
            divisor[k % length] += p*v
        if j:
            for k, v in enumerate(linear_power(centre, width, j-1)):
                rhs[(k+2) % length] += p*j*v*width**2
    return solve_first_column_value(divisor, rhs)


def cluster(moments, errors, centre, half_width, tolerance, rank_cap=None, gap=None):
    """P8-POST. A null count means that this particular test was inconclusive."""
    y = [rational(v) for v in moments]
    eps = [rational(v) for v in errors]
    c, w, tol = map(rational, (centre, half_width, tolerance))
    if not y or len(y) != len(eps) or min(eps) < 0:
        raise ValueError("use paired nonempty data with nonnegative errors")
    if any(v + e < 0 or v - e > 1 for v, e in zip(y, eps)):
        raise ValueError("infeasible moment coordinate")
    if not 0 < 2*w < c <= 1 or tol <= 0:
        raise ValueError("require 0 < 2*half_width < centre <= 1 and positive tolerance")
    if rank_cap is not None and (type(rank_cap) is not int or rank_cap < 0):
        raise ValueError("invalid rank_cap")
    if gap is not None and rational(gap) <= 0:
        raise ValueError("gap must be positive")
    result = {"count": None, "mean_interval": None, "single_level": None,
              "rank_cap": rank_cap, "gap": None if gap is None else str(rational(gap))}
    error = radius(eps, c-w, rank_cap)
    if error is None:
        return result
    poly = determinant(y)
    theta = min(Q(1, 2), tol/(4*w))
    if not strictly_above(poly, c, w, error/theta):
        return result
    count = disk_count(poly, c, w/2)
    if count is None or count != disk_count(poly, c, 2*w):
        return result
    result["count"] = count
    if count:
        length = 2
        while 2 * len(y) * w / 2**(length-1) > tol/2:
            length += 1
        mean = c + centre_sum(poly, c, w, length) / count
        lo, hi = max(c-w, mean-tol/count), min(Q(1), c+w, mean+tol/count)
        if hi < lo:
            raise ValueError("certified bounds conflict, check the spectral hypotheses")
        result["mean_interval"] = [str(lo), str(hi)]
        if count == 1 or (gap is not None and rational(gap) >= 2*w):
            result["single_level"] = True
    return result


if __name__ == "__main__":
    try:
        print(json.dumps(cluster(**json.load(sys.stdin))))
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        sys.exit(f"invalid input: {exc}")
