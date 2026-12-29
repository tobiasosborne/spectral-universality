"""Exact finite constructions for the proposed Phase III claims.

All labels are zero-based. Words are three bra-to-ket permutation tuples.
In a normalized triple only a,b are independent, and c=(ab)^-1.
This module needs only the Python 3.11 standard library.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from math import factorial

Perm = tuple[int, ...]
Word = tuple[Perm, Perm, Perm]
Record = tuple[int, Perm, Perm]


def identity(n: int) -> Perm:
    return tuple(range(n))


def inverse(p: Perm) -> Perm:
    result = [-1] * len(p)
    for i, j in enumerate(p):
        if not 0 <= j < len(p) or result[j] != -1:
            raise ValueError("not a permutation")
        result[j] = i
    return tuple(result)


def compose(a: Perm, b: Perm) -> Perm:
    """Apply b first. Arguments are permutations on the same label set."""
    return tuple(a[j] for j in b)


def cycles(p: Perm) -> list[Perm]:
    seen = set()
    result = []
    for i in range(len(p)):
        if i not in seen:
            orbit = []
            j = i
            while j not in seen:
                orbit.append(j)
                seen.add(j)
                j = p[j]
            result.append(tuple(orbit))
    return result


@dataclass(frozen=True)
class Cover:
    """Oriented cover over the three ordered values. See P3-TRIPLE."""

    a: Perm
    b: Perm

    def __post_init__(self):
        if not self.a or len(self.a) != len(self.b):
            raise ValueError("positive common degree required")
        inverse(self.a)
        inverse(self.b)

    @classmethod
    def from_word(cls, word: Word) -> Cover:
        s, t, u = word
        if not len(s) == len(t) == len(u):
            raise ValueError("arc degrees must agree")
        inverse(u)
        return cls(compose(inverse(s), t), compose(inverse(t), u))

    @property
    def n(self) -> int:
        return len(self.a)

    @property
    def c(self) -> Perm:
        return inverse(compose(self.a, self.b))

    def word(self) -> Word:
        return identity(self.n), self.a, compose(self.a, self.b)

    def reflection(self) -> Cover:
        return Cover.from_word(tuple(inverse(p) for p in self.word()))

    def passport(self) -> tuple[Counter, ...]:
        """Counts of cycle lengths at 0,1,infinity respectively."""
        return tuple(Counter(map(len, cycles(p))) for p in (self.a, self.b, self.c))

    def _order(self, root: int) -> list[int]:
        queue = [root]
        seen = {root}
        for i in queue:
            for j in (self.a[i], self.b[i]):
                if j not in seen:
                    queue.append(j)
                    seen.add(j)
        return queue

    def components(self) -> list[list[int]]:
        seen = set()
        result = []
        for i in range(self.n):
            if i not in seen:
                component = self._order(i)
                seen.update(component)
                result.append(component)
        return result

    def genus(self) -> int:
        if len(self._order(0)) != self.n:
            raise ValueError("genus requires a connected cover")
        return 1 + (self.n - sum(sum(row.values()) for row in self.passport())) // 2

    def rooted(self, root: int) -> Record:
        """Canonical record of the connected component rooted at this sheet."""
        if not 0 <= root < self.n:
            raise ValueError("invalid root")
        order = self._order(root)
        label = {j: i for i, j in enumerate(order)}
        a = tuple(label[self.a[i]] for i in order)
        b = tuple(label[self.b[i]] for i in order)
        return len(order), a, b

    def classify(self) -> tuple[tuple[Record, ...], int]:
        """Canonical multiset and deck order. Quadratic on connected covers."""
        copies = Counter()
        decks = 1
        for component in self.components():
            best = None
            count = 0
            for i in component:
                rec = self.rooted(i)
                if best is None or rec < best:
                    best, count = rec, 1
                elif rec == best:
                    count += 1
            copies[best] += 1
            decks *= count
        for count in copies.values():
            decks *= factorial(count)
        return tuple(sorted(copies.elements())), decks

    def canonical_word(self) -> Word:
        records, _ = self.classify()
        a, b = [], []
        for _, u, v in records:
            offset = len(a)
            a.extend(i + offset for i in u)
            b.extend(i + offset for i in v)
        return Cover(tuple(a), tuple(b)).word()

    def lift(self, alpha: tuple[Perm, ...], beta: tuple[Perm, ...],
             unramified: bool = True) -> Cover:
        """P3-LIFT. Label (i,t) by m*i+t. Components need not be connected."""
        if len(alpha) != self.n or len(beta) != self.n or not alpha[0]:
            raise ValueError("one permutation per base sheet for each generator")
        m = len(alpha[0])

        def expand(p, action):
            result = []
            for j, perm in zip(p, action):
                if len(perm) != m:
                    raise ValueError("unequal fibre degrees")
                inverse(perm)
                result.extend(m * j + v for v in perm)
            return tuple(result)

        top = Cover(expand(self.a, alpha), expand(self.b, beta))
        if unramified:
            for old, new in zip(self.passport(), top.passport()):
                if {k: m*v for k, v in old.items()} != new:
                    raise ValueError("branched intermediate projection")
        return top

    def projections_to(self, base: Cover) -> list[Perm]:
        """Equivariant maps to a connected base. Both sources must be connected.

        Each result is a list of base images, not generally a permutation.
        Compare passports or use returns separately to test ramification.
        """
        if len(self._order(0)) != self.n or len(base._order(0)) != base.n:
            raise ValueError("connected covers required")
        if self.n % base.n:
            return []
        result = []
        for root in range(base.n):
            labels = {0: root}
            queue = [0]
            valid = True
            for i in queue:
                for p, q in ((self.a, base.a), (self.b, base.b)):
                    j, v = p[i], q[labels[i]]
                    if j not in labels:
                        labels[j] = v
                        queue.append(j)
                    elif labels[j] != v:
                        valid = False
                        break
                if not valid:
                    break
            if valid:
                result.append(tuple(labels[i] for i in range(self.n)))
        return result


@dataclass(frozen=True)
class Periods:
    """Ordered basis (d, b+a*tau0). The offset b may retain full turns."""

    d: int
    b: int
    a: int

    def __post_init__(self):
        if self.d <= 0 or self.a <= 0:
            raise ValueError("positive periods required")

    @property
    def m(self) -> int:
        return self.d * self.a

    def label(self, x, y):
        quotient, residue = divmod(y, self.a)
        return self.d * residue + (x - self.b * quotient) % self.d

    def coordinates(self, label):
        return label % self.d, label // self.d

    def sublattice(self, other: Periods) -> Periods:
        """Columns of other in this basis, reduced to Hermite form."""
        d = self.d * other.d
        b = self.d * other.b + self.b * other.a
        return Periods(d, b % d, self.a * other.a)

    def cover(self, q: int = 4) -> Cover:
        """P3-TORUS (1). tau0=i when q=4, and exp(pi*i/3) otherwise."""
        sixth = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
        if q == 4:
            shifts = ((1, 0), (0, 1), (-1, 0), (0, -1))
        elif q in (3, 6):
            shifts = sixth[::6//q]
        else:
            raise ValueError("q must be 3, 4 or 6")
        j = 2 if q == 6 else 1
        a, b = [], []
        for u in range(self.m):
            x, y = self.coordinates(u)
            for k, (dx, dy) in enumerate(shifts):
                a.append(q*u + (k+1) % q)
                b.append(q*self.label(x+dx, y+dy) + (k+j) % q)
        return Cover(tuple(a), tuple(b))


def sublattices(m: int):
    """All Hecke summands with their multiplicities before dividing by m."""
    if m < 1:
        raise ValueError("positive index required")
    for d in range(1, m+1):
        if m % d == 0:
            for b in range(d):
                yield Periods(d, b, m//d)


def recover_periods(f: Cover, q: int = 4, root: int = 0) -> Periods:
    """Invert the torus construction at a chosen root, modulo full turns."""
    orders = {4: (4, 4, 2), 6: (6, 3, 2), 3: (3, 3, 3)}
    if q not in orders or not 0 <= root < f.n or len(f._order(root)) != f.n:
        raise ValueError("bad signature, root or disconnected cover")
    if any(set(row) != {e} for e, row in zip(orders[q], f.passport())):
        raise ValueError("wrong passport")
    # Right multiplication reverses order. x=T*R^(-j), y=R*x*R^(-1).
    inv = inverse(f.a)
    x = compose(inv, f.b)
    if q == 6:
        x = compose(inv, x)
    y = compose(inv, compose(x, f.a))
    # For q=3, lambda=exp(2*pi*i/3)=tau0-1.
    if q == 3:
        y = compose(x, y)
    orbit = {root: 0}
    i = x[root]
    while i != root:
        orbit[i] = len(orbit)
        i = x[i]
    d = len(orbit)
    i = y[root]
    a = 1
    while i not in orbit:
        i = y[i]
        a += 1
    return Periods(d, (-orbit[i]) % d, a)


def mesh_passport(d: int, g: int, M: int, pad: int = 0):
    """P3-NET (2), allowing extra idle sheets."""
    if M < 2 or M % 2 or d < 1 or g < 0 or pad < 0:
        raise ValueError("invalid mesh parameters")
    l = d * (M//2)**2
    R = 2*d + 2*g - 2
    if R > l:
        raise ValueError("impossible number of simple points")
    return (Counter({1: 2*d + pad, 2: d, 4: l-d}),
            Counter({1: pad, 4: l}),
            Counter({1: pad, 2: 2*l - 2*R, 4: R}))


def division(periods: Periods) -> Cover:
    """Square quotient of multiplication with ideal lattice periods.

    The unit coordinate is the positive edge from black to white.
    Rotation of its direction back to +1 multiplies the black label by -i.
    """
    for x, y in ((periods.d, 0), (periods.b, periods.a)):
        if periods.label(-y, x) != 0:
            raise ValueError("the lattice must be invariant under i")
    a, b = [], []
    for i in range(periods.m):
        x, y = periods.coordinates(i)
        a.append(periods.label(y, -x))
        b.append(periods.label(y, -x-1))
    return Cover(tuple(a), tuple(b))


def _edge(p: tuple[int, int], q: tuple[int, int], M: int) -> int:
    """P3-SPHERE step 1 in w coordinates. Return the quotient edge label."""
    if sum(p) % 2:
        p, q = q, p
    x, y = p
    dx, dy = q[0] - x, q[1] - y
    if dx*dx + dy*dy != 1:
        raise ValueError("expected neighbouring grid points")
    # Rotate the black vertex by the inverse edge direction, then divide by 1-i.
    u, v = x*dx + y*dy, y*dx - x*dy
    return ((u-v)//2) % M + M * (((u+v)//2) % M)


def _patch(origin, M):
    x, y = origin

    def vertex(i, j):
        return x+i, y+j

    return (_edge(vertex(1, 0), vertex(1, 1), M),
            _edge(vertex(2, 1), vertex(3, 1), M),
            _edge(vertex(1, 1), vertex(2, 1), M))


def edge_lift(base: Cover, d: int, labels: dict[int, Perm]) -> Cover:
    """Transport d labels from black to white on each oriented dessin edge.

    Missing edge labels are the identity. The projection of (i,h) is i.
    The intermediate map can branch only in face interiors. P3-GRAPH.
    """
    if d < 1:
        raise ValueError("positive fibre degree required")
    neutral = identity(d)
    back = {}
    for i, p in labels.items():
        if not 0 <= i < base.n or len(p) != d:
            raise ValueError("invalid edge or fibre degree")
        back[i] = inverse(p)
    a, b = [], []
    for i, j in enumerate(base.b):
        white = compose(back.get(j, neutral), labels.get(i, neutral))
        a.extend(range(d * base.a[i], d * (base.a[i]+1)))
        b.extend(d * j + h for h in white)
    return Cover(tuple(a), tuple(b))


def mesh_cover(d: int, M: int, labels: dict[int, Perm]) -> Cover:
    """P3-NET certificate input on the division grid, with simple branching.

    To construct an approximation, the transports must come from the
    specified source presentation. An arbitrary choice gives a new curve.
    """
    if M < 2 or M % 2:
        raise ValueError("positive even mesh required")
    top = edge_lift(division(Periods(M, 0, M)), d, labels)
    if top.passport() != mesh_passport(d, top.genus(), M):
        raise ValueError("expected only simple branching in face interiors")
    return top


def _matching(d: int, start: int, pairs: int) -> Perm:
    p = list(range(d))
    for j in range(start, start+2*pairs, 2):
        p[j], p[j+1] = p[j+1], p[j]
    return tuple(p)


def example_mesh(d: int, g: int, M: int) -> Cover:
    """Explicit positive or zero genus example in the common passport.

    Four pairwise face-disjoint slits add simple points with involutions.
    This constructs one curve. It does not approximate a supplied target.
    """
    if M < 8 or M % 2 or not 0 <= g < d:
        raise ValueError("need even M >= 8 and 0 <= g < d")
    slits = (((2, 0), (2, 1)), ((4, 0), (4, 1)),
             ((0, 2), (1, 2)), ((0, 4), (1, 4)))
    labels = {}
    for (p, q), start, pairs in zip(slits, (0, 1, 0, 1),
                                     (d//2, (d-1)//2, min(d//2, g), max(g-d//2, 0))):
        if pairs:
            labels[_edge(p, q, M)] = _matching(d, start, pairs)
    f = mesh_cover(d, M, labels)
    if f.genus() != g:
        raise ArithmeticError("slit construction produced the wrong genus")
    return f


def _replace(a, b, first, second, chord, left_black):
    """Replace two internal edges by leaves, with a parallel edge at the chord."""
    extra = len(a)
    for perm, old, before in ((a if left_black else b, first, True),
                              (b if left_black else a, second, False)):
        # Detach the end losing an incidence. Both rotations have bounded order.
        prev = old
        while perm[prev] != old:
            prev = perm[prev]
        perm[prev] = perm[old]
        perm[old] = old
        after = chord
        if before:
            while perm[after] != chord:
                after = perm[after]
        perm.append(perm[after])
        perm[after] = extra


def sphere_normalizer(d: int, g: int, M: int) -> Cover:
    """P3-SPHERE steps 1-4. Degree d*M*M+g on a connected sphere."""
    s = (M-1)//7
    if M < 8 or M % 2 or d < 1 or g < 0 or d*s*s < g:
        raise ValueError("need even M >= 8 and d*floor((M-1)/7)^2 >= g >= 0")
    patches = []
    for i in range((g+d-1)//d):
        x, y = 1 + 4*(i % s), 1 + 3*(i//s)
        e1, e2, chord = _patch((x, y), M)
        patches.append((e1, e2, chord, (x+y) % 2 == 0))
    sphere = example_mesh(d, 0, M)
    a, b = list(sphere.a), list(sphere.b)
    for i in range(g):
        j, h = divmod(i, d)
        u, v, w, left_black = patches[j]
        _replace(a, b, d*u+h, d*v+h, d*w+h, left_black)
    result = Cover(tuple(a), tuple(b))
    if result.passport() != mesh_passport(d, g, M, pad=g) or result.genus() != 0:
        raise ArithmeticError("sphere construction failed its passport or genus test")
    return result


def small_spheres() -> tuple[Cover, Cover, Cover]:
    """The three fixed probes in P3-SPHERE step 6."""
    first = division(Periods(2, 0, 2))
    second = division(Periods(4, 2, 2))
    return first, second, edge_lift(first, 2, {1: (1, 0)})
