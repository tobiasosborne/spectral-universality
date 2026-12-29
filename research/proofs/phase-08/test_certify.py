"""Exact tests local to Phase VIII. Run with the sibling certify.py in place."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
import unittest

from certify import certify, hermite, right_count, signature


def moments(p, order):
    return [sum(x**k for x in p) for k in range(1, order + 1)]


class CertificateTests(unittest.TestCase):
    def test_trace_form(self):
        # x^2(x-1)(x+1)(x^2+1) has three distinct real roots.
        f = [0, 0, -1, 0, 0, 0, 1]
        self.assertEqual(hermite(f, [1]), 3)
        self.assertEqual(hermite(f, [0, 1]), 0)
        self.assertEqual(hermite(f, [0, 0, 1]), 2)
        self.assertEqual(signature([[Q(0), Q(1)], [Q(1), Q(0)]]), 0)

    def test_small_spectra(self):
        for rank in range(1, 5):
            for entries in combinations_with_replacement(range(1, 7), rank):
                if sum(entries) > 6:
                    continue
                p = [Q(x, 6) for x in entries]
                data = moments(p, rank)
                for k in range(1, 7):
                    t = Q(k, 6)
                    expected = None if t in p else sum(x > t for x in p)
                    result = certify(data, [0] * rank, t, rank)
                    self.assertEqual(result["count"], expected, (p, t))

    def test_noisy_and_ambiguous(self):
        self.assertEqual(certify([1, "5/8"], [0, "1/1000"], "1/2", 2)["count"], 1)
        self.assertIsNone(certify([1, "5/8"], [0, "1/8"], "1/2", 2)["count"])
        self.assertIsNone(certify([1], [0], "1/5")["count"])

    def test_infinite_geometric(self):
        # p_j=2^-j, j>=1. No rank cap.
        data = [Q(1, 2**k - 1) for k in range(1, 14)]
        result = certify(data, [0] * len(data), "3/8")
        self.assertEqual(result["count"], 1)

    def test_half_plane_complex_zeros(self):
        # x^2-x+1 has no real roots but both have real part 1/2.
        for t, count in [(Q(1, 4), 2), (Q(1, 2), None), (Q(3, 4), 0)]:
            self.assertEqual(right_count([Q(1), Q(-1), Q(1)], t, Q(0)), count)

    def test_bad_inputs(self):
        for args in [([], [], 1), ([1], [-1], 1), ([1], [0], 0), ([1], [0], 1, -1),
                     ([1], [0], 0.5), ([True], [0], 1), ([2], [0], 1)]:
            with self.assertRaises((ValueError, TypeError)):
                certify(*args)


if __name__ == "__main__":
    unittest.main()
