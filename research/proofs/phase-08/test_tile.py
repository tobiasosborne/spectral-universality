"""Compare the Phase VIII compiler to Phase III's independent cover calculus."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys
import unittest

from tile import cylinder_word, tile_word

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "phase-03"))
from replica import Cover, Periods


def adjoint(edges):
    reflected = [None] * len(edges)
    for output, (target, length, twist) in enumerate(edges):
        reflected[target] = (output, length, -twist)
    return reflected


class TileTests(unittest.TestCase):
    def cover(self, mesh, edges, collar=1):
        word = tile_word(mesh, edges, collar)
        cover = Cover.from_word(word)
        vertices = len(edges)//2
        m = mesh**2 * (4 * collar * vertices + sum(e[1] for e in edges))
        self.assertEqual(cover.n, 4*m)
        self.assertEqual(cover.passport(),
                        (Counter({4: m}), Counter({4: m}),
                         Counter({2: 2*m-4*vertices, 4: 2*vertices})))
        return cover

    def test_signed_hnf(self):
        for d, length, twist in ((2, 1, 0), (4, 1, 1), (4, 2, -1), (6, 1, 2)):
            got = Cover.from_word(cylinder_word(d, length, twist))
            expected = Periods(d, twist, d*length).cover()
            self.assertEqual(got.classify(), expected.classify())
        plus = Cover.from_word(cylinder_word(4, 2, 1))
        minus = Cover.from_word(cylinder_word(4, 2, -1))
        self.assertNotEqual(plus.classify(), minus.classify())

    def test_two_vertices(self):
        for perm in permutations(range(4)):
            edges = [(p, i % 2, i-2) for i, p in enumerate(perm)]
            cover = self.cover(2, edges)
            if set(perm[:2]) == {0, 1}:
                self.assertEqual(len(cover.components()), 2)
            else:
                self.assertEqual(cover.genus(), 3)

    def test_full_turn_and_adjoint(self):
        edges = [(1, 1, 1), (0, 2, -1)]
        cover = self.cover(4, edges)
        self.assertEqual(cover.genus(), 2)
        shifted = self.cover(4, [(1, 1, -3), (0, 2, 7)])
        self.assertEqual(cover, shifted)
        reflected = self.cover(4, adjoint(edges))
        self.assertEqual(reflected.classify(), cover.reflection().classify())

    def test_double_and_matched_ports(self):
        cover = self.cover(2, [(2, 0, 0), (3, 0, 0), (0, 0, 0), (1, 0, 0)])
        self.assertEqual(cover.genus(), 3)
        self.assertEqual(cover.classify(), cover.reflection().classify())
        cover = self.cover(2, [(0, 0, 0), (1, 1, 0)], collar=2)
        self.assertEqual(cover.genus(), 2)

    def test_asymmetric_adjoint(self):
        edges = [(2, 1, 1), (0, 0, 2), (3, 0, -1), (1, 1, 0)]
        cover = self.cover(4, edges)
        reflected = self.cover(4, adjoint(edges))
        self.assertEqual(reflected.classify(), cover.reflection().classify())

    def test_bad_inputs(self):
        for mesh, edges in [(1, []), (2, []), (2, [(0, 0, 0)]),
                            (2, [(0, 1, 0), (0, 1, 0)]),
                            (2, [(1, -1, 1), (0, 0, 0)]),
                            (2, [(True, 1, 0), (0, 1, 0)])]:
            with self.assertRaises((ValueError, TypeError)):
                tile_word(mesh, edges)


if __name__ == "__main__":
    unittest.main()
