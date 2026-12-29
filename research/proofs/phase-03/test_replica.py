"""Exact small checks of the Phase III constructors, independent of the DAG."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import factorial, gcd
import unittest

from replica import (Cover, Periods, compose, division, edge_lift, example_mesh,
                     identity, inverse, mesh_cover, recover_periods, small_spheres,
                     sphere_normalizer, sublattices)


class OrientedWords(unittest.TestCase):
    def test_all_pairs_through_four(self):
        for n in range(1, 5):
            perms = list(permutations(range(n)))
            classes = Counter()
            orders = {}
            for a, b in product(perms, repeat=2):
                f = Cover(a, b)
                key, decks = f.classify()
                classes[key] += 1
                orders[key] = decks
                self.assertEqual(Cover.from_word(f.word()), f)
                self.assertEqual(compose(a, compose(b, f.c)), identity(n))
                self.assertEqual(f.reflection().reflection(), f)
                self.assertEqual(f.reflection().passport(), f.passport())
                self.assertEqual(decks, sum(compose(t, a) == compose(a, t)
                                            and compose(t, b) == compose(b, t)
                                            for t in perms))
                self.assertEqual(Cover.from_word(f.canonical_word()).classify(),
                                 (key, decks))
            for key, size in classes.items():
                self.assertEqual(orders[key]*size, factorial(n))

    def test_independent_labels(self):
        f = Periods(5, 1, 1).cover()
        u = tuple(reversed(range(f.n)))
        v = tuple((3*i+1) % f.n for i in range(f.n))
        word = tuple(compose(u, compose(p, inverse(v))) for p in f.word())
        self.assertEqual(Cover.from_word(word).classify(), f.classify())
        with self.assertRaises(ValueError):
            Cover.from_word(((0, 0), (0, 1), (0, 1)))
        with self.assertRaises(ValueError):
            Cover((0, 1), (0, 1)).genus()

    def test_intermediate_branching(self):
        sphere = Cover((0,), (0,))
        swap = ((1, 0),)
        neutral = ((0, 1),)
        with self.assertRaises(ValueError):
            sphere.lift(swap, neutral)
        branched = sphere.lift(swap, neutral, unramified=False)
        self.assertEqual(branched.genus(), 0)
        self.assertEqual(branched.projections_to(sphere), [(0, 0)])
        self.assertEqual(sphere.lift(neutral, neutral).classify()[1], 2)


class Torus(unittest.TestCase):
    def test_all_three_rows(self):
        for q, orders in [(4, (4, 4, 2)), (6, (6, 3, 2)), (3, (3, 3, 3))]:
            base = Periods(1, 0, 1).cover(q)
            for m in range(1, 11):
                classes = defaultdict(list)
                for lattice in sublattices(m):
                    f = lattice.cover(q)
                    self.assertEqual(f.genus(), 1)
                    self.assertEqual(f.passport(), tuple(Counter({e: q*m//e})
                                                          for e in orders))
                    self.assertEqual(len(f.projections_to(base)), q)
                    self.assertEqual(recover_periods(f, q), lattice)
                    self.assertEqual(recover_periods(f.reflection(), q).m, m)
                    key, decks = f.classify()
                    self.assertEqual(decks, len(f.projections_to(f)))
                    classes[key].append(decks)
                for deck_orders in classes.values():
                    self.assertEqual(set(deck_orders), {m*q//len(deck_orders)})

    def test_dated_signed_skew(self):
        for m in range(1, 9):
            for s in (-2, -1, 0, 1, 2):
                f = Periods(m, -s, 1).cover()
                A, B, C = f.word()
                delta = (1, s, -1, -s)
                self.assertEqual(A, identity(4*m))
                for i in A:
                    j, k = divmod(i, 4)
                    self.assertEqual(B[i], 4*j+(k+1) % 4)
                    self.assertEqual(C[i], 4*((j+delta[k]) % m)+(k+2) % 4)
                opposite = Periods(m, s, 1).cover()
                self.assertEqual(f.reflection().classify(), opposite.classify())

    def test_hecke_flag_counts(self):
        for m, k in product(range(1, 13), repeat=2):
            flags = Counter(a.sublattice(b)
                            for a in sublattices(m) for b in sublattices(k))
            expected = {}
            for L in sublattices(m*k):
                h = gcd(L.d, L.b, L.a, m, k)
                expected[L] = sum(r for r in range(1, h+1) if h % r == 0)
            self.assertEqual(flags, expected)


class Mesh(unittest.TestCase):
    def test_actual_spheres_and_slits(self):
        for M in (8, 10, 16):
            for d in range(1, 6):
                for g in range(d):
                    f = example_mesh(d, g, M)
                    b = sphere_normalizer(d, g, M)
                    self.assertEqual((f.genus(), b.genus()), (g, 0))
                    self.assertEqual((f.n, b.n), (d*M*M, d*M*M+g))
                    self.assertEqual(f.passport()[2][4], 2*d + 2*g - 2)
                    for x, y in zip(f.passport(), b.passport()):
                        self.assertEqual(y, x + Counter({1: g}))
                    self.assertEqual(Cover.from_word(b.word()), b)
        self.assertEqual(sphere_normalizer(3, 10, 16).n, 778)
        with self.assertRaises(ValueError):
            sphere_normalizer(1, 2, 8)

    def test_three_small_controls(self):
        p, q, r = small_spheres()
        self.assertEqual([x.n for x in (p, q, r)], [4, 8, 8])
        self.assertEqual([x.genus() for x in (p, q, r)], [0]*3)
        f = example_mesh(3, 2, 8)
        l = f.n//4
        powers = (2-2*f.genus()-l, l-3, 3+f.genus()-1)
        for j in range(3):
            for e in (2, 4):
                exponent = sum(t*x.passport()[j][e]
                               for t, x in zip(powers, (p, q, r)))
                self.assertEqual(exponent, f.passport()[j][e])

    def test_face_boundaries(self):
        f = division(Periods(2, 0, 2))
        # Edge 0 meets the same face twice, edge 1 meets distinct faces.
        self.assertEqual(len(edge_lift(f, 2, {0: (1, 0)}).components()), 2)
        self.assertEqual(mesh_cover(2, 2, {1: (1, 0)}).genus(), 0)
        with self.assertRaises(ValueError):
            mesh_cover(3, 8, {1: (1, 2, 0)})
        with self.assertRaises(ValueError):
            division(Periods(3, 0, 1))


if __name__ == "__main__":
    unittest.main()
