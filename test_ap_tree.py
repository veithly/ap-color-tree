import itertools
import json
import random
import unittest
from ap_tree import solve, verify


def brute(v):
    edges = [(i,j,k) for i,j,k in itertools.combinations(range(len(v)),3)
             if v[i]+v[k] == 2*v[j]]
    return any(all(not (c[i] == c[j] == c[k]) for i,j,k in edges)
               for c in itertools.product(range(2), repeat=len(v)))


class Test(unittest.TestCase):
    def test_all_subsets(self):
        for m in range(1024):
            v = [i-5 for i in range(10) if m >> i & 1]
            cert = json.loads(json.dumps(solve(v)))
            self.assertTrue(verify(v, cert))
            self.assertEqual("colors" in cert, brute(v))

    def test_random(self):
        r = random.Random(75)
        for _ in range(180):
            v = sorted(r.sample(range(-17,18), r.randrange(12)))
            c = solve(v[::-1] + v)
            self.assertTrue(verify(v, c))
            self.assertEqual("colors" in c, brute(v))

    def test_affine(self):
        for d in (1, -1, 10**100+1):
            for k in (8,9,21):
                v = [d*i-10**120 for i in range(k)]
                cert = solve(v)
                self.assertTrue(verify(v,cert))
                self.assertEqual("colors" in cert, k < 9)

    def test_corruption(self):
        bad = [{"colors":[1]*9},{"colors":[0,0]}, {"root":0,"tree":None},
               {"root":0,"tree":[0,None,None]}, {"root":True,"tree":None},
               {"root":0,"tree":[-1,None,None]}, None, {}]
        for c in bad:
            self.assertFalse(verify(range(9), c))

    def test_domain(self):
        with self.assertRaises(TypeError):
            solve([True, 2])
        with self.assertRaises(TypeError):
            verify([1.5], {"colors":[1]})
