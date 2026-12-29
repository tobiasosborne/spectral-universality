"""Exact integer contractions for P2-T and P2-UNIFORM, Python 3.11+.

This independent consistency check uses Gaussian integer pairs. A raw
degree-n value for the unit vector is the displayed Gaussian integer
divided by the squared norm of the eight-entry input raised to n.
"""

from itertools import product

ZERO = (0, 0)
BITS = (0, 1)


def conjugate(x):
    return x[0], -x[1]


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def multiply(x, y):
    a, b = x
    c, d = y
    return a*c - b*d, a*d + b*c


def dot(x, y):
    result = ZERO
    for a, b in zip(x, y, strict=True):
        result = add(result, multiply(a, conjugate(b)))
    return result


def contract(nodes):
    """Eliminate all common bits of two tensors at once, using exact products."""
    nodes = [(tuple(labels), values) for labels, values in nodes]
    assert all(len(set(labels)) == len(labels) for labels, _ in nodes)
    legs = [j for labels, _ in nodes for j in labels]
    assert all(legs.count(j) == 2 for j in set(legs))
    while len(nodes) > 1:
        sets = [set(labels) for labels, _ in nodes]
        _, _, i, j = min(
            (len(left ^ right), len(left | right), i, j)
            for i, left in enumerate(sets) for j, right in enumerate(sets[:i])
        )
        front, f = nodes.pop(i)
        back, g = nodes.pop(j)
        keys = front + tuple(k for k in back if k not in front)
        out = tuple(k for k in keys if k not in sets[i] & sets[j])
        ix = tuple(keys.index(k) for k in back)
        iy = tuple(keys.index(k) for k in out)
        table = {}
        for state in product(BITS, repeat=len(keys)):
            value = multiply(f[state[:len(front)]], g[tuple(state[k] for k in ix)])
            target = tuple(state[k] for k in iy)
            table[target] = add(table.get(target, ZERO), value)
        nodes.append((out, table))
    labels, values = nodes[0]
    assert not labels
    return values[()]


def direct(psi, d, a, b):
    """Literal bra-to-ket spin contraction, with HNF sheet reduction."""
    bra = {k: conjugate(z) for k, z in psi.items()}

    def slot(x, y, k, region):
        turns, y = divmod(y, a)
        x = (x - b*turns) % d
        return x, y, k % 4, region

    nodes = []
    for x, y, k in product(range(d), range(a), range(4)):
        nodes.append(([slot(x, y, k, r) for r in range(3)], psi))
        dx, dy = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]
        nodes.append(([slot(x, y, k, 0), slot(x, y, k+1, 1),
                       slot(x+dx, y+dy, k+2, 2)], bra))
    return contract(nodes)


def local_factors(psi):
    """Build the row factors independently via their two Gram expressions."""
    four = list(product(BITS, repeat=4))
    f = {(i, j, x, y): dot([psi[p, i, x] for p in BITS],
                            [psi[p, j, y] for p in BITS]) for i, j, x, y in four}
    v = {(i, j, p, q): dot([psi[p, i, x] for x in BITS],
                            [psi[q, j, x] for x in BITS]) for i, j, p, q in four}

    def vector(tensor, i, j):
        return [tensor[i, j, x, y] for x, y in product(BITS, repeat=2)]

    kernel = {}
    for i, l, j, k in four:
        value = dot(vector(v, i, l), vector(v, j, k))
        assert value == dot(vector(f, i, j), vector(f, l, k))
        kernel[i, l, j, k] = value
    return f, {k: conjugate(z) for k, z in f.items()}, kernel


def rows(psi, d, a, b):
    """Trace the positive kernel in (5) with right shift to power b."""
    f, adjoint, kernel = local_factors(psi)
    nodes = []
    for y, x in product(range(a), range(d)):
        i, j, k, l, bottom0, bottom1 = [(y, x, r) for r in range(6)]
        right = (x + 1) % d
        top = ((y+1, x) if y+1 < a else (0, (x-b) % d))
        nodes.append(((i, l, bottom0, bottom1), adjoint))
        nodes.append(((j, k, top+(4,), top+(5,)), f))
        nodes.append(((i, (y, right, 3), j, (y, right, 2)), kernel))
    return contract(nodes)


def main():
    data = ((1, 0), (0, 1), (1, 1), (2, 0),
            (0, 2), (0, -1), (-1, 1), (-1, 0))
    psi = dict(zip(product(BITS, repeat=3), data, strict=True))
    print("squared norm", dot(data, data)[0])
    for d, a, b in [(1, 1, 0), (2, 1, 1), (2, 2, 0),
                    (3, 1, 1), (4, 1, 2), (5, 1, 2), (3, 2, 1)]:
        value = direct(psi, d, a, b)
        if (d, a, b) in {(5, 1, 2), (3, 2, 1)}:
            assert value[1] != 0
        assert rows(psi, d, a, b) == value
        assert rows(psi, d, a, -b) == conjugate(value)
        print((d, a, b), value)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions check the contractions.")
    main()
