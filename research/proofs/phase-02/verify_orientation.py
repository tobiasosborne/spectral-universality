"""Integer checks for P2-NINE. Run with Python 3.11+ and assertions enabled.

All permutations are images, on zero-based letters. There are no elliptic
function evaluations, discrete harmonic solvers or floating-point tolerances.
"""
from itertools import permutations


def compose(p, q):
    return tuple(p[i] for i in q)


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def cycles(p):
    unseen = set(range(len(p)))
    sizes = []
    while unseen:
        j = min(unseen)
        length = 0
        while j in unseen:
            unseen.remove(j)
            length += 1
            j = p[j]
        sizes.append(length)
    return tuple(sorted(sizes, reverse=True))


def connected(a, h):
    seen = {0}
    while True:
        new = seen | {a[i] for i in seen} | {h[i] for i in seen}
        if new == seen:
            return len(seen) == len(a)
        seen = new


def classify(a, h_type, b_type):
    """Count candidates, correct third passport, transitive, orbits, exceptions."""
    n = len(a)
    ai = inverse(a)
    central = [p for p in permutations(range(n)) if compose(p, a) == compose(a, p)]
    reversing = [p for p in permutations(range(n)) if compose(p, a) == compose(ai, p)]
    counts = [0] * 5
    exceptions = []
    for h in permutations(range(n)):
        if cycles(h) != h_type:
            continue
        counts[0] += 1
        if cycles(compose(ai, h)) != b_type:
            continue
        counts[1] += 1
        if not connected(a, h):
            continue
        counts[2] += 1
        if any(compose(p, compose(h, inverse(p))) < h for p in central):
            continue
        counts[3] += 1
        hi = inverse(h)
        if any(compose(p, h) == compose(hi, p) for p in reversing):
            continue
        counts[4] += 1
        # A bare odd interchange of B and C suffices in these four orbits.
        p = next(p for p in permutations(range(n))
                 if compose(p, a) == compose(h, p) and compose(p, h) == compose(a, p))
        exceptions.append((h, p))
    return counts, exceptions


def low_degrees():
    a6 = (1, 2, 3, 0, 5, 4)
    a8 = (1, 2, 3, 0, 5, 6, 7, 4)
    rows = (
        (a6, (4, 2), (4, 2), [90, 16, 16, 2, 2]),
        (a8, (4, 4), (4, 4), [1260, 116, 116, 6, 0]),
        (a8, (4, 4), (4, 2, 1, 1), [1260, 160, 160, 6, 2]),
        (a8, (4, 4), (2, 2, 2, 2), [1260, 13, 12, 2, 0]),
        (a8, (4, 2, 2), (4, 2, 2), [1260, 114, 112, 5, 0]),
    )
    for a, ht, bt, expected in rows:
        counts, exceptions = classify(a, ht, bt)
        assert counts == expected
        print(cycles(a), ht, bt, counts, exceptions)


def energy():
    n = 9
    a = (0, 2, 3, 5, 6, 1, 7, 8, 4)
    h = (2, 3, 6, 7, 0, 1, 4, 5, 8)
    assert connected(a, h)
    assert all(cycles(p) == (4, 4, 1) for p in (a, h, compose(inverse(a), h)))
    # An edge is labelled by its ket slot. The bra reads the permuted slots.
    faces = [(i, n + i, 2*n + i) for i in range(n)]
    faces += [(i, n + a[i], 2*n + h[i]) for i in range(n)]
    start = (0, 1, 0, 1, 0, 1, 0, 1, 2,
             3, 4, 4, 4, 5, 4, 5, 5, 5,
             6, 7, 6, 6, 8, 8, 6, 8, 8)
    end = start[n:] + start[:n]
    assert set(start) == set(range(n))
    forms = [{7: -1, 14: -1, 23: 1, 25: 1},
             {3: -1, 6: 1, 12: 1, 16: -1, 24: -1, 25: 1}]
    u, v = [[f.get(i, 0) for i in range(3*n)] for f in forms]
    twice_area = 0
    for j, face in enumerate(faces):
        p, q, r = face
        assert (end[p], end[q], end[r]) == (start[q], start[r], start[p])
        assert all(sum(f[i] for i in face) == 0 for f in (u, v))
        twice_area += (1 if j < n else -1) * (u[p]*v[q] - v[p]*u[q])
    assert twice_area == 2

    potentials = (
        (0, -7, 4, -1, -5, 3, -2, -6, 5,
         -1, -6, -3, -6, 2, -7, 2, -2, 4,
         -1, -6, -4, -4, 4, 0, 1, 4, 5,
         0, -6, -2, -5, 3, -1, -1, -1, 4),
        (0, -6, -3, -3, 0, -6, -6, -3, 0,
         -3, -4, 1, -3, -3, -2, -3, -7, -3,
         -3, -3, -3, -3, -2, 1, -7, -3, -4,
         -4, -3, -2, -7, 1, -3, -3, -3, -3),
    )

    def adjusted(f, p):
        # Values multiplied by 16, in the five edge groups of the proof.
        entries = []
        for i in range(3*n):
            entries.append(8*f[i] + p[n+i] - p[start[i]])
            entries.append(8*f[i] + p[end[i]] - p[n+i])
        for face in faces:
            for i in range(3):
                j, k, l = face[i:] + face[:i]
                entries.append(-8*f[l] + p[n+k] - p[n+j])
        return entries

    x = adjusted(u, potentials[0])
    y = adjusted(v, potentials[1])
    gram = []
    for lo, hi in [(0, 18), (18, 36), (36, 54), (54, 81), (81, 108)]:
        gram.append(tuple(sum(f[j]*g[j] for j in range(lo, hi))
                          for f, g in [(x, x), (x, y), (y, y)]))
    assert gram == [(51, 11, 180), (51, 11, 180), (54, 14, 180),
                    (56, 13, 180), (56, 13, 180)]
    a, b, c = map(sum, zip(*gram))
    det_num = a*c - b*b
    assert (a, b, c) == (268, 62, 900)
    assert det_num == 237356
    assert 5*(det_num - 3*256**2) < det_num  # eta < 1/5
    assert a*c < 500**2
    assert 10*b > b+500 and 2*(10*b+500-b) < 8*a and 5*a < 4*c
    print("twice intersection", twice_area, "Gram numerators", gram)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions check the certificate.")
    low_degrees()
    energy()
