"""Tests for Phase VIII's rational a posteriori cluster certificate."""
from fractions import Fraction as Q
import unittest

from cluster import cluster, disk_count, strictly_above, centre_sum
from certify import determinant


def moments(p, order):
    return [sum(x**k for x in p) for k in range(1, order + 1)]


class ClusterTests(unittest.TestCase):
    def test_exact_disks(self):
        p = [Q(1, 2), Q(1, 4), Q(1, 4)]
        poly = determinant(moments(p, 3))
        self.assertEqual(disk_count(poly, Q(1, 4), Q(1, 16)), 2)
        self.assertEqual(disk_count(poly, Q(1, 2), Q(1, 16)), 1)
        self.assertIsNone(disk_count(poly, Q(1, 2), Q(1, 4)))
        self.assertIsNone(disk_count(poly, Q(1, 4), Q(1, 4)))
        self.assertFalse(strictly_above(poly, Q(1, 2), Q(1, 4), Q(0)))
        self.assertFalse(strictly_above(poly, Q(1, 4), Q(1, 4), Q(0)))

    def test_noisy_mean(self):
        p = [Q(1, 2), Q(1, 4), Q(1, 4)]
        y = moments(p, 3)
        y[-1] += Q(1, 10**10)
        args = (y, [0, 0, "1/10000000000"], "13/50", "1/16", "1/10000")
        out = cluster(*args, rank_cap=3, gap="1/5")
        self.assertEqual(out["count"], 2)
        self.assertTrue(out["single_level"])
        lo, hi = map(Q, out["mean_interval"])
        self.assertTrue(lo <= Q(1, 4) <= hi)
        self.assertLessEqual(hi-lo, Q(1, 10000))
        self.assertIsNone(cluster(*args, rank_cap=3)["single_level"])
        self.assertIsNone(cluster(*args)["count"])

    def test_split_pair_and_nonzero_offset(self):
        p = [Q(49, 100), Q(26, 100), Q(25, 100)]
        y = moments(p, 3)
        out = cluster(y, [0]*3, "13/50", "3/50", "1/10000", rank_cap=3)
        self.assertEqual(out["count"], 2)
        self.assertIsNone(out["single_level"])
        lo, hi = map(Q, out["mean_interval"])
        self.assertTrue(lo <= Q(51, 200) <= hi)
        got = centre_sum(determinant(y), Q(13, 50), Q(3, 50), 8)
        self.assertLess(abs(got+Q(1, 100)), Q(1, 100000))

    def test_empty_window(self):
        result = cluster(["1/2"], [0], "1/4", "1/32", "1/20", rank_cap=1)
        self.assertEqual(result["count"], 0)
        self.assertIsNone(result["mean_interval"])


if __name__ == "__main__":
    unittest.main()
