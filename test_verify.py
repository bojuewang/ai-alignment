import json
import unittest
from pathlib import Path

from sweep import encode, run
from verify import BudgetError, LIMIT, integer, presentation, verdict


class Tests(unittest.TestCase):
    def setUp(self):
        examples = Path(__file__).parent / "examples"
        self.task = presentation((examples / "task.json").read_bytes())
        self.proof = json.loads((examples / "proof.json").read_bytes())

    def test_example(self):
        self.assertEqual(verdict(self.task, encode(self.proof)), "accept")
        for change in [dict(free_rank=True), dict(torsion=[4]), dict(D=[[2]]),
                       dict(V=[[1, -2], [0, 2]]), dict(n=2), dict(U=[[False]])]:
            self.assertEqual(verdict(self.task, encode(self.proof | change)), "reject")

    def test_empty(self):
        for n, rows, u, v in [(0, [], [], []), (1, [], [], [[1]]), (0, [[]], [[1]], [])]:
            task = presentation(encode(dict(n=n, relators=rows)))
            proof = dict(U=u, V=v, D=rows, free_rank=n, torsion=[])
            self.assertEqual(verdict(task, encode(proof)), "accept")

    def test_invalid_words(self):
        for letter in (0, -3, True, 1.5):
            with self.assertRaises(ValueError):
                presentation(encode(dict(n=2, relators=[[letter]])))

    def test_dimensions(self):
        presentation(encode(dict(n=32, relators=[[]]*32)))
        for m, n in [(33, 0), (0, 33)]:
            with self.assertRaises(BudgetError):
                presentation(encode(dict(n=n, relators=[[]]*m)))

    def test_noncanonical(self):
        for a, b in [(2, 3), (0, 2), (-1, 2)]:
            matrix = [[a, 0], [0, b]]
            identity = [[1, 0], [0, 1]]
            proof = dict(U=identity, V=identity, D=matrix, free_rank=int(not a),
                         torsion=[x for x in (a, b) if x > 1])
            self.assertEqual(verdict((2, matrix), encode(proof)), "reject")

    def test_nonunit_on_kernel(self):
        for key in ("U", "V"):
            proof = dict(U=[[1]], D=[[0]], V=[[1]], free_rank=1, torsion=[])
            proof[key] = [[2]]
            self.assertEqual(verdict((1, [[0]]), encode(proof)), "reject")

    def test_row_swap(self):
        proof = dict(U=[[0, 1], [1, 0]], V=[[1]], D=[[3], [0]], free_rank=0, torsion=[3])
        self.assertEqual(verdict((1, [[0], [3]]), encode(proof)), "accept")

    def test_decode(self):
        raw = encode(self.proof)
        self.assertEqual(verdict(self.task, raw.ljust(LIMIT)), "accept")
        self.assertEqual(verdict(self.task, raw.ljust(LIMIT+1)), "over-budget")
        self.assertEqual(integer(str(2**4096-1)), 2**4096-1)
        self.assertEqual(verdict(self.task, encode([2**4096])), "over-budget")
        for bad in [b'\xff', b'NaN', b'{"U": [],' + raw[1:], b'[' * 5000]:
            self.assertEqual(verdict(self.task, bad), "reject")

    def test_sweep(self):
        self.assertEqual(run(), {("valid", "accept"): 245, ("alternative", "accept"): 245,
                                 ("wrong-claim", "reject"): 245, ("broken-witness", "reject"): 245})
